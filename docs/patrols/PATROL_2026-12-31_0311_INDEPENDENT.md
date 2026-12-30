# 巡檢報告 2026-12-31_0311（patrol-v2，正式）

## 卡關（已試 3 輪仍沒上網站，不再自動重送）

- https://www.threads.com/@taiwaneseopera168/post/DhfacclI34D：判讀後未定案：date-too-far,date-not-in-quote
- https://www.threads.com/@taiwaneseopera168/post/DhfacPvGDak：判讀後未定案：date-too-far,date-not-in-quote
- https://www.threads.com/@taiwaneseopera168/post/DhedrSWltMd：判讀後未定案：judge-needs-check
- https://www.baoan.org.tw/famliyopera.php?lang=tw：寫入未完成：date 欄兩份保安宮資料互相矛盾：官網寫「2027-04-21 3/15 三 …學院部 《鐵面情》」，現有卡片依據的保安宮日程表海報（已看原圖，右下註記 115.11.18）寫 4/22 為學院部《鐵面情》。提案忠於官網原文，但官網 source.datetime 為 null，無法證明比海報新，不能排除是舊版。需向廟方、戲曲學院或較新公告確認。與 chg-008 是同一組對調，兩筆必須一起處理，不可只改一筆。；date 欄兩份保安宮資料互相矛盾：官網寫「2027-04-22 3/16 四 …高職部 《魚美人》」，現有卡片依據的保安宮日程表海報（已看原圖，右下註記 115.11.18）寫 4/21 為高職部《魚美人》。提案忠於官網原文，但官網 source.datetime 為 null，無法判定哪一份較新。與 chg-007 是同一組對調，兩筆必須一起處理，不可只改一筆。

## 下一輪自動處理（不用決定）

- 官網／售票「寬宏售票」這輪沒抓到任何節目連結（清單是空的或版面改了）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-31T03:11:44+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 10、部分 11、失敗 0、未讀 0 |
| 資料 | 送判讀 51 篇／圖 1 張；變更提案 11、確認一致 5、送查證 14（成立 11、與卡相同 16、查無佐證不收 8）、退回 0、漏處置 0；已過期不收 5、遠期暫存 75 |
| 寫入 | 寫入 6、add_card 拒絕 0、審查未通過 5 |
| 發布 | verified；SHA 0f4d8d503cbf5ad07f3d23c56f3952754554ec07；Actions 52825370082 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-6 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 3；送出貼文 51 篇、圖片 1 張、正文約 17783 字
- 略過（已判讀未變動）135 篇；窗口外 93 篇
- 第二次審查：有（11 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:h.akito_1996 | 部分 | 首屏 5 篇、累積 7 篇；最新 2026-12-28T15:38:50+08:00、最舊 2026-12-21T16:48:16+08:00；捲動 1 次、停止原因 reached-window；圖片下載 13 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/threads_h.akito_1… |
| threads:the_rin.lpm | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-31T03:07:02+08:00、最舊 2026-12-31T02:45:23+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 4 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 5 篇、累積 18 篇；最新 2026-12-30T14:56:05+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 4 次、停止原因 no-new-after-3；圖片下載 34 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 5 篇、累積 12 篇；最新 2026-12-30T23:14:27+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 3 次、停止原因 reached-window；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 13 篇；最新 2026-12-30T20:10:29+08:00、最舊 2026-12-22T01:15:35+08:00；捲動 4 次、停止原因 reached-window；圖片下載 18 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 11 篇；最新 無、最舊 無；捲動 7 次、停止原因 no-new-after-3；圖片下載 22 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 6 篇、累積 7 篇；最新 2026-12-27T03:13:55+08:00、最舊 2026-12-17T10:03:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 15 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 1 篇、累積 5 篇；最新 2026-12-30T03:14:07+08:00、最舊 2026-12-20T17:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 20 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 2 篇、累積 4 篇；最新 2026-12-25T03:14:17+08:00、最舊 2026-12-12T12:30:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/facebook_61574134… |
| facebook:mhysun | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-25T03:14:27+08:00、最舊 2026-12-20T16:55:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 21 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/facebook_mhysun.j… |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 部分 | 首屏 2 篇、累積 5 篇；最新 2026-12-26T03:14:48+08:00、最舊 2026-12-07T10:32:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-31_0311/facebook_lanyang.… |
| facebook:Taichungpuppettheater | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 2 篇皆有處置；圖片 1 張皆已判讀 | 不變式通過、逐篇處置完成 |
| culture | 完整 | 35 筆皆有處置 | 逐筆處置完成 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 640 個活動、本輪有變 380、抓取 380、戲曲相關且未過期 59、延後 0、錯誤 0

