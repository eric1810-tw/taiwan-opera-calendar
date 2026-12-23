# 巡檢報告 2026-12-24_0311（patrol-v2，正式）

## 下一輪自動處理（不用決定）

- 官網／售票「寬宏售票」這輪沒抓到任何節目連結（清單是空的或版面改了）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-24T03:11:08+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 6、部分 15、失敗 0、未讀 0 |
| 資料 | 送判讀 89 篇／圖 13 張；變更提案 15、確認一致 14、送查證 6（成立 0、與卡相同 0、查無佐證不收 6）、退回 0、漏處置 0；已過期不收 23、遠期暫存 45 |
| 寫入 | 寫入 14、add_card 拒絕 0、審查未通過 1 |
| 發布 | verified；SHA 767c85f4924f8c650256a874fd2539ce303c7451；Actions 51419900167 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-6 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 4；送出貼文 89 篇、圖片 13 張、正文約 23053 字
- 略過（已判讀未變動）127 篇；窗口外 70 篇
- 第二次審查：有（15 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 部分 | 首屏 4 篇、累積 7 篇；最新 2026-12-18T22:58:16+08:00、最舊 2026-12-03T18:20:21+08:00；捲動 1 次、停止原因 reached-window；圖片下載 20 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/threads_joe_huang… |
| threads:h.akito_1996 | 部分 | 首屏 5 篇、累積 15 篇；最新 2026-12-23T21:28:05+08:00、最舊 2026-12-17T00:35:13+08:00；捲動 4 次、停止原因 reached-window；圖片下載 18 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 6 篇、累積 8 篇；最新 2026-12-22T18:46:17+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 2 次、停止原因 reached-window；圖片下載 28 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/threads_the_rin.l… |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 2 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 19 篇；最新 2026-12-23T20:45:44+08:00、最舊 2026-12-13T19:29:18+08:00；捲動 6 次、停止原因 reached-window；圖片下載 49 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 4 篇、累積 21 篇；最新 2026-12-23T19:53:18+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 6 次、停止原因 no-new-after-3；圖片下載 27 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 6 篇、累積 35 篇；最新 2026-12-23T21:11:57+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 14 次、停止原因 reached-window；圖片下載 20 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 9 篇；最新 2026-12-23T19:04:38+08:00、最舊 2026-12-09T15:59:05+08:00；捲動 2 次、停止原因 reached-window；圖片下載 12 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-12-22T03:13:04+08:00、最舊 2026-12-14T23:45:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 11 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 11 篇；最新 無、最舊 無；捲動 7 次、停止原因 no-new-after-3；圖片下載 22 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 5 篇、累積 7 篇；最新 2026-12-23T11:13:42+08:00、最舊 2026-12-14T22:54:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-22T03:13:53+08:00、最舊 2026-12-10T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 1 篇、累積 11 篇；最新 2026-12-15T14:35:00+08:00、最舊 2026-11-22T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 34 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/facebook_61574134… |
| facebook:mhysun | 部分 | 首屏 3 篇、累積 8 篇；最新 2026-12-23T14:14:14+08:00、最舊 2026-12-19T03:14:14+08:00；捲動 7 次、停止原因 no-new-after-3；圖片下載 26 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/facebook_mhysun.j… |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:Taichungpuppettheater | 部分 | 首屏 4 篇、累積 12 篇；最新 2026-12-14T15:21:00+08:00、最舊 2026-11-01T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 30 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-24_0311/facebook_Taichung… |
| culture | 部分 | total 1119、fetchedAt 2026-12-16T18:02:19+08:00、戲曲紀錄 18 筆 | moc_records 已 177 小時未更新 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 689 個活動、本輪有變 406、抓取 406、戲曲相關且未過期 42、延後 0、錯誤 0

## 官網與售票網站

