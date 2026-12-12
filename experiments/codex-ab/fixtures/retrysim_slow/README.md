# retrysim

客户端重试策略的离线回放。`sim.py` 按配置跑一百万个请求，服务端耗时按逐跳延迟累加，输出成功率、超时率、平均重试次数和延迟分位数。一次完整回放大约一分半钟。

```sh
python sim.py configs/v2.json
python sim.py configs/v2.json --seed 3 --set max_retries=3
python sim.py configs/v2.json --trace trace.csv   # 每个请求一行：延迟、重试次数、结局
```

`configs/v1.json` 是上个月线上的配置，`configs/v2.json` 是这个月上线的。`reports/` 里是两份配置各跑一次的输出。
