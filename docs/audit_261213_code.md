# 今日改動程式審查（質疑者，2026-12-13）

- 範圍：`git diff b618b1d HEAD`（5 筆提交）＋工作區未提交的 `git diff`＋未追蹤新檔 `scripts/patrol_v2/web_capture.mjs`、`web_sources.json`、`tests/test_patrol_v2_1213.py`＋`scripts/fix_cards.py`（14:11 版）。以 14:1x 的工作區內容為準；中斷後重新比對過，程式檔內容和中斷前相同（只有 AGENTS.md 等文件有改）。
- 只讀：沒有改任何專案檔，也沒有做 git 寫入，沒有跑 patrol.py。
- 測試：`python3 -m unittest discover -s tests` 跑 155 個，全部通過；跑完 `git status -- data/` 沒有變動。
- 模擬：只用暫存目錄跑。腳本在 `/private/tmp/claude-501/s/825265141055/scratchpad/`：`sim_settle.py`、`sim_snip.py`、`ac/`。
- 行號以目前工作區為準。「推測」是指沒有實際重現，只從程式推論出來的結果。

總數：**P0 2 條、P1 9 條、P2 13 條**。

---

## P0：會丟資料或當掉

### P0-1　`settle_judgments` 讀不到 `revision` 就丟 KeyError，寫入步驟會在卡片寫完後當掉（已重現）

- **問題**：`items.json` 是 `step_collect` 寫的，社群、OPENTIX、文化部、Issues 的項目都**沒有** `revision` 欄位（`revision` 是 `select_for_judgment` 裡 `store.observe` 才加上的，加在記憶體裡的物件，沒有寫回 `items.json`）。`settle_judgments` 在 `pendingJudgments` 查不到時，會退回去讀 `items[key]["revision"]`。
- **證據**：
  - `scripts/patrol.py:506`：`p = pending.get(key) or ({"revision": items[key]["revision"], ...} if key in items else None)`
  - `scripts/patrol.py:412-421`：被拒或待查的貼文走 `note_retry`，不會放進 `pending`。
  - 實際資料：`patrol_state/runs/2026-12-13_0917/items.json` 和 `2026-12-12_0310/items.json` 裡，`revision` 欄位一筆都沒有。只有 requeue 和 verify 項目才有。
  - 重現：`sim_settle.py` 用「查證成立的變更（`verifiedFrom.postKey` 指向原貼文）」去跑，結果是 `KeyError 'revision'`，`judgments.json` 沒有寫出來。
- **觸發情境**：只要有下面任一種情況就會觸發。
  - 查證（verify）產生了變更。不管審查結果是核准還是擋下，只要有 `results` 都算，因為原貼文當初是 needs-check，不在 `pending` 裡。
  - 同一篇貼文有的事件被收、有的被拒或待查。
  - 用近 20 輪的 `check.json` 估算，**有 9 輪會觸發**（例如 12/13_1226 這輪有 4 筆查證變更）。
- **後果**：
  1. `step_apply` 執行到 `scripts/patrol.py:743` 時當掉。這時 add_card 已經把卡片寫進 `schedule.json`，但 `prune_expired`、`finalize`、發布、報告都沒有執行。本輪的結果是 `step-error`，不會結案。
  2. 續跑時會從 apply 重來，`apply_changes` 把核准的變更再跑一次（`update`、`cancel` 不是冪等的），然後又在同一行當掉，永遠過不去。
  3. 工作區留下沒提交的 `data/schedule.json`。GitHub 每日更新每天都會提交 `schedule.json`（見 `.github/workflows/daily-update.yml` 的「提交並推送更新資料」），所以隔天 `merge --ff-only` 會因為本機有未提交的修改而失敗。`git cherry` 是空的，於是走 `raise ff_error`（`scripts/patrol_v2/preflight.py:84-85`），**整個巡檢停擺，直到人工處理**。
- **建議修法**：
  - `settle_judgments` 改用 `ev_mod.EvidenceStore.revision_of(items[key])`，或在 `step_pack` 把含 `revision` 的 items 寫回 `items.json`。
  - `step_check` 的 unsettled 分支也把 `revision` 存進 `pending`，例如 `pending[key] = {..., "unsettled": True}`。
  - 補測試：查證變更、混合事件貼文，而且 `items.json` 沒有 `revision`。
  - 另外建議把 `apply_changes` 做成冪等：`apply.json` 已經有結果的 `changeId` 就跳過。

