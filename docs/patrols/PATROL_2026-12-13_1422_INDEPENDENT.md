# 巡檢報告 2026-12-13_1422（patrol-v2，正式）

## 讀取受限（需要在巡檢瀏覽器登入 Threads 一次，見工作說明書）

- threads:h.akito_1996、threads:jing__1017、threads:taiwaneseopera168、threads:yolin1991、threads:yuzhongluo

## 下一輪自動處理（不用決定）

- 官網／售票「寬宏售票」這輪沒抓到任何節目連結（清單是空的或版面改了）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-13T14:22:21+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 8、部分 13、失敗 0、未讀 0 |
| 資料 | 送判讀 110 篇／圖 0 張；變更提案 13、確認一致 47、送查證 22（成立 4、與卡相同 1、查無佐證不收 16）、退回 0、漏處置 0；已過期不收 4、遠期暫存 45 |
| 寫入 | 寫入 5、add_card 拒絕 3、審查未通過 5 |
| 發布 | verified；SHA 0bdaf53790a4ba8914a85e23fabc458499a0b5b8；Actions 49079535567 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-opus-5-5 | get_session self：effort=high |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 5；送出貼文 110 篇、圖片 0 張、正文約 87574 字
- 略過（已判讀未變動）65 篇；窗口外 81 篇
- 第二次審查：有（13 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:h.akito_1996 | 部分 | 首屏 9 篇、累積 9 篇；最新 2026-12-12T23:47:20+08:00、最舊 2026-09-27T00:04:33+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 10 張 | 未登入 Threads，只看得到最新幾篇（較舊的讀不到）；不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 5 篇；最新 2026-12-09T19:47:08+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1422/threads_the_rin.l… |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 3 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-13T02:16:48+08:00、最舊 2026-12-13T00:33:04+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 4 張 | 未登入 Threads，只看得到最新幾篇（較舊的讀不到）；不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026… |
| threads:taiwaneseopera168 | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-13T13:21:47+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 3 張 | 未登入 Threads，只看得到最新幾篇（較舊的讀不到）；不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026… |
| threads:jing__1017 | 部分 | 首屏 8 篇、累積 8 篇；最新 2026-12-12T01:21:30+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 2 張 | 未登入 Threads，只看得到最新幾篇（較舊的讀不到）；不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-11T14:25:00+08:00、最舊 2026-12-09T13:03:04+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 5 張 | 未登入 Threads，只看得到最新幾篇（較舊的讀不到）；不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 7 篇、累積 11 篇；最新 2026-12-12T14:23:40+08:00、最舊 2026-12-03T14:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 10 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1422/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-05-07T12:00:00+08:00、最舊 2026-05-07T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 18 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1422/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 2 篇、累積 10 篇；最新 2026-12-12T14:24:01+08:00、最舊 2026-12-01T16:59:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1422/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 4 篇、累積 12 篇；最新 2026-12-12T14:24:11+08:00、最舊 2026-11-19T21:53:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 16 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1422/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-12-12T14:24:22+08:00、最舊 2026-11-30T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 12 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1422/facebook_61574134… |
| facebook:mhysun | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 部分 | 首屏 3 篇、累積 7 篇；最新 2026-12-11T14:24:54+08:00、最舊 2026-11-19T10:01:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 11 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-13_1422/facebook_lanyang.… |
| facebook:Taichungpuppettheater | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 2 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| culture | 部分 | total 1144、fetchedAt 2026-12-12T20:04:45+08:00、戲曲紀錄 19 筆 | 資料新鮮；逐筆處置待判讀後確認 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 724 個活動、本輪有變 724、抓取 724、戲曲相關且未過期 44、延後 0、錯誤 0

## 官網與售票網站

