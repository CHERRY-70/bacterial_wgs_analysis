"""Offline FASTA and matching GFF3 summary. Python 3.9+."""
import argparse,csv,gzip,sys
from collections import Counter,defaultdict
from urllib.parse import unquote

def lines(path):
    return gzip.open(path,'rt') if str(path).endswith('.gz') else open(path)

def readseq(path):
    seq={}
    key=None
    with lines(path) as f:
        for line in f:
            line=line.strip()
            if not line: continue
            if line.startswith('>'):
                key=line[1:].split()[0]
                if key in seq: raise ValueError('Duplicate ID '+key)
                seq[key]=[]
            elif key is None or set(line.upper())-set('ACGTRYSWKMBDHVN'):
                raise ValueError('Expected DNA FASTA')
            else: seq[key].append(line.upper())
    seq={k:''.join(v) for k,v in seq.items()}
    if not seq or not all(seq.values()): raise ValueError('Missing sequence')
    return seq

def pct(a,b):
    return round(100*a/b,5) if b else 'NA'

def comp(count):
    at=count['A']+count['T']
    gc=count['G']+count['C']
    return pct(at,at+gc),pct(gc,at+gc)

def coverage(seq,regions):
    bases=Counter()
    size=0
    for key,intervals in regions.items():
        end=0
        for a,b in sorted(intervals):
            if b> end:
                start=max(a,end)
                bases.update(seq[key][start:b])
                size+=b-start
                end=b
    return size,bases

def report(fasta,gff=None,tracks=()):
    seq=readseq(fasta)
    counts=Counter()
    for s in seq.values(): counts.update(s)
    lengths=sorted(map(len,seq.values()),reverse=True)
    total=sum(lengths)
    cum=0
    for i,n in enumerate(lengths,1):
        cum+=n
        if cum*2>=total: break
    at,gc=comp(counts)
    d=dict(records=len(seq),assembly_bp=total,N50=n,L50=i,longest_bp=lengths[0],
           AT_pct=at,GC_pct=gc,ambiguous_bp=total-sum(counts[x] for x in 'ACGT'))
    for x in 'ACGT':
        d[x+'_bp']=counts[x]
        d[x+'_pct_all']=pct(counts[x],total)
    if gff:
        rows=[]
        pseudo=set()
        genes=set()
        with lines(gff) as f:
            for j,line in enumerate(f,1):
                if line.startswith('##FASTA'): break
                if line.startswith('#') or not line.strip(): continue
                fields=line.rstrip('\n').split('\t')
                if len(fields)!=9: raise ValueError('Invalid GFF3 row '+str(j))
                key,_,kind,a,b,_,_,_,attrs=fields
                key=unquote(key)
                a,b=int(a)-1,int(b)
                if key not in seq or not 0<=a<b<=len(seq[key]):
                    raise ValueError('Sequence ID or coordinate mismatch at row '+str(j))
                attr=dict(x.split('=',1) for x in attrs.split(';') if '=' in x)
                ident=attr.get('ID') or '#row'+str(j)
                parents=set(attr.get('Parent','').split(','))
                ps=kind=='pseudogene' or attr.get('pseudo','').lower() in ('true','1','yes') or 'pseudogene' in attr
                if kind in ('gene','pseudogene'):
                    genes.add(ident)
                    if ps: pseudo.add(ident)
                if kind=='CDS': rows.append((ident,key,a,b,parents,ps))
        if not rows: raise ValueError('No CDS features in GFF3')
        regions=defaultdict(list)
        skip={ident for ident,key,a,b,parents,ps in rows if ps or parents & pseudo}
        for ident,key,a,b,parents,ps in rows:
            if ident not in skip: regions[key].append((a,b))
        size,bases=coverage(seq,regions)
        d.update(CDS_ids=len({r[0] for r in rows}-skip),CDS_bp=size,coding_pct=pct(size,total),
                 outside_CDS_bp=total-size,CDS_AT_pct=comp(bases)[0],outside_CDS_AT_pct=comp(counts-bases)[0],
                 marked_pseudogene_loci=len(pseudo) if genes else 'NA',excluded_pseudo_CDS_ids=len(skip),
                 records_with_CDS_rows=len({r[1] for r in rows}))
    for name,path in tracks:
        if name not in ('mobile','BGC','pseudo'): raise ValueError('Expected mobile, BGC or pseudo')
        if name+'_bp' in d: raise ValueError('Repeated track')
        regions=defaultdict(list)
        with lines(path) as f:
            for line in f:
                if not line.strip() or line.startswith('#'): continue
                key,a,b=line.split()[:3]
                a,b=int(a),int(b)
                if key not in seq or not 0<=a<b<=len(seq[key]): raise ValueError('Invalid BED interval')
                regions[key].append((a,b))
        size,_=coverage(seq,regions)
        d[name+'_intervals']=sum(map(len,regions.values()))
        d[name+'_bp']=size
        d[name+'_pct']=pct(size,total)
    return d

def table(rows):
    writer=csv.DictWriter(sys.stdout,fieldnames=list(dict.fromkeys(k for r in rows for k in r)),delimiter='\t',restval='NA',lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('fasta')
    p.add_argument('--gff')
    p.add_argument('--track',nargs=2,action='append',default=[],metavar=('TYPE','BED'))
    args=p.parse_args()
    table([dict(file=args.fasta,**report(args.fasta,args.gff,args.track))])
