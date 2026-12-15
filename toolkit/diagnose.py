import argparse,csv,math
from decision import run as decision_run
from pathlib import Path
from collections import defaultdict

def read(path,keys,nums,ints):
    rows=[]; seen=set()
    with path.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not set(keys+nums)<=set(reader.fieldnames or []): raise ValueError(f'Missing columns: {path}')
        for n,r in enumerate(reader,2):
            k=tuple((r[x] or '').strip() for x in keys)
            if any(not x or x.upper()=='ALL' for x in k) or k in seen: raise ValueError(f'Invalid or duplicate key: {path}:{n}')
            seen.add(k); v=[float(r[x]) for x in nums]
            if any(not math.isfinite(x) or x<0 for x in v) or any(v[i]!=int(v[i]) for i in ints): raise ValueError(f'Invalid numeric value: {path}:{n}')
            rows.append((k,v))
    if not rows: raise ValueError(f'Empty input: {path}')
    return rows

def write(path,header,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f); w.writerow(header); w.writerows(rows)
def ratio(n,d): return n/d if d else None
def fmt(x): return 'N/A' if x is None else f'{x:,.2f}'
def change(a,b): return None if a is None or b is None or a==0 else 100*(b/a-1)
def metrics(v):
    s,p,c,r=v; return [ratio(100*p,s),ratio(100*c,s),ratio(r,s)]
def main():
    p=argparse.ArgumentParser(); p.add_argument('traffic',type=Path); p.add_argument('--products',type=Path,required=True); p.add_argument('--output',type=Path,default=Path('output')); a=p.parse_args()
    t=read(a.traffic,['period','page','channel','device'],['sessions','purchase_events','add_to_cart_events','revenue'],[0,1,2]); products=read(a.products,['period','sku','unit_price'],['quantity','revenue'],[0]); g=defaultdict(lambda:[0]*4); warnings=[]
    for (period,page,ch,dev),v in t:
        if period not in ('before','after') or page not in ('site','seasonal'): raise ValueError('Expected before/after and site/seasonal')
        if not v[0] and any(v[1:]): raise ValueError('Activity with zero sessions')
        if not v[0]: warnings.append(['warning',f'Zero sessions: {period}/{page}/{ch}/{dev}'])
        for k in [(period,page,'detail',ch,dev),(period,page,'total','ALL','ALL'),(period,page,'channel',ch,'ALL'),(period,page,'device','ALL',dev)]:
            for i,x in enumerate(v): g[k][i]+=x
    if any((p,q,'total','ALL','ALL') not in g or g[(p,q,'total','ALL','ALL')][0]<=0 for p in ('before','after') for q in ('site','seasonal')): raise ValueError('Missing required period/page or zero total sessions')
    a.output.mkdir(parents=True,exist_ok=True); o=a.output
    names=['purchase_events_per_100_sessions','cart_events_per_100_sessions','revenue_per_session']
    write(o/'01_traffic_diagnosis.csv',['period','page','level','channel','device','sessions','purchase_events','add_to_cart_events','revenue',*names],[[*k,*v,*metrics(v)] for k,v in sorted(g.items())])
    comparisons=[]
    for k,v in sorted(g.items()):
        if k[0]!='before': continue
        post=g.get(('after',*k[1:]))
        if post is None: warnings.append(['warning',f'Missing after segment: {k}']); continue
        for name,b,c in zip(['sessions',*names],[v[0],*metrics(v)],[post[0],*metrics(post)]): comparisons.append(['pre_post',*k[1:],name,b,c,change(b,c)])
    for k,v in sorted(g.items()):
        if k[1]!='seasonal': continue
        base=g.get((k[0],'site',*k[2:]))
        if base is None: continue
        for name,b,c in zip(names,metrics(base),metrics(v)): comparisons.append([k[0]+'_site_benchmark',*k[1:],name,b,c,change(b,c)])
    write(o/'02_benchmark_comparison.csv',['comparison','page','level','channel','device','metric','baseline','observed','relative_change_pct'],comparisons)
    sku=defaultdict(lambda:[0,0]); bands=defaultdict(lambda:[0,0]); totals=defaultdict(float)
    for (period,s,price),(q,r) in products:
        price=float(price)
        if period not in ('before','after') or not math.isfinite(price) or price<0: raise ValueError('Invalid product period or price')
        band='under_5000' if price<5000 else '5000_7999' if price<8000 else '8000_9999' if price<10000 else '10000_plus'
        for d,k in [(sku,(period,s)),(bands,(period,band))]: d[k][0]+=q; d[k][1]+=r
        totals[period]+=r
    for d,file,label in [(sku,'03_product_performance.csv','sku'),(bands,'04_price_band_analysis.csv','price_band')]:
        write(o/file,['period',label,'quantity','revenue','revenue_share_pct'],[[*k,*v,ratio(100*v[1],totals[k[0]])] for k,v in sorted(d.items(),key=lambda x:(x[0][0],-x[1][1],x[0][1]))])
    warnings.extend([['info',f'Validated {len(t)} traffic and {len(products)} product rows'],['info','Aggregate levels overlap; never sum across levels. Site includes seasonal traffic if defined that way in source.']]); write(o/'05_data_quality.csv',['severity','message'],warnings)
    lines=['# Seasonal EC business diagnosis','','Purchase and cart event rates are events per 100 sessions, not unique-session CVR. Revenue is in input currency (sample: JPY).','','## Seasonal page: before vs after','','| Metric | Before | After | Relative change (%) |','|---|---:|---:|---:|']
    for row in comparisons:
        if row[:5]==['pre_post','seasonal','total','ALL','ALL']: lines.append('| '+ ' | '.join([row[5],*map(fmt,row[6:])])+' |')
    lines+=['','## Matched site benchmarks','','| Period | Metric | Site | Seasonal | Relative gap (%) |','|---|---|---:|---:|---:|']
    for row in comparisons:
        if row[0].endswith('benchmark') and row[2]=='total': lines.append('| '+' | '.join([row[0],row[5],*map(fmt,row[6:])])+' |')
    lines+=['','## Product mix','']
    for period in sorted(totals):
        top=max(((k[1],v[1]) for k,v in bands.items() if k[0]==period),key=lambda x:x[1]); lines.append(f'- {period}: leading price band {top[0]}, revenue share {fmt(ratio(100*top[1],totals[period]))}%.')
        ranked=sorted((v[1] for k,v in sku.items() if k[0]==period),reverse=True); lines.append(f'- {period}: top three SKU revenue share {fmt(ratio(100*sum(ranked[:3]),totals[period]))}%.')
    lines+=['','## Suggested checks','']
    for period in ('before','after'):
        total=g.get((period,'seasonal','total','ALL','ALL'))
        if total and total[0]:
            for k,v in sorted(g.items()):
                if k[:2]==(period,'seasonal') and k[2] in ('channel','device') and v[0] and metrics(v)[0]<metrics(total)[0]: lines.append(f'- {period}: {k[2]} {k[3] if k[2]=="channel" else k[4]} has below-average purchase event efficiency; check intent, page experience and sample size.')
    lines+=['- Compare traffic volume and purchase efficiency before adding acquisition spend. Review product exposure against observed demand.','- Match period length, attribution, currency and traffic definitions. Pre/post differences do not establish causality.','- Product and traffic revenue may differ by attribution; do not reconcile without matching definitions.']
    (o/'06_business_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8'); decision_run(o); print(f'Generated eleven reports in {o}')
if __name__=='__main__':
    try: main()
    except (ValueError,OSError,TypeError) as e: raise SystemExit(f'Input error: {e}')