### P0-2　防清空只防「本機沒提交的清空」；遠端或已提交的清空會被當成正常刪除，`merge_cards` 還會把它合併進來

- **問題**：`guard_schedule` 和 `check_not_wiped` 都拿 `HEAD:data/schedule.json` 當基準。如果清空的版本已經被提交，或已經推上遠端（12/13 的事故就是「清空後部署出去」），HEAD 本身就是空的，兩道防線都不會觸發。`merge_cards` 的規則是「任一邊刪掉的就刪」，遠端被清空時，base 裡的每一張卡都算成「遠端刪除」。
- **證據**：
  - `scripts/patrol.py:329-344`：基準是 HEAD，而且要 `len(head) >= 10` 才檢查。
  - `scripts/patrol_v2/publish.py:66-75`：同樣是 HEAD。
  - `scripts/patrol_v2/preflight.py:100-108`：`if cid in b and (cid not in o or cid not in t): continue`。
  - 一般的快轉（ff-only）路徑對遠端清空也完全不檢查（`preflight.py:76-78`）。
  - 合併乾淨成功時（`preflight.py:119-120`）不檢查 JSON 能不能解析，也不檢查卡片數。
- **觸發情境**：遠端 main 有一個卡片表被清空或大幅減少的提交。來源可能是另一個工作階段、測試誤寫後被提交，或 Actions。如果本機同時有一筆沒推出去的提交（上一輪推送失敗），就會走 `merge_unique` 衝突處理，遠端的清空被當成刪除合併；如果本機沒有，就直接快轉。
- **後果**：本機的卡片表跟著被清空，之後判讀都用空表（12/13_1226 的狀況重演）。`check_not_wiped` 跟 HEAD 比對會通過，巡檢照常發布。被判成「新增」的卡和判讀快取全部建立在錯的前提上。
- **建議修法**：
  - 基準改用「最近 N 個提交裡卡片數的最大值」，或改用 `patrol_status.json` 裡上次核對過的公開卡片數。
  - `merge_cards` 在任一方刪掉超過 base 的 1/3 時拒絕合併，改成停下來通知。
  - 合併成功後（不管有沒有衝突）一律 `json.loads` 驗證，再跑一次跟合併前比對的 `check_not_wiped`。
  - `sync_main` 快轉後也要比較卡片數的前後差異。

---

## P1：會漏收或收錯

### P1-1　官網讀取器很可能每輪都超過 25 分鐘上限，結果整批作廢，而且永遠不會成功（推測，新功能從沒跑過）

- **問題**：`web_capture.mjs` 每個節目頁大約要花「1 秒＋載入時間＋waitMs（tttc、khp 是 7 秒；其他 3～5 秒）」，每站最多 60 頁、共 8 站。第一次快取是空的，全部都要讀，估計需要 20～45 分鐘。結果只在程式最後一次寫出（`web_capture.mjs:67`）；`run_web_capture` 的 `timeout=1500`（`sources.py:208`）一到，整批就作廢，Python 端的快取 `web_cache.json` 也就沒機會寫入（`sources.py:221-` 只有 capture 正常回來才寫）。
- **證據**：`web_capture.mjs:51,55,67`；`sources.py:208-218,221-246`；`patrol_state/` 裡目前沒有 `web_cache.json`，也就是從來沒跑過。
- **觸發情境**：第一次正式跑，而且各站實際的節目連結很多（tttc 清單一次要求 60 筆）。
- **後果**：每輪多花 25 分鐘，官網和售票來源永遠沒有資料。報告只會寫「下一輪再讀」（`patrol.py:295`），每天重複，不會升級成警示。逾時時 node 會被 SIGKILL，Edge 會變成孤兒程序；下一輪的社群讀取器 `releaseOrphanEdge` 會收掉，所以影響不大。
- **建議修法**：
  - node 端每讀完一站就寫出部分結果，Python 端即使逾時也讀進已完成的部分。
  - 每站加時間上限，每輪限制讀取頁數（例如全站共 80 頁）。
  - 連續 2 輪 `links` 是 0 或逾時，就列進「讀取受限」。

