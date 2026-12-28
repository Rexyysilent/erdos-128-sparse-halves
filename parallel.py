import multiprocessing as mp,sys,json,lzma
from fractions import Fraction
from pathlib import Path
sys.path.insert(0,str(Path('replay/E128-022700').resolve()))
import replay as r,eband as e
m=r.verify_local()
raw=r.choose_data(m)
def get(k):return json.loads(lzma.decompress(raw[k]))
reps,flags,center=get('e28500-proof')
e.integers(reps);e.integers(flags)
g=m['grid']
assert e.T==Fraction(227,10000) and e.GRID==100000 and g==sorted(set(g)) and g[0]==24800 and g[-1]==36200 and len(g)==46
sys9=e.construct(reps,flags)
print('Blocks, roots, hosts',len(sys9[0]),len(sys9[1]),sys9[2])
assert sys9[2]==1897
def node(i):
    n=center if i==center[0] else get('e'+str(i))
    assert n[0]==i
    e.integers(n)
    X,B=e.coefficient_node(n,*sys9)
    assert max(X)<0
    print('Node',i,'PASS')
    return X,B
def link(k):
    i,j=g[k:k+2]
    def entry(t):
        n=center if t==center[0] else get('e'+str(t))
        return n,*values[t]
    rec=get('el%d-%d'%(i,j));e.integers(rec)
    val=e.bridge(entry(i),entry(j),rec,*sys9[:2])
    assert val<0 and val==expected[i,j]
    print('Link',i,j,val)
    return val
expected={(int(i),int(j)):Fraction(s) for i,j,s in (line.split() for line in Path('Expected-intervals.txt').read_text().splitlines()[1:])}
ctx=mp.get_context('fork')
with ctx.Pool(7) as pool:values=dict(zip(g,pool.map(node,g,chunksize=1)))
with ctx.Pool(7) as pool:scores=pool.map(link,range(len(g)-1),chunksize=1)
print('PASS',len(values),'knots',len(scores),'links. Largest normalized Bernstein coefficient', max(scores))