- 臺灣戲曲中心：節目連結 12、本輪讀取 12、戲曲相關且未過期 7
- 傳藝高雄園區：節目連結 6、本輪讀取 6、戲曲相關且未過期 6
- 傳藝中心當期活動：節目連結 21、本輪讀取 21、戲曲相關且未過期 10
- 大稻埕戲苑：節目連結 1、本輪讀取 1、戲曲相關且未過期 1
- 臺北戲棚：節目連結 1、本輪讀取 1、戲曲相關且未過期 1
- udn 售票：節目連結 5、本輪讀取 5、戲曲相關且未過期 0
- 年代售票：節目連結 3、本輪讀取 3、戲曲相關且未過期 0
- 寬宏售票：節目連結 0、本輪讀取 0、戲曲相關且未過期 0
- KKTIX：最新 100 個活動中戲曲相關 0 筆

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | update | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02Y8RazHrXYM8VEDQrGM3U4oiCMaLXFAwQyyuHcecMoN2RjjmdRu5Twyq4Y3Ku64Yl | 明華園天字戲劇團｜塩埕天后宮普渡場外台演出｜台南市南區金華路一段358號｜2026-12-13 其他 15:00、2026-12-13 其他 19:00、2026-12-14 其他 15:00、2026-12-14 其他 19:00、20… | time：卡 12/12 時間未公布 正戲、12/13 時間未公布 正戲、12/14 時間未公布 正戲、12/15 時間未公布 正戲、12/16 時間未公布 正戲、12/17 時間未公布 正戲、12/18 時間未公布 正戲 → 文 202… | approve：海報（Read 圖檔確認）寫明【台南塩埕天后宮普渡場】下午3:00晚上7:00、國曆115/12/12~12/18、台… | updated  |
| chg-002 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜尖山顯濟殿外台演出｜澎湖縣湖西鄉尖山29-6號(尖山顯濟殿)｜2026-12-13 正戲 未公布 |  | approve：戲路表第3列「12/12-12/13 … 澎湖縣湖西鄉尖山29-6號(尖山顯濟殿)」；官方粉專 12-06 戲路表（c… | rejected duplicate |
| chg-003 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜南寮保安宮外台演出｜澎湖縣湖西鄉南寮村15-2號(南寮保安宮)｜2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026-12-16 正戲 未公布、2026-12-17 正戲 未公布、2026-1… |  | reject：與 chg-005 同一場（明華園天字 南寮保安宮 12/14–12/18），保留 chg-005（官方粉專、有發文時… | held  |
| chg-004 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02csnfyU6ZNe6GNiLJkLre2Y9YH8jVPhmDXE15SyxmBiVe5a8tdYbKVTWnTKdXszpcl&id=100063868113954 | 明華園天字戲劇團｜下茄苳外台演出｜台南市後壁區下茄苳4號｜2026-12-22 正戲 未公布 |  | reject：與 chg-006 同一場（明華園天字 台南市後壁區下茄苳4號 12/22），保留 chg-006（含廟名【後壁泰安宮… | held  |
| chg-005 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0SxUGGGh5zfsuLR1eJwKStRyictLVQu6BQR2L5ekJAKTLPPRHK4zDMB3aRGx9B2g1l | 明華園天字戲劇團｜南寮保安宮外台演出｜澎湖縣湖西鄉南寮村15-2號【南寮保安宮】｜2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026-12-16 正戲 未公布、2026-12-17 正戲 未公布、2026-1… |  | approve：官方粉專戲路表：11/06 12/14（一）天后宮普渡場；澎湖縣湖西鄉南寮村15-2號【南寮保安宮】，11/07–11… | rejected duplicate |
| chg-006 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0SxUGGGh5zfsuLR1eJwKStRyictLVQu6BQR2L5ekJAKTLPPRHK4zDMB3aRGx9B2g1l | 明華園天字戲劇團｜後壁泰安宮外台演出｜台南市後壁區下茄苳4號【後壁泰安宮】｜2026-12-22 正戲 未公布 |  | approve：socialDirect：戲路表「11/14 12/22（二）台南市後壁區下茄苳4號【後壁泰安宮】」，劇團、日期、地點… | added  |
| chg-007 | add | https://www.opentix.life/event/2127365738163011585 | 未公布｜武俠新篇章《俠虎征途》｜恆春文化中心劇場館表演廳（屏東縣 恆春鎮東門路1巷18號1樓）｜2027-01-23 正戲 19:30 |  | approve：OPENTIX 原文「場次：2027-01-23 19:30｜地點：恆春文化中心劇場館表演廳」，劇種有「老少親子皆宜的… | rejected troupe-not-in-quote,title-not-in-quote |
| chg-008 | add | https://www.opentix.life/event/2112491789982539777 | 燕玲戲劇團｜《韓信設窖安軍心》｜高雄中山堂劇場（高雄市 左營區實踐路71號）｜2027-03-20 正戲 14:30、2027-03-21 正戲 14:30 |  | approve：OPENTIX 原文兩場「2027-03-20 14:30」「2027-03-21 14:30」高雄中山堂劇場，簡介「… | added  |
| chg-009 | add | https://www.taipeieye.com/tw/program/nowshowing/ | 舞樂藝劇表演藝術團、鴻明歌劇團｜魚美人｜臺北戲棚｜2026-12-16 正戲 20:00、2026-12-18 正戲 20:00、2026-12-19 正戲 20:00、2026-12-23 正戲 20:00、2026-12-25 正戲 … |  | approve：臺北戲棚節目頁「魚美人 2026/12/09～2026/12/26 每週三、五、六晚間八點」，附歌仔戲介紹、演出團體鴻… | added  |
| chg-010 | add（查證成立） | https://eventgo.tw/event/45882a32-0473-47ab-a2ac-b3d81e5514b3（原貼文 https://www.threads.com/@taiwaneseopera168/post/DfWAAt6CT5a） | 燕玲戲劇團｜《韓信設窖安軍心》｜高雄中山堂劇場｜2027-03-20 正戲 14:30、2027-03-21 正戲 未公布 |  | reject：與 chg-008 同一場（燕玲戲劇團《韓信設窖安軍心》高雄中山堂 3/20–21），保留 chg-008；本筆 3/… | held  |
| chg-011 | add（查證成立） | https://www.taipeieye.com/tw/（原貼文 https://www.opentix.life/event/1863403624657735681） | 舞樂藝劇表演藝術團、鴻明歌劇團｜魚美人｜臺北戲棚｜2026-12-16 正戲 20:00、2026-12-18 正戲 20:00、2026-12-19 正戲 20:00、2026-12-23 正戲 20:00、2026-12-25 正戲 … |  | reject：與 chg-009 同一場（臺北戲棚《魚美人》12/16–12/26），保留 chg-009；本筆來源為首頁，劇情介紹… | held  |
| chg-012 | add（查證成立） | https://www.ajhotel.com.tw/?p=8029（原貼文 https://www.opentix.life/event/2118224839110914049） | 李靜芳｜三王京彩會名伶 安捷盛會-京、豫、歌仔戲之公益匯演｜大稻埕戲苑 9F 劇場｜2027-01-09 正戲 14:00 |  | needs-check：日期時間地點有據（「2027/1/9(六) 13:30入場、14:00開始~17:00 地點：大稻埕戲苑 9F 劇場」… | held  |
| chg-013 | add（查證成立） | https://www.tco.gov.taipei/News_Content.aspx?n=0D9B6F778A90E631&sms=778856C209BCE527&s=F470C82322452651（原貼文 https://www.opentix.life/event/2117511890340880385） | 烏貓戲出｜櫻蓮小姊妹－有阿姊的地方，就是家｜臺北市中山堂光復廳｜2027-04-10 正戲 19:30、2027-04-11 正戲 19:30 |  | approve：臺北市立國樂團頁「歌仔戲：櫻蓮小姊妹－有阿姊的地方，就是家 2027/04/10（六）19:30 2027/04/11… | added  |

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

## 紀錄檔

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-13_1422/state.json
- 巡檢紀錄：patrol_runs/2026-12-13_1422.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-13_1422/
- 產生時間：2026-12-13T15:01:01+08:00