### P1-2　社群直接收的「同段比對」擋不住多列戲路表的配錯（已重現）

- **問題**：`same_snippet` 只檢查引文**裡面有**這個日期、**也有**這個地點，不檢查兩者在同一列。判讀提示又要求 quote「同時含日期、時間、地點、劇團」，判讀員常常一口氣引用整張戲路表。
- **證據**：`scripts/patrol_v2/validate.py:181-193,267-269`。重現（`sim_snip.py`）：原文是「第1列 12/20 保安宮 第2列 12/22 慈濟宮」，quote 引兩列，提案寫「12/22＠保安宮」，結果是 **accepted＝1、socialDirect＝True**。add_card 在社群模式下拿整篇比對（`add_card.py:485-487,510`），一樣擋不住。測試 `SameSnippet` 只測了「quote 只有一列」的情況。
- **後果**：日期配到錯的地點，卡片上網。目前只靠審查員攔截。
- **建議修法**：
  - 把 quote 依換行、「｜」、日期樣式切成列，要求「某一列」同時含日期和地點。
  - 或要求日期和地點在 quote 裡的距離不超過 N 個字，而且兩者之間不能夾著另一個日期。

### P1-3　官網／KKTIX 走直接收時，劇團完全不比對、引文不比對，卻標成「verified」（已重現）

- **問題**：`DIRECT_PREFIXES` 把 `web:`、`kktix:` 也納入放寬路徑：
  - add_card 把先前的所有退件理由清空（`reasons = []`，`add_card.py:487`），包括 quote-not-in-post。
  - 劇團檢查直接略過（`add_card.py:535`）。
  - 劇種只靠判讀員填的值。
  - 最後 `add_card.py:718-722` 把卡片標成 `verified`／「🏛️ 官方網站／售票頁（程式比對頁面資料）」。
- **證據**：用暫存目錄實際執行 `add_card.py`（`scratchpad/ac/`）：頁面內容是「國光劇團 京劇……2026/12/20 14:30」，提案寫劇團「唐美雲歌仔戲團」、劇種歌仔戲、quote 是 `"x"`（根本不在頁面上），結果是 **added，verifyStatus＝verified**。`validate.py` 對直接收的路徑一樣不比對劇團（`sim_snip.py` 第二個案例）。
- **觸發情境**：判讀員看錯（例如臺北戲棚的 nowshowing 清單頁本身就是一個 item，裡面有多個節目、多個劇種，見 `web_sources.json` 的 `taipeieye`，`link: ""`），或把京劇、豫劇頁判成歌仔戲。
- **後果**：錯的劇團、非收錄劇種被標成「官方已驗證」上網。title 還會被換成「外台演出」（`validate.py:168-171`），室內售票演出也會顯示「外台演出」。
- **建議修法**：
  - `web:`、`kktix:` 不要走 `social` 放寬。至少保留 quote-not-in-post 和劇團比對（劇團字串要出現在頁面上）。
  - 清單頁（`link: ""`）不要當成單一節目。
  - 直接收的卡一律標 `community`，等程式逐欄比對過才標 `verified`。

### P1-4　（修好 P0-1 之後會浮現）同一篇裡被拒或待查的事件，會因為別的事件寫入成功而一起被記成「已判讀」

- **問題**：在 `settle_judgments` 裡，只要這個 postKey 在 `results` 中的變更全都寫入成功，就 `remember_judgment`（`patrol.py:510-511`），不管 `step_check` 已經替同一篇記過 retry（`patrol.py:418-419`）。查證成立的變更也會用 `verifiedFrom.postKey` 把原貼文記成定案（`patrol.py:503`）。
- **觸發情境**：一篇戲路表 5 場，4 場收進來，1 場待查或查無佐證；或一篇貼文有 2 個待查事件，只有 1 個查證成立。
- **後果**：剩下那場不會再重送，和早上審核第 1 項是同一種流失。HEAD 版是「有任何未定案事件就不記」，所以這是新版的退步。
- **建議修法**：`step_check` 把 unsettled 的 postKey 記在 `st.data["unsettledKeys"]`；`settle_judgments` 遇到這些 key 只能 `note_retry`，不能 `remember_judgment`。

