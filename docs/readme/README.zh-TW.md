<div align="center">

# ForeverGM Panel

**勘察場地，設計遭遇戰，讓玩家帶著值得講述的故事回去。**

![ForeverGM Panel – 一位遊戲管理員在世界地圖上方召喚巨龍](../../assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 [English](../../README.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Español](README.es.md)<br>
[Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · **繁體中文**
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 個 GM 頁面** · **12 種語言版本**

[**下載 Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**下載 Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki/ZH-TW-Home) · [安裝](#doc-installation) · [設計遭遇戰](#doc-build-an-encounter) · [玩家支援](#doc-player-support) · [伺服器管理](#doc-server-management) · [命令速查](#doc-command-reference) · [更新日誌](../../ForeverGMPanel/CHANGELOG.txt)

</div>

想象一下，玩家們來到熟悉的十字路口。今晚，路上多了一道路障，衛兵高聲示警，而另一邊正盤踞著一頭巨龍。

有了 **ForeverGM Panel**，你能在同一個遊戲內視窗勘察路口、按實際大小預覽路障，再讓衛兵開口說話。活動中途若有人求助，點幾下就能檢視角色、裝備和法術。

面板讓 **ForeverCore** 的遊戲管理員透過圖形介面使用伺服器命令。按名稱搜尋、檢視 3D 模型，或把滑鼠懸停在按鈕上檢視對應命令。

<a name="doc-choose-your-build"></a>
## 選擇版本

| 版本 | 包含內容 |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | ForeverCore 啟動器軟體包附帶的版本。包含全部 11 個頁面、3D 瀏覽器、專業工具和世界事件。 |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | 本分支的最新構建。確認標記更清晰，機器人數量設定由伺服器反饋，同時修復了死亡或幽靈形態下執行命令的問題。 |

> [!IMPORTANT]
> **GM 權限由伺服器決定。** 插件傳送的命令和手動輸入的一樣。你需要相容的 ForeverCore 伺服器和有權執行相關操作的賬號。機器人頁面使用 PlayerbotV2。

<a name="doc-installation"></a>
## 安裝

1. 退出 WoW，在上方下載 **Stable** 或 **Dev**。
2. 解壓 ZIP。開啟倉庫目錄，將**內層** `ForeverGMPanel` 資料夾複製到 `_forever_/Interface/AddOns/`。更新時替換舊版本。
3. 確認檔案位於 `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc`。
4. 啟動遊戲，在插件列表中啟用 **ForeverGM Panel**，輸入 **`/fgm`** 或點選小地圖按鈕。

**第一次使用？** 試試 `/fgm objects`，搜尋一個熟悉的場景物體。拖動模型旋轉，用滾輪縮放。無需實際擺放物體就能先熟悉瀏覽器。

<a name="doc-build-an-encounter"></a>
## 設計遭遇戰

### 🗺️ 尋找理想地點

開啟**傳送**，搜尋伺服器儲存的地點，或直接前往主城或 Forever 區域。找到合適的進場路線後，面向玩家來的方向，選擇**在此儲存**。

個人書籤會記住地圖、座標**和朝向**。給它取名為*十字路口入口*，每次修改後都能回到相同視角。書籤只儲存在本地。你還可以把玩家送到伺服器儲存的地點，即使對方已經離線。

### 🏗️ 按實際大小檢視佈景

路障在模型視窗裡可能看起來正合適，放到現場卻堵住整條路。用**物件**頁面在儲存前確認是否合適。

1. 按名稱查詢物體、開啟收藏或瀏覽附近的物體。
2. 站在打算放置佈景的位置，選擇**在世界中試放（30 秒）**。
3. 確認預覽並繞著它走一圈。臨時物體會在 30 秒後消失。
4. 位置合適後，放置一個儲存的例項。透過**移到這裡**和旋轉控制元件微調場景。

你還可以啟用物體、列出重新整理點或刪除已放置的例項。在物體密集的區域編輯前，請核實選中的重新整理點。

### 🐉 安排出場角色

開啟**生物**，搜尋衛兵並檢視實時 3D 模型。把經常出場的角色加入收藏。想看看 NPC 平時在哪裡活動時，**前往該處**會在當前地圖尋找匹配生物，找不到就使用已儲存的重新整理點。

| 場景 | 操作 |
| --- | --- |
| 排練遭遇戰 | **暫時生成**在你的位置建立臨時生物。 |
| 保留永久守門人 | **在此生成（儲存）**建立持久重新整理點。請先核對確認視窗中的模型。 |
| 提醒接近的玩家 | 選中衛兵，使用**說**或**大喊**讓它念出臺詞。 |
| 親自扮演角色 | **變形**透過模型 ID 改變外觀。**解除變形**恢復原貌。 |

### 🎪 讓節慶來到城裡

開啟**事件**，選擇**查看進行中的事件**瞭解當前活動。按名稱搜尋，或用節慶快捷選項查詢**暗月馬戲團**、**荊棘谷釣魚大賽**和季節性慶典。

啟動或停止前檢視事件詳情。兩種操作都會要求確認。修改後再次點選**查看進行中的事件**，從伺服器重新整理列表。

**第一場活動的靈感：** 把釣魚點存為書籤，在岸邊預覽幾件佈景，讓臨時 NPC 宣佈開幕。然後檢視釣魚大賽詳情，決定何時開始。

<a name="doc-player-support"></a>
## 玩家支援

### 🛡️ GM工具與玩家

玩家反饋自己卡住了。開啟**GM工具**，快速使用脫離卡死、解散坐騎、復活和修理等操作。切換到**玩家**，改動前先在 3D 檢視中核對選中的角色。

- **在幕後工作。** 控制 GM 模式、可見性、飛行和聊天徽章。用滑塊調整移動速度和角色體型。
- **調查角色問題。** 列出當前光環，檢查目標，按需使用等級、金幣和角色管理工具。
- **處理違規行為。** 禁言或封禁時選擇時長並記錄原因。

在 **Dev** 中，**擊殺**、**移除光環**、**重置冷卻時間**和**重生**都放在獨立的**謹慎使用**區域。小 **!** 標記當前需要確認的按鈕。

### 🗡️ 物品 · 找到合適的獎勵

在伺服器上按物品名稱搜尋，按品質或型別篩選結果。瀏覽護甲、武器和坐騎，在實時預覽中讓自己的角色試穿護甲或試用武器。

把活動獎品加入**最愛**，下一位獲勝者上前時可檢視最近發放的物品。你可以把物品發給自己、當前目標或指定角色，也可以郵寄或查詢誰已擁有它。

### 📖 法術、天賦和專業

搜尋伺服器法術列表或瀏覽職業法術書。選中法術，核對接受者，確認後即可教給自己或目標。也支援天賦搜尋。學習法術不會改變天賦點分配。

**正在測試製作配方？** 開啟**法術與天賦 → 專業技能**，選擇自己、玩家或機器人。無需從頭培養新工匠就能復現指定的技能點數。

| 控制元件 | 效果 |
| --- | --- |
| **學習專業** | 從學徒和 1 點技能開始。 |
| **設定等級** | 選擇 1 到 300 的技能點數，自動先學習所需等級。 |
| **最高（300）** | 學習直至大師級的所有等級並達到 300 點技能。 |
| **升滿並學習全部配方** | 新增伺服器已知的該專業全部配方。採集專業和釣魚不可用。 |
| **移除專業** | 移除專業、技能及該專業的所有已學配方。 |

面板會要求確認，並在傳送專業命令前再次核對目標。

<a name="doc-server-management"></a>
## 伺服器管理

### 📣 伺服器 · 協調維護

檢視伺服器資訊和工單，釋出公告，安排延遲重啟或停服。若隊伍還需要一分鐘結束戰鬥，可用**取消重啟或關閉**停止倒計時。同一頁面還提供過載操作。

### 🤖 機器人 · 管理 PlayerbotV2 人口

檢視報告並調整世界人口。艦隊控制允許批次上線、下線、召喚機器人或統一設定等級。在有玩家的伺服器上操作前，請確認影響範圍。

在 **Dev** 中，開啟**機器人**會向伺服器查詢當前**世界人口**設定。選擇**設定檔**可交還給伺服器配置檔案控制。

### ⌨️ 控制檯 · 儲存最常用的命令

直接執行命令、回看歷史或儲存常用命令以便下次使用。如果每場活動前都要重複同樣的檢查，可以把命令放進**已儲存的指令**。

<a name="doc-whats-new-in-dev"></a>
## Dev 有哪些新內容？

| 版本 | 主要改進 |
| --- | --- |
| **1.3.2** | **幽靈狀態也可以使用復活。** 死亡後 WoW 禁止普通發言時，面板會透過向自己傳送密語來傳送命令。感謝 Karrz 報告並修復此問題。 |
| **1.3.1** | 機器人數量由伺服器反饋，新增**設定檔**按鈕、更清晰的確認標記和獨立的**謹慎使用**區域。世界事件操作現已集中在**事件**頁面。 |
| **1.3.0 · Stable** | 新增**事件**頁面，提供節慶快捷搜尋、當前事件查詢和啟動與停止前的確認。 |

[閱讀完整更新日誌](../../ForeverGMPanel/CHANGELOG.txt)

<a name="doc-command-reference"></a>
## 命令速查

在 `/fgm` 後新增頁面名稱，即可直達相應頁面。

| 場景搭建 | 玩家支援 | 管理 |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| 快捷命令 | 操作 |
| --- | --- |
| `/fgm` 或 `/forevergm` | 顯示或隱藏面板 |
| `/fgm settings` | 開啟設定，也可右鍵點選小地圖按鈕 |
| `/fgm reset` | 重置視窗位置並顯示面板 |
| `/fgm minimap` | 顯示或隱藏小地圖按鈕 |
| `/fgm lang de` | 切換到德語。可替換為下方任意程式碼。 |
| `/fgm help` | 顯示命令幫助 |

**更喜歡用快捷鍵？** 建立包含 `/run ForeverGMPanel_Toggle()` 的宏，放到動作欄併為該位置繫結按鍵。

<details>
<summary><strong>語言和遊戲內設定</strong></summary>

選擇**選項 → 插件 → ForeverGM Panel**，或在 `/fgm lang` 後新增以下程式碼之一。

| 語言 | 程式碼 | 語言 | 程式碼 |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>命令為什麼沒有執行？</strong></summary>

- **搜尋沒有結果。** 搜尋需要查詢伺服器，請稍候。
- **戰鬥中命令出現在聊天框。** 核對命令後按回車傳送。
- **命令被拒絕。** 將滑鼠懸停在控制元件上檢視命令，請伺服器管理員核對你的賬號權限。
- **死亡後按鈕沒有響應。** Dev 1.3.2 包含針對死亡角色和幽靈形態的修復。

</details>

<details>
<summary><strong>分支和歸檔版本</strong></summary>

面板在 PlayerbotV2 伺服器模組中開發。新版本會複製到此倉庫。

- `ForeverGMPanel-dev` 跟蹤最新開發構建。
- `ForeverGMPanel-stable` 對應啟動器附帶的版本。
- `ForeverGMPanel-beta/<version>` 從 1.3.0 開始保留獨立構建。更早的改動可查閱更新日誌。

</details>

<a name="doc-guides-and-community"></a>
## 指南與社群

[英文指南](../../ForeverGMPanel/README-EN.txt) · [德文指南](../../ForeverGMPanel/README-DE.txt) · [加入 Discord](https://discord.gg/QJBM6tR3E4)

由 **Tempritscher (OxideGer)** 為 WoW Forever 社群開發。

<a name="doc-copyright-and-license"></a>
## 版權與許可

Copyright (C) 2026 Tempritscher (OxideGer)

採用[GNU 通用公共許可證第 2 版](../../LICENSE)。你可以使用、修改和分享本插件。無論是否修改，分享時都須遵守以下要求。

- 保留版權宣告和許可證。
- 清楚說明做了哪些修改。
- 按相同許可證提供完整原始碼。

不得將此程式碼冒充為自己的作品，也不得將其併入閉源專案。

<!-- translated-from: d234cdb291f0eba0f2bba289b1e1b918e0e3fa2dc1e285db0eac17f74483b2b9 -->
