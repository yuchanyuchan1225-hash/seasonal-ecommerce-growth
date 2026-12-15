[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

# Seasonal EC Growth Toolkit

Run from the repository root with Python 3.10+ (standard library only). Sample data are fictional. Replace the sample CSVs with your own local files; never upload confidential data. The report uses purchase events per 100 sessions, not unique-session CVR. Compare equal periods and consistent attribution. Opportunities overlap and are not forecasts.

```sh
python toolkit/diagnose.py toolkit/sample_data/traffic.csv --products toolkit/sample_data/products.csv --output output
```

[Simulator](simulator.html) · [CSV schema](SCHEMA.md) · [Sample data](sample_data/)

Outputs: 01–08 CSV/Markdown diagnostics and 09 decision reports (EN/JA/ZH).