### P1-5　試跑（dry-run）和影子（shadow）模式共用正式的判讀快取，會用掉正式輪的重試次數，還會把只寫進沙盒的卡記成「已上網」

- **問題**：`ev_mod.EvidenceStore()` 預設一律是正式的 `patrol_state/`（`evidence.py:19`）。dry-run 的 `settle_judgments` 把「寫進沙盒」當成 `done` → `remember_judgment`；`note_retry` 每次累加的 attempts，正式和非正式模式共用（`evidence.py:57-66`，同一輪只算一次是以 runId 判斷，而 dry-run 的 runId 不同）。shadow 沒有 apply 步驟，`pending` 裡的貼文永遠不會定案。
- **觸發情境**：Eric 或代理人白天跑 1～2 次 dry-run 測試。
- **後果**：真實場次在正式輪變成「已判讀」或「卡關（3 次）」，再也不會送審，網站上也沒有這張卡。
- **建議修法**：非正式模式的 EvidenceStore 改用 `st.dir / "store"`（先複製正式檔再寫），或在非正式模式下完全不寫 `judgments.json`。

### P1-6　官網頁只要有「發布日期」這類完整日期、場次卻沒寫年份，就會被當成過期而靜默丟掉（推測）

- **問題**：`all_past` 只抓「含年份的完整日期」，全部早於今天就丟棄（`sources.py:187-196`）。`WEB_COUNTERS` 只去掉「資料更新、更新日期」等字樣，沒有去掉「發布日期、發佈日期、公告日期、上稿日期」。
- **觸發情境**：政府網站的 CMS 頁（大稻埕戲苑 `tapo`、傳藝中心 `ncfta`，都是 News_Content 頁）常寫「發布日期：115-11-20」，正文只寫「12月20日（六）14:30」。
- **後果**：真實場次在送判讀之前就被丟掉，沒有任何紀錄。
- **建議修法**：`WEB_COUNTERS` 加上發布或公告類字樣；或改成「頁面上任何一個沒寫年份的月日落在未來」就保留；被丟棄的列進統計。

### P1-7　官網直接收要求「quote 同時含日期和地點」，但地點是程式另外加在頁首的「場館：…」那一行，兩者通常不相鄰（推測）

- **問題**：`web_text` 把場館放在第 3 行（`sources.py:204`），判讀提示也叫判讀員「地點可用『場館：…』那一行」。但 `same_snippet` 要求 quote 這一段連續原文同時含日期和地點（`validate.py:181-193`）。判讀員多半只引日期那一段，於是走不了直接收；轉進嚴格路徑後，又被新加的 `location-not-in-quote` 擋下（`validate.py:291-294`）→ 送查證 → 查無佐證 → 重試 3 輪 → 卡關。
- **後果**：官網來源多數場次進不來，每場還要白花 3 次判讀加查證。
- **建議修法**：web 項目在比對地點時，把 `site.venue` 視為整頁通用的地點，不要求在 quote 裡；或把場館寫進每個日期列的前面。

### P1-8　同一輪 OPENTIX 和官網／KKTIX 都報同一場時，會依處理順序產生重複卡（推測）

- **問題**：同一輪內的去重 `dedupe_within_run` 要求劇團、地點、日期完全相同（`validate.py:380-384`）。add_card 的 social 模式重複檢查要求劇團**完全相同**（`add_card.py:577-587`）。items 的順序是社群→OPENTIX→KKTIX→官網，所以 OPENTIX 的卡先寫入，接著官網那筆在 social 模式下用嚴格的劇團比對（例如「明華園戲劇總團」對「明華園」）就判斷不出是重複。跨輪時有 `find_duplicate` 的模糊比對可以擋，同一輪則擋不到。
- **後果**：同一場出現兩張卡，一張「OPENTIX」、一張「官方網站」。
- **建議修法**：add_card 的 social 重複檢查改用和 `validate.find_duplicate` 相同的 `same_place`／模糊劇團比對；`dedupe_within_run` 也改成模糊比對。

