# 巡檢報告 2026-12-22_0311（patrol-v2，正式）

## 卡關（已試 3 輪仍沒上網站，不再自動重送）

- https://www.threads.com/@h.akito_1996/post/DhIfMGWEiFg：判讀後未定案：date-not-in-quote
- https://www.threads.com/@jing__1017/post/DhFm6q3kZz6：判讀後未定案：judge-needs-check
- https://www.opentix.life/event/1863403624657735681：判讀後未定案：judge-needs-check

## 下一輪自動處理（不用決定）

- 官網／售票「寬宏售票」這輪沒抓到任何節目連結（清單是空的或版面改了）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-22T03:11:10+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 6、部分 15、失敗 0、未讀 0 |
| 資料 | 送判讀 87 篇／圖 1 張；變更提案 3、確認一致 7、送查證 5（成立 0、與卡相同 0、查無佐證不收 5）、退回 0、漏處置 0；已過期不收 20、遠期暫存 47 |
| 寫入 | 寫入 3、add_card 拒絕 0、審查未通過 0 |
| 發布 | verified；SHA d2e2326c842f89a59c0dcdb6ebbcfcf3e3d61dfb；Actions 50882130173 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-5 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 4；送出貼文 87 篇、圖片 1 張、正文約 22309 字
- 略過（已判讀未變動）139 篇；窗口外 77 篇
- 第二次審查：有（3 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 部分 | 首屏 4 篇、累積 7 篇；最新 2026-12-18T22:58:16+08:00、最舊 2026-12-03T18:20:21+08:00；捲動 1 次、停止原因 reached-window；圖片下載 20 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/threads_joe_huang… |
| threads:h.akito_1996 | 部分 | 首屏 5 篇、累積 26 篇；最新 2026-12-21T16:48:16+08:00、最舊 2026-11-15T22:11:55+08:00；捲動 4 次、停止原因 reached-window；圖片下載 40 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 6 篇；最新 2026-12-18T19:51:05+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/threads_the_rin.l… |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 12 篇；最新 2026-12-21T14:50:38+08:00、最舊 2026-12-13T19:29:18+08:00；捲動 4 次、停止原因 reached-window；圖片下載 29 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 5 篇、累積 38 篇；最新 2026-12-21T23:08:46+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 20 次、停止原因 max-scrolls；圖片下載 34 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 5 篇、累積 39 篇；最新 2026-12-22T00:27:15+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 15 次、停止原因 reached-window；圖片下載 21 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 7 篇；最新 2026-12-22T01:15:35+08:00、最舊 2026-12-10T17:33:43+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 3 篇、累積 7 篇；最新 2026-12-22T00:13:25+08:00、最舊 2026-12-14T23:45:00+08:00；捲動 3 次、停止原因 reached-window；圖片下載 12 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-05-07T12:00:00+08:00、最舊 2026-05-07T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 4 篇、累積 6 篇；最新 2026-12-19T03:13:51+08:00、最舊 2026-12-14T16:24:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-21T18:14:02+08:00、最舊 2026-12-13T18:49:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 1 篇、累積 11 篇；最新 2026-12-16T03:14:12+08:00、最舊 2026-11-22T10:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 34 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/facebook_61574134… |
| facebook:mhysun | 部分 | 首屏 4 篇、累積 7 篇；最新 2026-12-21T21:14:23+08:00、最舊 2026-12-16T03:14:23+08:00；捲動 7 次、停止原因 no-new-after-3；圖片下載 24 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/facebook_mhysun.j… |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:Taichungpuppettheater | 部分 | 首屏 4 篇、累積 12 篇；最新 2026-12-14T15:21:00+08:00、最舊 2026-11-01T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 30 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-22_0311/facebook_Taichung… |
| culture | 部分 | total 1119、fetchedAt 2026-12-16T18:02:19+08:00、戲曲紀錄 18 筆 | moc_records 已 129 小時未更新 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 690 個活動、本輪有變 401、抓取 401、戲曲相關且未過期 41、延後 0、錯誤 0

