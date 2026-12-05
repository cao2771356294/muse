# 译界 · ProTranslate 网页版

适用于 GitHub Pages 的中英翻译网页，手机和电脑都可使用。

## 发布到 GitHub Pages

1. 将本目录的 `index.html`、`README.md` 和隐藏文件 `.nojekyll` 上传到仓库的 `main` 分支根目录（本项目在 `ProTranslate/` 文件夹下发布）。
2. 在仓库的 **Settings → Pages** 中设置 **Deploy from a branch → main → / (root)**，然后保存。
3. 部署完成后打开 Pages 页面显示的网址。项目站点通常是 `https://用户名.github.io/仓库名/`。

## 翻译模式

- **在线翻译（MyMemory 免费额度）**。默认启用，免 API Key，也无需下载模型。原文会发送给 MyMemory，每次最多 500 字节，并受服务额度限制。
- **在线 AI 翻译**。提供原有 AI 服务预设及自定义接口。接口需要允许当前网页跨域访问，用户在自己的浏览器中填写 API Key。领域、术语和专家精译适用于此模式。


## 本地预览

在本目录运行 `python3 -m http.server 8000`，然后打开 `http://localhost:8000/`。