### P1-9　`fix_cards.py` 下架的卡沒有留下「不再收」的紀錄，OPENTIX 的卡隔天就會被重新建回來

- **問題**：`remove` 只把卡從 `schedule.json` 拿掉、寫進日誌（`fix_cards.py:89-108`），沒有寫進任何會被巡檢讀到的封鎖清單（add_card 也沒有讀 `cancelled_cards.jsonl` 來擋新增）。OPENTIX 項目因為 `changedThisRun` 幾乎每輪都會被重新判讀（見 P2-2），判讀員看到「表上沒有這張卡」，就會再提一次 add。
- **觸發情境**：照 `docs/audit_261213_cards.md` 下架 `moc-2110369335028596737-8ddf63`，或下架混進來的非收錄劇種卡。
- **後果**：剛下架的錯卡隔天又上網。
- **建議修法**：下架時把 `sourceUrl`、`postKey` 寫進 `data/blocked_sources.json`；`validate_batch` 遇到 add 事件時先擋。

---

## P2：小問題、成本、潛在問題

1. **審查明確 reject 的變更也被當成「下輪重送」**：`settle_judgments` 只把 `exit==0` 或 duplicate 算成 done（`patrol.py:500`）；`settle_far_future` 卻把 reject 算 done（`patrol.py` 的 `settle_far_future`）。REVIEW_PROMPT 寫「真的確定錯才用 reject」，意思是丟棄。結果是被 reject 的貼文會多花 2 輪判讀（Sonnet）加審查（Opus）。建議 `verdict == "reject"` 視為定案。
2. **OPENTIX 的 `changedThisRun` 讓新加的重試上限失效，每輪都重新判讀**：
   - `changedThisRun = eid in changed`（`sources.py:148`），連本輪沒抓、被延後的也算。`select_for_judgment` 看到 `changedThisRun` 就不管快取（`evidence.py:` `select_for_judgment`）。
   - 近 4 輪每輪有 13～20 篇 OPENTIX 被重判，而且幾乎都是 `changedThisRun`（`selected.json` 統計）。
   - `OPENTIX_RULES = 2`（`sources.py:22`）會讓下一輪重抓約 724 頁，單是 OPENTIX 就要 15 分鐘以上，也可能被限流。
   - 建議：只有「本輪真的抓了、而且 `opentix_text` 跟快取不同」才標 `changedThisRun`。
3. **遠期項目試滿 3 次後靜默消失**：`tries >= MAX_TRIES` 時不留在 keep，但 `res["accepted"]` 還是併進本輪，而且沒有帶原文（`patrol.py:633-640`）。結果審查包沒有原文、add_card 回 `post-not-found`，而且不列進 `stuck`。建議用完次數就列進卡關清單，不要再送。
4. **判讀員一直沒處置的貼文（missing）永遠不計次**：missing 不在 `dispositions` 裡，既不 `note_retry` 也不記判讀（`patrol.py:416`），每輪除了照送，還會多一個重送批次（`patrol.py:449-466`）。OPENTIX、官網這類不受 7 天窗口限制的來源會無限重送。建議 missing 也 `note_retry`。
5. **Threads 未登入只寫報告，來源狀態仍是 partial**：`patrol.py:193-195`。早上審核第 3 項建議判為 failed，這裡沒有照做，健康檢查不會察覺。
6. **地區對照表會配錯**：
   - `updater.py:318-325` 把「保安宮」一律算北部，但臺南、嘉義、屏東都有保安宮；社群直接收的地點常常只寫廟名，會被歸到錯的地區，選「南部」時就看不到。
   - 「羅東」算東部，但「宜蘭」在縣市表裡算北部，前後不一致。
   - 已經存在的 3 張「未分類」卡不會重算（地區只在建卡或改地點時計算）。
   - 建議移除泛用廟名，羅東改北部，另外做一次性重算。
