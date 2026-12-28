# Running the bacterial genome analysis scripts

Start with an **assembled bacterial genome in DNA FASTA format**. If you have only R1 and R2 FASTQ reads, assemble them first. The scripts run separately. For a first look at one genome, follow steps 1–5. Step 6 requires a matching GFF3 annotation.

## 1. Download the repository

Use Bash on Ubuntu, Linux, WSL or macOS with Git installed. If you already cloned the repository, open that directory and skip cloning.

```bash
git clone https://github.com/CHERRY-70/bacterial_wgs_analysis.git
cd bacterial_wgs_analysis
ls -lh
```

Check for `basics.py`, `coding.py`, `compare.py`, `dnds.py`, `track.py`, `run_optional.sh` and this guide. Run all commands from the repository directory.

## 2. Use your existing Conda environment

If your prompt already shows `(bioinfo)`, continue in that terminal. You can check the active environment and Python interpreter without changing anything.

```bash
echo "$CONDA_DEFAULT_ENV"
python3 -c 'import sys; print(sys.executable); print(sys.version)'
```

Confirm that the interpreter belongs to the active environment and is Python 3.9 or newer. **Steps 4 and 6 use only the Python standard library.** Go straight to step 3 for the basic reports.

### Optional dependencies

Check only the package you need. Pyrodigal is used for step 5. Biopython is used for GenBank conversion and pairwise dN/dS.

```bash
python3 -c 'import pyrodigal; print(pyrodigal.__version__)'
python3 -c 'import Bio; print(Bio.__version__)'
```

If a required package is missing, run only its installation command in the active environment. Review the proposed changes before accepting. If the package is already installed, skip its installation.

```bash
conda install -c conda-forge -c bioconda pyrodigal
conda install -c conda-forge biopython
```

The scripts were checked with Pyrodigal 3.7.1 and Biopython 1.89. Record the versions you use.

## 3. Prepare the input and results folders

Replace the source path below with the location of your uncompressed assembly. The copy is named `contigs.fasta` so the later commands can be used as written. For gzipped input, keep the `.gz` suffix and adjust the Python commands accordingly.

```bash
mkdir -p input results
cp "/path/to/contigs.fasta" input/contigs.fasta
ls -lh input/
```

Keep your input and results folders local. This repository is public. Use fresh filenames for each assembly because `cp` and `>` can overwrite previous files.

## 4. Generate the basic genome report

```bash
python3 basics.py input/contigs.fasta > results/genome_basics.tsv
column -t -s $'\t' results/genome_basics.tsv
```

If `column` is unavailable or the table is too wide, open the TSV in a spreadsheet with tab as the delimiter. The first row contains field names and the second contains values.

| Field | Meaning |
|---|---|
| `records` | Number of FASTA sequences |
| `assembly_bp` | Total sequence length in bases, including ambiguous positions |
| `longest_bp` | Longest sequence in bases |
| `N50` | Sequence length at which the longest records together reach half the assembly span |
| `L50` | Number of records needed to reach that point |
| `ambiguous_bp` | Positions other than A, C, G and T |
| `AT_pct`, `GC_pct` | Percentages among A, C, G and T positions |
| `A_bp`, `C_bp`, `G_bp`, `T_bp` | Individual nucleotide counts |
| Fields ending in `_pct_all` | Each nucleotide as a percentage of all positions |

Assembly span can differ from genome size. These statistics cannot establish completeness, contamination or evolutionary changes in AT bias.

## 5. Estimate coding density from FASTA

For a sufficiently long single-isolate assembly, use single-genome training. If you prefer to use existing CDS annotations, skip to step 6.

```bash
python3 coding.py input/contigs.fasta single > results/coding_density.tsv
column -t -s $'\t' results/coding_density.tsv
```

The report gives the predicted CDS count, partial CDS count, total bases covered by predicted CDS and predicted coding percentage. Overlaps count once. Partial calls contribute to coverage and do not establish pseudogenes. The alternative `meta` mode uses pretrained models and must be selected explicitly.

## 6. Use matching annotations

Use a bacterial GFF3 from the same assembly release with matching sequence IDs and coordinates. The script checks IDs and bounds but cannot verify that the underlying bases match.

```bash
cp "/path/to/annotation.gff3" input/annotation.gff3
python3 basics.py input/contigs.fasta --gff input/annotation.gff3 > results/annotated_genome.tsv
column -t -s $'\t' results/annotated_genome.tsv
```

This report adds the annotated CDS count, coding density, bases outside CDS, AT percentages inside and outside CDS, and explicitly marked pseudogene counts.

Coding percentage = 100 × union of CDS bases / assembly span. A shared ID counts once for multipart CDS. Rows without IDs count separately. The GFF3 parser excludes CDS explicitly marked pseudo or pseudogene and CDS with a directly marked gene parent. It expects bacterial gene-to-CDS relationships. It does not infer gene disruption or follow transcript hierarchies. marked_pseudogene_loci counts gene or pseudogene features with explicit evidence in the file. Zero marks do not prove that a genome lacks pseudogenes. Outside-CDS sequence includes RNA loci and unannotated bases.

## 7. Choose additional analyses by input

| Analysis | Required input | Script |
|---|---|---|
| Mobile element, pseudogene or BGC coverage | Existing feature annotations for the assembly | `track.py` and `basics.py` |
| Assembly size and composition comparisons | Multiple FASTA files and a named reference | `compare.py` |
| ANI | Query and reference FASTA files | `run_optional.sh` with FastANI |
| Pangenome | Compatible annotated genomes | `run_optional.sh` with Panaroo |
| Pairwise dN/dS | Aligned orthologous coding sequences | `dnds.py` |