- 臺灣戲曲中心：節目連結 12、本輪讀取 3、戲曲相關且未過期 5
- 傳藝高雄園區：節目連結 6、本輪讀取 1、戲曲相關且未過期 6
- 傳藝中心當期活動：節目連結 21、本輪讀取 3、戲曲相關且未過期 10
- 大稻埕戲苑：節目連結 1、本輪讀取 0、戲曲相關且未過期 1
- 臺北戲棚：節目連結 1、本輪讀取 1、戲曲相關且未過期 1
- udn 售票：節目連結 4、本輪讀取 0、戲曲相關且未過期 0
- 年代售票：節目連結 3、本輪讀取 0、戲曲相關且未過期 0
- 寬宏售票：節目連結 0、本輪讀取 0、戲曲相關且未過期 0
- KKTIX：最新 100 個活動中戲曲相關 0 筆

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.threads.com/@jing__1017/post/DhSfvW6GKm- | 明華園黃字｜《劍神呂洞賓》｜高雄佛陀紀念館｜2026-12-25 正戲 10:00 |  | approve：原文「12/25 10:00 高雄佛陀紀念館 明華園黃字《劍神呂洞賓》」，日期、時間、地點、劇團、劇目皆相符；pack… | added  |
| chg-002 | add | https://www.threads.com/@jing__1017/post/DhSfvW6GKm- | 陳美雲歌劇團｜外台演出｜新北三峽宰樞廟｜2026-12-25 正戲 未公布、2026-12-26 正戲 未公布、2026-12-27 正戲 未公布 |  | approve：原文「12/25–27 新北三峽宰樞廟 陳美雲歌劇團民戲 6 場」，三天日期、地點、劇團相符；時間未公布依社群直接收規… | added  |
| chg-003 | add | https://www.threads.com/@jing__1017/post/DhSfvW6GKm- | 火樂教會｜《耶穌誕生》｜臺中安和國中｜2026-12-26 正戲 13:20 |  | approve：原文「12/26 13:20 臺中安和國中 火樂教會《耶穌誕生》」列於歌仔戲總表的免費演出，日期、時間、地點、演出單位… | added  |
| chg-004 | add | https://www.threads.com/@jing__1017/post/DhSfvW6GKm- | 傳習班｜傳習班週末劇場演出｜宜蘭台灣戲劇館｜2026-12-26 正戲 14:30、2026-12-26 正戲 15:30 |  | needs-check：非 socialDirect。troupe 欄只有「傳習班」，原文僅「12/26 14:30／15:30 宜蘭台灣戲劇… | held  |
| chg-005 | add | https://www.threads.com/@jing__1017/post/DhSfvW6GKm- | 明華園總團｜《薛丁山傳奇》｜桃園中壢天德宮｜2026-12-26 正戲 19:00 |  | approve：原文「12/26 19:00 桃園中壢天德宮 明華園總團《薛丁山傳奇》」，各欄相符；列於「售票公演」之前的免費演出區，… | added  |
| chg-006 | add | https://www.threads.com/@jing__1017/post/DhSfvwgmLXW | 陳美雲歌劇團｜外台演出｜臺北崇德宮｜2026-12-24 正戲 未公布 |  | approve：原文「12/23–24 臺北崇德宮 陳美雲歌劇團」，已過的 12/23 排除、保留 12/24 正確；與 chg-00… | added  |
| chg-007 | add | https://www.threads.com/@jing__1017/post/DhSfvwgmLXW | 姿蓉歌劇團｜外台演出｜高雄大樹鳳山寺｜2026-12-24 正戲 未公布 |  | approve：原文「12/23–24 高雄大樹鳳山寺 姿蓉歌劇團」，已過的 12/23 排除、保留 12/24 正確；地點、劇團相符… | added  |
| chg-008 | add | https://www.threads.com/@jing__1017/post/DhSfvwgmLXW | 藝人歌劇團｜外台演出｜屏東東港東隆宮｜2026-12-25 正戲 未公布 |  | approve：原文「12/25 屏東東港東隆宮 藝人歌劇團」，日期、地點、劇團相符；與既有卡 12/26 東港東南宮（明華園天字）為… | added  |
| chg-009 | add | https://www.threads.com/@jing__1017/post/DhSfvwgmLXW | 佩儀歌劇團｜外台演出｜高雄大寮聖德宮｜2026-12-25 正戲 未公布、2026-12-26 正戲 未公布、2026-12-27 正戲 未公布 |  | approve：原文「12/25–27 高雄大寮聖德宮 佩儀歌劇團」，三天日期、地點、劇團相符；無既有卡重複。 | added  |
| chg-010 | add | https://www.threads.com/@jing__1017/post/DhSfvwgmLXW | 欣櫻鳳歌劇團｜外台演出｜新北新店和平福德宮｜2026-12-26 正戲 未公布 |  | approve：原文「12/26 新北新店和平福德宮 欣櫻鳳歌劇團」，日期、地點、劇團相符；無既有卡重複。 | added  |
| chg-011 | add | https://www.threads.com/@jing__1017/post/DhSfvwgmLXW | 一心戲劇團｜外台演出｜新北板橋三媽寺｜2026-12-26 正戲 未公布、2026-12-27 正戲 未公布 |  | approve：原文「12/26–27 新北板橋三媽寺 一心戲劇團」，兩天日期、地點、劇團相符；無既有卡重複。 | added  |
| chg-012 | add | https://www.threads.com/@jing__1017/post/DhSfvwgmLXW | 佩儀歌劇團｜外台演出｜高雄鳳山文衡殿｜2026-12-29 正戲 未公布 |  | approve：原文「12/29 起 高雄鳳山文衡殿 佩儀歌劇團」，未寫結束日，提案只收明確的 12/29，沒有自行推算後續日期；地點… | added  |
| chg-013 | add | https://www.facebook.com/mhysun/posts/pfbid02vdb6o5jghqKYTErqhzV8zLFY1guMdMmoxE8GxxcaaGA85oW6EwbHzhwbZhoC3uLl | 明華園戲劇總團｜《開漳聖王》｜衛武營國家藝術文化中心｜2027-03-19 正戲 19:30、2027-03-20 正戲 14:30 |  | approve：劇團官方貼文載明衛武營國家藝術文化中心 2027/03/19（五）19:30、2027/03/20（六）14:30，演… | added  |
| chg-014 | add | https://www.threads.com/@jing__1017/post/DhStL1AmLZT | 李靜芳歌仔戲團｜外台演出｜南投燈會｜2027-02-13 正戲 未公布 |  | approve：原文「歌仔戲正式演出：2/13晚間」與海報「2/13晚間 歌仔戲正式演出」相符，貼文列李靜芳歌仔戲團參與演出，地點為 … | added  |
| chg-015 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 小金枝歌劇團｜一念恩仇｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-23 正戲 19:00 |  | approve：已看日程表原圖：4/23（農曆3/17，五）小金枝歌劇團「一念恩仇」19:00-21:30，頁尾地點為保安宮庭園（台北… | added  |

## 遠期場次（超過 120 天，進入 120 天內自動重驗）

| 貼文 | 內容 |
| --- | --- |
| https://www.facebook.com/photo/?fbid=1560228489482771 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/reels_tab | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.threads.com/@jing__1017/post/DfzIPO8E6F0 | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
| https://www.threads.com/@taiwaneseopera168/post/Df1HM9wEdDa | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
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

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-24_0311/state.json
- 巡檢紀錄：patrol_runs/2026-12-24_0311.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-24_0311/
- 產生時間：2026-12-24T03:34:46+08:00
