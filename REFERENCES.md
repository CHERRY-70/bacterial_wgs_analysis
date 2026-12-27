# Software and method references

Use the original papers below to credit the methods you ran. Record the software versions, settings and repository commit used for your results. The application studies show how other researchers used the methods. They did not use this repository.

## Which papers go with each analysis?

| Analysis | Implementation | Original publications | Published application |
|---|---|---|---|
| CDS prediction and predicted coding density | [coding.py](coding.py) calls Pyrodigal. The script calculates coverage from predicted CDS intervals. | [Pyrodigal](https://doi.org/10.21105/joss.04296) and [Prodigal](https://doi.org/10.1186/1471-2105-11-119) | [Ciuchcinski et al., 2025](https://doi.org/10.1038/s41597-025-05989-4) |
| Average nucleotide identity | [run_optional.sh](run_optional.sh) runs FastANI. [compare.py](compare.py) summarizes its output. | [FastANI](https://doi.org/10.1038/s41467-018-07641-9) | [Hassan et al., 2026](https://doi.org/10.1186/s12866-026-04950-8) |
| Pangenome inference | [run_optional.sh](run_optional.sh) runs Panaroo. [compare.py](compare.py) counts gene families in its presence–absence matrix. | [Panaroo](https://doi.org/10.1186/s13059-020-02090-4) | [Hassan et al., 2026](https://doi.org/10.1186/s12866-026-04950-8) |
| Pairwise dN/dS | [dnds.py](dnds.py) calls Biopython with the Nei–Gojobori method (NG86). | [Biopython](https://doi.org/10.1093/bioinformatics/btp163) and [Nei & Gojobori](https://doi.org/10.1093/oxfordjournals.molbev.a040410) | [Roberts & Josephs, 2023](https://doi.org/10.1093/genetics/iyad074) |
| Genome annotation supplied for pangenome analysis | Prokka is one possible upstream source of compatible GFF3 files. | [Prokka](https://doi.org/10.1093/bioinformatics/btu153) if used | [Hassan et al., 2026](https://doi.org/10.1186/s12866-026-04950-8) |
| Biosynthetic gene cluster (BGC) coverage | [track.py](track.py) uses Biopython to read existing antiSMASH GenBank regions. [basics.py](basics.py) measures their coverage. | [Biopython](https://doi.org/10.1093/bioinformatics/btp163) and [antiSMASH](https://doi.org/10.1093/nar/gkr466) for the original calls | [Paoli et al., 2022](https://doi.org/10.1038/s41586-022-04862-3) for BGC prediction |

## Original software and method papers

1. **Pyrodigal** — Larralde M (2022). [Pyrodigal: Python bindings and interface to Prodigal, an efficient method for gene prediction in prokaryotes](https://doi.org/10.21105/joss.04296). *Journal of Open Source Software* 7(72), 4296. The [Pyrodigal citation guide](https://pyrodigal.readthedocs.io/en/stable/guide/publications.html) requests credit for both Pyrodigal and Prodigal.
2. **Prodigal** — Hyatt D et al. (2010). [Prodigal: prokaryotic gene recognition and translation initiation site identification](https://doi.org/10.1186/1471-2105-11-119). *BMC Bioinformatics* 11, 119.
3. **FastANI** — Jain C et al. (2018). [High throughput ANI analysis of 90K prokaryotic genomes reveals clear species boundaries](https://doi.org/10.1038/s41467-018-07641-9). *Nature Communications* 9, 5114.
4. **Panaroo** — Tonkin-Hill G et al. (2020). [Producing polished prokaryotic pangenomes with the Panaroo pipeline](https://doi.org/10.1186/s13059-020-02090-4). *Genome Biology* 21, 180.
5. **Biopython** — Cock PJA et al. (2009). [Biopython: freely available Python tools for computational molecular biology and bioinformatics](https://doi.org/10.1093/bioinformatics/btp163). *Bioinformatics* 25, 1422–1423.
6. **NG86** — Nei M & Gojobori T (1986). [Simple methods for estimating the numbers of synonymous and nonsynonymous nucleotide substitutions](https://doi.org/10.1093/oxfordjournals.molbev.a040410). *Molecular Biology and Evolution* 3, 418–426.
7. **Prokka** — Seemann T (2014). [Prokka: rapid prokaryotic genome annotation](https://doi.org/10.1093/bioinformatics/btu153). *Bioinformatics* 30, 2068–2069.
8. **antiSMASH** — Medema MH et al. (2011). [antiSMASH: rapid identification, annotation and analysis of secondary metabolite biosynthesis gene clusters in bacterial and fungal genome sequences](https://doi.org/10.1093/nar/gkr466). *Nucleic Acids Research* 39, W339–W346.

## Published applications

- **Gene prediction** — Ciuchcinski K, Bluszcz A & Dziewit L (2025). [Taxonomy, function and plasmids of microbial soil communities of Polish salt graduation towers](https://doi.org/10.1038/s41597-025-05989-4). *Scientific Data* 12, 1702. The authors used Pyrodigal to predict coding sequences on filtered soil metagenome contigs.
- **Comparative bacterial genomics** — Hassan F, Türkyılmaz S & El-Mahdy TS (2026). [Comparative genomics reveals synteny-guided remodeling of carbohydrate-foraging and intrinsic resistance in an ocular Chryseobacterium isolate, NG-CE01](https://doi.org/10.1186/s12866-026-04950-8). *BMC Microbiology* 26, 326. The authors used FastANI for nucleotide identity, Prokka for annotation and Panaroo to compare gene content across 14 genomes.
- **Pairwise dN/dS** — Roberts M & Josephs EB (2023). [Weaker selection on genes with treatment-specific expression consistent with a limit on plasticity evolution in Arabidopsis thaliana](https://doi.org/10.1093/genetics/iyad074). *Genetics* 224, iyad074. This plant study applied the Nei–Gojobori method with a custom Biopython script to gapless codon alignments. It illustrates the calculation outside bacterial genomics.
- **BGC prediction** — Paoli L et al. (2022). [Biosynthetic potential of the global ocean microbiome](https://doi.org/10.1038/s41586-022-04862-3). *Nature* 607, 111–118. The authors used antiSMASH to identify BGCs in marine microbial genomes.

## Reporting results from these scripts

- For assembly length, N50/L50, nucleotide composition, interval coverage and size comparisons, cite the exact repository commit and describe the calculation in [START_HERE.md](START_HERE.md). These are local Python calculations.
- For supplied pseudogene, mobile element or BGC annotations, credit the source that generated the calls. The scripts summarize supplied coordinates. They do not run Prokka or antiSMASH.
- If you use `compare.py rates` alone, cite the method that produced your dN and dS values. The script divides supplied rates and does not estimate substitutions.
