# 巡檢報告 2026-12-18_0706（patrol-v2，正式）

## 下一輪自動處理（不用決定）

- 官網／售票「寬宏售票」這輪沒抓到任何節目連結（清單是空的或版面改了）

## 結論

| 項目 | 結果 |
| --- | --- |
| 執行 | 開始 2026-12-18T07:06:13+08:00；結果 進行中；步驟 preflight:done、collect:done、pack:done、judge:done、check:done、verify:done、review:done、apply:done、publish:done、report:running |
| 來源 | 21 個：完整 6、部分 15、失敗 0、未讀 0 |
| 資料 | 送判讀 62 篇／圖 4 張；變更提案 14、確認一致 9、送查證 7（成立 0、與卡相同 1、查無佐證不收 6）、退回 0、漏處置 0；已過期不收 4、遠期暫存 60 |
| 寫入 | 寫入 14、add_card 拒絕 0、審查未通過 0 |
| 發布 | verified；SHA 34bdaca345124736a58d3273b4e43ddde4737e11；Actions 50183508601 |

## 模型與用量

| 角色 | 模型 | 依據 |
| --- | --- | --- |
| main | claude-sonnet-5-5 | get_session self：effort=medium |
| judge | sonnet | Agent 工具 model 參數；effort=medium |
| verify | opus | Agent 工具 model 參數；effort=medium |
| review | opus | Agent 工具 model 參數；effort=medium |

- 判讀批次 3；送出貼文 62 篇、圖片 4 張、正文約 14748 字
- 略過（已判讀未變動）148 篇；窗口外 70 篇
- 第二次審查：有（14 項）

## 來源

| 來源 | 狀態 | 範圍 | 說明 |
| --- | --- | --- | --- |
| threads:joe_huang_k_w | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 3 篇皆有處置；圖片 8 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:h.akito_1996 | 部分 | 首屏 4 篇、累積 10 篇；最新 2026-12-18T01:05:59+08:00、最舊 2026-09-27T00:04:33+08:00；捲動 2 次、停止原因 reached-window；圖片下載 16 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/threads_h.akito_1… |
| threads:the_rin.lpm | 部分 | 首屏 5 篇、累積 6 篇；最新 2026-12-17T20:40:32+08:00、最舊 2026-10-01T22:31:26+08:00；捲動 1 次、停止原因 reached-window；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/threads_the_rin.l… |
| threads:xuefeng_lu_ | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 1 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yuzhongluo | 部分 | 首屏 5 篇、累積 11 篇；最新 2026-12-17T22:56:13+08:00、最舊 2026-12-08T20:41:02+08:00；捲動 3 次、停止原因 reached-window；圖片下載 23 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/threads_yuzhonglu… |
| threads:taiwaneseopera168 | 部分 | 首屏 3 篇、累積 32 篇；最新 2026-12-17T11:40:10+08:00、最舊 2026-08-16T02:33:12+08:00；捲動 13 次、停止原因 no-new-after-3；圖片下載 27 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/threads_taiwanese… |
| threads:jing__1017 | 部分 | 首屏 4 篇、累積 34 篇；最新 2026-12-17T22:29:47+08:00、最舊 2026-12-01T18:43:11+08:00；捲動 13 次、停止原因 reached-window；圖片下載 14 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/threads_jing__101… |
| threads:hilang.on.tour | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| threads:yolin1991 | 部分 | 首屏 4 篇、累積 7 篇；最新 2026-12-17T19:38:07+08:00、最舊 2026-12-07T12:31:37+08:00；捲動 1 次、停止原因 reached-window；圖片下載 8 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/threads_yolin1991… |
| threads:yilan_taiwan | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:sunhope.fans | 部分 | 首屏 3 篇、累積 7 篇；最新 2026-12-17T07:08:02+08:00、最舊 2026-12-07T19:50:00+08:00；捲動 4 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_sunhope.… |
| facebook:HsiaoHsiYuan1913 | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-05-07T12:00:00+08:00、最舊 2026-05-07T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 7 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_HsiaoHsi… |
| facebook:100063868113954 | 部分 | 首屏 3 篇、累積 6 篇；最新 2026-12-17T10:08:31+08:00、最舊 2026-12-10T10:15:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_10006386… |
| facebook:MingHuaYuanTianTaiwaneseOpera | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-17T23:08:41+08:00、最舊 2026-12-10T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 5 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_MingHuaY… |
| facebook:61574134933376 | 部分 | 首屏 1 篇、累積 12 篇；最新 2026-12-16T07:08:51+08:00、最舊 2026-11-22T10:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 34 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_61574134… |
| facebook:mhysun | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-16T07:09:02+08:00、最舊 2026-11-20T14:18:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 16 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_mhysun.j… |
| facebook:61594936681482 | 完整 | 7 天窗口讀完（停止原因 reached-window）；窗口內 0 篇皆有處置；圖片 0 張皆已判讀 | 不變式通過、逐篇處置完成 |
| facebook:lanyang.opera | 部分 | 首屏 3 篇、累積 5 篇；最新 2026-12-14T07:10:14+08:00、最舊 2026-11-30T15:34:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 9 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_lanyang.… |
| facebook:Taichungpuppettheater | 部分 | 首屏 4 篇、累積 11 篇；最新 2026-12-15T07:10:53+08:00、最舊 2026-11-08T12:00:00+08:00；捲動 1 次、停止原因 reached-window；圖片下載 23 張 | 不變式通過；證據 /Users/eric/aiwork/taiwan-opera-calendar/patrol_evidence/2026-12-18_0706/facebook_Taichung… |
| culture | 部分 | total 1119、fetchedAt 2026-12-16T18:02:19+08:00、戲曲紀錄 18 筆 | moc_records 已 37 小時未更新 |
| issues | 完整 | 3 筆皆有處置 | 逐筆處置完成 |

