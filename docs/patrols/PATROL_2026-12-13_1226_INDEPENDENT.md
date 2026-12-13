# 巡檢報告 2026-12-13_1226（patrol-v2，正式）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-13T12:26:11+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 8、部分 13、失敗 0、未讀 0 |
| 資料 | 送判讀 69 篇／圖 2 張；變更提案 30、確認一致 0、送查證 16（成立 4、與卡相同 0、查無佐證不收 12）、退回 0、漏處置 0；已過期不收 14、遠期暫存 33 |
| 寫入 | 寫入 6、add_card 拒絕 0、審查未通過 24 |
| 發布 | verified；SHA 4032dd8db762c5da40ee861b0f3e55477a5d2b23；Actions 49068860661 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-5 | get_session self：effort=medium（本工作階段早上回報值） |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 3；送出貼文 69 篇、圖片 2 張、正文約 19809 字
- 略過（已判讀未變動）69 篇；窗口外 81 篇
- 第二次審查：有（30 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:h.akito_1996 | 部分 | 首屏 9 篇、累積 9 篇；最新 2026-12-12T23:47:20+08:00、最舊 2026-09-27T00:04:33+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 10 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 5 篇；最新 2026-12-09T19:47:08+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/threads_the_rin.l… |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 3 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-13T02:16:48+08:00、最舊 2026-12-13T00:33:04+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 4 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-13T12:17:37+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 0 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 8 篇、累積 8 篇；最新 2026-12-12T01:21:30+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 2 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-11T14:25:00+08:00、最舊 2026-12-09T13:03:04+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 5 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 7 篇、累積 11 篇；最新 2026-12-12T12:27:30+08:00、最舊 2026-12-03T14:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 10 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-05-07T12:00:00+08:00、最舊 2026-05-07T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 18 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 2 篇、累積 10 篇；最新 2026-12-12T12:27:52+08:00、最舊 2026-12-01T16:59:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 4 篇、累積 12 篇；最新 2026-12-12T12:28:02+08:00、最舊 2026-11-19T21:53:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 16 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-12-11T12:28:13+08:00、最舊 2026-11-30T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 12 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/facebook_61574134… |
| facebook:mhysun | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 部分 | 首屏 3 篇、累積 7 篇；最新 2026-12-11T12:28:46+08:00、最舊 2026-11-19T10:01:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 11 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1226/facebook_lanyang.… |
| facebook:Taichungpuppettheater | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 2 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| culture | 部分 | total 1144、fetchedAt 2026-12-12T20:04:45+08:00、戲曲紀錄 19 筆 | 資料新鮮；逐筆處置待判讀後確認 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 724 個活動、本輪有變 435、抓取 250、戲曲相關且未過期 32、延後 185、錯誤 0

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.threads.com/@jing__1017/post/Dg0QNHtE75Q | 秀琴歌劇團｜外台演出｜林園鳳聖宮｜2026-12-13 扮仙 18:00 |  | needs-check：內容正確：原文『⛩️ 林園鳳聖宮…⏰ 12/13晚上 6:00 扮仙』，12/13 18:00 扮仙、秀琴歌劇團、林園… | held  |
| chg-002 | add | https://www.threads.com/@jing__1017/post/Dfb76NniZzO | 未公布｜《三王京彩會名伶 安捷盛會－京、豫、歌仔戲之公益匯演》｜大稻埕戲苑 9F 劇場｜2027-01-09 正戲 14:00 |  | reject：跟 chg-023 是同一場：2027/1/9 14:00 大稻埕戲苑 9F《三王京彩會名伶 安捷盛會》。chg-02… | held  |
| chg-003 | add | https://www.facebook.com/photo/?fbid=122315789156250015 | 明華園星字戲劇團｜《斷案青天－陰錯陽差》｜高雄中山堂劇場戶外陽光草坪｜2026-12-13 正戲 19:00 |  | approve：原文『12/13（日）明華園星字戲劇團《斷案青天－陰錯陽差》』、『每場次開演時間｜19:00』、『演出地點｜高雄中山堂… | added  |
| chg-004 | add | https://www.threads.com/@jing__1017/post/Df7IaxPCXZ6 | 烏貓戲出｜《白賊七》粉絲見面會｜浸劇場（高雄市鼓山區裕豐里慶豐街 18 號 2 樓）｜2026-12-19 其他 14:30 |  | approve：原文『日期：2026 年 12 月 19 日（六） 時間：14:30 – 16:30』、『地點：浸劇場（高雄市鼓山區裕… | added  |
| chg-005 | add | https://www.facebook.com/lanyang.opera/reels_tab | 蘭陽戲劇團｜《楊宗保與穆桂英》｜基隆表演藝術中心 演藝廳（基隆市中正區信一路181號）｜2026-12-13 正戲 14:30 |  | needs-check：內容正確：海報判讀『蘭陽戲劇團《楊宗保與穆桂英》12/13 (Sun.) 14:30 基隆表演藝術中心 演藝廳』。但備… | held  |
| chg-006 | add | https://www.threads.com/@jing__1017/post/DgFuantExzL | 秀琴歌劇團｜外台演出｜鳳聖宮 高雄市林園區漁港路100號旁邊｜2026-12-13 扮仙 18:00 |  | reject：跟 chg-001 是同一場（秀琴歌劇團、林園鳳聖宮、12/13 18:00 扮仙）；備份也已有卡 auto-2026… | held  |
| chg-007 | add | https://www.threads.com/@jing__1017/post/DgFuantExzL | 秀琴歌劇團｜《范蠡獻西施》｜鹽埕天后宮 (臺南市南區鹽埕路291巷15號)｜2026-12-19 正戲 未公布 |  | needs-check：內容正確：戲路表『農曆11/11 國曆12/19 《范蠡獻西施》 鹽埕天后宮 (臺南市南區鹽埕路291巷15號)』。但… | held  |
| chg-008 | add | https://www.threads.com/@jing__1017/post/DgFuantExzL | 秀琴歌劇團｜外台演出｜崑崙宮 台南市仁德區上崙里德崙路456號｜2026-12-24 扮仙 18:00 |  | approve：戲路表第3列『農曆11/16 國曆12/24 崑崙宮 台南市仁德區上崙里德崙路456號 ＊晚上6:00 扮仙』，12/… | added  |
| chg-009 | add | https://www.threads.com/@jing__1017/post/DgFuantExzL | 秀琴歌劇團｜外台演出｜雙良宮 台南公園停車場｜2026-12-26 扮仙 17:30 |  | approve：戲路表第4列『農曆11/18 國曆12/26 雙良宮 台南公園停車場 ＊下午5:30 扮仙』，12/26 17:30 … | added  |
| chg-010 | add | https://www.threads.com/@jing__1017/post/DgFuantExzL | 秀琴歌劇團｜外台演出｜忠興宮 高雄市湖內區中正路二段602號｜2027-01-01 扮仙 17:30、2027-01-02 扮仙 17:30、2027-01-03 扮仙 17:30 |  | approve：戲路表第5列『農曆11/24~11/26 國曆116/1/1~1/3 忠興宮 高雄市湖內區中正路二段602號 ＊下午5… | added  |
| chg-011 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜尖山顯濟殿(澎湖縣湖西鄉尖山29-6號)｜2026-12-13 正戲 未公布 |  | needs-check：尖山顯濟殿出現在戲路表每列的『第2行』或分號後面：第1列寫『同列第2行 澎湖縣湖西鄉尖山29-6號』，第3列寫『12/… | held  |
| chg-012 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜天后宮普渡場(台南市南區金華路一段358號)｜2026-12-13 正戲 未公布、2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026-12-16 正戲 未公布、2026-12-17… |  | needs-check：內容正確：戲路表第3、4列 12/12-12/13 和 12/14-12/18 都在天后宮普渡場（台南市南區金華路一段… | held  |
| chg-013 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜南寮保安宮(澎湖縣湖西鄉南寮村15-2號)｜2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026-12-16 正戲 未公布、2026-12-17 正戲 未公布、2026-12-18 … |  | needs-check：南寮保安宮在第4列分號後面（第二欄）：『12/14-12/18 …(天后宮普渡場)；澎湖縣湖西鄉南寮村15-2號(南寮… | held  |
| chg-014 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜台南市後壁區下茄苳4號｜2026-12-22 正戲 未公布 |  | needs-check：『台南市後壁區下茄苳4號』在第5列分號後面（第二欄）：『12/22 …(金龍殿)；台南市後壁區下茄苳4號』，跟金龍殿同… | held  |
| chg-015 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜金龍殿(台南市安平區古堡街58號)｜2026-12-22 正戲 未公布、2026-12-23 正戲 未公布、2026-12-24 正戲 未公布 |  | needs-check：內容正確：第5列 12/22 和第6列『12/23-12/24 …(金龍殿)』，金龍殿 12/22–12/24 三天。… | held  |
| chg-016 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園戲劇總團｜《李靖斬龍》｜基隆市仁愛區國門廣場｜2026-12-25 正戲 19:00 |  | needs-check：內容正確：第7列『奕萱外調戶外演出 明華園戲劇總團《李靖斬龍》 12/25 晚上7:00 基隆市仁愛區國門廣場』，劇團… | held  |
| chg-017 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜東南宮(屏東縣東港鎮共和街1號)｜2026-12-26 正戲 未公布 |  | needs-check：內容正確：第8列『12/26 農曆11/18 屏東縣東港鎮東港里共和街1號(東港東南宮)』。但備份已有卡 auto-2… | held  |
| chg-018 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜慈濟宮(高雄市湖內區信義路255號)｜2026-12-31 正戲 未公布 |  | needs-check：內容正確：第9列『12/31 農曆11/23 高雄市湖內區信義路255號(慈濟宮)』。但備份已有卡 auto-2026… | held  |
| chg-019 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜高雄市大寮區拷潭路(174-1號)｜2027-01-01 正戲 未公布、2027-01-02 正戲 未公布、2027-01-03 正戲 未公布 |  | needs-check：第10列判讀寫『1/1-1/13 農曆11/24-11/26』，國曆和農曆互相矛盾；照農曆換算是 1/1–1/3，提案… | held  |
| chg-020 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜外台演出｜烏崁靖海宮(澎湖縣馬公市烏崁里72號)｜2027-01-05 正戲 未公布、2027-01-06 正戲 未公布、2027-01-07 正戲 未公布、2027-01-08 正戲 未公布、2027-01-09 正戲… |  | needs-check：內容正確：第11列『1/5-1/13 … 烏崁靖海宮，第一波演出時間1/5-1/13、第二波演出時間1/16-1/18… | held  |
| chg-021 | add | https://www.opentix.life/event/2085264572835840001 | 唐美雲歌仔戲團｜《南都幽靈夜譚》｜衛武營國家藝術文化中心歌劇院（高雄市 鳳山區三多一路1號）｜2026-12-13 正戲 14:30 |  | needs-check：內容正確：OPENTIX『場次：2026-12-13 14:30｜地點：衛武營國家藝術文化中心歌劇院』。但備份已有卡 … | held  |
| chg-022 | add | https://www.opentix.life/event/2081542988953264129 | 唐美雲歌仔戲團｜《南都幽靈夜譚》｜臺中國家歌劇院大劇院（臺中市 西屯區惠來路二段101號）｜2026-12-26 正戲 14:30、2026-12-27 正戲 14:30 |  | needs-check：內容正確：OPENTIX 12/26、12/27 都是 14:30，臺中國家歌劇院大劇院。但備份已有卡 tmy-tc-… | held  |
| chg-023 | add | https://www.opentix.life/event/2118224839110914049 | 安捷管理顧問股份有限公司｜三王京彩會名伶 安捷盛會-京、豫、歌仔戲之公益匯演｜大稻埕戲苑（臺北市 大同區迪化街一段21號9樓）｜2027-01-09 正戲 14:00 |  | needs-check：日期、時間、地點對得上：OPENTIX『場次：2027-01-09 14:00｜地點：大稻埕戲苑』。但這場是『京、豫、… | held  |
| chg-024 | add | https://www.opentix.life/event/2127728757512794112 | 上西園掌中劇團｜《古城會》｜恆春文化中心劇場館表演廳（屏東縣 恆春鎮東門路1巷18號1樓）｜2027-01-09 正戲 14:30 |  | needs-check：內容正確：OPENTIX『上西園掌中劇團《古城會》』『場次：2027-01-09 14:30｜地點：恆春文化中心劇場館… | held  |
| chg-025 | add | https://www.opentix.life/event/2122158147577700353 | 臺北木偶劇團｜《天寶圖》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-01-16 正戲 14:00 |  | needs-check：內容正確：OPENTIX『【掌中戲】臺北木偶劇團《天寶圖》』『2027-01-16 14:00｜大稻埕戲苑曲藝場』、『… | held  |
| chg-026 | add | https://www.opentix.life/event/2121084985763876864 | 國立傳統藝術中心（臺灣戲曲中心）｜小羊圍爐｜臺灣戲曲中心臺灣音樂館B1視聽室（臺北市 士林區文林路751號）｜2027-01-30 其他 10:30、2027-01-30 其他 14:30、2027-01-31 其他 10:30 |  | approve：OPENTIX 三個場次『2027-01-30 10:30』『2027-01-30 14:30』『2027-01-31… | added  |
| chg-027 | add（查證成立） | https://www.opentix.life/event/2123316650408214529（原貼文 https://www.facebook.com/sunhope.fans/posts/pfbid02zkpAWpWjRa6aKHsTVk76hmjcZxUQGVxmzSpLNFxk4kPojcDuZMxuGtd5FbrVKX2Nl） | 尚和歌仔戲劇團｜《驫．馬的心事》名駒與牠們的英雄（上集）｜田和越．茶劇場｜2026-12-13 正戲 13:30、2026-12-13 正戲 16:30 |  | needs-check：內容正確：原文『12/13( 日)下午場13:30演出』『12/13( 日)暮光場16:30演出』，地點田和越．茶劇場… | held  |
| chg-028 | add（查證成立） | https://cloud.culture.tw/frontsite/inquiry/eventInquiryAction.do?method=showEventDetail&uid=6aaacec826b324165c32e41c（原貼文 https://www.opentix.life/event/2099337927309197313） | 烏貓戲出｜《燈殼樓的委託-小戲蟲拜先生》｜大稻埕戲苑曲藝場｜2026-12-13 正戲 14:30 |  | needs-check：內容正確：iCulture 列出『2026-12-13 14:30 ~ 15:30』大稻埕戲苑曲藝場（12/13 11… | held  |
| chg-029 | add（查證成立） | https://cloud.culture.tw/frontsite/inquiry/eventInquiryAction.do?method=showEventDetail&uid=6af3500526b3245efc7537be（原貼文 https://www.opentix.life/event/2117448495120871425） | 三昧堂創意木偶團隊｜重生 布袋戲音樂劇｜嘉義縣表演藝術中心實驗劇場｜2027-01-10 正戲 14:00 |  | needs-check：內容正確：iCulture『重生 布袋戲音樂劇』『2027-01-10 14:00 ~ 16:30』嘉義縣表演藝術中心… | held  |
| chg-030 | add（查證成立） | https://cloud.culture.tw/frontsite/inquiry/eventInquiryAction.do?method=showEventDetail&uid=6b15950e26b3245efc753917（原貼文 https://www.opentix.life/event/2127365738163011585） | 全樂閣木偶劇團｜武俠新篇章《俠虎征途》｜恆春文化中心劇場館表演廳｜2027-01-23 正戲 19:30 |  | needs-check：日期、時間、地點對得上：『2027-01-23 19:30 ~ 21:30 屏東縣恆春鎮東門路1巷18號1樓』。但原文… | held  |

## 遠期場次（超過 120 天，進入 120 天內自動重驗）

| 貼文 | 內容 |
| --- | --- |
| https://www.facebook.com/photo/?fbid=1560228489482771 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/reels_tab | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.threads.com/@taiwaneseopera168/post/DfWAAt6CT5a | 烏貓戲出｜《白賊七》｜高雄中山堂劇場(高雄市左營區實踐路71號)｜2027-04-17、2027-04-18 |
| https://www.threads.com/@taiwaneseopera168/post/DfWAAt6CT5a | 薪傳歌仔戲劇團｜《封神榜．文王食子》｜高雄中山堂劇場(高雄市左營區實踐路71號)｜2027-04-24、2027-04-25 |
| https://www.threads.com/@jing__1017/post/DfzIPO8E6F0 | 烏貓戲出｜《白賊七》｜高雄中山堂劇場｜2027-04-17、2027-04-18 |
| https://www.threads.com/@jing__1017/post/DfzIPO8E6F0 | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
| https://www.threads.com/@taiwaneseopera168/post/Df1HM9wEdDa | 烏貓戲出｜《白賊七》｜高雄中山堂劇場｜2027-04-17、2027-04-18 |
| https://www.threads.com/@taiwaneseopera168/post/Df1HM9wEdDa | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 羅裕誴歌劇團｜《滄海神醫》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-13 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 秀琴歌劇團｜《林投姐》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-14 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 秀琴歌劇團｜《盤絲洞》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-15 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 孫凱琳歌劇團｜恨鎖天倫夢｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-16 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 孫凱琳歌劇團｜情渡千年｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-17 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 民安歌劇團｜包公審烏盆｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-18 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 鴻明歌劇團｜一文錢｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-19 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 國立臺灣戲曲學院歌仔戲學系高職部｜《魚美人》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-21 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 國立臺灣戲曲學院歌仔戲學系學院部｜《鐵面情》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-22 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 小金枝歌劇團｜一念恩仇｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-23 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 唐美雲歌仔戲團青年團｜哪吒傳｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-24 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 明華園玄字戲劇團｜三打白骨精｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-26 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 蘭陽戲劇團｜福氣臨門｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-28 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 保安宮杏壇歌仔戲社｜宋宮秘史｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-29 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 臺北市永樂國小歌仔戲劇團｜義女情｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-30 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 文惜歌仔戲劇團｜《龍鳳餅》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-01 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 陳麗香歌仔戲團｜雙遊庵｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-02 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 一心戲劇團｜《刺客列傳魚腸劍》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-03 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 李靜芳歌仔戲團｜穆桂英破洪州(祭祀公業吳家記酬神戲)｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-04 |
| https://www.threads.com/@yuzhongluo/post/DgGCBBfD3VQ | 羅裕誴歌劇團｜《滄海神醫》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-13 |
| https://www.threads.com/@yuzhongluo/post/DgGCBBfD3VQ | 文惜歌仔戲劇團｜《龍鳳餅》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-01 |
| https://www.threads.com/@jing__1017/post/DgXjFq1IZU6 | 薪傳歌仔戲劇團｜《鎖麟囊》｜高雄左營中山堂劇場｜2027-06-05、2027-06-06 |
| https://www.threads.com/@jing__1017/post/DgXjFq1IZU6 | 薪傳歌仔戲劇團｜《通靈先生》｜臺北-城市舞臺｜2027-12-25、2027-12-26 |
| https://www.threads.com/@jing__1017/post/DgZyrnSE-at | 烏貓戲出｜《霞咪 FLASH》｜大表演廳｜2027-06-12、2027-06-13 |
| https://www.opentix.life/program/2113566343072129025 | 薪傳歌仔戲劇團｜【2027戲曲新秀專場舞臺】薪傳歌仔戲劇團《封神榜．文王食子》｜高雄中山堂劇場（高雄市左營區實踐路71號）｜2027-04-24、2027-04-25 |

## 紀錄檔

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-13_1226/state.json
- 巡檢紀錄：patrol_runs/2026-12-13_1226.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-13_1226/
- 產生時間：2026-12-13T12:54:30+08:00
