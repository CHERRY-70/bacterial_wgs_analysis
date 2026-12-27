"""Convert an explicit GFF3 feature type or antiSMASH GenBank regions to BED."""
import argparse
from basics import lines
from urllib.parse import unquote

def intervals(args):
    if args.feature:
        with lines(args.path) as src:
            for line in src:
                if line.startswith('##FASTA'): break
                if not line.strip() or line.startswith('#'): continue
                row=line.rstrip().split('\t')
                if len(row)!=9: raise ValueError('Invalid GFF3')
                if row[2] in args.feature: yield unquote(row[0]),int(row[3])-1,int(row[4])
    else:
        from Bio import SeqIO
        with lines(args.path) as src:
            for rec in SeqIO.parse(src,'genbank'):
                for feature in rec.features:
                    if feature.type=='region':
                        for part in feature.location.parts:
                            yield rec.id,int(part.start),int(part.end)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path')
    m=p.add_mutually_exclusive_group(required=True)
    m.add_argument('--feature',action='append')
    m.add_argument('--antismash',action='store_true')
    data=list(intervals(p.parse_args()))
    if not data: p.error('No matching intervals. Check type and file.')
    for row in data: print(*row,sep='\t')