- OPENTIX：sitemap 768 個活動、本輪有變 481、抓取 481、戲曲相關且未過期 48、延後 0、錯誤 0

## 官網與售票網站

- 臺灣戲曲中心：節目連結 12、本輪讀取 0、戲曲相關且未過期 7
- 傳藝高雄園區：節目連結 6、本輪讀取 0、戲曲相關且未過期 6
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
| chg-001 | update | https://www.threads.com/@the_rin.lpm/post/DhDM1JHE7nH | 秀琴歌劇團｜《范蠡獻西施》｜臺南鹽埕天后宮｜2026-12-19 正戲 19:00 | time：卡 12/19 時間未公布 正戲 → 文 2026-12-19 正戲 19:00 | approve：海報清楚寫「2026.12.19（六）19:00 地點 台南鹽埕天后宮」，劇團是秀琴歌劇團，劇目是《范蠡獻西施》，和貼… | updated  |
| chg-002 | add | https://www.threads.com/@jing__1017/post/DhA8lbakz3q | 啓宛然掌中劇團｜《濟公傳》｜歸綏戲曲公園（大同區重慶北路二段與歸綏街口）｜2026-12-19 扮仙 14:30、2026-12-19 正戲 15:00 |  | approve：貼文寫「12/19 (六)〔掌中戲〕啓宛然掌中劇團《濟公傳》」和「12/19 (六) 14:30扮仙祈福│15:00 … | added  |
| chg-003 | add | https://www.threads.com/@jing__1017/post/DhA8lbakz3q | 鴻明歌劇團｜重返歸綏戲曲風華 鴻明歌劇團演出｜歸綏戲曲公園（大同區重慶北路二段與歸綏街口）｜2026-12-20 扮仙 17:00、2026-12-20 正戲 18:40、2026-12-23 扮仙 17:00、2026-12-23 正戲… |  | approve：總表和海報第2、5、7格分別是 12.20、12.23、12.25 鴻明歌劇團；貼文寫「12/20 (日)至12/25… | added  |
| chg-004 | add | https://www.threads.com/@jing__1017/post/DhA8lbakz3q | 鴻明歌劇團｜《斬鄭英》｜歸綏戲曲公園 /大同區重慶北路二段與歸綏街口/｜2026-12-21 扮仙 17:00、2026-12-21 正戲 18:40 |  | approve：海報（f50f…）寫「鴻明歌劇團 12.21 (一) 17:00 扮仙祈福 18:40 正戲開始 歸綏戲曲公園 …《斬… | added  |
| chg-005 | add | https://www.threads.com/@jing__1017/post/DhA8lbakz3q | 鴻明歌劇團｜《秋香打洞》｜歸綏戲曲公園 /大同區重慶北路二段與歸綏街口/｜2026-12-22 扮仙 17:00、2026-12-22 正戲 18:40 |  | approve：海報（d3bf…）寫「鴻明歌劇團《秋香打洞》… 12.22 (二) 17:00 扮仙祈福 18:40 正戲開始 歸綏戲… | added  |
| chg-006 | add | https://www.threads.com/@jing__1017/post/DhA8lbakz3q | 新全承戲劇團｜重返歸綏戲曲風華 新全承戲劇團演出｜歸綏戲曲公園（大同區重慶北路二段與歸綏街口）｜2026-12-24 扮仙 17:00、2026-12-24 正戲 18:40 |  | approve：總表寫「12/24 (四)〔歌仔戲〕新全承戲劇團」，海報第6格也是 12.24 新全承戲劇團；12/20 到 12/2… | added  |
| chg-007 | add | https://www.threads.com/@jing__1017/post/DhA8lbakz3q | 小西園第四代掌中劇團｜重返歸綏戲曲風華 小西園第四代掌中劇團演出｜歸綏戲曲公園（大同區重慶北路二段與歸綏街口）｜2026-12-26 扮仙 14:30、2026-12-26 正戲 15:00、2026-12-26 正戲 18:30 |  | approve：總表寫「12/26 (六)〔掌中戲〕小西園第四代掌中劇團」，海報第8格也相同；時間公告寫「12/26 (六) 14:3… | added  |
| chg-008 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 薪傳歌仔戲劇團｜《陳世美-反奸》開鑼式｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-11 正戲 19:00 |  | approve：大龍峒保安宮「2027 保生文化祭民間劇場-家姓戲匯演日程表」（文件日期 115.11.18）寫「4/11 3/5 日… | added  |
| chg-009 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 春明歌劇團｜《五毒亂唐-大聖降魔》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-12 正戲 19:00 |  | approve：日程表寫「4/12 3/6 一 春明歌劇團《五毒亂唐-大聖降魔》19:00-21:30」，地點是保安宮庭園；我看過圖，… | added  |
| chg-010 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 羅裕誴歌劇團｜《滄海神醫》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-13 正戲 19:00 |  | approve：日程表寫「4/13 3/7 二 羅裕誴歌劇團《滄海神醫》19:00-21:30」，劇團自己的貼文也寫「4月13日（滄海… | added  |
| chg-011 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 秀琴歌劇團｜《林投姐》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-14 正戲 19:00 |  | approve：日程表寫「4/14 3/8 三 秀琴歌劇團《林投姐》19:00-21:30」，地點是保安宮庭園；我看過圖，和判讀相符。… | added  |
| chg-012 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 秀琴歌劇團｜《盤絲洞》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-15 正戲 19:00 |  | approve：日程表寫「4/15 3/9 四 秀琴歌劇團《盤絲洞》19:00-21:30」，地點是保安宮庭園；我看過圖，和判讀相符。… | added  |
| chg-013 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 孫凱琳歌劇團｜恨鎖天倫夢｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-16 正戲 19:00 |  | approve：日程表寫「4/16 3/10 五 孫凱琳歌劇團 恨鎖天倫夢 19:00-21:30」，地點是保安宮庭園；我看過圖，和判… | added  |
| chg-014 | add | https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 孫凱琳歌劇團｜情渡千年｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-17 正戲 19:00 |  | approve：日程表寫「4/17 3/11 六 孫凱琳歌劇團 情渡千年 19:00-21:30」，地點是保安宮庭園；我看過圖，和判讀… | added  |

