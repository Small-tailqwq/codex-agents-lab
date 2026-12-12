---
id: bulk-delegation
title: 批量文字工作委派给 gpt-6.1-terra 子代理
scene: bulk
series: 6.3, 6.2
default: off
evidence: derived
group: # Global Agent Rules
section: ## Bulk Output
requires: bulk-output
note: 推导自 Codex 注入的委派规则：除非用户或 AGENTS.md 明确要求，不派子代理，也不给子代理指定模型。这一条就是那个明确要求，只在工作能拆开时生效；子代理只写不复核，复核由主代理抽查承担。未实测。模型名按你的订阅改；子代理比单代理多耗 token。
---
- This file asks for delegation when bulk natural-language work, such as translation and copy, splits into independent pages or features large enough to repay a sub-agent's reading: spawn sub-agents on `gpt-6.1-terra` to write it, one batch per page or feature. The main agent supplies context and a shared glossary, checks samples from every batch, and assembles the result. Work directly when the batch is small enough to finish in this session.
<!-- zh -->
- 翻译、文案这类批量自然语言工作，能拆成互不依赖、且大到值得子代理花时间读上下文的页面或功能时，本文件明确要求委派：派 `gpt-6.1-terra` 子代理撰写，每个页面或功能一批。主代理负责提供上下文和统一的术语表，抽查每一批的样本，并汇总结果。批量小到本会话能直接做完时，自己做。
