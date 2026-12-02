<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# Model_Council

模型會審工作流：一道題目交由 Claude、Gemini 兩個中型模型輪流審查修改（新題目先各自獨立作答），收斂後由 Claude 側合併結論，再寫回既有多 agent 交接工作流。
