"""Sequential pen assembly: analytical capacity and event-based flow shop."""
import csv, json, math
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
A=json.loads((ROOT/'data/assumptions.json').read_text())
TASKS=list(csv.DictReader((ROOT/'data/tasks.csv').open()))
TIMES=[float(t['Assumed seconds']) for t in TASKS]
GROUPS={'Baseline':[[0,1],[2,3],[4,5,6]],'Redesign':[[0,1],[2,3],[4,5],[6]]}
def loads(groups):
    return [sum(TIMES[i] for i in g) for g in groups]
def capacity(groups, minutes=420):
    return math.floor(minutes*60/max(loads(groups)))
def simulate(groups, seed, cv=A['cv'], minutes=A['minutes'], quality=A['yield']):
    # Common task-level random draws allow paired comparisons.
    rng=np.random.default_rng(seed)
    n=3000
    sigma=math.sqrt(math.log1p(cv**2))
    durations=rng.lognormal(-sigma*sigma/2,sigma,(n,len(TIMES)))*TIMES
    good=rng.random(n)<quality
    free=[0.0]*len(groups)
    completed=accepted=0
    for j in range(n):
        finish=0.0
        for k,g in enumerate(groups):
            finish=max(finish,free[k])+sum(durations[j,i] for i in g)
            free[k]=finish
        if finish>minutes*60: break
        completed+=1; accepted+=int(good[j])
    return completed,accepted

def economics(base,new,demand=A['demand']):
    gain=(min(new,demand)-min(base,demand))*A['contribution']-A['wage']*A['paid_hours']
    return gain, A['investment']/gain if gain>0 else None, -A['investment']+sum(gain*A['shifts_year']/(1+A['discount'])**y for y in range(1,A['years']+1))

def run():
    rows=[]
    for cv in [0,.1,.2]:
        for minutes in [390,420]:
            for name,g in GROUPS.items():
                for r in range(A['replications']):
                    total,good=simulate(g,A['seed']+r,cv,minutes)
                    rows.append([cv,minutes,name,r,total,good])
    with (ROOT/'results/simulation.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['cv','minutes','scenario','replication','completed','good']);w.writerows(rows)
    summary={}
    for name,g in GROUPS.items():
        subset=[r for r in rows if r[:3]==[.1,420,name]]
        summary[name]={'loads':loads(g),'capacity':capacity(g),'efficiency':sum(TIMES)/(len(g)*max(loads(g))),'mean_good':float(np.mean([r[5] for r in subset])),'mean_completed':float(np.mean([r[4] for r in subset]))}
    summary['economics']=economics(summary['Baseline']['mean_good'],summary['Redesign']['mean_good'])
    (ROOT/'results/summary.json').write_text(json.dumps(summary,indent=2))
    return summary
if __name__=='__main__': print(run())
