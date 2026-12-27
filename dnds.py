"""Pairwise NG86 estimates for supplied, gap-free codon alignments."""
import argparse,math
from Bio import Align
from Bio.Align.analysis import calculate_dn_ds
from Bio.Data import CodonTable
from basics import table

def estimate(path,code):
    aln=Align.read(path,'fasta')
    if len(aln)!=2 or not aln.shape[1] or aln.shape[1]%3: raise ValueError('Expected two aligned full-codon sequences')
    codons=CodonTable.unambiguous_dna_by_id[code]
    for s in aln:
        if set(s)-set('ACGT') or any(s[i:i+3] in codons.stop_codons for i in range(0,len(s),3)):
            raise ValueError('Use uppercase unambiguous DNA, no gaps or stop codons')
    dn,ds=calculate_dn_ds(aln,method='NG86',codon_table=codons)
    valid=lambda x: x>=0 and math.isfinite(x)
    return dict(file=path,code=code,method='NG86',dN=dn if valid(dn) else 'NA',dS=ds if valid(ds) else 'NA',
                omega=dn/ds if valid(dn) and valid(ds) and ds>0 else 'NA')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--code',required=True,type=int)
    p.add_argument('alignment',nargs='+')
    args=p.parse_args()
    table([estimate(f,args.code) for f in args.alignment])
