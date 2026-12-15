[日本語](README.md) · [English](README.en.md) · [简体中文](README.zh-CN.md)

# Growing Seasonal E-commerce Sales Under Resource Constraints

> Optimize conversion before scaling acquisition.

**[View the full interactive-language case](https://yuchanyuchan1225-hash.github.io/seasonal-ecommerce-growth/)**

## Observed commercial results

| Metric | Observed change | Comparison |
| --- | ---: | --- |
| Purchase events per session | **+69.3%** | Early vs. post-update phase |
| Revenue per session | **+99.9%** | Early vs. post-update phase |
| Daily year-end seasonal sales | **3.09×** | Early vs. final sales phase |

## Business constraints and improvement approach

- Year-end promotions concentrate competition into a short selling window, putting upward pressure on advertising costs.
- Advertising budgets are capped, limiting the scope for additional acquisition.
- Limited staffing and development capacity make major system changes difficult within the campaign.
- Fixed selling deadlines leave little time for planning, execution and measurement.

Under these constraints, the approach focused on generating more sales from existing traffic. Device- and channel-level purchase behavior and product sales were analyzed to identify opportunities to improve on-site conversion and drive implementation.

## The case · STAR

### S — Situation

Early seasonal sales needed improvement within a fixed reservation window. Native CMS limitations resulted in long product lists and unclear purchase navigation. On-site navigation between content and product pages was also weak.

### T — Task

Independently identify commercial and UX bottlenecks through sales and behavioral data, substantiate the findings, and translate them into actionable requirements for the content team.

### A — Action

I independently extracted and analyzed GA4 and order data using Python and SQL, comparing purchase efficiency and sales by price band. Products priced at ¥5,000–7,999 accounted for approximately 65% of target merchandise revenue, revealing a mismatch with the originally selected hero visual. I defined the key page improvements, including clearer purchase navigation and a collapsible product list, and coordinated implementation by the content owner. Deadline-based CRM reminders complemented the page improvements.

### R — Result

Following the page update, product-list landing sessions showed higher purchase efficiency and revenue per session. Daily year-end seasonal merchandise sales rose further during the final promotional period.

**Personal contribution:** My contribution: independent diagnosis, evidence and requirements; content owner: page implementation.

## What to examine when seasonal sales fall short

> **During seasonal campaigns, rising advertising CPA can coincide with a larger pool of consumers actively shopping. Where seasonal demand already generates sufficient traffic, acquisition volume is often not the primary lever for improvement; first verify the potential of existing traffic.**

- When sales fall short, examine both traffic volume and purchase rates to identify room for improvement.
- Pay particular attention to mobile and organic search performance, comparing comparable pages, site averages and historical sales periods.
- Review actual best-selling products and price bands against hero imagery and product placement.
- Where systems or development capacity are constrained, prioritize changes feasible with existing capabilities before the selling deadline.
- Review purchase rates and revenue per session after changes, then reconsider resource allocation across advertising, CRM and site improvements.

## Practical takeaways

Slow sales do not necessarily indicate insufficient acquisition. When resources are limited, examine opportunities within existing operations—including traffic utilization, on-site conversion and merchandising—alongside additional investment.

## Measurement notes

Observational comparison, not an A/B test. Seasonality, traffic mix and CRM may also contribute. GA4 metrics include purchases within sessions beginning on the product-list page, not necessarily purchases of listed products. Company and brand identities are omitted. Sales metrics refer to the anonymized target product category, not all year-end seasonal products.

## Related work

[WeChat Receipt Intelligence](https://yuchanyuchan1225-hash.github.io/japan-retail-crm-wechat-ocr/)

[Contact / GitHub](https://github.com/yuchanyuchan1225-hash)


## Toolkit

[Simulator](https://yuchanyuchan1225-hash.github.io/seasonal-ecommerce-growth/toolkit/simulator.html) · [Toolkit documentation](toolkit/README.md)