## 官網與售票網站

- 臺灣戲曲中心：節目連結 12、本輪讀取 11、戲曲相關且未過期 7
- 傳藝高雄園區：節目連結 6、本輪讀取 5、戲曲相關且未過期 6
- 傳藝中心當期活動：節目連結 21、本輪讀取 19、戲曲相關且未過期 10
- 大稻埕戲苑：節目連結 1、本輪讀取 1、戲曲相關且未過期 1
- 臺北戲棚：節目連結 1、本輪讀取 1、戲曲相關且未過期 1
- udn 售票：節目連結 4、本輪讀取 4、戲曲相關且未過期 0
- 年代售票：節目連結 3、本輪讀取 3、戲曲相關且未過期 0
- 寬宏售票：節目連結 0、本輪讀取 0、戲曲相關且未過期 0
- KKTIX：最新 100 個活動中戲曲相關 0 筆

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0cNXiRYoLULRikH9NumfpbzgMqEMRPPiAKLDmpfL9vt2EKNNqdVCarnAxgHJecjWDl | 明華園天字戲劇團｜《戲韻傳千古，台語續傳承》｜屏東縣屏東市長青學苑服務協會｜2027-01-06 其他 09:00 |  | approve：原文「1/6（三）09:00–11:00《戲韻傳千古，台語續傳承》屏東縣屏東市長青學苑服務協會」與海報（明華園天字戲劇… | added  |
| chg-002 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0cNXiRYoLULRikH9NumfpbzgMqEMRPPiAKLDmpfL9vt2EKNNqdVCarnAxgHJecjWDl | 明華園天字戲劇團｜《以戲為橋，以語為根》｜新埤鄉立圖書館｜2027-01-16 其他 09:00 |  | approve：原文「1/16（六）09:00–11:00《以戲為橋，以語為根》新埤鄉立圖書館」與海報（01/16(六) 09:00-… | added  |
| chg-003 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 國立臺灣戲曲學院歌仔戲學系高職部｜《魚美人》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-21 正戲 19:00 |  | approve：海報「2027 保生文化祭民間劇場-家姓戲匯演日程表」列「4/21 3/15 三 國立臺灣戲曲學院歌仔戲學系高職部《魚… | added  |

## 遠期場次（超過 120 天，進入 120 天內自動重驗）

