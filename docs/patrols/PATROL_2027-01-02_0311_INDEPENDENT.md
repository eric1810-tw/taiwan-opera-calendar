# 巡檢報告 2027-01-02_0311（patrol-v2，正式）

## 下一輪自動處理（不用決定）

- 官網／售票「寬宏售票」這輪沒抓到任何節目連結（清單是空的或版面改了）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2027-01-02T03:11:15+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 6、部分 15、失敗 0、未讀 0 |
| 資料 | 送判讀 85 篇／圖 4 張；變更提案 4、確認一致 4、送查證 3（成立 0、與卡相同 0、查無佐證不收 3）、退回 0、漏處置 0；已過期不收 15、遠期暫存 71 |
| 寫入 | 寫入 3、add_card 拒絕 0、審查未通過 1 |
| 發布 | verified；SHA 05e06a26a85e14d84a428d627ca8f5dea1e61799；Actions 53187958831 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-6 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 4；送出貼文 85 篇、圖片 4 張、正文約 20669 字
- 略過（已判讀未變動）145 篇；窗口外 70 篇
- 第二次審查：有（4 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 部分 | 首屏 4 篇、累積 7 篇；最新 2027-01-01T17:30:21+08:00、最舊 2026-12-14T17:45:03+08:00；捲動 1 次、停止原因 reached-window；圖片下載 14 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/threads_joe_huang… |
| threads:h.akito_1996 | 部分 | 首屏 4 篇、累積 8 篇；最新 2027-01-01T16:45:59+08:00、最舊 2026-12-22T13:41:20+08:00；捲動 1 次、停止原因 reached-window；圖片下載 14 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 7 篇；最新 2026-12-31T20:13:17+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 23 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/threads_the_rin.l… |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 38 篇；最新 2027-01-01T18:58:28+08:00、最舊 2026-12-25T19:13:54+08:00；捲動 15 次、停止原因 reached-window；圖片下載 39 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 4 篇、累積 25 篇；最新 2027-01-01T17:42:35+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 13 次、停止原因 reached-window；圖片下載 39 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 5 篇、累積 12 篇；最新 2027-01-01T20:56:09+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 3 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 13 篇；最新 2027-01-01T20:46:21+08:00、最舊 2026-12-24T18:52:38+08:00；捲動 4 次、停止原因 reached-window；圖片下載 16 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 6 篇、累積 7 篇；最新 2027-01-01T13:13:15+08:00、最舊 2026-12-17T00:57:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 11 篇；最新 無、最舊 無；捲動 7 次、停止原因 no-new-after-3；圖片下載 22 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 2 篇、累積 11 篇；最新 2027-01-01T03:13:54+08:00、最舊 2026-12-10T10:15:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 19 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 2 篇、累積 4 篇；最新 2027-01-01T12:14:05+08:00、最舊 2026-12-25T10:30:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 3 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 3 篇、累積 3 篇；最新 2027-01-01T03:14:15+08:00、最舊 2026-12-15T14:35:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 5 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_61574134… |
| facebook:mhysun | 部分 | 首屏 3 篇、累積 5 篇；最新 2027-01-01T10:14:25+08:00、最舊 2026-12-22T21:32:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 16 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_mhysun.j… |
| facebook:61594936681482 | 部分 | 首屏 3 篇、累積 4 篇；最新 無、最舊 無；捲動 4 次、停止原因 no-new-after-3；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_61594936… |
| facebook:lanyang.opera | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:Taichungpuppettheater | 部分 | 首屏 2 篇、累積 11 篇；最新 2026-12-14T15:21:00+08:00、最舊 2026-12-14T15:08:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 29 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2027-01-02_0311/facebook_Taichung… |
| culture | 完整 | 29 筆皆有處置 | 逐筆處置完成 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 639 個活動、本輪有變 369、抓取 369、戲曲相關且未過期 57、延後 0、錯誤 0

## 官網與售票網站

