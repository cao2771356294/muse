# 币安合约成交额前20 交易机会

币安 U 本位永续合约成交额前 20 的交易机会页面，手机和电脑都可使用。

## 数据来源

- 币安公开 API，无需 API Key：`fapi.binance.com` / `www.binance.com` / `data-api.binance.vision`
- 页面打开时先读同目录的 `oi.json`（3 小时内有效），过期或失败时浏览器直接调币安接口补算
- 持仓变化：今日北京时间 0 点起的持仓量变化百分比，由 `fetch_oi.py` 对成交额前 40 的合约计算

## 自动更新

`.github/workflows/oi.yml` 每 15 分钟运行一次（GitHub Actions 只能放在仓库根目录的 `.github/workflows/`，所以它不在 `BinanceTop20/` 文件夹里）：

1. 运行 `BinanceTop20/fetch_oi.py`
2. 更新 `BinanceTop20/oi.json` 并提交回仓库

## 发布到 GitHub Pages

本项目在仓库的 `BinanceTop20/` 文件夹下发布，仓库已启用 Pages（Deploy from a branch → main → / (root)），推送后直接访问：

`https://cao2771356294.github.io/muse/BinanceTop20/`
