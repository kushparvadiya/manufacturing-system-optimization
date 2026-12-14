"""Compare contiguous workstation assignments for a sequential assembly line."""
from itertools import combinations
import csv
from src.model import ROOT, A, TIMES, loads, capacity

def partitions(n):
    for cuts in combinations(range(1, len(TIMES)), n-1):
        edges=(0,*cuts,len(TIMES))
        yield [list(range(a,b)) for a,b in zip(edges,edges[1:])]

def best(n):
    return min(partitions(n), key=lambda g:(max(loads(g)),sum(x*x for x in loads(g))))

def rpw():
    target=A['minutes']*60/A['demand']
    groups=[[]]
    for i in sorted(range(len(TIMES)),key=lambda i:sum(TIMES[i:]),reverse=True):
        if groups[-1] and sum(TIMES[j] for j in groups[-1])+TIMES[i]>target:
            groups.append([])
        groups[-1].append(i)
    return groups

def run():
    with (ROOT/'results/alternatives.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['stations','partitions','loads_seconds','cycle_seconds','capacity'])
        for n in range(1,len(TIMES)+1):
            g=best(n)
            w.writerow([n,sum(1 for _ in partitions(n)), ' / '.join(map(str,loads(g))),max(loads(g)),capacity(g)])
    with (ROOT/'results/break_even.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['margin','net_per_shift','npv'])
        for m in [.4,.6,176/260,.7,.9,1.1]:
            gain=260*m-176
            w.writerow([m,gain,-2000+sum(gain*250/1.1**y for y in range(1,4))])
if __name__=='__main__':
    run()
