#!/usr/bin/env python3
"""
MediaForge 构建期模型准备脚本（GitHub Actions 兜底路径）。

LaMa 去水印模型通常已直接提交在 app/src/main/assets/；本脚本只在模型缺失时
联网下载并做移动端兼容的权重量化。onnxruntime 固定 1.19.2，与 App 打包的
onnxruntime-android 版本保持一致。
"""
import os
import sys
import urllib.request

import numpy as np
import onnx
from onnx import numpy_helper, TensorProto

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "app", "src", "main", "assets")
LAMA_OUT = os.path.join(ASSETS, "inpaint_model.onnx")

LAMA_URLS = [
    "https://huggingface.co/Carve/LaMa-ONNX/resolve/main/lama_fp32.onnx",
    "https://hf-mirror.com/Carve/LaMa-ONNX/resolve/main/lama_fp32.onnx",
]


def download_stream(urls, out, min_bytes):
    if os.path.exists(out) and os.path.getsize(out) > min_bytes:
        print(f"cached: {out} ({os.path.getsize(out) >> 20} MB)")
        return True
    for url in urls:
        try:
            print(f"downloading {url} ...", flush=True)
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=600) as resp, open(out, "wb") as f:
                total = 0
                while True:
                    chunk = resp.read(1 << 22)
                    if not chunk:
                        break
                    f.write(chunk)
                    total += len(chunk)
                    if total % (50 << 20) < (1 << 22):
                        print(f"  downloaded {total >> 20} MB", flush=True)
            if os.path.getsize(out) > min_bytes:
                print(f"downloaded {os.path.getsize(out)} bytes")
                return True
        except Exception as e:
            print(f"  failed: {e}", flush=True)
    return False


def quantize_conv_weights(model):
    """Conv 权重逐输出通道 int8 + DequantizeLinear（QDQ），不产生移动端不支持的 QOperator 节点。"""
    g = model.graph
    added_dq = {}
    n_q = 0
    for node in g.node:
        if node.op_type != "Conv" or len(node.input) < 2:
            continue
        wname = node.input[1]
        if wname in added_dq:
            node.input[1] = added_dq[wname]
            continue
        init = next((i for i in g.initializer if i.name == wname), None)
        if init is None:
            continue
        w = numpy_helper.to_array(init)
        if w.ndim != 4:
            continue
        wmax = np.max(np.abs(w), axis=(1, 2, 3)).astype(np.float32)
        wmax[wmax == 0] = 1e-8
        best_scale = wmax / 127.0
        best_err = None
        for k in (0.8, 0.9, 1.0):
            sc = wmax * k / 127.0
            wq_try = np.clip(np.round(w / sc[:, None, None, None]), -127, 127)
            err = float(np.sum((wq_try * sc[:, None, None, None] - w) ** 2))
            if best_err is None or err < best_err:
                best_err = err
                best_scale = sc
        scale = best_scale.astype(np.float32)
        wq = np.clip(np.round(w / scale[:, None, None, None]), -127, 127).astype(np.int8)
        g.initializer.remove(init)
        wq_init = numpy_helper.from_array(wq, name=wname + "_i8")
        scale_init = numpy_helper.from_array(scale, name=wname + "_scale")
        g.initializer.extend([wq_init, scale_init])
        dq = onnx.helper.make_node(
            "DequantizeLinear",
            inputs=[wq_init.name, scale_init.name],
            outputs=[wname + "_dq"], axis=0, name=wname + "_dq_node",
        )
        idx = list(g.node).index(node)
        g.node.insert(idx, dq)
        node.input[1] = wname + "_dq"
        added_dq[wname] = wname + "_dq"
        n_q += 1
    print(f"conv-quantized {n_q} Conv weights (weight-only int8 QDQ)")
    return model


def assert_mobile_safe(path):
    """校验模型不含 onnxruntime-android CPU EP 不支持的量化算子。"""
    model = onnx.load(path)
    ops = {}
    for n in model.graph.node:
        ops[n.op_type] = ops.get(n.op_type, 0) + 1
    bad = [op for op in ops if op in ("ConvInteger", "MatMulInteger", "QLinearConv",
                                      "QLinearMatMul", "DynamicQuantizeLinear")]
    if bad:
        raise RuntimeError(f"模型包含移动端不支持的量化算子: {bad}")
    print(f"op check ok: {path} 无移动端不兼容算子")


def verify_lama(path):
    import onnxruntime as ort
    sess = ort.InferenceSession(path, providers=["CPUExecutionProvider"])
    names = [i.name for i in sess.get_inputs()]
    img = (np.random.rand(1, 3, 512, 512) * 0.9 + 0.05).astype(np.float32)
    msk = np.zeros((1, 1, 512, 512), np.float32)
    msk[:, :, 200:300, 200:300] = 1.0
    out = sess.run(None, {names[0]: img, names[-1]: msk})[0]
    assert out.shape == (1, 3, 512, 512), f"bad shape {out.shape}"
    assert np.isfinite(out).all()
    print(f"verify ok: output range [{out.min():.1f}, {out.max():.1f}]")


def build_lama():
    if os.path.exists(LAMA_OUT) and os.path.getsize(LAMA_OUT) > 10_000_000:
        print(f"assets already bundled: {LAMA_OUT} ({os.path.getsize(LAMA_OUT) >> 20} MB), skip download")
        assert_mobile_safe(LAMA_OUT)
        verify_lama(LAMA_OUT)
        return 0
    fp32 = "/tmp/lama_fp32.onnx"
    if not download_stream(LAMA_URLS, fp32, 100_000_000):
        print("LAMA DOWNLOAD FAILED -> no inpaint model, app will use built-in algorithm")
        return 0
    model = onnx.load(fp32)
    model = quantize_conv_weights(model)
    onnx.save(model, LAMA_OUT)
    try:
        assert_mobile_safe(LAMA_OUT)
        verify_lama(LAMA_OUT)
        print(f"BUNDLED {LAMA_OUT} ({os.path.getsize(LAMA_OUT) >> 20} MB)")
    except Exception as e:
        print(f"quantized verify failed: {e} -> remove")
        if os.path.exists(LAMA_OUT):
            os.remove(LAMA_OUT)
    return 0


def main() -> int:
    os.makedirs(ASSETS, exist_ok=True)
    build_lama()
    return 0


if __name__ == "__main__":
    sys.exit(main())
