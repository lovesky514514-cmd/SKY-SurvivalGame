# 小心有诈！ · SKY-SurvivalGame

**今天也没被骗！！我的钱呢！！？**

一款 8-bit 像素风反诈生存网页小游戏。带着一万元虚拟存款，挑战三十天。

![Version](https://img.shields.io/badge/version-v0.9.4-B74334) ![Platform](https://img.shields.io/badge/platform-Web-75462E)

## 游戏特色

- 30 天生存挑战，71 个事件节点，随机事件与连锁后果。
- 根据余额动态抽取事件：余额低于 200 元时增加正常收入机会。
- 资产曲线、独立记账、止损机制与折叠式关键决定复盘。
- 棕红像素风界面、纸币下落动画及本地存档。

<p align="center"><img src="assets/icon.png" width="128" alt="小心有诈！"></p>

## 运行与部署

打开 `index.html` 即可游玩，无需安装依赖、注册账号或配置 API Key。

GitHub Pages：Settings → Pages → Deploy from a branch → `main` / `(root)` → Save。

## 测试

`python tests/regression.py`（需要 Python Playwright 和 Chromium，可使用 `CHROMIUM_PATH` 指定浏览器）。历史验收结果及未执行项见 [TESTS.md](TESTS.md)。

所有情境、概率与金额均为虚构，仅用于反诈教育体验，不代表现实诈骗发生率，不涉及真实交易。
