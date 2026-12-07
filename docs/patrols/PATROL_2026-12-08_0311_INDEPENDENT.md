# 巡檢報告 2026-12-08_0311（patrol-v2，正式）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-08T03:11:43+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 6、部分 15、失敗 0、未讀 0 |
| 資料 | 送判讀 66 篇／圖 9 張；變更提案 21、確認一致 10、送查證 13（成立 0、與卡相同 2、查無佐證不收 11）、退回 0、漏處置 0；已過期不收 6、遠期暫存 35 |
| 寫入 | 寫入 9、add_card 拒絕 3、審查未通過 9 |
| 發布 | verified；SHA 6b620ebc6507f216d42c5c13edcf7fedc6635576；Actions 47900839829 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-5 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 3；送出貼文 66 篇、圖片 9 張、正文約 12573 字
- 略過（已判讀未變動）56 篇；窗口外 81 篇
- 第二次審查：有（21 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 部分 | 首屏 4 篇、累積 16 篇；最新 2026-12-04T11:09:31+08:00、最舊 2026-11-16T16:30:38+08:00；捲動 1 次、停止原因 reached-window；圖片下載 22 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_joe_huang… |
| threads:h.akito_1996 | 部分 | 首屏 9 篇、累積 9 篇；最新 2026-12-07T20:00:47+08:00、最舊 2026-09-27T00:04:33+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 11 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 5 篇；最新 2026-12-07T19:27:44+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 6 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_the_rin.l… |
| threads:xuefeng_lu_ | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-06T05:05:14+08:00、最舊 2026-12-02T21:17:36+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 0 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_xuefeng_l… |
| threads:yuzhongluo | 部分 | 首屏 4 篇、累積 4 篇；最新 2026-12-07T15:52:30+08:00、最舊 2026-12-06T17:08:53+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 10 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 5 篇、累積 5 篇；最新 2026-12-07T20:58:19+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 8 篇、累積 8 篇；最新 2026-12-08T00:19:11+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 3 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 5 篇、累積 5 篇；最新 2026-12-07T12:31:37+08:00、最舊 2026-12-05T00:11:32+08:00；捲動 3 次、停止原因 no-new-after-3；圖片下載 4 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 4 篇、累積 12 篇；最新 2026-12-07T03:13:26+08:00、最舊 2026-11-29T23:43:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 10 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-05-07T12:00:00+08:00、最舊 2026-05-07T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 18 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 3 篇、累積 10 篇；最新 2026-12-07T03:13:49+08:00、最舊 2026-11-30T10:35:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 11 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-12-06T03:14:01+08:00、最舊 2026-10-21T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 22 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 3 篇、累積 10 篇；最新 2026-12-07T03:14:13+08:00、最舊 2026-11-13T12:19:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 19 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/facebook_61574134… |
| facebook:mhysun | 部分 | 首屏 3 篇、累積 11 篇；最新 2026-12-05T03:14:25+08:00、最舊 2026-11-08T22:15:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 42 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-08_0311/facebook_mhysun.j… |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 1 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:Taichungpuppettheater | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| culture | 部分 | total 1168、fetchedAt 2026-12-07T11:57:17+08:00、戲曲紀錄 21 筆 | 資料新鮮；逐筆處置待判讀後確認 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 736 個活動、本輪有變 610、抓取 250、戲曲相關且未過期 24、延後 360、錯誤 0

## 卡片變更

