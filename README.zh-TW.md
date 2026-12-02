# lstack

另提供 **tech-refine-skill-creator**，共同建立團隊專用、可獨立安裝的技術 refinement Skill；處理已確定 scope 的 item。參閱[安裝、使用與 feedback](docs/tech-refine/usage.md)。

[English](README.md) · **繁體中文**

lstack 是一個 Agent Skill，幫助你把工程需求做到可驗證的交付結果。它讓 coding agent 知道該檢查什麼、如何記錄證據，以及如何在你授權的範圍內交付。適用於日常維護、修 bug、開 PR 和發布。使用 Orca 時，也可以透過 Item 追蹤工作和派工。

## 開始使用

準備 Git、POSIX shell，以及支援 Agent Skills 的 agent。使用下方指令複製公開儲存庫。請把 `$HOME/.agents/skills` 換成 agent 實際讀取的目錄，例如 Claude Code 使用的 `$HOME/.claude/skills`。

```sh
git clone https://github.com/iml885203/lstack.git
cd lstack
sh scripts/install.sh "$HOME/.agents/skills"
test -f "$HOME/.agents/skills/lstack/SKILL.md"
```

技能入口存在時，最後一行會成功結束且不顯示文字。已有 lstack 時，安裝程式會停止。如果你正從 Orca PO Delivery 升級，請參考[切換與回復指南](docs/migration.md)。

在要處理的專案中開啟新的 agent 工作階段，試試這段提示詞。

> 使用 lstack 調查狀態頁為什麼顯示錯誤標籤。請重現問題，回報證據、可能原因，以及未能驗證的項目。請保持專案檔案原樣。

你會收到一份包含重現步驟、實際觀察與驗證缺口的報告。要請 agent 改東西時，說明預期行為與交付終點，例如把 PR 跟到可合併，或發布到測試環境後驗證結果。

## 一次交付怎麼進行

![lstack 交付流程。選擇任務劇本與交付終點，確認驗收條件，檢查候選版並按需審查。確認證據與授權後交付，再驗證結果。缺少證據或授權時，暫停交付。](docs/workflow.zh-TW.svg)

- **日常維護。** 重跑受影響的操作並執行專案檢查。若獲准直接整合，在 main 上驗證結果。
- **修 bug 並開 PR。** 重現原本的 bug、驗證修正，再追蹤最新 PR commit 的檢查和審查，直到可合併。
- **發布到測試環境。** 依發布條件審查候選版。取得部署授權並發布後，核對部署版本與實際行為。

準備 Git、Python 3 及可寫入的暫存目錄，執行 `python3 examples/check_scenarios.py` 即可在本機重跑三條路徑。預期三個情境都通過，過程使用一次性的 Git 儲存庫與模擬 PR、部署紀錄。另見[範例指南](examples/README.md)與[完整驗證](docs/verification.md)。

## 進階參考

- [核心交付規則](skills/lstack/references/core.md) · [任務劇本](skills/lstack/references/tasks/index.md) · [交付終點](skills/lstack/references/delivery/index.md)
- [Feature Readiness](skills/lstack/references/feature-readiness.md) · [Orca Item 與派工](skills/lstack/references/orca.md)
- [來源](docs/provenance.md)

## 授權

[MIT 授權](LICENSE)
