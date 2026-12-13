# 巡檢報告 2026-12-14_0311（patrol-v2，正式）

## 下一輪自動處理（不用決定）

- 官網／售票「寬宏售票」這輪沒抓到任何節目連結（清單是空的或版面改了）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-14T03:11:01+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 8、部分 13、失敗 0、未讀 0 |
| 資料 | 送判讀 102 篇／圖 12 張；變更提案 9、確認一致 59、送查證 18（成立 0、與卡相同 1、查無佐證不收 17）、退回 0、漏處置 0；已過期不收 31、遠期暫存 47 |
| 寫入 | 寫入 4、add_card 拒絕 0、審查未通過 5 |
| 發布 | verified；SHA c229522e36cfe52cc851f5b406985a4bc803c8c5；Actions 49154109794 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-5 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 5；送出貼文 102 篇、圖片 12 張、正文約 36022 字
- 略過（已判讀未變動）98 篇；窗口外 63 篇
- 第二次審查：有（9 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:h.akito_1996 | 部分 | 首屏 6 篇、累積 10 篇；最新 2026-12-12T23:47:20+08:00、最舊 2026-09-27T00:04:33+08:00；捲動 2 次、停止原因 reached-window；圖片下載 20 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 7 篇；最新 2026-12-09T19:47:08+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 11 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/threads_the_rin.l… |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 4 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 11 篇；最新 2026-12-13T19:29:18+08:00、最舊 2026-12-06T14:04:00+08:00；捲動 3 次、停止原因 reached-window；圖片下載 19 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 4 篇、累積 32 篇；最新 2026-12-13T22:39:08+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 10 次、停止原因 no-new-after-3；圖片下載 33 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 6 篇、累積 17 篇；最新 2026-12-13T21:11:57+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 6 次、停止原因 reached-window；圖片下載 6 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 8 篇；最新 2026-12-11T14:25:00+08:00、最舊 2026-12-05T16:32:34+08:00；捲動 2 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 7 篇、累積 7 篇；最新 2026-12-13T03:12:44+08:00、最舊 2026-12-07T00:14:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 6 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-05-07T12:00:00+08:00、最舊 2026-05-07T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-12-13T23:13:05+08:00、最舊 2026-12-06T22:42:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 5 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-12-13T19:13:15+08:00、最舊 2026-12-05T07:27:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 5 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-13T10:13:25+08:00、最舊 2026-12-05T14:32:00+08:00；捲動 2 次、停止原因 reached-window；圖片下載 11 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/facebook_61574134… |
| facebook:mhysun | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-13T22:14:00+08:00、最舊 2026-11-30T15:34:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-14_0311/facebook_lanyang.… |
| facebook:Taichungpuppettheater | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 2 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| culture | 部分 | total 1102、fetchedAt 2026-12-13T17:53:11+08:00、戲曲紀錄 17 筆 | 資料新鮮；逐筆處置待判讀後確認 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 682 個活動、本輪有變 360、抓取 360、戲曲相關且未過期 37、延後 0、錯誤 0

## 官網與售票網站

