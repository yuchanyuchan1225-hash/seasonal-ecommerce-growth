[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

# 季节性电商增长工具包

在仓库根目录使用Python 3.10以上运行，无需第三方库。示例为虚构数据。替换为本地CSV即可分析，不要公开机密数据。购买事件率为每百次访问的事件数，不等于订单转化率。比较相同期间及归因口径。改善机会存在重叠，不是预测。

```sh
python toolkit/diagnose.py toolkit/sample_data/traffic.csv --products toolkit/sample_data/products.csv --output output
```

[Simulator](simulator.html) · [CSV schema](SCHEMA.md) · [Sample data](sample_data/)

Outputs: 01–08 CSV/Markdown diagnostics and 09 decision reports (EN/JA/ZH).
