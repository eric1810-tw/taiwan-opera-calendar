# 臺灣戲曲情報站

動手前先讀 [WORK_MANUAL.md](WORK_MANUAL.md)（工作說明書）。重點：

- 問題由 Claude 自己查、自己修、自己驗證，寫進報告；只有需要 Eric 的帳號密碼授權、或要改收錄範圍時才找 Eric（說明書第 2 節）。
- 卡片只能經 `scripts/add_card.py`、`scripts/patrol.py` 寫入，不手改 `data/schedule.json`。
- 改程式照說明書第 8 節：備份 → 改 → 測試（不碰 `data/`）→ 逐檔提交 → 推送 → 核對公開網站卡片數。
- 受保護檔案與禁用的 git 指令見 `AGENTS.md`。