- 臺灣戲曲中心：節目連結 12、本輪讀取 3、戲曲相關且未過期 4
- 傳藝高雄園區：節目連結 6、本輪讀取 1、戲曲相關且未過期 6
- 傳藝中心當期活動：節目連結 21、本輪讀取 0、戲曲相關且未過期 10
- 大稻埕戲苑：節目連結 1、本輪讀取 0、戲曲相關且未過期 1
- 臺北戲棚：節目連結 1、本輪讀取 1、戲曲相關且未過期 0
- udn 售票：節目連結 2、本輪讀取 0、戲曲相關且未過期 0
- 年代售票：節目連結 3、本輪讀取 0、戲曲相關且未過期 0
- 寬宏售票：節目連結 0、本輪讀取 0、戲曲相關且未過期 0
- KKTIX：最新 100 個活動中戲曲相關 0 筆

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.facebook.com/mhysun/posts/pfbid02Zhtnze9iDsek9JWxMX9ZR4XbmVAiNehEtnHjyvxTPKSN9Jt1PKpdgwaqsTHv16eDl | 明華園總團｜《雪狐情》｜臺中市神岡區｜社口萬興宮｜2027-01-02 扮仙 19:00、2027-01-02 正戲 19:30 |  | approve：貼文「臺中市神岡區｜社口萬興宮 01/02（六）19:00 扮仙慶賀 19:30 大戲開鑼」與第 2 張海報「2027… | added  |
| chg-002 | add | https://www.threads.com/@joe_huang_k_w/post/Dhpe_Ugo4Ln | 古都｜大型布袋戲演出｜塩埕天后宮｜2027-01-02 正戲 未公布 |  | approve：socialDirect。貼文發於 2027-01-01 17:30，「明天古都來跟古都打對台…明天晚上歡迎大家一起來… | added  |
| chg-003 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 陳麗香歌仔戲團｜雙遊庵｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-02 正戲 19:00 |  | approve：日程表圖片 5/02（農曆3/26、日）列為「陳麗香歌仔戲團 雙遊庵 19:00-21:30」，頁尾展演地點為保安宮庭… | added  |
| chg-004 | add | https://www.baoan.org.tw/famliyopera.php?lang=tw | 陳麗香歌仔戲團｜雙遊庵｜保安宮庭園｜2027-05-02 正戲 19:00 |  | reject：與 chg-003 同一場，保留 chg-003（同為 2027-05-02 19:00 陳麗香歌仔戲團《雙遊庵》保安… | held  |

## 遠期場次（超過 120 天，進入 120 天內自動重驗）

