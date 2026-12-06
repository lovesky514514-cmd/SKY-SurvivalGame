# V0.9 验收记录

实际 Chromium / Playwright 回归结果：

- PASS：199、200、10000 元的阈值与概率边界（分别以 10000 个均匀采样点验证）；低余额及恢复阈值后的实时抽取；到期连锁事件优先。
- PASS：71 个节点、64 个基础入口（26 个收入、11 个生活、27 个风险或混合）。800 局机械策略模拟均正常结束且逐次记账一致；其中 400 局始终选原始首项的模拟均耗尽资金，另 400 局按已知数值择优的对照策略均完成 30 天、风险损失合计 0。低余额收入事件实际出现 14 次。此结果不等同于玩家测试或现实风险估计。
- PASS：收入与生活支出记账、投资连锁、资金耗尽、及时止损、模拟存储恢复、关键决定折叠、移动端横向溢出、无 JavaScript 异常及外部 HTTP 请求。
- NOT RUN：原生刷新持久化复验、真人试玩、GitHub Pages 部署。

## V0.9.1

- PASS：800 局回归及原有功能测试；图标解码、favicon 内嵌、桌面与移动端布局。
- NOT RUN：本地 file:// 刷新续玩（浏览器策略禁止访问）、真人试玩、GitHub Pages 部署。


V0.9.3: Chromium set_content, 320/390/768/1024/1366px title centering and no overflow PASS; start game 30-day progress PASS. File navigation blocked by environment; no new persistence test.

V0.9.4: Chromium set_content, 320/390/768/1024/1366px quote single-line fit and centering within content box PASS. No new gameplay or persistence tests.

## V0.9.4 源码整理复验

- PASS：移除未使用函数、状态变量、统计变量、冗余 CSS；补充核心逻辑注释。未改变事件数据、概率及存档格式。
- PASS：800 局机械策略回归，400 局首项策略耗尽资金，400 局择优策略完成挑战，风险损失合计 0；资金账本、概率边界、连锁事件、模拟存档恢复、折叠复盘、移动端溢出与 JS 异常检查均通过。
- PASS：320 / 390 / 768 / 1024 / 1366 px 下，首页、游戏、反馈、结算共 20 组截图与整理前逐像素一致（关闭动画、固定测试事件）。
- NOT RUN：真实页面刷新持久化（环境阻止页面导航）、真实玩家测试、线上部署复验。
