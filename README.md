# 徐凯 · AIGC 案例库

面向客户的 AIGC 成片案例站：25 条成片、四条内容产线、五步流程、三种合作方式。
纯静态（HTML/CSS/JS），无构建步骤，部署在 GitHub Pages。

线上：https://riches-code.github.io/xukai-aigc/

## 结构

```
index.html          页面结构（首屏 / 案例墙 / 产线 / 流程 / 合作方式 / 联系）
css/site.css        全站样式（深色 + 暖沙金）
js/site.js          案例渲染、筛选、弹层播放、导航
data/cases.js       案例数据（由 build.py 生成，改文案改这里最直接）
assets/videos/      25 条转码后的 mp4（合计约 73 MB）
assets/covers/      25 张 16:9 封面（1280 宽）
assets/og.jpg       微信/社交分享卡片
assets/wechat-qr.png 微信二维码
build.py            从 F:\视频\样片库\广告 转码视频 + 抽封面 + 生成 cases.json
```

## 更新案例

1. 把新片放进 `F:\视频\样片库\广告`
2. 在 `build.py` 的 `CASES` 里加一行：`(slug, 源文件名, 标题, 分类, 描述, 抽帧位置)`
   - 抽帧位置可写 `0.5`，也可写 `(0.52, 0.12)` 表示 52% 时间点 + 竖向裁切偏移
3. `py build.py` → 生成 `assets/videos`、`assets/covers`、`cases.json`
4. 把 `cases.json` 转成 `data/cases.js`（`window.CASES = …`），或直接手改 `data/cases.js`
5. `git add -A && git commit && git push`

## 转码参数

竖版 `scale=-2:'min(960,ih)'`、横版 `scale='min(1280,iw)':-2`，`crf 30`、`aac 64k`、`+faststart`。
微信内置浏览器只认 H.264 + AAC，所以统一走这套。
