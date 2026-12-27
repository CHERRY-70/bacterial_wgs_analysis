# Software and method references

Use the original papers below to credit the methods you ran. Record the software versions, settings and repository commit used for your results. The application studies show how other researchers used the methods. They did not use this repository.

**Accessing papers:** Select a paper title, tool or author to open PubMed Central or the journal PDF. For Prokka and Nei–Gojobori, the link opens the PubMed record. Each citation below also includes a DOI for reference managers and publisher access.

## Which papers go with each analysis?

| Analysis | Implementation | Original publications | Published application |
|---|---|---|---|
| CDS prediction and predicted coding density | [coding.py](coding.py) calls Pyrodigal. The script calculates coverage from predicted CDS intervals. | [Pyrodigal](https://joss.theoj.org/papers/10.21105/joss.04296.pdf) and [Prodigal](https://pmc.ncbi.nlm.nih.gov/articles/PMC2848648/) | [Ciuchcinski et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12569027/) |
| Average nucleotide identity | [run_optional.sh](run_optional.sh) runs FastANI. [compare.py](compare.py) summarizes its output. | [FastANI](https://pmc.ncbi.nlm.nih.gov/articles/PMC6269478/) | [Hassan et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13063519/) |
| Pangenome inference | [run_optional.sh](run_optional.sh) runs Panaroo. [compare.py](compare.py) counts gene families in its presence–absence matrix. | [Panaroo](https://pmc.ncbi.nlm.nih.gov/articles/PMC7376924/) | [Hassan et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13063519/) |
| Pairwise dN/dS | [dnds.py](dnds.py) calls Biopython with the Nei–Gojobori method (NG86). | [Biopython](https://pmc.ncbi.nlm.nih.gov/articles/PMC2682512/) and [Nei & Gojobori](https://pubmed.ncbi.nlm.nih.gov/3444411/) | [Roberts & Josephs, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484170/) |
| Genome annotation supplied for pangenome analysis | Prokka is one possible upstream source of compatible GFF3 files. | [Prokka](https://pubmed.ncbi.nlm.nih.gov/24642063/) if used | [Hassan et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13063519/) |
| Biosynthetic gene cluster (BGC) coverage | [track.py](track.py) uses Biopython to read existing antiSMASH GenBank regions. [basics.py](basics.py) measures their coverage. | [Biopython](https://pmc.ncbi.nlm.nih.gov/articles/PMC2682512/) and [antiSMASH](https://pmc.ncbi.nlm.nih.gov/articles/PMC3125804/) for the original calls | [Paoli et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259500/) for BGC prediction |

## Original software and method papers

1. **Pyrodigal** — Larralde M (2022). [Pyrodigal: Python bindings and interface to Prodigal, an efficient method for gene prediction in prokaryotes](https://joss.theoj.org/papers/10.21105/joss.04296.pdf). *Journal of Open Source Software* 7(72), 4296. The [Pyrodigal citation guide](https://pyrodigal.readthedocs.io/en/stable/guide/publications.html) requests credit for both Pyrodigal and Prodigal.  
  [Journal](https://joss.theoj.org/papers/10.21105/joss.04296) · [DOI](https://doi.org/10.21105/joss.04296)
2. **Prodigal** — Hyatt D et al. (2010). [Prodigal: prokaryotic gene recognition and translation initiation site identification](https://pmc.ncbi.nlm.nih.gov/articles/PMC2848648/). *BMC Bioinformatics* 11, 119.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/20211023/) · [DOI](https://doi.org/10.1186/1471-2105-11-119)
3. **FastANI** — Jain C et al. (2018). [High throughput ANI analysis of 90K prokaryotic genomes reveals clear species boundaries](https://pmc.ncbi.nlm.nih.gov/articles/PMC6269478/). *Nature Communications* 9, 5114.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/30504855/) · [DOI](https://doi.org/10.1038/s41467-018-07641-9)
4. **Panaroo** — Tonkin-Hill G et al. (2020). [Producing polished prokaryotic pangenomes with the Panaroo pipeline](https://pmc.ncbi.nlm.nih.gov/articles/PMC7376924/). *Genome Biology* 21, 180.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/32698896/) · [DOI](https://doi.org/10.1186/s13059-020-02090-4)
5. **Biopython** — Cock PJA et al. (2009). [Biopython: freely available Python tools for computational molecular biology and bioinformatics](https://pmc.ncbi.nlm.nih.gov/articles/PMC2682512/). *Bioinformatics* 25, 1422–1423.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/19304878/) · [DOI](https://doi.org/10.1093/bioinformatics/btp163)
6. **NG86** — Nei M & Gojobori T (1986). [Simple methods for estimating the numbers of synonymous and nonsynonymous nucleotide substitutions](https://pubmed.ncbi.nlm.nih.gov/3444411/). *Molecular Biology and Evolution* 3, 418–426.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/3444411/) · [DOI](https://doi.org/10.1093/oxfordjournals.molbev.a040410)
7. **Prokka** — Seemann T (2014). [Prokka: rapid prokaryotic genome annotation](https://pubmed.ncbi.nlm.nih.gov/24642063/). *Bioinformatics* 30, 2068–2069.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/24642063/) · [DOI](https://doi.org/10.1093/bioinformatics/btu153)
8. **antiSMASH** — Medema MH et al. (2011). [antiSMASH: rapid identification, annotation and analysis of secondary metabolite biosynthesis gene clusters in bacterial and fungal genome sequences](https://pmc.ncbi.nlm.nih.gov/articles/PMC3125804/). *Nucleic Acids Research* 39, W339–W346.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/21672958/) · [DOI](https://doi.org/10.1093/nar/gkr466)

## Published applications

- **Gene prediction** — Ciuchcinski K, Bluszcz A & Dziewit L (2025). [Taxonomy, function and plasmids of microbial soil communities of Polish salt graduation towers](https://pmc.ncbi.nlm.nih.gov/articles/PMC12569027/). *Scientific Data* 12, 1702. The authors used Pyrodigal to predict coding sequences on filtered soil metagenome contigs.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/41152332/) · [DOI](https://doi.org/10.1038/s41597-025-05989-4)
- **Comparative bacterial genomics** — Hassan F, Türkyılmaz S & El-Mahdy TS (2026). [Comparative genomics reveals synteny-guided remodeling of carbohydrate-foraging and intrinsic resistance in an ocular Chryseobacterium isolate, NG-CE01](https://pmc.ncbi.nlm.nih.gov/articles/PMC13063519/). *BMC Microbiology* 26, 326. The authors used FastANI for nucleotide identity, Prokka for annotation and Panaroo to compare gene content across 14 genomes.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/41918077/) · [DOI](https://doi.org/10.1186/s12866-026-04950-8)
- **Pairwise dN/dS** — Roberts M & Josephs EB (2023). [Weaker selection on genes with treatment-specific expression consistent with a limit on plasticity evolution in Arabidopsis thaliana](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484170/). *Genetics* 224, iyad074. This plant study applied the Nei–Gojobori method with a custom Biopython script to gapless codon alignments. It illustrates the calculation outside bacterial genomics.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/37094602/) · [DOI](https://doi.org/10.1093/genetics/iyad074)
- **BGC prediction** — Paoli L et al. (2022). [Biosynthetic potential of the global ocean microbiome](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259500/). *Nature* 607, 111–118. The authors used antiSMASH to identify BGCs in marine microbial genomes.  
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/35732736/) · [DOI](https://doi.org/10.1038/s41586-022-04862-3)

## Reporting results from these scripts

- For assembly length, N50/L50, nucleotide composition, interval coverage and size comparisons, cite the exact repository commit and describe the calculation in [START_HERE.md](START_HERE.md). These are local Python calculations.
- For supplied pseudogene, mobile element or BGC annotations, credit the source that generated the calls. The scripts summarize supplied coordinates. They do not run Prokka or antiSMASH.
- If you use `compare.py rates` alone, cite the method that produced your dN and dS values. The script divides supplied rates and does not estimate substitutions.
