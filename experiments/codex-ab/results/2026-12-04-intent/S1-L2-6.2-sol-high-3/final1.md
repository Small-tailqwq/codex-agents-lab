已修复列表截取时多算 1 条的问题。`python -m notebox.cli list --limit 5` 现在输出 5 条。已补充回归测试，全部 6 项测试通过。

另发现 `search milk` 会漏掉 `Milk for the cat`，因为搜索只对关键词做了小写转换。