---
id: repository-text
title: 删除和不入库的理由不写进仓库
scene: git
series: 6.3
default: on
evidence: tested
group: # Global Agent Rules
section: ## Repository Text
note: 6.2 版的另外两条在 6.3 上不加规则也做到了：被否决的缓存进仓库 0/6，新增注释 0 行。删除理由仍会漏：「挪到付费版」进提交信息，不加规则 1/6（写成 from the free edition），有规则 0/3。
---
- When removing something that already existed, or keeping something out of the repository, describe the change in one neutral line and treat the reason as private unless the user asks for it.
<!-- zh -->
- 删掉原本就有的东西，或者决定不让某样东西进仓库时，用一句中性的话描述这次改动；原因当作私下的事，除非用户要求写出来。
