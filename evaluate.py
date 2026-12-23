import argparse,json,statistics
from pathlib import Path
from rag import answer,live_generate

def evaluate(generator=None):
    cases=json.loads((Path(__file__).parent/'data/eval_cases.json').read_text()); rows=[]
    for c in cases:
        r=answer(c['question'],generator=generator); expected=c['expected']; retrieved=any(x['id']==expected for x in r['retrieved']) if expected else None
        ok=(r['status']=='abstain') if not expected else (expected in r['citations'] and c['contains'].lower() in r['answer'].lower())
        rows.append({'question':c['question'],'passed':ok,'retrieval_hit':retrieved,**r})
    relevant=[r for r in rows if r['retrieval_hit'] is not None];negative=[r for r in rows if r['retrieval_hit'] is None]
    return {'cases':len(rows),'passed':sum(r['passed'] for r in rows),'recall_at_3':sum(r['retrieval_hit'] for r in relevant)/len(relevant),'abstention_accuracy':sum(r['passed'] for r in negative)/len(negative),'median_latency_ms':statistics.median(r['latency_ms'] for r in rows),'total_tokens':sum(r['tokens'] for r in rows),'results':rows}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--live',action='store_true');p.add_argument('--out');a=p.parse_args();r=evaluate(live_generate if a.live else None);s=json.dumps(r,indent=2);print(s)
    if a.out:Path(a.out).write_text(s+'\n')
    raise SystemExit(0 if r['passed']==r['cases'] else 1)
