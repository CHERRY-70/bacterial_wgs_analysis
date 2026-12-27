# Bacterial whole-genome analysis

Summarize an assembled bacterial genome, estimate coding density and compare selected assemblies. Each script runs independently, so you can start with a single DNA FASTA file.

## Generate your first report

The basic report requires **Python 3.9 or later** and uses only the standard library. If you have raw FASTQ reads, assemble them before using these scripts.

```bash
git clone https://github.com/CHERRY-70/bacterial_wgs_analysis.git
cd bacterial_wgs_analysis
mkdir -p results
python3 basics.py /path/to/contigs.fasta > results/genome_basics.tsv
```

Replace `/path/to/contigs.fasta` with your assembly path. Compressed FASTA files ending in `.gz` are also supported.

Open `results/genome_basics.tsv` in a spreadsheet using tabs as the delimiter. The report includes assembly length, sequence count, N50, L50, longest sequence, nucleotide counts, ambiguous bases and AT/GC percentages.

## Choose the next analysis

| Goal | What you need | Script |
|---|---|---|
| Estimate coding density | Assembly FASTA and Pyrodigal | [coding.py](coding.py) |
| Measure annotated coding density and count marked pseudogenes | Assembly FASTA and matching GFF3 | [basics.py](basics.py) |
| Measure coverage of mobile elements, pseudogenes or biosynthetic gene clusters | Existing annotations for the same assembly | [track.py](track.py) and [basics.py](basics.py) |
| Compare assembly sizes and composition | A sample sheet and a named reference | [compare.py](compare.py) |
| Calculate average nucleotide identity (ANI) | Query and reference genomes, plus FastANI | [run_optional.sh](run_optional.sh) |
| Analyze the pangenome | Compatible annotated genomes and Panaroo | [run_optional.sh](run_optional.sh) |
| Estimate pairwise dN/dS | Aligned orthologous coding sequences and Biopython | [dnds.py](dnds.py) |

A smaller assembly alone does not establish evolutionary genome reduction. Coverage summaries depend on the annotations supplied.

**[Open the step-by-step guide](START_HERE.md)** for installation, input formats, commands and interpretation.

## References

[Software papers and published applications](REFERENCES.md) lists the original publications for each tool and method, links to studies that used them, and explains which references apply to each script.
