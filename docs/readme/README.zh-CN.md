<div align="center">

# ForeverGM Panel

**勘察场地，设计遭遇战，让玩家带着值得讲述的故事回去。**

![ForeverGM Panel – 一位游戏管理员在世界地图上方召唤巨龙](../../assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 [English](../../README.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Español](README.es.md)<br>
[Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · **简体中文** · [繁體中文](README.zh-TW.md)
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 个 GM 页面** · **12 种语言版本**

[**下载 Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**下载 Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki/ZH-CN-Home) · [安装](#doc-installation) · [设计遭遇战](#doc-build-an-encounter) · [玩家支持](#doc-player-support) · [服务器管理](#doc-server-management) · [命令速查](#doc-command-reference) · [更新日志](../../ForeverGMPanel/CHANGELOG.txt)

</div>

想象一下，玩家们来到熟悉的十字路口。今晚，路上多了一道路障，卫兵高声示警，而另一边正盘踞着一头巨龙。

有了 **ForeverGM Panel**，你能在同一个游戏内窗口勘察路口、按实际大小预览路障，再让卫兵开口说话。活动中途若有人求助，点几下就能查看角色、装备和法术。

面板让 **ForeverCore** 的游戏管理员通过图形界面使用服务器命令。按名称搜索、查看 3D 模型，或把鼠标悬停在按钮上查看对应命令。

<a name="doc-choose-your-build"></a>
## 选择版本

| 版本 | 包含内容 |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | ForeverCore 启动器软件包附带的版本。包含全部 11 个页面、3D 浏览器、专业工具和世界事件。 |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | 本分支的最新构建。确认标记更清晰，机器人数量设置由服务器反馈，同时修复了死亡或幽灵形态下执行命令的问题。 |

> [!IMPORTANT]
> **GM 权限由服务器决定。** 插件发送的命令和手动输入的一样。你需要兼容的 ForeverCore 服务器和有权执行相关操作的账号。机器人页面使用 PlayerbotV2。

<a name="doc-installation"></a>
## 安装

1. 退出 WoW，在上方下载 **Stable** 或 **Dev**。
2. 解压 ZIP。打开仓库目录，将**内层** `ForeverGMPanel` 文件夹复制到 `_forever_/Interface/AddOns/`。更新时替换旧版本。
3. 确认文件位于 `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc`。
4. 启动游戏，在插件列表中启用 **ForeverGM Panel**，输入 **`/fgm`** 或点击小地图按钮。

**第一次使用？** 试试 `/fgm objects`，搜索一个熟悉的场景物体。拖动模型旋转，用滚轮缩放。无需实际摆放物体就能先熟悉浏览器。

<a name="doc-build-an-encounter"></a>
## 设计遭遇战

### 🗺️ 寻找理想地点

打开**传送**，搜索服务器保存的地点，或直接前往主城或 Forever 区域。找到合适的进场路线后，面向玩家来的方向，选择**在此保存**。

个人书签会记住地图、坐标**和朝向**。给它取名为*十字路口入口*，每次修改后都能回到相同视角。书签只保存在本地。你还可以把玩家送到服务器保存的地点，即使对方已经离线。

### 🏗️ 按实际大小查看布景

路障在模型窗口里可能看起来正合适，放到现场却堵住整条路。用**物体**页面在保存前确认是否合适。

1. 按名称查找物体、打开收藏或浏览附近的物体。
2. 站在打算放置布景的位置，选择**在世界中试放（30 秒）**。
3. 确认预览并绕着它走一圈。临时物体会在 30 秒后消失。
4. 位置合适后，放置一个保存的实例。通过**移到这里**和旋转控件微调场景。

你还可以激活物体、列出刷新点或删除已放置的实例。在物体密集的区域编辑前，请核实选中的刷新点。

### 🐉 安排出场角色

打开**生物**，搜索卫兵并查看实时 3D 模型。把经常出场的角色加入收藏。想看看 NPC 平时在哪里活动时，**前往该处**会在当前地图寻找匹配生物，找不到就使用已保存的刷新点。

| 场景 | 操作 |
| --- | --- |
| 排练遭遇战 | **临时刷出**在你的位置创建临时生物。 |
| 保留永久守门人 | **在此刷出（保存）**创建持久刷新点。请先核对确认窗口中的模型。 |
| 提醒接近的玩家 | 选中卫兵，使用**说**或**大喊**让它念出台词。 |
| 亲自扮演角色 | **变形**通过模型 ID 改变外观。**解除变形**恢复原貌。 |

### 🎪 让节庆来到城里

打开**事件**，选择**查看进行中的事件**了解当前活动。按名称搜索，或用节庆快捷选项查找**暗月马戏团**、**荆棘谷钓鱼大赛**和季节性庆典。

启动或停止前查看事件详情。两种操作都会要求确认。修改后再次点击**查看进行中的事件**，从服务器刷新列表。

**第一场活动的灵感：** 把钓鱼点存为书签，在岸边预览几件布景，让临时 NPC 宣布开幕。然后查看钓鱼大赛详情，决定何时开始。

<a name="doc-player-support"></a>
## 玩家支持

### 🛡️ GM工具与玩家

玩家反馈自己卡住了。打开**GM工具**，快速使用脱离卡死、解散坐骑、复活和修理等操作。切换到**玩家**，改动前先在 3D 视图中核对选中的角色。

- **在幕后工作。** 控制 GM 模式、可见性、飞行和聊天徽章。用滑块调整移动速度和角色体型。
- **调查角色问题。** 列出当前光环，检查目标，按需使用等级、金币和角色管理工具。
- **处理违规行为。** 禁言或封禁时选择时长并记录原因。

在 **Dev** 中，**击杀**、**移除光环**、**重置冷却时间**和**重生**都放在独立的**谨慎使用**区域。小 **!** 标记当前需要确认的按钮。

### 🗡️ 物品 · 找到合适的奖励

在服务器上按物品名称搜索，按品质或类型筛选结果。浏览护甲、武器和坐骑，在实时预览中让自己的角色试穿护甲或试用武器。

把活动奖品加入**收藏**，下一位获胜者上前时可查看最近发放的物品。你可以把物品发给自己、当前目标或指定角色，也可以邮寄或查询谁已拥有它。

### 📖 法术、天赋和专业

搜索服务器法术列表或浏览职业法术书。选中法术，核对接受者，确认后即可教给自己或目标。也支持天赋搜索。学习法术不会改变天赋点分配。

**正在测试制作配方？** 打开**法术与天赋 → 专业**，选择自己、玩家或机器人。无需从头培养新工匠就能复现指定的技能点数。

| 控件 | 效果 |
| --- | --- |
| **学习专业** | 从学徒和 1 点技能开始。 |
| **设置等级** | 选择 1 到 300 的技能点数，自动先学习所需等级。 |
| **最高（300）** | 学习直至大师级的所有等级并达到 300 点技能。 |
| **升满并学习全部配方** | 添加服务器已知的该专业全部配方。采集专业和钓鱼不可用。 |
| **移除专业** | 移除专业、技能及该专业的所有已学配方。 |

面板会要求确认，并在发送专业命令前再次核对目标。

<a name="doc-server-management"></a>
## 服务器管理

### 📣 服务器 · 协调维护

查看服务器信息和工单，发布公告，安排延迟重启或停服。若队伍还需要一分钟结束战斗，可用**取消重启或关闭**停止倒计时。同一页面还提供重载操作。

### 🤖 机器人 · 管理 PlayerbotV2 人口

查看报告并调整世界人口。舰队控制允许批量上线、下线、召唤机器人或统一设置等级。在有玩家的服务器上操作前，请确认影响范围。

在 **Dev** 中，打开**机器人**会向服务器查询当前**世界人口**设置。选择**配置**可交还给服务器配置文件控制。

### ⌨️ 控制台 · 保存最常用的命令

直接执行命令、回看历史或保存常用命令以便下次使用。如果每场活动前都要重复同样的检查，可以把命令放进**已保存的命令**。

<a name="doc-whats-new-in-dev"></a>
## Dev 有哪些新内容？

| 版本 | 主要改进 |
| --- | --- |
| **1.3.2** | **幽灵状态也可以使用复活。** 死亡后 WoW 禁止普通发言时，面板会通过向自己发送密语来发送命令。感谢 Karrz 报告并修复此问题。 |
| **1.3.1** | 机器人数量由服务器反馈，新增**配置**按钮、更清晰的确认标记和独立的**谨慎使用**区域。世界事件操作现已集中在**事件**页面。 |
| **1.3.0 · Stable** | 新增**事件**页面，提供节庆快捷搜索、当前事件查询和启动与停止前的确认。 |

[阅读完整更新日志](../../ForeverGMPanel/CHANGELOG.txt)

<a name="doc-command-reference"></a>
## 命令速查

在 `/fgm` 后添加页面名称，即可直达相应页面。

| 场景搭建 | 玩家支持 | 管理 |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| 快捷命令 | 操作 |
| --- | --- |
| `/fgm` 或 `/forevergm` | 显示或隐藏面板 |
| `/fgm settings` | 打开设置，也可右键点击小地图按钮 |
| `/fgm reset` | 重置窗口位置并显示面板 |
| `/fgm minimap` | 显示或隐藏小地图按钮 |
| `/fgm lang de` | 切换到德语。可替换为下方任意代码。 |
| `/fgm help` | 显示命令帮助 |

**更喜欢用快捷键？** 创建包含 `/run ForeverGMPanel_Toggle()` 的宏，放到动作栏并为该位置绑定按键。

<details>
<summary><strong>语言和游戏内设置</strong></summary>

选择**选项 → 插件 → ForeverGM Panel**，或在 `/fgm lang` 后添加以下代码之一。

| 语言 | 代码 | 语言 | 代码 |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>命令为什么没有执行？</strong></summary>

- **搜索没有结果。** 搜索需要查询服务器，请稍候。
- **战斗中命令出现在聊天框。** 核对命令后按回车发送。
- **命令被拒绝。** 将鼠标悬停在控件上查看命令，请服务器管理员核对你的账号权限。
- **死亡后按钮没有响应。** Dev 1.3.2 包含针对死亡角色和幽灵形态的修复。

</details>

<details>
<summary><strong>分支和归档版本</strong></summary>

面板在 PlayerbotV2 服务器模块中开发。新版本会复制到此仓库。

- `ForeverGMPanel-dev` 跟踪最新开发构建。
- `ForeverGMPanel-stable` 对应启动器附带的版本。
- `ForeverGMPanel-beta/<version>` 从 1.3.0 开始保留独立构建。更早的改动可查阅更新日志。

</details>

<a name="doc-guides-and-community"></a>
## 指南与社区

[英文指南](../../ForeverGMPanel/README-EN.txt) · [德文指南](../../ForeverGMPanel/README-DE.txt) · [加入 Discord](https://discord.gg/QJBM6tR3E4)

由 **Tempritscher (OxideGer)** 为 WoW Forever 社区开发。

<a name="doc-copyright-and-license"></a>
## 版权与许可

Copyright (C) 2026 Tempritscher (OxideGer)

采用[GNU 通用公共许可证第 2 版](../../LICENSE)。你可以使用、修改和分享本插件。无论是否修改，分享时都须遵守以下要求。

- 保留版权声明和许可证。
- 清楚说明做了哪些修改。
- 按相同许可证提供完整源代码。

不得将此代码冒充为自己的作品，也不得将其并入闭源项目。

<!-- translated-from: d234cdb291f0eba0f2bba289b1e1b918e0e3fa2dc1e285db0eac17f74483b2b9 -->