Replace filenames in the optional commands with your actual paths. Run only the sections for which you have the required inputs.

### Optional mobile element, pseudogene and BGC coverage

Use existing calls for this exact assembly. These utilities summarize intervals and do not predict new elements or their functions. Each BED row is sequence ID, zero-based start, exclusive end. Supply one interval per feature when possible. Overlaps count only once within each track. Different tracks may overlap. Missing tracks are omitted. An empty BED means zero supplied intervals, so use it only for a confirmed empty result.

    python3 track.py elements.gff3 --feature mobile_genetic_element > mobile.bed
    python3 track.py input/annotation.gff3 --feature pseudogene > pseudo.bed
    python3 track.py full_assembly.gbk --antismash > regions.bed
    python3 basics.py input/contigs.fasta --gff input/annotation.gff3 --track mobile mobile.bed --track pseudo pseudo.bed --track BGC regions.bed > coverage.tsv

Choose actual GFF3 column 3 values. Repeat --feature for multiple types. The pseudogene conversion command requires literal pseudogene feature rows. Gene rows with pseudo=true are counted by basics.py instead. For antiSMASH use the whole assembly GenBank result with region features, never isolated region files with local coordinates. Split locations contribute multiple intervals. Interval counts are not necessarily distinct biological elements. After a conversion error discard the redirected file.

### Compare assemblies only when you choose a reference

    python3 compare.py compare samples.tsv --reference "$REFERENCE_ID" > comparison.tsv

Create samples.tsv and set REFERENCE_ID to the reference sample name. Use tab-separated sample and fasta columns. Optional columns are gff, mobile, BGC and pseudo. Paths are relative to the sheet. Leave unavailable entries blank. Give every sample a distinct name and explicitly choose the reference by sample name. Use comparable annotation methods and assemblies of similar quality.

shorter_than_reference_pct = 100 × (reference span − sample span) / reference span. Negative values indicate a larger assembly. Differences ending in pp are sample minus reference in percentage points. These measurements do not demonstrate evolutionary genome reduction. Assess missing sequence and shared ancestry before drawing conclusions.

### ANI and pangenome

The Bash wrapper uses the executables on your current PATH. Check for the tool you need with `command -v fastANI` or `command -v panaroo`. If it is missing, use `conda install -c conda-forge -c bioconda fastani` or `conda install -c conda-forge -c bioconda panaroo` in the active environment and review the proposed changes. Use a new output directory for every run. If you already have results, skip the external commands. No reference sets are downloaded.

    bash run_optional.sh ani ani_out query.fa ref1.fa ref2.fa

Read ani_out/ani.tsv. ANI_pct and the matched fraction of query fragments are separate columns. Compare refs.txt with returned pairs. Unreported pairs have no estimate. The calculation is directional. Use uncompressed FASTA paths.

    bash run_optional.sh pan pan_out moderate A.gff B.gff C.gff

Use distinct, consistently annotated Panaroo-compatible Prokka-style GFF3 files with embedded FASTA and unique basenames. Select strict, moderate or sensitive explicitly. Record your choice and installed tool versions. Strict core means a family present in every supplied genome. Shared accessory excludes families unique to one genome. Read pan_out/pan.tsv. Family counts depend on the supplied genomes.

To summarize existing results, use the following commands.

    python3 compare.py ani ani_out/raw.tsv > ani_summary.tsv
    python3 compare.py pan pan_out/results/gene_presence_absence.Rtab > pan_summary.tsv

Formats: five-column tab-separated FastANI output without header and Panaroo gene_presence_absence.Rtab with one binary column per genome.

### dN/dS (selection ratio)

If you have dN and dS estimates already, create rates.tsv with tab-separated column headers comparison, dN and dS. Supply substitution rates per site, not raw mutation counts.

    python3 compare.py rates rates.tsv > ratios.tsv

For pairwise estimates, check Biopython as in step 2. Supply two aligned orthologous coding sequences in each FASTA. Use full codons, uppercase ACGT, no gaps or stop codons. Choose the verified genetic code. Set GENETIC_CODE to the corresponding NCBI translation table number.

    python3 dnds.py --code "$GENETIC_CODE" alignment.fa > estimates.tsv

NG86 is a descriptive pairwise estimator. It does not select orthologs, align sequences or test for selection. Undefined or saturated estimates are marked NA. Zero dS gives no ratio. Small dS can make the ratio unstable.

## Scope and limitations

The scripts do not assess completeness or contamination, discover pseudogenes de novo or predict BGCs. No hybridization or chemistry result is inferred. In situ DNA hybridization requires experimental data. If digital DNA–DNA hybridization is intended, use an independent dDDH report with the reference, method, estimate and confidence interval. ANI cannot substitute for that report. Chemotaxonomic measurements require a specified chemical trait and assay. Genomic predictions alone cannot establish chemical composition. No external upload is included.

## Formats and documentation

- https://github.com/ParBLiSS/FastANI
- https://github.com/gtonkinhill/panaroo
- https://pyrodigal.readthedocs.io/
- https://biopython.org/docs/latest/api/Bio.Align.analysis.html

The wrapper requires Bash and Python 3.9+ on PATH alongside the chosen executable. The external FastANI and Panaroo programs were not run during packaging.
