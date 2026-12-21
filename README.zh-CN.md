# Otterly Health Lite 🦦 小水獭身体日记

[English](README.md) | **中文** | [日本語](README.ja.md) | [한국어](README.ko.md)

**打开就是一只知道你今天累不累的小水獭。**

HRV 四档状态、睡眠分、记心情月历、经期倒计时，一屏看完；桌面小组件一睁眼就看到。

**[▶ 零安装演示](https://magnolooo.github.io/otterly-health-lite/)** —— 不用注册，浏览器里直接玩，演示数据明确标注。
**安装 Skill**（Claude Code、Codex 等 Agent 客户端）：

```sh
npx skills add magnolooo/otterly-health-lite
```

![Otterly Health Lite 中文演示：小水獭 HRV 状态、睡眠分、心情月历与经期倒计时](docs/screenshot-zh.png)

演示页可切换 **中文 / English / 日本語 / 한국어**（默认英文），描述文案和
预览截图都会跟着语言一起换。四语截图：[English](docs/screenshot-en.png) ·
[中文](docs/screenshot-zh.png) · [日本語](docs/screenshot-ja.png) ·
[한국어](docs/screenshot-ko.png)

演示和完整版**共用同一套界面**——很浅的淡黄色、暖黄像素小水獭、大字留白、胶囊按钮。付费买的是功能（Apple 健康同步、腕温排卵预测、长期趋势解读、主题装扮、心情月报），不是 UI。

## 免费版有什么

- **HRV 身体状态四档**：超放松 / Chill / Tense / ストレス，按你自己的 HRV 分布判断，带能量条。
- **睡眠分**：时长 50 + 规律 30 + 中断 20，自动算，不用手填。
- **记心情月历**：晚上给今天选一个心情，月历里全是小水獭表情。
- **经期倒计时**：基础周期平均预计，明确标注是估算。
- **近 7 天趋势**：一周睡眠分小柱子。
- **小组件预览**：iPhone 长方形桌面小组件的样子。

## 免费 vs 完整

| | Lite（这个仓库） | Otterly Health 完整版 |
|---|---|---|
| 小水獭 HRV 状态 / 睡眠分 / 心情月历 / 经期预计 / 小组件 | ✅ 演示 + Skill | ✅ 同步你的 Apple 健康 |
| 趋势 | 近 7 天 | 长期趋势解读 |
| 腕温规律 / 排卵预测 | — | ✅ |
| 主题装扮 / 心情月报 / 梦话整理 | — | ✅ |
| 价格 | 免费 | Capafy US$4.99 一次性买断 |

**完整版：** https://capafy.ai/zh/agent/otterly-health-%E5%B0%8F%E6%B0%B4%E7%8D%AD%E6%97%A5%E8%AE%B0-apple%E5%81%A5%E5%BA%B7-hrv-%E7%9D%A1%E7%9C%A0%E5%88%86-%E5%A7%A8%E5%A6%88%E9%A2%84%E6%B5%8B-%E5%B0%8F%E7%BB%84%E4%BB%B6/6201281932
（US$4.99 一次性买断，无订阅。）

## 安装条件与边界（如实写）

- 演示什么都不用装；Skill 需要能运行 Skill 的 AI 客户端。**完整版**需要 iPhone Apple 健康，腕温需支持的 Apple Watch。
- 首次打开不自动同步，手动同步一次后自动；早上对齐昨晚睡眠。拉不到的数据如实显示，不编造。
- 演示数据是模拟的，标注「演示」，一键清除。
- **隐私**：健康数据只存你自己的空间/本地，不上传第三方、无追踪。
- 日记与自我观察工具，**非医疗器械**，不做诊断治疗建议；经期/排卵为估算。

## 姊妹项目

- [Otterly Lucky Lite](https://github.com/magnolooo/otterly-lucky-lite) —— 每日运势、电台、雷诺曼。
- [Otterly Daily Lite](https://github.com/magnolooo/otterly-daily-lite) —— 你的 AI，也该有一张日程表。

## 许可

代码与文字 MIT（见 [LICENSE](LICENSE)）。小水獭形象、素材与 UI 设计 © 作者，**不随 MIT 授权**，见 [ASSETS.md](ASSETS.md)。