## 官網與售票網站

- 臺灣戲曲中心：節目連結 12、本輪讀取 8、戲曲相關且未過期 4
- 傳藝高雄園區：節目連結 6、本輪讀取 5、戲曲相關且未過期 6
- 傳藝中心當期活動：節目連結 21、本輪讀取 21、戲曲相關且未過期 10
- 大稻埕戲苑：節目連結 1、本輪讀取 1、戲曲相關且未過期 1
- 臺北戲棚：節目連結 1、本輪讀取 1、戲曲相關且未過期 0
- udn 售票：節目連結 2、本輪讀取 2、戲曲相關且未過期 0
- 年代售票：節目連結 3、本輪讀取 3、戲曲相關且未過期 0
- 寬宏售票：節目連結 0、本輪讀取 0、戲曲相關且未過期 0
- KKTIX：最新 100 個活動中戲曲相關 0 筆

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.threads.com/@jing__1017/post/Dhkbr0PGDZY | 春美歌劇團｜外台演出｜茄萣九星壇 茄萣鄉和協村11鄰港埔2街1號｜2027-01-16 正戲 19:10、2027-01-17 正戲 19:10 |  | approve：原文「國曆1/16 、1/17 （116年） 農曆12/9 、12/10 ⛩️茄萣九星壇 茄萣鄉和協村11鄰港埔2街1… | added  |
| chg-002 | add | https://www.threads.com/@jing__1017/post/Dhkbr0PGDZY | 春美歌劇團｜外台演出｜灣裡保安宮 台南市灣裡路282巷68弄17號｜2027-01-26 扮仙 05:00、2027-01-26 正戲 19:10、2027-01-27 正戲 19:10 |  | approve：原文「國曆1/26 、1/27 （116年） 農曆12/19 、12/20 ⛩️灣裡保安宮 …🌟19日早上5:00扮仙… | added  |
| chg-003 | add | https://www.threads.com/@jing__1017/post/Dhkbr0PGDZY | 春美歌劇團｜外台演出｜台中水安宮 台中市南屯區溝墘里文心路一段 515 號｜2027-01-29 正戲 19:10、2027-01-30 正戲 19:10 |  | needs-check：troupe 欄有疑點：原文「國曆1/29 、1/30 …⛩️台中水安宮 台中市南屯區溝墘里文心路一段 515 號 🌟… | held  |
| chg-004 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 臺北市永樂國小歌仔戲劇團｜義女情｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-30 正戲 19:00 |  | approve：已看海報原圖：「4/30 3/24 五 臺北市永樂國小歌仔戲劇團 義女情 19:00-21:30」，頁尾「展演地點：保… | added  |
| chg-005 | add | https://www.baoan.org.tw/famliyopera.php?lang=tw | 臺北市永樂國小歌仔戲劇團｜義女情｜保安宮庭園｜2027-04-30 正戲 19:00 |  | reject：與 chg-004 同一場，保留 chg-004。內容本身無誤（2027-04-30 永樂國小歌仔戲劇團《義女情》19… | held  |
| chg-006 | add（查證成立） | https://shintrun.com/performances/%e5%a4%a7%e7%a8%bb%e5%9f%95%e9%9d%92%e5%b9%b4%e6%88%b2%e6%9b%b2%e8%97%9d%e8%a1%93%e7%af%80%e3%80%8a%e8%83%ad%e8%84%82%e6%b7%9a%e3%80%8b/（原貼文 https://www.threads.com/@taiwaneseopera168/post/DhfacclI34D） | 薪傳歌仔戲劇團｜大稻埕青年戲曲藝術節《胭脂淚》｜大稻埕戲苑９樓劇場｜2027-03-13 正戲 14:30、2027-03-14 正戲 14:30 |  | approve：薪傳歌仔戲劇團官網原文「大稻埕青年戲曲藝術節《胭脂淚》 演出場次與購票 2027/03/13（六）14:30 大稻埕戲… | added  |
| chg-007 | change（查證成立） | https://www.baoan.org.tw/famliyopera.php?lang=tw（原貼文 https://www.threads.com/@taiwaneseopera168/post/DhfacclI34D） | 國立臺灣戲曲學院歌仔戲學系學院部｜《鐵面情》｜保安宮庭園｜2027-04-21 正戲 19:00 | date：卡 2027/04/22 → 文 2027-04-21 | needs-check：date 欄兩份保安宮資料互相矛盾：官網寫「2027-04-21 3/15 三 …學院部 《鐵面情》」，現有卡片依據的… | held  |
| chg-008 | change（查證成立） | https://www.baoan.org.tw/famliyopera.php?lang=tw（原貼文 https://www.threads.com/@taiwaneseopera168/post/DhfacclI34D） | 國立臺灣戲曲學院歌仔戲學系高職部｜《魚美人》｜保安宮庭園｜2027-04-22 正戲 19:00 | date：卡 2027/04/21 → 文 2027-04-22 | needs-check：date 欄兩份保安宮資料互相矛盾：官網寫「2027-04-22 3/16 四 …高職部 《魚美人》」，現有卡片依據的… | held  |
| chg-009 | add（查證成立） | https://www.baoan.org.tw/famliyopera.php?lang=tw（原貼文 https://www.threads.com/@taiwaneseopera168/post/DhfacclI34D） | 臺北市永樂國小歌仔戲劇團｜義女情｜保安宮庭園｜2027-04-30 正戲 19:00 |  | reject：與 chg-004 同一場，保留 chg-004。本筆與 chg-005 來源、內容完全相同，location 缺地址… | held  |
| chg-010 | add（查證成立） | https://tixfun.com/UTK0201_?PRODUCT_ID=Q02C21IF（原貼文 https://www.threads.com/@taiwaneseopera168/post/DhedrSWltMd） | 臺北市藝文推廣處｜歌仔戲妝容班｜大稻埕戲苑｜2027-03-04 其他 19:00 |  | approve：售票頁原文「431 歌仔戲妝容班（30人） 本季新開班級 教師：楊玉萍 教室：801 上課時間：19:00-21:00… | added  |
| chg-011 | update（查證成立） | https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266014（原貼文 https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266014） | 明華園戲劇總團｜《無名霧嶼》｜臺灣戲曲中心大表演廳｜2027-04-17 正戲 14:30、2027-04-18 正戲 14:30 |  | approve：現有卡片 artist 為「未公布」，同一官方頁面原文「主演｜孫翠鳳、陳昭婷、陳昭賢、吳米娜」，後段「領銜主演」四人也… | updated  |

