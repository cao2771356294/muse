# 译界 · ProTranslate 网页版

界面采用提供的参考 HTML。桌面显示并排的原文和译文，手机端纵向排列。工具栏包含术语表、翻译历史、模型设置与浅色／深色切换。

## GitHub Pages 部署

将 `index.html`、`styles.css`、`README.md` 和 `.nojekyll` 放在仓库的同一目录。已有 Pages 站点可直接更新对应目录。新站点在 **Settings → Pages** 选择 **Deploy from a branch → main → / (root)**。样式已编译，上传后无需在 GitHub 安装构建工具。

## 翻译服务

默认使用 MyMemory，联网即可使用，无需 API Key。原文会发送给该服务，每次最多 500 字节，且受免费额度限制。右上角「模型」可选择 DeepSeek Flash 或其他兼容 OpenAI API 的在线服务，用户在应用内输入自己的 API Key。术语与专家精译适用于在线 AI 模式。接口须允许网页跨域调用。