- 臺灣戲曲中心：節目連結 12、本輪讀取 0、戲曲相關且未過期 7
- 傳藝高雄園區：節目連結 6、本輪讀取 0、戲曲相關且未過期 5
- 傳藝中心當期活動：節目連結 21、本輪讀取 0、戲曲相關且未過期 10
- 大稻埕戲苑：節目連結 1、本輪讀取 0、戲曲相關且未過期 1
- 臺北戲棚：節目連結 1、本輪讀取 1、戲曲相關且未過期 1
- udn 售票：節目連結 5、本輪讀取 0、戲曲相關且未過期 0
- 年代售票：節目連結 3、本輪讀取 0、戲曲相關且未過期 0
- 寬宏售票：節目連結 0、本輪讀取 0、戲曲相關且未過期 0
- KKTIX：最新 100 個活動中戲曲相關 0 筆

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.threads.com/@yuzhongluo/post/Dg4xf4ykj5H | 東峰歌劇團｜外台演出｜下營｜2026-12-22 正戲 未公布、2026-12-23 正戲 未公布 |  | needs-check：原文「農曆11月15、16日 國曆12月22、23日 #下營 #支援東峰歌劇團」國曆與農曆對不起來：同篇「農曆11月1… | held  |
| chg-002 | add | https://www.threads.com/@jing__1017/post/DgxHpA8E7qQ | 明華園戲劇總團｜外台演出｜台南塩埕天后宮建醮普度場｜2026-12-19 正戲 未公布 |  | reject：與 chg-005 同一場（明華園戲劇總團 12/19 塩埕天后宮普渡場），保留 chg-005。chg-005 的海… | held  |
| chg-003 | add | https://www.threads.com/@jing__1017/post/DgxHpA8E7qQ | 春美歌劇團｜外台演出｜台南塩埕天后宮建醮普度場｜2026-12-19 正戲 未公布 |  | approve：社群直接收：廟方海報（8353b264…jpg）寫「12月19日 普度當天 最高潮 明華園戲劇總團、秀琴歌劇團、春美歌… | added  |
| chg-004 | change | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02XUoAeD4auFZBnx5MpsjqM5sEruM5CQSLqZL7ZEeeSnurmw9AU2Adwhc3mD67K59ul | 明華園天字戲劇團｜外台演出｜台南市南區金華路一段358號｜2026-12-14 扮仙 18:00、2026-12-14 正戲 未公布、2026-12-15 扮仙 18:00、2026-12-15 正戲 未公布、2026-12-16 扮仙 … | time：卡 12/12 時間未公布 正戲、12/13 15:00、12/13 19:00、12/14 15:00、12/14 19:00、12/15 15:00、12/15 19:00、12/16 15:00、12/16 19:00、1… | approve：天字團官方粉專 2026-12-13 發的異動公告，比卡片來源（12-06 戲路表）新。公告圖寫「2026/12/14… | changed  |
| chg-005 | add | https://www.threads.com/@taiwaneseopera168/post/DgzjJ7kkRCc | 明華園戲劇總團｜《真命天子》｜台南市南區金華路一段392號｜2026-12-19 扮仙 19:00、2026-12-19 正戲 19:30 |  | approve：海報 f4f45801…webp 寫「115年12月19日 週六 晚上19:00 扮仙慶賀 19:30 大戲開鑼」「《… | added  |
| chg-006 | add | https://www.threads.com/@taiwaneseopera168/post/DgzjJ7kkRCc | 春美歌劇團｜塩埕天后宮建醮普度場外台演出｜塩埕天后宮｜2026-12-19 正戲 未公布 |  | reject：與 chg-003 同一場（春美歌劇團 12/19 塩埕天后宮普渡場），保留 chg-003。這筆的地點只寫「塩埕天后… | held  |
| chg-007 | add | https://www.threads.com/@taiwaneseopera168/post/DgzjJcNESvP | 明華園天字戲劇團｜南寮保安宮外台演出｜澎湖縣湖西鄉南寮村15-2號(南寮保安宮)｜2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026-12-16 正戲 未公布、2026-12-17 正戲 未公布、2026-1… |  | approve：戲路表圖 7fa16207…webp 的「12/14-12/18｜11/6-11/10」列有兩個地點：台南市南區金華路… | added  |
| chg-008 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 羅裕誴歌劇團｜《滄海神醫》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-13 正戲 19:00 |  | needs-check：原文只有「2027年~再度入選~台北保生文化祭 4月13日（滄海神醫） 羅裕誴歌劇團」，也沒有圖片。提案引文裡的「19… | held  |
| chg-009 | add | https://www.threads.com/@yuzhongluo/post/DgGCBBfD3VQ | 羅裕誴歌劇團｜《滄海神醫》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-13 正戲 19:00 |  | needs-check：與 chg-008 同一場（羅裕誴歌劇團 2027-04-13《滄海神醫》），是同一帳號 2 分鐘內發的重複貼文。引文… | held  |

## 遠期場次（超過 120 天，進入 120 天內自動重驗）

| 貼文 | 內容 |
| --- | --- |
| https://www.facebook.com/photo/?fbid=1560228489482771 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/reels_tab | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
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
| https://www.threads.com/@taiwaneseopera168/post/DfWAAt6CT5a | 烏貓戲出｜《白賊七》｜高雄中山堂劇場(高雄市左營區實踐路71號)｜2027-04-17、2027-04-18 |
| https://www.threads.com/@taiwaneseopera168/post/DfWAAt6CT5a | 薪傳歌仔戲劇團｜《封神榜．文王食子》｜高雄中山堂劇場(高雄市左營區實踐路71號)｜2027-04-24、2027-04-25 |
| https://www.opentix.life/event/2113561906438021120 | 烏貓戲出｜《白賊七》｜高雄中山堂劇場（高雄市 左營區實踐路71號）｜2027-04-17、2027-04-18 |
| https://www.opentix.life/event/2113566343072129025 | 薪傳歌仔戲劇團｜《封神榜．文王食子》｜高雄中山堂劇場（高雄市 左營區實踐路71號）｜2027-04-24、2027-04-25 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13890 | 明華園戲劇總團｜《無名霧嶼》｜臺灣戲曲中心大表演廳｜2027-04-17、2027-04-18 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13905 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳｜2027-05-22、2027-05-22、2027-05-23 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13884 | 真快樂掌中劇團X印尼蕭八山布袋戲團｜《入戲：1935》｜臺灣戲曲中心小表演廳｜2027-05-28、2027-05-29、2027-05-30 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13894 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266018 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳｜2027-05-22、2027-05-22、2027-05-23 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266017 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266014 | 明華園戲劇總團｜《無名霧嶼》｜臺灣戲曲中心大表演廳｜2027-04-17、2027-04-18 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266013 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266010 | 烏貓戲出｜《霞咪 FLASH》｜臺灣戲曲中心大表演廳｜2027-06-12、2027-06-13 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266009 | 真快樂掌中劇團X印尼蕭八山布袋戲團｜《入戲：1935》｜臺灣戲曲中心小表演廳｜2027-05-28、2027-05-29、2027-05-30 |
| https://khp.ncfta.gov.tw/home/zh-tw/What'sOn/156197 | 薪傳歌仔戲劇團｜《封神榜．文王食子》｜傳藝高雄園區（高雄市左營區軍校路51號）｜2027-04-24、2027-04-25 |
| https://khp.ncfta.gov.tw/home/zh-tw/What'sOn/156196 | 烏貓戲出｜《白賊七》｜傳藝高雄園區（高雄市左營區軍校路51號）｜2027-04-17、2027-04-18 |

## 紀錄檔

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-14_0311/state.json
- 巡檢紀錄：patrol_runs/2026-12-14_0311.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-14_0311/
- 產生時間：2026-12-14T03:41:36+08:00
