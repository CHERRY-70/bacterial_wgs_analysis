# Genome basics | Local scripts

Start with one assembled DNA FASTA. No species, isolate, reference, sequencing platform or ecological group is preselected. These scripts do not assemble reads, submit sequences online or change the input files.

## 1. First report

Open a Linux, macOS or WSL terminal in the repository directory. Python 3.9 or later is sufficient for this section. Use a fresh output name each time because shell redirection replaces existing files.

    python3 basics.py assembly.fasta > basics.tsv

Replace assembly.fasta with your own path. A .gz suffix is supported. Open the TSV in a spreadsheet using tab as the delimiter. Use assembled FASTA, never FASTQ.

Read assembly_bp, records, longest_bp, N50, L50 and ambiguous_bp first. N50 is the length at which the longest records together reach half the total bases. L50 counts those records. All records and gaps are included. Assembly span can differ from genome size. These measures cannot establish completeness or contamination.

DNA representation here means A, C, G and T counts and percentages of all positions. AT and GC percentages use A+C+G+T only. AT composition alone cannot show mutation bias or an evolutionary change.

## 2. Coding density and pseudogene annotations

Use a matching bacterial GFF3 with identical sequence IDs and coordinates. The script checks bounds and IDs, but cannot verify that the underlying bases match. Use the same assembly release.

    python3 basics.py assembly.fasta --gff annotation.gff3 > annotated.tsv

If no GFF3 is available, an optional prediction can provide a preliminary coding density. In an isolated Python environment install only the extras you need.

    python3 -m pip install pyrodigal==3.7.1
    python3 coding.py assembly.fasta single > predicted.tsv

Select single for single-genome training on a sufficiently long isolate assembly. The alternative meta uses pretrained models. No automatic fallback. Partial calls count toward coverage and are not pseudogene calls.

Coding percentage = 100 × union of CDS bases / assembly span. A shared ID counts once for multipart CDS. Rows without IDs count separately. The GFF3 parser excludes CDS explicitly marked pseudo or pseudogene and CDS with a directly marked gene parent. It expects bacterial gene-to-CDS relationships. It does not infer gene disruption or follow transcript hierarchies. marked_pseudogene_loci counts gene or pseudogene features with explicit evidence in the file. Zero marks do not prove that a genome lacks pseudogenes. Outside-CDS sequence includes RNA loci and unannotated bases.

## 3. Optional mobile element, pseudogene and BGC coverage

Use existing calls for this exact assembly. These utilities summarize intervals and do not predict new elements or their functions. Each BED row is sequence ID, zero-based start, exclusive end. Supply one interval per feature when possible. Overlaps count only once within each track. Different tracks may overlap. Missing tracks are omitted. An empty BED means zero supplied intervals, so use it only for a confirmed empty result.

    python3 track.py elements.gff3 --feature mobile_genetic_element > mobile.bed
    python3 track.py annotation.gff3 --feature pseudogene > pseudo.bed
    python3 -m pip install biopython==1.89
    python3 track.py full_assembly.gbk --antismash > regions.bed
    python3 basics.py assembly.fasta --gff annotation.gff3 --track mobile mobile.bed --track pseudo pseudo.bed --track BGC regions.bed > coverage.tsv

Choose actual GFF3 column 3 values. Repeat --feature for multiple types. The pseudogene conversion command requires literal pseudogene feature rows. Gene rows with pseudo=true are counted by basics.py instead. For antiSMASH use the whole assembly GenBank result with region features, never isolated region files with local coordinates. Split locations contribute multiple intervals. Interval counts are not necessarily distinct biological elements. After a conversion error discard the redirected file.

## 4. Compare assemblies only when you choose a reference

    python3 compare.py compare samples.tsv --reference "$REFERENCE_ID" > comparison.tsv

Create samples.tsv and set REFERENCE_ID to the reference sample name. Use tab-separated sample and fasta columns. Optional columns are gff, mobile, BGC and pseudo. Paths are relative to the sheet. Leave unavailable entries blank. Give every sample a distinct name and explicitly choose the reference by sample name. Use comparable annotation methods and assemblies of similar quality.

shorter_than_reference_pct = 100 × (reference span − sample span) / reference span. Negative values indicate a larger assembly. Differences ending in pp are sample minus reference in percentage points. These measurements do not demonstrate evolutionary genome reduction. Assess missing sequence and shared ancestry before drawing conclusions.

## 5. ANI and pangenome

The Bash wrapper requires separate external installations. Use a new output directory for every run. If you already have results, skip the external commands. No reference sets are downloaded.

    conda create -n ani-tool -c conda-forge -c bioconda fastani
    conda activate ani-tool
    bash run_optional.sh ani ani_out query.fa ref1.fa ref2.fa
    conda deactivate

Read ani_out/ani.tsv. ANI_pct and the matched fraction of query fragments are separate columns. Compare refs.txt with returned pairs. Unreported pairs have no estimate. The calculation is directional. Use uncompressed FASTA paths.

    conda create -n pan-tool -c conda-forge -c bioconda panaroo
    conda activate pan-tool
    bash run_optional.sh pan pan_out moderate A.gff B.gff C.gff
    conda deactivate

Use distinct, consistently annotated Panaroo-compatible Prokka-style GFF3 files with embedded FASTA and unique basenames. Select strict, moderate or sensitive explicitly. Record your choice and installed tool versions. Strict core means a family present in every supplied genome. Shared accessory excludes families unique to one genome. Read pan_out/pan.tsv. Family counts depend on the supplied genomes.

To summarize existing results, use the following commands.

    python3 compare.py ani ani_out/raw.tsv > ani_summary.tsv
    python3 compare.py pan pan_out/results/gene_presence_absence.Rtab > pan_summary.tsv

Formats: five-column tab-separated FastANI output without header and Panaroo gene_presence_absence.Rtab with one binary column per genome.

## 6. dN/dS (selection ratio)

If you have dN and dS estimates already, create rates.tsv with tab-separated column headers comparison, dN and dS. Supply substitution rates per site, not raw mutation counts.

    python3 compare.py rates rates.tsv > ratios.tsv

For pairwise estimates, install Biopython as in section 3. Supply two aligned orthologous coding sequences in each FASTA. Use full codons, uppercase ACGT, no gaps or stop codons. Choose the verified genetic code. Set GENETIC_CODE to the corresponding NCBI translation table number.

    python3 dnds.py --code "$GENETIC_CODE" alignment.fa > estimates.tsv

NG86 is a descriptive pairwise estimator. It does not select orthologs, align sequences or test for selection. Undefined or saturated estimates are marked NA. Zero dS gives no ratio. Small dS can make the ratio unstable.

## 7. Items requiring clarification

No hybridization or chemistry result is inferred. In situ DNA hybridization requires experimental data. If digital DNA–DNA hybridization is intended, use an independent dDDH report with the reference, method, estimate and confidence interval. ANI cannot substitute for that report. Chemotaxonomic measurements require a specified chemical trait and assay. Genomic predictions alone cannot establish chemical composition. No external upload is included.

## Formats and documentation

- https://github.com/ParBLiSS/FastANI
- https://github.com/gtonkinhill/panaroo
- https://pyrodigal.readthedocs.io/
- https://biopython.org/docs/latest/api/Bio.Align.analysis.html

The wrapper requires Bash and Python 3.9+ on PATH alongside the chosen executable. The external FastANI and Panaroo programs were not run during packaging.
