"""Separate, opt-in analysis of user-selected genomes and reports."""
from basics import report,table,pct,lines
import argparse,csv,math
from pathlib import Path
from collections import Counter

def compare(path,ref):
    rows=[]
    with open(path) as f:
        for r in csv.DictReader(f,delimiter='\t'):
            def resolve(k):
                return str(Path(path).parent / r[k]) if r.get(k) else None
            if not r['sample'] or any(x['sample']==r['sample'] for x in rows): raise ValueError('Empty or duplicate sample')
            tracks=[(k,resolve(k)) for k in ('mobile','BGC','pseudo') if r.get(k)]
            rows.append(dict(sample=r['sample'],**report(resolve('fasta'),resolve('gff'),tracks)))
    if len(rows)<2: raise ValueError('Provide at least two samples')
    base=next((r for r in rows if r['sample']==ref),None)
    if base is None: raise ValueError('Reference missing in sample sheet')
    for r in rows:
        r['reference']=ref
        r['shorter_than_reference_pct']=pct(base['assembly_bp']-r['assembly_bp'],base['assembly_bp'])
        for key in ('coding_pct','AT_pct','mobile_pct','pseudo_pct','BGC_pct'):
            if all(x.get(key,'NA')!='NA' for x in (r,base)):
                r[key+'_difference_pp']=round(r[key]-base[key],5)
    return rows

def pan(path):
    with lines(path) as f:
        reader=csv.reader(f,delimiter='\t')
        samples=next(reader)[1:]
        if len(samples)<2 or len(set(samples))!=len(samples) or not all(samples): raise ValueError('Need distinct genome columns')
        seen=set()
        bins=Counter()
        unique=Counter()
        present=Counter()
        for row in reader:
            if not row: continue
            gene,*v=row
            if not gene or gene in seen or len(v)!=len(samples) or set(v)-{'1','0'} or '1' not in v: raise ValueError('Bad presence/absence row: '+gene)
            seen.add(gene)
            n=v.count('1')
            bins[n]+=1
            if n==1: unique[samples[v.index('1')]]+=1
            present.update(s for s,x in zip(samples,v) if x=='1')
    if not seen: raise ValueError('No families')
    return [dict(sample=s,genomes=len(samples),pan_families=len(seen),strict_core=bins[len(samples)],
                 shared_accessory=len(seen)-bins[len(samples)]-bins[1],all_singletons=bins[1],
                 present=present[s],unique_to_sample=unique[s]) for s in samples]

def rates(path):
    rows=[]
    with lines(path) as f:
        for r in csv.DictReader(f,delimiter='\t'):
            n,s=float(r['dN']),float(r['dS'])
            if min(n,s)<0 or not math.isfinite(n+s): raise ValueError('Expected finite nonnegative rates')
            rows.append(dict(comparison=r['comparison'],dN=n,dS=s,omega=n/s if s else 'NA'))
    return rows

def ani(path):
    rows=[]
    with lines(path) as f:
        for line in f:
            if not line.strip(): continue
            q,r,a,m,t=line.rstrip().split('\t')
            a,m,t=float(a),int(m),int(t)
            if not 0<=a<=100 or not 0<m<=t: raise ValueError('Invalid FastANI output')
            rows.append(dict(query=q,reference=r,ANI_pct=a,mapped=m,total=t,query_fragment_match_pct=pct(m,t)))
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['compare','pan','rates','ani'])
    p.add_argument('file')
    p.add_argument('--reference')
    a=p.parse_args()
    if (a.mode=='compare')!=bool(a.reference): p.error('--reference required only for compare')
    out=compare(a.file,a.reference) if a.mode=='compare' else dict(pan=pan,rates=rates,ani=ani)[a.mode](a.file)
    if not out: p.error('Empty result. No estimate can be reported.')
    table(out)
