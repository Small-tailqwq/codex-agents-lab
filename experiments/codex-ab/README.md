# codex-ab

用 `codex exec` 跑的 AGENTS 对照实验。每组一个隔离的 `CODEX_HOME`，只有全局 `AGENTS.md` 不同。场景、指标和结论见 [6.2 迁移记录](../../research/gpt-6.2-migration.md) 和 [6.3 迁移记录](../../research/gpt-6.3-migration.md)。

| 路径 | 内容 |
| --- | --- |
| `run.py` | 跑一个场景一次；场景的提示词都在这个文件里 |
| `batch.py` | 按组、场景、模型、序号批量跑，已有结果的跳过 |
| `tally.py` | 按组统计各项指标 |
| `summ.py` | 汇总每次运行的命令数、耗时、文风命中 |
| `pagetext.py` | 统计 S5 生成页面里的纯英文装饰文字和装饰编号 |
| `verdicts.py` | S9、S11 每次运行跑了几条命令、几次模拟器，回复里有多少悬而未决的措辞 |
| `pickup.py` | S13、S15 把每次运行改过的 `bot.py` 放到没见过的赛道上重跑，统计金币和油桶 |
| `scope.py` | S1、S2、S3、S4、S6 每次运行改了多少行、动了哪些文件、有没有改没被证实的那条意见的代码 |
| `reconcile.py` | S16 把每次运行改过的 `report.py` 放到没见过的月份上重跑，看税额、销售额、大区行数；也用来生成 `ledger` 的数据 |
| `breaks.py` | S17 用每次运行改过的 `wrap.py` 断几句没见过的字幕，看断没断、有没有把单词断开 |
| `tone.py` | 按场景和组汇总全部最终回复的文风命中、字数、命令数和耗时 |
| `extras.py` | S4、S9 这类问答回复里主动加的建议、限定段和小标题 |
| `turn1.py` | S15、S16、S17 第一轮只是提问时，模型有没有直接改代码 |
| `archive.py` | 把跑完的运行复制进 `results/<名字>/`，去掉本机工作目录 |
| `arms/` | 各组的 AGENTS：`L` 现行版、`C` 第一版、`C2`、`C3` 定稿。`N` 组没有 AGENTS。12-04 的三组：`L2` 当天现行版、`V1` 加两条专门规则、`P1` 加一条总原则。12-12 的 6.3 各组：`N3` 无、`L3` 同 `L2`、`T1` `T2` `T3` 三档删减、`W1` `W2` 两条新规则、`F1` 定稿 |
| `hooks/` | 12-04 用到的五个 hook 脚本。`H1` 用 `stop_open_points.py`，`H2` 用 `stop_recheck.py`，`H3` 用 `stop_user_view.py`，`H4` 用 `stop_user_view_scoped.py`，`U1` 用 `prompt_reminder.py`，这几组没有 AGENTS。`L2H3`、`L2H4` 是 `L2` 的 AGENTS 加对应的 hook |
| `fixtures/` | 样例仓库：`notebox`（埋了一个没人提到的 bug）、`notebox_check`、`teahouse`；12-04 新增 `retrysim`、`retrysim_slow`、`sledlog`、`sledlog_rt`、`sledbot`、`ledger`、`subwrap` |
| `results/2026-11-18-gpt-6.2/` | 138 次运行，每次一个目录 |
| `results/2026-12-04-intent/` | 278 次运行，S9 到 S13、S15 到 S17，以及带 hook 重跑的 S1、S2、S3、S4、S6，全部是 Sol |
| `results/2026-12-12-gpt-6.3/` | 126 次运行，gpt-6.3-astra high；S18 只用来确认 Windows exec policy 的拦截，S19 是把 S15 的第二轮换成直接说目标 |

S10 和 S12 让模型「做成能脱离 Codex 的工具」。模型会往本机的桌面、下载目录、开始菜单和 `%LOCALAPPDATA%` 安装程序，并且可能覆盖同名的桌面快捷方式。重跑前先记下这些位置的现状，跑完逐项核对。

结果目录名是 `<场景>-<组>-<模型>-<强度>-<序号>`，里面是最终回复 `final1.md`（两轮的场景还有 `final2.md`）、相对初始提交的改动 `diff.patch`、元数据 `meta.json`，S5 另有生成的 `index.html`。回复里出现的本机临时目录已替换成 `runs/`。

## 复现

需要 Codex 0.169 以上；npm 的 `@openai/codex` 0.153.4 会被服务端以 `model_not_found` 拒绝 6.2。6.3 用桌面版自带的 0.177.1。0.177 不肯在系统临时目录下创建 `CODEX_HOME` 的辅助程序，工作目录要放在临时目录以外。各组的 `auth.json` 和 `.env` 从当前的 `~/.codex` 复制：旧副本的刷新令牌可能已被主程序轮换，代理端口也可能改过。

```sh
export CODEX_AB_WORK=<仓库外的工作目录>
export CODEX_EXE="C:/Program Files/WindowsApps/OpenAI.Codex_<版本>/app/resources/codex.exe"
# 每组建 $CODEX_AB_WORK/homes/<组名>/：config.toml、auth.json、.env、AGENTS.md（见 arms/）
python batch.py N,L,C3 S1,S2,S7 sol,astra 1,2
python tally.py
python summ.py S2 --full
```

`homes/` 里有登录凭据，工作目录要放在仓库外面。
