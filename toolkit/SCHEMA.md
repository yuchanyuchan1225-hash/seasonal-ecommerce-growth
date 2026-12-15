# CSV schema / 項目定義 / 字段说明

UTF-8 CSV. Use equal-length before/after periods, consistent currency and attribution. No pre-aggregated ALL rows. / 同期間・同一通貨・同一計測条件。ALL集計行は除外。 / 同周期、币种及归因，禁止ALL汇总行。

| Traffic field | English | 日本語 | 中文 |
|---|---|---|---|
| period | before or after | 改善前後 | 改善前后 |
| page | seasonal or site | 季節ページ・全体 | 季节页或全站 |
| channel | traffic source | 流入経路 | 渠道 |
| device | device category | 端末 | 设备 |
| sessions | session count | セッション数 | 访问量 |
| purchase_events | purchase event count | 購入イベント数 | 购买事件数 |
| add_to_cart_events | cart event count | カート追加数 | 加购事件数 |
| revenue | attributed revenue | 計測売上 | 归因收入 |

| Product field | English | 日本語 | 中文 |
|---|---|---|---|
| period | before or after | 改善前後 | 改善前后 |
| sku | product identifier | 商品ID | 商品编号 |
| unit_price | unit price | 単価 | 单价 |
| quantity | units sold | 販売数 | 销量 |
| revenue | merchandise revenue | 商品売上 | 商品销售额 |

Site and seasonal rows overlap; never add them. / 全体と季節ページは重複。 / 全站与季节页不可相加。
