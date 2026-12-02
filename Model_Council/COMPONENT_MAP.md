# COMPONENT_MAP.md — Model_Council 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **定位**：「模型會審」工作流——堪用模型分發題目，Claude/Gemini 中型模型盲抽＋交叉審＋修稿，收斂後由堪用模型合併寫回現有工作流。現處 `[plan]`，規劃見 `LLM_MEMORY.md` B 區。
- **管轄**：母倉 `Andy_AI_AGENT_WorkFlow` 下獨立子工作流(同 dir 成對 `AGENTS.md`＋`LLM_MEMORY.md`)，交接與審閱獨立於母倉。
- **Build**：無（新專案，待後續規劃）
- **Test**：無（新專案，待後續規劃）
- **程式碼慣例**：無（新專案，待後續規劃）

## 1. 結構與跨模組契約

```
Model_Council/
├── AGENTS.md            ← 憲法(Online v19，與母倉逐 byte 一致)
├── CLAUDE.md / GEMINI.md ← @./AGENTS.md
├── LLM_MEMORY.md / COMPONENT_MAP.md
└── README.md
```

- Git hook：沿用母倉根 `scripts/hooks/`(`core.hooksPath=scripts/hooks`)；`pre-commit` 依最近成對錨點判本 dir 管轄。

## 2. 核心決策與否決理由

- （尚無已定案決策）

## 3. 環境隱性條件與地雷

- （尚無已驗證條目）

## 4. 驗證台帳

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