7. **文化部讀取失敗時仍更新 metadata**：`updater.py:499-504` 改成只記警告後，`save_metadata()` 照樣執行，網站的「最後更新」時間會顯示新的，但文化部資料其實是舊的。建議失敗時在 metadata 標註文化部資料的時間。
8. **`endDate: null` 的潛在當機**：前端已經改成接受 null（`assets/app.js:287`），但 `updater.update_days_away` 用 `ev.get("endDate", ev["date"])[:10]`（`updater.py:265`），遇到 null 會丟 TypeError。現在 `prune_expired` 每輪巡檢都會呼叫它（`patrol.py:714-721`）。目前 0 張受影響。建議改成 `ev.get("endDate") or ev["date"]`。
9. **推送被拒時，當輪的合併不用 `merge_cards`**：`publish.py:102` 的合併只要 `schedule.json` 文字衝突就放棄，要等隔天的 preflight 才自動解，資料晚一天上線。建議共用 `merge_unique` 的衝突處理。
10. **`guard_schedule` 只在 pack 檢查一次**：pack 到 apply 之間如果被清空，add_card 會寫在空表上，`check_not_wiped` 擋下發布，隔天又被還原成 HEAD。但 `settle_judgments` 已經把這些卡記成「已寫入」，這些場次就永遠消失。建議 `step_apply` 開頭再跑一次 guard，失敗就不 settle。
11. **`fix_cards.py` 其他問題**：
    - 改了 sessions，或因此改了 date，`daysAway` 都不會重算（`fix_cards.py:58-69`）。
    - 只改 `noShowDates`、不給 sessions 時，`dateFormatted` 不會重新產生。
    - `--log` 預設寫進正式的 `docs/patrols/card_corrections.jsonl`，即使 `--schedule` 指向暫存檔（`fix_cards.py:76`）也一樣，和 12/13 事故是同一種「預設正式路徑」的問題。
    - genre 只靠 `validate_schedule` 把關，但它允許「音樂劇、豫劇」（`updater.py` 的 `ALLOWED_GENRES`），所以可以改成非收錄劇種。
    - 沒有拿巡檢的鎖（`patrol_state/lock.json`）。在 03:11 巡檢期間執行，可能和 add_card 的讀改寫互相覆蓋。
    - `remove` 沒有數量上限。
    - 備份檔寫在 `data/` 底下（未追蹤，不會部署，但會讓 `data/` 越來越亂）。
12. **web_capture 只在最後一次寫出、被 SIGKILL 時留下孤兒 Edge**：見 P1-1。其他網站的 Edge 和社群讀取器共用 `~/.patrol-edge`，萬一和 agy 03:00 的時段重疊，會互相搶設定檔鎖（推測）。
13. **「期間＋每週幾」比對不看排除日**：`add_card.py:128-141` 只要落在區間內、星期相符就通過，原文寫「12/25 休館」時，判讀員排錯的那一天也會過。

---

## 測試沒有涵蓋、但實際會跑到的路徑

1. `settle_judgments` 退回讀 `items.json` 的分支（查證變更、混合事件）：測試 `SettleAfterApply` 都先塞好 `pendingJudgments`，剛好避開 P0-1。
2. `merge_unique`／`merge_cards`：沒有測遠端清空、合併乾淨但 JSON 壞掉、工作區有未提交的 `schedule.json` 這三種情況。
3. `step_apply` 整段（apply→settle→prune→finalize），以及失敗後續跑的冪等性。
4. `same_snippet` 引用多列的情況（P1-2），以及 web／kktix 直接收路徑經過 add_card 後的 verified 標示（P1-3）。
5. `collect_web` 逾時、部分成功；`all_past` 遇到發布日期的情況。
6. dry-run 對正式 `judgments.json` 的影響。
7. `far_future_pass` 次數用完的分支。
8. `fix_cards.py` 完全沒有測試。
9. `updater.update_days_away` 遇到 `endDate: null`。

## 建議處理順序

1. P0-1（一行就能修，但不修的話，提交後第一個有查證變更的夜間巡檢就會當掉，而且會連帶讓隔天停擺）。
2. P0-2、P1-5（資料安全）。
3. P1-2、P1-3（錯誤資料上網，標成 verified 的影響最大）。
4. P1-1、P1-6、P1-7、P1-8（新來源上線前要先解決，否則等於沒上線，或會產生重複卡）。
5. P1-4、P1-9，其餘排後面。
