# 臺灣戲曲情報站：代理人作業守則 (AGENTS.md)

**先完整讀 [WORK_MANUAL.md](WORK_MANUAL.md)（工作說明書），以它為準。** 本檔只列最重要的鐵律。

1. **環境與語言（最高優先級鐵律）**：工作目錄為 `/Users/eric/aiwork/taiwan-opera-calendar`；時區一律為 `Asia/Taipei`（時間標記帶 `+08:00`）；所有思考（Thinking）、工具呼叫說明與過程訊息（toolSummary）、回答、回報一律嚴格使用**臺灣繁體中文（zh-TW）**，嚴禁夾雜英文摘要。
2. **問題自己解決**：故障、漏收、錯誤由代理人自己查原因、修好、驗證，寫進報告；只有需要 Eric 帳號密碼授權、或要改收錄範圍時才找 Eric（見說明書第 2 節）。
3. **6 個受保護檔案（嚴禁更動）**：`ISSUES_REVIEW.md`、`PROJECT_HANDOVER.md`、`patrol_runs/2026-10-16_0300.json`、`CLAUDE_AUDIT_2026-09-30.md`、`CLOUDFLARE_HANDOVER.md`、`CODEX_TASK_REVIEW_FIXES_2026-09-30.md`。嚴禁 stage、修改、移動或刪除。
4. **禁用 Git 指令**：嚴禁 `git add .`、`git add -A`、`git reset --hard`、`git stash`、`git push --force`、`git clean`。提交時一律逐檔指定。不 rerun 舊的 Actions。
5. **建卡底線**：建卡與改卡一律透過 `scripts/add_card.py` 或 `scripts/patrol.py`；不得直接編輯 `data/schedule.json`、`data/patrol_status.json`。
6. **測試不得碰正式資料**：會寫檔的測試一律用暫存資料夾；跑完確認 `git status -- data/` 沒變。
7. **上線驗收**：推送到 `origin/main`、該 SHA 的 Actions 成功、公開網站卡片數與本機一致，三項都過才算完成。
8. **瀏覽器**：巡檢設定檔一律 `~/.patrol-edge`；只用 `child_process.spawn` 啟動 Edge；不讀設定檔內的 cookie、密碼等資料；不替 Eric 登入。