| 貼文 | 內容 |
| --- | --- |
| https://www.facebook.com/photo/?fbid=1560228489482771 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/reels_tab | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.threads.com/@jing__1017/post/DfzIPO8E6F0 | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
| https://www.threads.com/@taiwaneseopera168/post/Df1HM9wEdDa | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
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
| https://www.threads.com/@yuzhongluo/post/DgGCBBfD3VQ | 文惜歌仔戲劇團｜《龍鳳餅》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-01 |
| https://www.threads.com/@jing__1017/post/DgXjFq1IZU6 | 薪傳歌仔戲劇團｜《鎖麟囊》｜高雄左營中山堂劇場｜2027-06-05、2027-06-06 |
| https://www.threads.com/@jing__1017/post/DgXjFq1IZU6 | 薪傳歌仔戲劇團｜《通靈先生》｜臺北-城市舞臺｜2027-12-25、2027-12-26 |
| https://www.threads.com/@jing__1017/post/DgZyrnSE-at | 烏貓戲出｜《霞咪 FLASH》｜大表演廳｜2027-06-12、2027-06-13 |
| https://www.opentix.life/program/2113566343072129025 | 薪傳歌仔戲劇團｜【2027戲曲新秀專場舞臺】薪傳歌仔戲劇團《封神榜．文王食子》｜高雄中山堂劇場（高雄市左營區實踐路71號）｜2027-04-24、2027-04-25 |
| https://www.threads.com/@taiwaneseopera168/post/DfWAAt6CT5a | 薪傳歌仔戲劇團｜《封神榜．文王食子》｜高雄中山堂劇場(高雄市左營區實踐路71號)｜2027-04-24、2027-04-25 |
| https://www.opentix.life/event/2113566343072129025 | 薪傳歌仔戲劇團｜《封神榜．文王食子》｜高雄中山堂劇場（高雄市 左營區實踐路71號）｜2027-04-24、2027-04-25 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13905 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳｜2027-05-22、2027-05-22、2027-05-23 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13884 | 真快樂掌中劇團X印尼蕭八山布袋戲團｜《入戲：1935》｜臺灣戲曲中心小表演廳｜2027-05-28、2027-05-29、2027-05-30 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13894 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266018 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳｜2027-05-22、2027-05-22、2027-05-23 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266017 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266013 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266010 | 烏貓戲出｜《霞咪 FLASH》｜臺灣戲曲中心大表演廳｜2027-06-12、2027-06-13 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266009 | 真快樂掌中劇團X印尼蕭八山布袋戲團｜《入戲：1935》｜臺灣戲曲中心小表演廳｜2027-05-28、2027-05-29、2027-05-30 |
| https://khp.ncfta.gov.tw/home/zh-tw/What'sOn/156197 | 薪傳歌仔戲劇團｜《封神榜．文王食子》｜傳藝高雄園區（高雄市左營區軍校路51號）｜2027-04-24、2027-04-25 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02bkpBJAz4kMKkzMjJd3RZLKbmhRRYRmkkb57yiVdMGc6hFvn71JRfdSb7FUrxZA8al | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.opentix.life/event/2130207288013201409 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳（臺北市 士林區文林路751號）｜2027-05-22、2027-05-22、2027-05-23 |
| https://www.opentix.life/event/2130574457984147456 | 真快樂掌中劇團｜《入戲：1935》｜臺灣戲曲中心小表演廳（臺北市 士林區文林路751號）｜2027-05-28、2027-05-29、2027-05-30 |
| https://www.opentix.life/event/2130847188285046784 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳（臺北市 士林區文林路751號）｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.opentix.life/event/2125153021680046080 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳（臺北市 士林區文林路751號）｜2027-06-05、2027-06-06 |
| https://www.opentix.life/event/2131239593257529345 | 烏貓戲出｜《霞咪FLASH》｜臺灣戲曲中心大表演廳（臺北市 士林區文林路751號）｜2027-06-12、2027-06-13 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0YDAzP1MhuAi3re1TdNqubTVysboa8bjMNMVHQPKKh4ki6NkMNzB1f74Y75zaEYVsl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.opentix.life/program/2130207288013201409 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳（臺北市士林區文林路751號）｜2027-05-22、2027-05-22、2027-05-23 |
| https://www.opentix.life/program/2130574457984147456 | 真快樂掌中劇團｜《入戲：1935》｜臺灣戲曲中心小表演廳（臺北市士林區文林路751號）｜2027-05-28、2027-05-29、2027-05-30 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02bafB12iKvm5zcnsVveyzmY82vWBZKJCmVB3y5gmxzrmHQcjpzMX2PENDteDw7nXpl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0Y31z5s5y5bkfgkPKNEodsBU5pyEwh7FeTmuKS9AqWstGKfy5mKZApYvJKH1quQhAl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02btThGY1nvuDYwRSrrxCmTgzLcdnZUBBDYBGzgQYb73YN3ZyhZG8H1XbDDbk7wRsTl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0XrrynipEG6sSoiVarwVMUqCK3GD5EaRXixuoTpmq4BagXdGe4z9Po8kgr9jnWKQil | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13888 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02biJgyPk47UFc8gpadoQSspTLJuwnSskfvtCVsWxABN3JPD25k6466qzR78qSRNnWl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |

## 紀錄檔

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-22_0311/state.json
- 巡檢紀錄：patrol_runs/2026-12-22_0311.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-22_0311/
- 產生時間：2026-12-22T03:36:23+08:00
