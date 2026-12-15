[English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

# 季節商材EC 売上改善ツール

Python 3.10以上（標準ライブラリのみ）でリポジトリのルートから実行します。サンプルは架空データです。自社データはローカルで使用し、機密情報を公開しないでください。購入イベント率は100セッション当たりのイベント数であり、注文率とは異なります。同期間・同計測条件で比較してください。改善余地は重複し、予測値ではありません。

```sh
python toolkit/diagnose.py toolkit/sample_data/traffic.csv --products toolkit/sample_data/products.csv --output output
```

[Simulator](simulator.html) · [CSV schema](SCHEMA.md) · [Sample data](sample_data/)

Outputs: 01–08 CSV/Markdown diagnostics and 09 decision reports (EN/JA/ZH).