| 編號 | 動作 | 來源 | 內容 | 差異 | 審查 | 寫入 |
| --- | --- | --- | --- | --- | --- | --- |
| chg-001 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜東隆宮外台演出｜高雄市鳳山區林森路60巷49號(五甲東隆宮)｜2026-12-09 正戲 未公布、2026-12-10 正戲 未公布 |  | needs-check：海報1第1列明寫「12/8-12/10（10/30-11/2）高雄市鳳山區林森路60巷49號(五甲東隆宮)」，海報2亦… | held  |
| chg-002 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜尖山顯濟殿外台演出｜澎湖縣湖西鄉尖山29-6號(尖山顯濟殿)｜2026-12-08 正戲 未公布、2026-12-09 正戲 未公布、2026-12-10 正戲 未公布、2026-12-11 正戲 未公布、2026-12… |  | approve：海報1：12/8-12/10、12/11、12/12-12/13 三列皆有「澎湖縣湖西鄉尖山29-6號(尖山顯濟殿)」… | rejected duplicate |
| chg-003 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜天后宮普渡場外台演出｜台南市南區金華路一段358號(天后宮普渡場)｜2026-12-12 正戲 未公布、2026-12-13 正戲 未公布、2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026… |  | approve：海報1：12/12-12/13 與 12/14-12/18 兩列皆有「台南市南區金華路一段358號(天后宮普渡場)」，… | added  |
| chg-004 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜南寮保安宮外台演出｜澎湖縣湖西鄉南寮村15-2號(南寮保安宮)｜2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026-12-16 正戲 未公布、2026-12-17 正戲 未公布、2026-1… |  | approve：海報1：12/14-12/18 列「澎湖縣湖西鄉南寮村15-2號(南寮保安宮)」，5 天；海報2逐日 12/14–12… | rejected duplicate |
| chg-005 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜金龍殿外台演出｜台南市安平區古堡街58號(金龍殿)｜2026-12-22 正戲 未公布、2026-12-23 正戲 未公布、2026-12-24 正戲 未公布 |  | approve：海報1：12/22 列與 12/23-12/24 列皆為「台南市安平區古堡街58號(金龍殿)」，共 3 天；海報2 1… | added  |
| chg-006 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜後壁區下茄苳外台演出｜台南市後壁區下茄苳4號｜2026-12-22 正戲 未公布 |  | reject：與 chg-014（另一帳號 MingHuaYuanTianTaiwaneseOpera 同日 03:14 發布的同劇… | held  |
| chg-007 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園戲劇總團｜《李靖斬龍》｜基隆市仁愛區國門廣場｜2026-12-25 正戲 19:00 |  | approve：海報1第7列：「奕萱外調戶外演出 明華園戲劇總團《李靖斬龍》 12/25 晚上7:00 基隆市仁愛區國門廣場」，劇團（… | added  |
| chg-008 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜東港東南宮外台演出｜屏東縣東港鎮東港里共和街1號(東港東南宮)｜2026-12-26 正戲 未公布 |  | approve：海報1第8列：「12/26（11/18）屏東縣東港鎮東港里共和街1號(東港東南宮)」，1 天；海報2一致。chg-01… | added  |
| chg-009 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜湖內慈濟宮外台演出｜高雄市湖內區信義路255號(慈濟宮)｜2026-12-31 正戲 未公布 |  | approve：海報1第9列：「12/31（11/23）高雄市湖內區信義路255號(慈濟宮)」；海報2一致。chg-017 為重複，已… | added  |
| chg-010 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜大寮區拷潭路外台演出｜高雄市大寮區拷潭路174-1號｜2027-01-01 正戲 未公布、2027-01-02 正戲 未公布、2027-01-03 正戲 未公布 |  | approve：海報1第10列：「1/1-1/3（11/24-11/26）高雄市大寮區拷潭路174-1號」，年份跨至 2027 正確；… | added  |
| chg-011 | add | https://www.facebook.com/permalink.php?story_fbid=pfbid02chdfgKppZ2cbQs9ayy4ofvp7yNp8kroYxvfcRRwgZy72HNAaMKNmGfpGiTEuPUvql&id=100063868113954 | 明華園天字戲劇團｜烏崁靖海宮外台演出｜澎湖縣馬公市烏崁里72號(烏崁靖海宮)｜2027-01-05 正戲 未公布、2027-01-06 正戲 未公布、2027-01-07 正戲 未公布、2027-01-08 正戲 未公布、2027-01-… |  | approve：海報1第11列「1/5-1/13 澎湖縣馬公市烏崁里72號(烏崁靖海宮)」，右側紅字註「第一波演出時間1/5-1/13… | added  |
| chg-012 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜天后宮普渡場外台演出｜台南市南區金華路一段358號《天后宮普渡場》｜2026-12-12 正戲 未公布、2026-12-13 正戲 未公布、2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026… |  | reject：與 chg-003（帳號 100063868113954 同日 03:13 發布的同劇團同月戲路表）為同一組場次，兩筆… | held  |
| chg-013 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜南寮保安宮外台演出｜澎湖縣湖西鄉南寮村15-2號【南寮保安宮】｜2026-12-14 正戲 未公布、2026-12-15 正戲 未公布、2026-12-16 正戲 未公布、2026-12-17 正戲 未公布、2026-1… |  | reject：與 chg-004 為同一檔（南寮保安宮 12/14–12/18），兩筆皆 add、currentCard=null，… | held  |
| chg-014 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜後壁泰安宮外台演出｜台南市後壁區下茄苳4號【後壁泰安宮】｜2026-12-22 正戲 未公布 |  | approve：海報2：「11/14 12/22（二）台南市後壁區下茄苳4號【後壁泰安宮】」，海報1第5列同址同日（未寫廟名）。本筆地… | rejected duplicate |
| chg-015 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜金龍殿外台演出｜台南市安平區古堡街58號【金龍殿】｜2026-12-22 正戲 未公布、2026-12-23 正戲 未公布、2026-12-24 正戲 未公布 |  | reject：與 chg-005 為同一檔（金龍殿 12/22–12/24），兩筆皆 add、currentCard=null，同時… | held  |
| chg-016 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜東港東南宮外台演出｜屏東縣東港鎮共和街1號【東南宮】｜2026-12-26 正戲 未公布 |  | reject：與 chg-008 為同一場（東港東南宮 12/26），兩筆皆 add、currentCard=null，同時核准會重… | held  |
| chg-017 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜湖內慈濟宮外台演出｜高雄市湖內區中賢里信義路255號【慈濟宮】｜2026-12-31 正戲 未公布 |  | reject：與 chg-009 為同一場（湖內慈濟宮 12/31），兩筆皆 add、currentCard=null，同時核准會重… | held  |
| chg-018 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜大寮區拷潭路外台演出｜高雄市大寮區拷潭路174之1號｜2027-01-01 正戲 未公布、2027-01-02 正戲 未公布、2027-01-03 正戲 未公布 |  | reject：與 chg-010 為同一檔（大寮拷潭路 2027-01-01～01-03），兩筆皆 add、currentCard=… | held  |
| chg-019 | add | https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02WKxStJ3i2HZXLwf7qcSncgzVcH8uKDtMMxhRgygsQJeu5vUGtu6kmqRjFfqbkECvl | 明華園天字戲劇團｜烏崁靖海宮外台演出｜澎湖縣馬公市烏崁里72號【澎湖烏崁靖海宮】｜2027-01-05 正戲 未公布、2027-01-06 正戲 未公布、2027-01-07 正戲 未公布、2027-01-08 正戲 未公布、2027-0… |  | reject：與 chg-011 為同一檔（烏崁靖海宮 1/5–1/13、1/16–1/18），兩筆皆 add、currentCar… | held  |
| chg-020 | add | https://www.opentix.life/program/2127728757512794112 | 上西園掌中劇團｜《古城會》｜恆春文化中心劇場館表演廳（屏東縣恆春鎮東門路1巷18號1樓）｜2027-01-09 正戲 14:30 |  | approve：source.text：「上西園掌中劇團《古城會》」「場次：2027/01/09 14:30:00｜恆春文化中心劇場館… | added  |
| chg-021 | add | https://www.threads.com/@taiwaneseopera168/post/Dgo6A2CkWaM | 明華園戲劇總團｜「貓．阿修羅」｜台南文化中心｜2026-12-11 正戲 未公布、2026-12-13 正戲 未公布 |  | approve：source.text：「明華園戲劇總團 帶來年度原創大戲「貓．阿修羅」要在12/11(五)跟12/13(日)各演出一… | added  |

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

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-08_0311/state.json
- 巡檢紀錄：patrol_runs/2026-12-08_0311.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-08_0311/
- 產生時間：2026-12-08T03:45:34+08:00
