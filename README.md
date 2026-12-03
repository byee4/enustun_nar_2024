# A phage nucleus-associated RNA-binding protein is required for jumbo phage infection

Scripts and notebooks for the ChmC (PhiPA3 gp61) eCLIP analysis in:

> Enustun E, Armbruster EG, Lee J, Zhang S, Yee BA, Malukhina K, Gu Y, Deep A, Naritomi JT, Liang Q, Aigner S, Adler BA, Cress BF, Doudna JA, Chaikeeratisak V, Cleveland DW, Ghassemian M, Bintu B, Yeo GW, Pogliano J, Corbett KD. A phage nucleus-associated RNA-binding protein is required for jumbo phage infection. *Nucleic Acids Research* 2024;52(8):4440-4455. https://doi.org/10.1093/nar/gkae216

## Data

- GEO: [GSE243675](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243675) (BioProject PRJNA1019367). 8 samples, all single-end eCLIP read 1 from P. aeruginosa infected with PhiPA3 (45 min):
  `SA_gp61-sfGFP_IP_1/2` (GFP-ChmC IP), `SA_gp61-sfGFP_IN_1/2` (size-matched input), `SA_sfGFP_IP_1/2` (GFP-alone IP), `SA_sfGFP_IN_1/2`.
- Raw FASTQs on TSCC: `/projects/ps-yeolab4/seqdata/20221012_stefan_stamp/igm-storage2.ucsd.edu/221010_A00953_0636_BHNW3JDRX2/Lane2/` (in GEO; md5 of `SA_gp61-sfGFP_IP_1_S11_L002_R1_001.fastq.gz` matches the GEO submission checksum).
- Processed outputs on TSCC: `/projects/ps-yeolab3/bay001/stefan_eray_20221012/permanent_data/` (pipeline results in `pseudomonas_aeruginosa_phage/results/`, IDR peaks in `08_IDR/unique_mapping_only/results/`). All 22 GEO processed files (16 bigWigs, 4 per-replicate peak BEDs, 2 IDR BEDs) match these outputs by md5; the two IDR BEDs and one peak BED downloaded from GEO were re-checked against them.
- Genome: P. aeruginosa PA01 (`NC_002516.2`) + PhiPA3 (`NC_028999.1`) combined FASTA and GFF3 supplied by the Corbett lab (PhiPA3 annotation `PhiPA3_features_updatedKDC.gff3`).

## Contents

