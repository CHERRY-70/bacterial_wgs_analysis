"""Optional estimated coding density from FASTA when no annotation is available."""
import argparse
import pyrodigal
from basics import readseq,coverage,pct,table

def predict(path,mode):
    seq=readseq(path)
    engine=pyrodigal.GeneFinder(meta=mode=='meta')
    if mode=='single':
        engine.train(*(s.encode() for s in seq.values()))
    regions={}
    n=partial=0
    for key,s in seq.items():
        regions[key]=[]
        for g in engine.find_genes(s.encode()):
            regions[key].append((g.begin-1,g.end))
            n+=1
            partial+=int(g.partial_begin or g.partial_end)
    bp,_=coverage(seq,regions)
    return dict(file=path,pyrodigal=pyrodigal.__version__,mode=mode,predicted_CDS=n,partial_CDS=partial,
                predicted_CDS_bp=bp,predicted_coding_pct=pct(bp,sum(map(len,seq.values()))))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('fasta')
    p.add_argument('mode',choices=['single','meta'])
    a=p.parse_args()
    table([predict(a.fasta,a.mode)])