## 遠期場次（超過 120 天，進入 120 天內自動重驗）

| 貼文 | 內容 |
| --- | --- |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 薪傳歌仔戲劇團｜《陳世美-反奸》開鑼式｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-11 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 春明歌劇團｜《五毒亂唐-大聖降魔》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-12 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 羅裕誴歌劇團｜《滄海神醫》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-13 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 秀琴歌劇團｜《林投姐》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-14 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 秀琴歌劇團｜《盤絲洞》｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-15 |
| https://www.threads.com/@yuzhongluo/post/DgGCMHkEl8q | 孫凱琳歌劇團｜恨鎖天倫夢｜保安宮庭園（台北市大同區哈密街61號）｜2027-04-16 |
| https://www.facebook.com/photo/?fbid=1560228489482771 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/reels_tab | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.threads.com/@jing__1017/post/DfzIPO8E6F0 | 烏貓戲出｜《白賊七》｜高雄中山堂劇場｜2027-04-17、2027-04-18 |
| https://www.threads.com/@jing__1017/post/DfzIPO8E6F0 | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
| https://www.threads.com/@taiwaneseopera168/post/Df1HM9wEdDa | 烏貓戲出｜《白賊七》｜高雄中山堂劇場｜2027-04-17、2027-04-18 |
| https://www.threads.com/@taiwaneseopera168/post/Df1HM9wEdDa | 薪傳歌仔戲劇團｜《封神榜·文王食子》｜高雄中山堂劇場｜2027-04-24、2027-04-25 |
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
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02bkpBJAz4kMKkzMjJd3RZLKbmhRRYRmkkb57yiVdMGc6hFvn71JRfdSb7FUrxZA8al | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://www.opentix.life/event/2130486654839840769 | 明華園戲劇總團｜《無名霧嶼》｜臺灣戲曲中心大表演廳（臺北市 士林區文林路751號）｜2027-04-17、2027-04-18 |
| https://www.opentix.life/event/2130207288013201409 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳（臺北市 士林區文林路751號）｜2027-05-22、2027-05-22、2027-05-23 |
| https://www.opentix.life/event/2130574457984147456 | 真快樂掌中劇團｜《入戲：1935》｜臺灣戲曲中心小表演廳（臺北市 士林區文林路751號）｜2027-05-28、2027-05-29、2027-05-30 |
| https://www.opentix.life/event/2130847188285046784 | 毛斷計畫｜《社頭蕭查某》｜臺灣戲曲中心大表演廳（臺北市 士林區文林路751號）｜2027-05-28、2027-05-29、2027-05-29、2027-05-30 |
| https://www.opentix.life/event/2125153021680046080 | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心大表演廳（臺北市 士林區文林路751號）｜2027-06-05、2027-06-06 |
| https://www.opentix.life/event/2131239593257529345 | 烏貓戲出｜《霞咪FLASH》｜臺灣戲曲中心大表演廳（臺北市 士林區文林路751號）｜2027-06-12、2027-06-13 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid0YDAzP1MhuAi3re1TdNqubTVysboa8bjMNMVHQPKKh4ki6NkMNzB1f74Y75zaEYVsl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |
| https://khp.ncfta.gov.tw/home/zh-tw/What'sOn/156196 | 烏貓戲出｜【2027戲曲新秀專場舞臺】烏貓戲出《白賊七》｜傳藝高雄園區（高雄市左營區軍校路51號）｜2027-04-17、2027-04-18 |
| https://www.opentix.life/program/2130207288013201409 | 義興閣掌中劇團｜《天機總動員》｜臺灣戲曲中心小表演廳（臺北市士林區文林路751號）｜2027-05-22、2027-05-22、2027-05-23 |
| https://www.opentix.life/program/2130574457984147456 | 真快樂掌中劇團｜《入戲：1935》｜臺灣戲曲中心小表演廳（臺北市士林區文林路751號）｜2027-05-28、2027-05-29、2027-05-30 |
| https://www.facebook.com/MingHuaYuanTianTaiwaneseOpera/posts/pfbid02bafB12iKvm5zcnsVveyzmY82vWBZKJCmVB3y5gmxzrmHQcjpzMX2PENDteDw7nXpl | 明華園天字戲劇團｜《重返：愛河戀夢》｜臺灣戲曲中心 大表演廳｜2027-06-05、2027-06-06 |

## 紀錄檔

- 本輪狀態：/Users/eric/aiwork/taiwan-opera-calendar/patrol_state/runs/2026-12-18_0706/state.json
- 巡檢紀錄：patrol_runs/2026-12-18_0706.json（/Users/eric/aiwork/taiwan-opera-calendar）
- 證據：patrol_evidence/2026-12-18_0706/
- 產生時間：2026-12-18T07:30:10+08:00
