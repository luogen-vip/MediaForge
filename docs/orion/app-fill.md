# Orion App 内提交填写表（中文对照）

> 正式提交请在 Orion Store App 的表单中填写；点“生成 GitHub Issue”后，App 才会记录本地提交次数与 XP，随后在浏览器打开新 Issue 并提交。

## 基础选择

- **平台（Platform）**：`Android`（页面一般显示为 Android）
- **来源模式**：选“**从仓库**”（From repo），不要选“Obtainium 导出 / Obtainium JSON”。

## 1. 来源（Source）

| App 页面中文 | 对应英文 | 填写内容 |
|---|---|---|
| 仓库链接 | Repo URL | `https://github.com/luogen-vip/MediaForge` |

## 2. 详情（Details）

| App 页面中文 | 对应英文 | 填写内容 |
|---|---|---|
| 应用名称 | App name / Name | `媒体格式工坊` |
| 分类 | Category | 选“**媒体**”；后台值为 `Media` |
| 作者 / 开发者或作者 | Author | `luogen-vip` |
| 应用 ID | App ID | 自动生成，应为 `media-forge` |

## 3. 商店资料（Store listing）

| App 页面中文 | 对应英文 | 填写内容 |
|---|---|---|
| 简介 | Description | 粘贴下面这段英文：<br>`Offline Android media toolkit for video-to-audio conversion, audio transcoding, video conversion, image format conversion, resizing, cropping, watermark removal and real format detection. Built with Kotlin, Jetpack Compose and FFmpegKit.` |
| 图标链接 | Icon URL | `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/icons/icon-512.png` |

## 4. 发布（Release）

| App 页面中文 | 对应英文 | 填写内容 |
|---|---|---|
| Android 包名 / 包名 | Package name | `com.logan.mediaforge` |
| 发布关键字 / 发布资源关键字 | Release keyword | `MediaForge` |

## 5. 截图链接（Screenshots）

已从你提供的真机截图中选用 3 张，按顺序填入截图链接区：

1. 视频转换参数页：
   `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/screenshots/1-convert.webp`
2. 转换任务中心：
   `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/screenshots/2-tasks.webp`
3. 图片去水印页：
   `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/screenshots/3-watermark.webp`

提交前确认三张截图缩略图都能正常显示；不需要再勾选“无截图确认 / 源仓库与 F-Droid 暂无截图，直接提交”。

## 提交动作

1. 在 Orion App 内确认仓库链接、应用名称、分类、作者、简介、图标、包名、发布关键字和截图填写无误。
2. 确认三张截图缩略图正常显示。
3. 点击“**生成 GitHub Issue**”（Generate GitHub issue）。
4. 弹出提示后点击“**打开 GitHub Issue**”（Open GitHub issue）。
5. 在浏览器中确认 Issue 正文 JSON 与 `docs/orion/submission.json` 一致，然后提交 Issue。
6. 新 Issue 提交后，把链接回填到本目录的 `submission-issue-url.txt`。
