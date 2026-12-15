from pathlib import Path
import csv

def run(o):
    with (o/'01_traffic_diagnosis.csv').open(encoding='utf-8') as f: rows=list(csv.DictReader(f))
    def get(period,page): return next(r for r in rows if r['period']==period and r['page']==page and r['level']=='total')
    b,a,s=get('before','seasonal'),get('after','seasonal'),get('after','site')
    n0,n1,r0,r1=map(float,[b['sessions'],a['sessions'],b['revenue'],a['revenue']]);
    if min(n0,n1,float(s['sessions']))<=0: raise ValueError('Positive sessions required for decision analysis')
    u0,u1=r0/n0,r1/n1
    volume=(n1-n0)*(u0+u1)/2; efficiency=(u1-u0)*(n0+n1)/2
    with (o/'07_growth_drivers.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['driver','revenue_change']);w.writerows([['traffic',volume],['revenue_per_session',efficiency],['total',r1-r0]])
    opp=[]
    for r in rows:
        if r['period']!='after' or r['page']!='seasonal' or r['level'] not in ('channel','device','total'):continue
        n=float(r['sessions']); target=float(s['revenue_per_session']) if r['level']=='total' else u1
        if n: opp.append((r['level'],r['channel'] if r['level']=='channel' else r['device'],n,max(0,n*target-float(r['revenue']))))
    opp.sort(key=lambda x:-x[3])
    with (o/'08_opportunities.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['level','segment','sessions','illustrative_revenue_gap']);w.writerows(opp)
    gap=max(0,n1*float(s['revenue_per_session'])-r1)
    texts={
    'en':('Decision support','Traffic contribution','Revenue per session contribution','Illustrative site benchmark opportunity','Check checkout and purchase friction if cart efficiency exceeds site but purchase efficiency trails.','Rank opportunities within each level only. Channel and device overlap; never add gaps. Benchmarks are scenarios, not forecasts. Equal period lengths and comparable attribution are required.','Investigate high-gap segments before allocating resources; feasibility, costs and margins require human review.'),
    'ja':('経営判断の支援','流入数の寄与','セッション当たり売上の寄与','全体水準を仮定した売上改善余地','加購イベント率が全体を上回り、購入イベント率が下回る場合は購入手続きや導線を確認する。','改善余地は同一集計階層内で比較する。チャネルと端末は重複するため合算不可。試算は予測ではない。期間・計測条件の統一が必要。','改善余地の大きい区分から検証し、実行可能性・費用・利益率を踏まえて判断する。'),
    'zh-CN':('经营决策辅助','流量贡献','单位流量收入贡献','达到全站水平的假设销售空间','若加购事件率高于全站而购买事件率低于全站，检查购买流程及导线。','仅在同一汇总层级比较机会，渠道与设备重叠，不可相加。测算不是预测，要求期间长度及归因口径一致。','优先核查差距较大的细分，结合实施可行性、成本和毛利判断。')}
    for lang,t in texts.items():
        lines=[f'# {t[0]}','',f'- {t[1]}: {volume:,.2f}',f'- {t[2]}: {efficiency:,.2f}',f'- {t[3]}: {gap:,.2f}','', '| Level | Segment | Sessions | Revenue gap |','|---|---|---:|---:|']
        lines += [f'| {l} | {k} | {n:,.0f} | {v:,.2f} |' for l,k,n,v in opp]
        if float(a['cart_events_per_100_sessions'])>float(s['cart_events_per_100_sessions']) and float(a['purchase_events_per_100_sessions'])<float(s['purchase_events_per_100_sessions']):lines+=['',t[4]]
        lines+=['',t[5],'',t[6]]
        (o/f'09_decision_report.{lang}.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