## 遠期場次（超過 120 天，進入 120 天內自動重驗）

| 貼文 | 內容 |
| --- | --- |
| https://www.facebook.com/photo/?fbid=1560228489482771 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/reels_tab | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 臺北市永樂國小歌仔戲劇團｜義女情｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-30 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 文惜歌仔戲劇團｜《龍鳳餅》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-01 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 陳麗香歌仔戲團｜雙遊庵｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-02 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 一心戲劇團｜《刺客列傳魚腸劍》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-03 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 李靜芳歌仔戲團｜穆桂英破洪州(祭祀公業吳家記酬神戲)｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-04 |
| https://www.threads.com/@yuzhongluo/post/DgGCBBfD3VQ | 文惜歌仔戲劇團｜《龍鳳餅》｜保安宮庭園（台北市大同區哈密街61號）｜2027-05-01 |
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
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 臺北市永樂國小歌仔戲劇團｜義女情｜保安宮庭園｜2027-04-30 |
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 文惜歌仔戲劇團｜《龍鳳餅》｜保安宮庭園｜2027-05-01 |
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 陳麗香歌仔戲團｜雙遊庵｜保安宮庭園｜2027-05-02 |
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 一心戲劇團｜《刺客列傳魚腸劍》｜保安宮庭園｜2027-05-03 |
| https://www.baoan.org.tw/famliyopera.php?lang=tw | 李靜芳歌仔戲團｜穆桂英破洪州｜保安宮庭園｜2027-05-04 |
| https://tttc.ncfta.gov.tw/home/zh-tw/activities/13888 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |
| https://www.ncfta.gov.tw/News_Content3.aspx?n=2802&s=266013 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳｜2027-06-05、2027-06-06 |

## 紀錄檔

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-31_0311/state.json
- 巡檢紀錄：patrol_runs/2026-12-31_0311.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-31_0311/
- 產生時間：2026-12-31T03:39:53+08:00