| File | Description | Feeds |
|---|---|---|
| `from_corbettlab/run_STAR_2_7_genomeGenerate.sh` | Builds the STAR 2.7.6a index of the combined PA01 + PhiPA3 genome. | Genome index used by the eCLIP pipeline |
| `01_generate_annotations/create_clipper_annotations.ipynb` | Writes the exon BED and `AS.STRUCTURE.COMPILED.gff` gene file that CLIPper needs for a custom species (`PaPA01PhiPA3combined`). | Methods: "Annotations from P. aeruginosa PA01 and PhiPA3 were used to construct a custom CLIPper index." (probable; see notes) |
| `pseudomonas_aeruginosa_phage.yaml` | Input manifest for the single-end eCLIP pipeline (`eCLIP_singleend`, eclip 0.7.1): UMI extraction, adapter trimming, RepBase repeat removal, STAR mapping, UMI dedup, CLIPper, input normalization, bigWigs. | GEO bigWigs and per-replicate `peakClusters.normed.compressed.bed` files (md5 match); usable read counts in Results (see below) |
| `08_IDR/unique_mapping_only.yaml` | Input manifest for the IDR / merge-peaks pipeline (`eCLIP_full_IDR_pipeline_2inputs_scatter`, eclipidrmergepeaks 0.1.1, default cutoffs) on the uniquely mapped pipeline outputs. | GEO `SA_gp61-sfGFP_rep1.vs.SA_gp61-sfGFP_rep2.bed` and `SA_sfGFP_rep1.vs.SA_sfGFP_rep2.bed` (md5 match); Methods peak cutoffs |
| `06_featurecounts/create_SAF_files.ipynb` | Converts the combined GFF3 genes to a featureCounts SAF file. | Gene counts below |
| `06_featurecounts/run_featureCounts.sh` | featureCounts (v1.5.3 per the output header; `-s 1`) on the deduplicated, uniquely mapped BAMs of all 8 samples. The second command (`-M`, multimapping) was not used downstream. | `counts.txt` |
| `06_featurecounts/tpm_rpkm.ipynb` | RPKM/TPM from `counts.txt` → `tpm.tsv`. | Expressed-gene filter in Fig 4C |
| `07_metagene/plot_metagene.ipynb`, `density.py`, `normalization_functions.py`, `misc.py`, `__init__.py` | Metagene of input-subtracted read density (from the pipeline's RPM bigWigs of usable reads) around annotated PhiPA3 start codons (50 nt up, 150 nt down) for expressed phage genes (mean TPM >= 1; 372 genes in the last saved figure). Helper modules are from [yeolab/rbp-maps](https://github.com/yeolab/rbp-maps). | Fig 4C (probable) |
| `09_check_enrichment/Figure4B.ipynb` | B. Yee's re-check (2023-04-20) of the published panel: log2(mean IP TPM / (mean input TPM + 1)) per gene from `tpm.tsv`, host vs phage, GFP-ChmC vs GFP, violin plot. | Re-check of Fig 4B (panel made by E. Enustun; see notes) |
| `05_motif_analysis/motif_cmds.ipynb`, `05_motif_analysis/inputs/bash_scripts/motif_analysis.sh` | HOMER `findMotifsGenome.pl` (`-rna -len 6`, shuffled background) on the IDR peaks. | Results: "We performed motif analysis to identify any defined sequences bound by ChmC, but could not unambiguously identify a preferred binding motif." (probable) |

### Numbers in the paper

- Results ("ChmC binds phage mRNAs"): "We obtained ∼1.6M uniquely-mapping sequence reads for GFP-tagged PhiPA3 ChmC across two independent replicates (1161658 + 423427 reads), and 1.5M reads for control GFP samples (1070428 + 423357 reads)." These are the pipeline's usable (uniquely mapped, deduplicated) reads: `SA_gp61-sfGFP_IP_1` 1,161,658; `SA_gp61-sfGFP_IP_2` 423,427; `SA_sfGFP_IP_2` 1,070,428; `SA_sfGFP_IP_1` 423,357 (`pseudomonas_aeruginosa_phage/qc/qc.csv`).
- Methods ("eCLIP-Seq"): "peaks found to be enriched above a log2(fold change) of 3 and –log10(Fisher Exact or chi-square P-value) threshold of 3 were deemed significant and merged using IDR". The GEO IDR BEDs have minimum -log10 P 3.00 / log2 FC 3.01 (149 ChmC and 85 GFP peaks).
- Results: "phage mRNAs were slightly enriched (median log2(fold enrichment) of 0.186) compared to input samples, while host-encoded mRNAs were significantly depleted (median log2(fold enrichment) of –1.54)". The panel was made by E. Enustun; `09_check_enrichment/Figure4B.ipynb` is B. Yee's re-check and gives close but not identical medians (see notes).

## Tools

From the logs and outputs: eCLIP pipeline 0.7.1 (`/projects/ps-yeolab4/software/eclip/0.7.1`, toil 3.15.0a1; adapter FASTAs from the 0.7.0 examples), cutadapt 1.14, STAR 2.7.6a (BAM `@PG`), RepBase 18.05 repeat index, CLIPper (version not recorded), eclipidrmergepeaks 0.1.1 (toil 3.15.0a1), featureCounts 1.5.3, HOMER (`module load homer`, version not recorded). Notebooks ran in the `python3essential` environment (kernel `python3essential-0.0.5` for the annotation, SAF and metagene notebooks); `plot_metagene.ipynb` needs pybedtools, pyBigWig (via `density.py`), matplotlib_venn and ipywidgets. The Methods name CLIPper and IDR but give no versions. The run folders' version marker files read `ECLIP_pseudomonas_aeruginosa_phage_VERSION-0.7.0` and `IDR_unique_mapping_only_VERSION-0.1.0`, while both run logs resolve the workflow CWL files from the `eclip/0.7.1` and `eclipidrmergepeaks/0.1.1` installs; the versions above are the installs the logs show were run.

## Co-author analyses (not included)

No co-author code was found on TSCC. The paper's text does not include an author-contribution statement. Analyses outside this repo:

| Analysis | Who | Code |
|---|---|---|
| Fig 4B (IP vs input enrichment of phage and host mRNAs; Results medians 0.186 and -1.54) | Eray Enustun (B. Yee's re-check, `09_check_enrichment/Figure4B.ipynb`, is included) | Not found |
| Fig 4A and Supplementary Fig S5 (eCLIP coverage tracks, "eCLIP validation") | Not stated; no B. Yee figure code found. The GEO bigWigs are the likely source. | Not found |
| AlphaFold2 / DALI structure predictions (Fig 2, Supplementary Fig S2), catGRANULE (Supplementary Fig S4A) | Not stated (Corbett lab) | Not found |
| Mass spectrometry and label-free quantitation (Fig 6C, Supplementary Tables S5-S6) | Not stated (Ghassemian lab) | Not found |
| Microscopy, mRNA FISH, fluorescence polarization, plaque assays | Not stated (Pogliano / Corbett / Bintu labs) | Not found |

## Notes

- Notebook outputs were cleared (outputs, execution counts and cell metadata). Two pasted screenshots (markdown attachments) were removed from `plot_metagene.ipynb`; the markdown cells that referred to them were kept.
- Paths refer to the original storage on the UCSD TSCC cluster (`/home/bay001/projects/stefan_eray_20221012/permanent_data/` = `/projects/ps-yeolab3/bay001/stefan_eray_20221012/permanent_data/`). BAMs, bigWigs, peak files, genome files and count tables are not included.
- Everything in this repo uses the uniquely mapped reads from the standard pipeline, as the Methods describe. Over 65% of reads in every sample mapped to too many loci in the combined genome, so a multimapping re-analysis (STAR re-mapping, CLIPper, IDR with multimappers, and an IDR run with log2 FC >= 2) was also done; none of it produced a published result and it is left out. `motif_cmds.ipynb` ran HOMER on both the log2 FC >= 3 (published) and the log2 FC >= 2 IDR peaks; the latter came from a modified copy of the IDR pipeline that is not included.
- Fig 4B: the paper reports median log2(fold enrichment) of 0.186 for phage and -1.54 for host mRNAs (Results, "ChmC binds phage mRNAs"). The published panel was made by Eray Enustun. `09_check_enrichment/Figure4B.ipynb` (2023-04-20, "Double checks figure 4B") is B. Yee's re-check: it computes log2(mean IP TPM / (mean input TPM + 1)) from `tpm.tsv` (2022-12-15) and draws the same four groups. As saved (infinite values set to 0) it gives ChmC medians of 0.23 (phage) and -1.51 (host); dropping infinite values gives host -1.54. The ChmC phage range (-3.74 to 6.60) and host minimum (-6.25) match the published violins. Keeping genes with mean input TPM > 3 gives 0.188 and -1.57, close to the published 0.186 and -1.54, so the published panel probably used the same per-gene values with an expression filter; the exact filter is not known.
- CLIPper index: `create_clipper_annotations.ipynb` writes the gene and exon files for the custom species `PaPA01PhiPA3combined` named in the pipeline manifest. The CLIPper install that held that species is no longer on TSCC, so the index files cannot be compared; all 4,848 gene names in the four CLIPper `peakClusters.bed` files are gene IDs written by the notebook. A gffutils database built from the same GFF3 (`run_build_gffutils_db.sh`) had no consumer and is left out.
- Fig 4C: the notebook plots all four IPs; the hls palette gives `SA_gp61-sfGFP_IP_1` red and `SA_gp61-sfGFP_IP_2` green, matching the legend ("replicate #1 red, replicate #2 green"). The published panel could not be compared with the last saved SVG.
- Sequencing instrument: the Methods and GEO (GPL24583) say Illumina HiSeq 4000, but the FASTQ read names and run folder carry instrument ID `A00953` (flowcell `HNW3JDRX2`), which is a NovaSeq 6000.
- The same sequencing run holds other samples (`SA_CTL_D0`, `SA_NAIB_D0`, `SA_NEUROG2`) from a different project. None of the code here processes them.

## License

See `LICENSE` (UC Regents, non-commercial academic use).
