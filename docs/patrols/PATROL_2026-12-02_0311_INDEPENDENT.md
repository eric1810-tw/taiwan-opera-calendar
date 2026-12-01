# 巡檢報告 2026-12-02_0311（patrol-v2，正式）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-02T03:11:34+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 4、部分 17、失敗 0、未讀 0 |
| 資料 | 送判讀 74 篇／圖 7 張；變更提案 6、確認一致 16、送查證 15（成立 1、與卡相同 0、查無佐證不收 14）、退回 0、漏處置 0；已過期不收 3、遠期暫存 35 |
| 寫入 | 寫入 2、add_card 拒絕 4、審查未通過 0 |
| 發布 | verified；SHA f7a66c5e91ff74c4fd91a6aa66cc98b26123bc08；Actions 46727422635 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-5 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 3；送出貼文 74 篇、圖片 7 張、正文約 14728 字
- 略過（已判讀未變動）54 篇；窗口外 79 篇
- 第二次審查：有（6 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 部分 | 首屏 4 篇、累積 17 篇；最新 2026-12-01T23:06:31+08:00、最舊 2026-11-12T22:16:50+08:00；捲動 1 次、停止原因 reached-window；圖片下載 18 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_joe_huang… |
| threads:h.akito_1996 | 部分 | 首屏 7 篇、累積 7 篇；最新 2026-12-02T01:39:11+08:00、最舊 2026-09-27T00:04:33+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 4 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 5 篇；最新 2026-11-26T18:08:05+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 6 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_the_rin.l… |
| threads:xuefeng_lu_ | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-02T03:03:59+08:00、最舊 2026-11-26T13:01:03+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 0 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_xuefeng_l… |
| threads:yuzhongluo | 部分 | 首屏 5 篇、累積 5 篇；最新 2026-12-02T01:14:26+08:00、最舊 2026-12-01T23:27:56+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-02T00:47:37+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 0 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 7 篇、累積 7 篇；最新 2026-12-02T00:41:20+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 5 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-02T01:19:36+08:00、最舊 2026-11-27T13:55:30+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 5 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_yolin1991… |
| threads:yilan_taiwan | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-11-25T23:54:46+08:00、最舊 2026-11-20T16:14:20+08:00；捲動 1 次、停止原因 reached-window；圖片下載 6 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/threads_yilan_tai… |
| facebook:sunhope.fans | 部分 | 首屏 5 篇、累積 10 篇；最新 2026-11-30T03:13:11+08:00、最舊 2026-11-23T17:02:00+08:00；捲動 2 次、停止原因 reached-window；圖片下載 12 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 5 篇、累積 7 篇；最新 2026-05-07T12:00:00+08:00、最舊 2026-05-07T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 3 篇、累積 12 篇；最新 2026-12-01T03:13:35+08:00、最舊 2026-11-21T15:53:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 17 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 3 篇、累積 12 篇；最新 2026-11-28T03:13:45+08:00、最舊 2026-10-15T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 26 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-12-01T03:13:56+08:00、最舊 2026-10-23T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 18 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/facebook_61574134… |
| facebook:mhysun | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-11-27T03:14:06+08:00、最舊 2026-11-06T10:07:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 50 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/facebook_mhysun.j… |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-12-01T03:14:27+08:00、最舊 2026-09-27T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 19 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-02_0311/facebook_lanyang.… |
| facebook:Taichungpuppettheater | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| culture | 部分 | total 1192、fetchedAt 2026-12-01T19:26:00+08:00、戲曲紀錄 23 筆 | 資料新鮮；逐筆處置待判讀後確認 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 759 個活動、本輪有變 635、抓取 250、戲曲相關且未過期 31、延後 385、錯誤 0

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.opentix.life/program/2117448495120871425 | 未公布｜重生 布袋戲音樂劇｜嘉義縣表演藝術中心實驗劇場（嘉義縣民雄鄉建國路二段265號）｜2027-01-10 正戲 14:00 |  | approve：source.text「活動：重生 布袋戲音樂劇」「場次：2027/01/10 14:00:00｜嘉義縣表演藝術中心實… | added  |
| chg-002 | add | https://www.opentix.life/program/2122158147577700353 | 臺北木偶劇團｜【掌中戲】臺北木偶劇團《天寶圖》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-01-16 正戲 14:00 |  | approve：source.text「【掌中戲】臺北木偶劇團《天寶圖》」「2027/01/16 14:00:00｜大稻埕戲苑曲藝場（… | added  |
| chg-003 | add | https://www.threads.com/@jing__1017/post/DgabqIkE_dc | 烏貓戲出｜劉廷英賣身｜池上玉清宮（臺東縣池上鄉福文村文化路20號）｜2026-12-05 正戲 18:00 |  | approve：海報一右上「12/5(六) 18:00 劉廷英賣身」、底部「地點：池上玉清宮（臺東縣池上鄉福文村文化路20號）」「演出… | rejected duplicate |
| chg-004 | add | https://www.threads.com/@jing__1017/post/DgabqIkE_dc | 烏貓戲出｜白賊七｜池上玉清宮（臺東縣池上鄉福文村文化路20號）｜2026-12-06 正戲 18:00 |  | approve：海報二右上「12/6(日) 18:00 古路歌仔戲 白賊七」、底部「12/6 ▸ 白賊七」與地點、團隊「烏貓戲出」一致… | rejected duplicate |
| chg-005 | add | https://www.facebook.com/didnon.li/posts/pfbid027cSdFRooTUJKwaKr45xhF6m8KpfceUSUxHxZNvjjUFoUbUCjZgDpmvBP7mK56e64l | 尚和歌仔戲劇團｜茶戲之旅 讀唱劇場｜隱樵山房｜2026-12-06 正戲 14:00 |  | approve：海報「茶戲之旅 讀唱劇場」「演出團隊｜尚和歌仔戲劇團」「12/6(日) 14:00」「活動地點 隱樵山房」，流程 14… | rejected title-not-in-quote |
| chg-006 | add（查證成立） | https://cloud.culture.tw/frontsite/inquiry/eventInquiryAction.do?method=showEventDetail&uid=6b07a149eb435b8d5058a7a4（原貼文 https://cloud.culture.tw/） | 陳麗香歌仔戲團｜陳麗香歌仔戲團115年傳統戲曲下鄉巡演活動｜溪州鄉三聖宮（溪州鄉西畔村溪下路250-2號）｜2026-12-07 扮仙 15:00、2026-12-07 正戲 19:00 |  | approve：iCulture 原文「國曆12/07（農曆10/29)週一…溪州鄉西畔村溪下路250-2號『三聖宮』」「※扮仙時間：… | rejected title-not-in-quote |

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
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 薪傳歌仔戲劇團｜《陳世美-反奸》開鑼式｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-11 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 春明歌劇團｜《五毒亂唐-大聖降魔》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-12 |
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

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-02_0311/state.json
- 巡檢紀錄：patrol_runs/2026-12-02_0311.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-02_0311/
- 產生時間：2026-12-02T03:33:12+08:00
