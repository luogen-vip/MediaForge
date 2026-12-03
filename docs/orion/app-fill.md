# Orion App 内提交填写表

> 正式提交请在 Orion Store App 的表单中填写；点“生成 GitHub Issue”后，App 才会记录本地提交次数与 XP，随后在浏览器打开新 Issue 并提交。

## 基础选择

- 平台：Android
- 来源模式：From repo / 从仓库（不要选 Obtainium）

## 1. Source（仓库地址）

- Repo URL: `https://github.com/luogen-vip/MediaForge`

## 2. Details（详情）

- Name: `媒体格式工坊`
- Category: `Media`
- Author: `luogen-vip`
- App ID: 自动生成，应为 `media-forge`

## 3. Store listing（商店展示）

- Description:
  `Offline Android media toolkit for video-to-audio conversion, audio transcoding, video conversion, image format conversion, resizing, cropping, watermark removal and real format detection. Built with Kotlin, Jetpack Compose and FFmpegKit.`
- Icon URL:
  `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/icons/icon-512.png`

## 4. Release（发布识别）

- Package name: `com.logan.mediaforge`
- Release keyword: `MediaForge`

## 5. Screenshots（截图待补充）

当前目录 JSON 中截图列表为空。Orion 表单允许勾选“无截图确认”后提交，但正式上架前建议补 3 张真机截图。安装 v1.4.6 后，建议在手机上截取并上传到仓库 `assets/screenshots/`，再把公开直链填入：

1. 转换页（视频/音频参数与输出格式）
2. 任务页（任务进度、结果预览或播放条）
3. 图片/去水印/识别页（任选一个最能展示核心能力的页面）

截图直链格式：

- `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/screenshots/1-convert.png`
- `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/screenshots/2-tasks.png`
- `https://raw.githubusercontent.com/luogen-vip/MediaForge/main/assets/screenshots/3-tool.png`

如果暂时不补截图，在截图区勾选“无截图确认 / no screenshots”选项后再提交。

## 提交动作

1. 在 Orion App 内确认仓库、描述、图标、包名、关键词和分类填写无误。
2. 如果截图已上传，确认三张截图缩略图正常显示；若审核表单要求必须有截图，请先补截图再提交。
3. 点击 `Generate GitHub issue / 生成 GitHub Issue`。
4. 弹出提示后点击 `Open GitHub issue / 打开 GitHub Issue`。
5. 在浏览器中确认 Issue 正文 JSON 与 `docs/orion/submission.json` 一致，然后提交 Issue。
6. 新 Issue 提交后，把链接回填到本目录的 `submission-issue-url.txt`。