| 貼文 | 內容 |
| --- | --- |
| https://www.facebook.com/photo/?fbid=1560228489482771 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/reels_tab | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 陳麗香歌仔戲團｜雙遊庵｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-02 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 一心戲劇團｜《刺客列傳魚腸劍》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-03 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 李靜芳歌仔戲團｜穆桂英破洪州(祭祀公業吳家記酬神戲)｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-04 |
| https://www.threads.com/@jing__1017/post/DgXjFq1IZU6 | 薪傳歌仔戲劇團｜《鎖麟囊》｜高雄左營中山堂劇場｜2027-06-05、2027-06-06 |
| https://www.threads.com/@jing__1017/post/DgXjFq1IZU6 | 薪傳歌仔戲劇團｜《通靈先生》｜臺北-城市舞臺｜2027-12-25、2027-12-26 |
| https://www.threads.com/@jing__1017/post/DgZyrnSE-at | 烏貓戲出｜《霞咪 FLASH》｜大表演廳｜2027-06-12、2027-06-13 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13905 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳｜2027-05-22、2027-05-22、2027-05-23 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13884 | 真快樂掌中劇團X印尼蕭八山布袋戲團｜《入戲：1935》｜臺灣戲曲中心小表演廳｜2027-05-28、2027-05-29、2027-05-30 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13894 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266018 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳｜2027-05-22、2027-05-22、2027-05-23 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266017 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266013 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266010 | 烏貓戲出｜《霞咪 FLASH》｜臺灣戲曲中心大表演廳｜2027-06-12、2027-06-13 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266009 | 真快樂掌中劇團X印尼蕭八山布袋戲團｜《入戲：1935》｜臺灣戲曲中心小表演廳｜2027-05-28、2027-05-29、2027-05-30 |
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
| https://www.opentix.life/event/2133472648899256320 | 上西園掌中劇團｜《古城會》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-05-08 |
| https://www.opentix.life/event/2133489487833595905 | 山宛然劇團｜《愛放屁的山狗大》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-05-22 |
| https://www.opentix.life/event/2133491718626582529 | 承西園掌中劇團｜《木盒劍》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-06-05 |
| https://www.opentix.life/event/2133843459676012544 | 小西園第四代掌中劇團｜《我不是壞小孩》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-06-19 |
| https://www.opentix.life/event/2133844962061291521 | 雲林五洲小桃源掌中劇團｜《仙劍琉璃》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-07-03 |
| https://www.opentix.life/event/2133845722923020289 | 陳錫煌傳統掌中劇團｜《豬八戒欲娶某??》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-07-10 |
| https://www.opentix.life/event/2133846302391902209 | 西田社傳統劇場｜《金簫客前傳知音情仇》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-07-24 |
| https://www.opentix.life/event/2133847175822987265 | 真雲林閣掌中劇團｜《花開有時盡》傳統版｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-08-07 |
| https://www.opentix.life/event/2133850237970259969 | 雷音劇坊｜《掠賊賠千金》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-08-21 |
| https://www.opentix.life/event/2133851023659868161 | 戲偶子劇團｜《以帝國之名--福爾摩沙植物發現啟航》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-09-04 |
| https://www.opentix.life/event/2133851560409235456 | 不貳偶劇｜《斬鄭恩》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-09-18 |
| https://www.opentix.life/event/2133852085639675905 | 昇平五洲園｜《穆桂英之降龍木》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-10-02 |
| https://www.opentix.life/event/2133852534853828608 | 五洲勝義閣掌中劇團｜《濟公傳之錯點魁星》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-10-16 |
| https://www.opentix.life/event/2133853077904228353 | 天宏園掌中劇團｜《執法斬親（下）》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-10-30 |
| https://www.opentix.life/event/2122159624194289665 | 大中華五洲園掌中戲團｜《七劍十三俠之御史判姻緣》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-11-13 |
| https://www.opentix.life/event/2133853548291969025 | 春秋閣掌中劇團｜《施公洞庭之決戰毒龍索》｜大稻埕戲苑曲藝場（臺北市 大同區迪化街一段21號8樓）｜2027-11-27 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266919 | 不貳偶劇｜《放羊記》｜臺灣戲曲中心小表演廳｜2027-06-05、2027-06-05、2027-06-06 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13886 | 烏貓戲出｜《霞咪 FLASH》｜臺灣戲曲中心大表演廳｜2027-06-12、2027-06-13 |
| https://www.opentix.life/program/2133472648899256320 | 上西園掌中劇團｜《古城會》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-05-08 |
| https://www.opentix.life/program/2133489487833595905 | 山宛然劇團｜《愛放屁的山狗大》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-05-22 |
| https://www.opentix.life/program/2133491718626582529 | 承西園掌中劇團｜《木盒劍》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-06-05 |
| https://www.opentix.life/program/2122159624194289665 | 大中華五洲園掌中戲團｜《七劍十三俠之御史判姻緣》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-11-13 |
| https://www.opentix.life/program/2133843459676012544 | 小西園第四代掌中劇團｜《我不是壞小孩》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-06-19 |
| https://www.opentix.life/program/2133844962061291521 | 雲林五洲小桃源掌中劇團｜《仙劍琉璃》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-07-03 |
| https://www.opentix.life/program/2133845722923020289 | 陳錫煌傳統掌中劇團｜《豬八戒欲娶某??》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-07-10 |
| https://www.opentix.life/program/2133846302391902209 | 西田社傳統劇場｜《金簫客前傳知音情仇》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-07-24 |
| https://www.opentix.life/program/2133847175822987265 | 真雲林閣掌中劇團｜《花開有時盡》傳統版｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-08-07 |
| https://www.opentix.life/program/2133850237970259969 | 雷音劇坊｜《掠賊賠千金》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-08-21 |
| https://www.opentix.life/program/2133851023659868161 | 戲偶子劇團｜《以帝國之名--福爾摩沙植物發現啟航》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-09-04 |
| https://www.opentix.life/program/2133851560409235456 | 不貳偶劇｜《斬鄭恩》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-09-18 |
| https://www.opentix.life/program/2133852085639675905 | 昇平五洲園｜《穆桂英之降龍木》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-10-02 |
| https://www.opentix.life/program/2133852534853828608 | 五洲勝義閣掌中劇團｜《濟公傳之錯點魁星》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-10-16 |
| https://www.opentix.life/program/2133853077904228353 | 天宏園掌中劇團｜《執法斬親（下）》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-10-30 |
| https://www.opentix.life/program/2133853548291969025 | 春秋閣掌中劇團｜《施公洞庭之決戰毒龍索》｜大稻埕戲苑曲藝場（臺北市大同區迪化街一段21號8樓）｜2027-11-27 |
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 陳麗香歌仔戲團｜雙遊庵｜保安宮庭園｜2027-05-02 |
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 一心戲劇團｜《刺客列傳魚腸劍》｜保安宮庭園｜2027-05-03 |
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 李靜芳歌仔戲團｜穆桂英破洪州｜保安宮庭園｜2027-05-04 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13888 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266013 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0271jNMd2bf9dd66Zo8PWrrepoeEoWG1X5eX91v5NCURTrFQ8gdqyhtQsvW6Uu9C1Nl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |

## 紀錄檔

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2027-01-02_0311/state.json
- 巡檢紀錄：patrol_runs/2027-01-02_0311.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2027-01-02_0311/
- 產生時間：2027-01-02T03:29:09+08:00
