#!/bin/bash
#PBS -N motif_analysis
#PBS -o /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/bash_scripts/motif_analysis.sh.out
#PBS -e /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/bash_scripts/motif_analysis.sh.err
#PBS -V
#PBS -l walltime=40:00:00
#PBS -l nodes=1:ppn=1
#PBS -A yeo-group
#PBS -q home
#PBS -t 1-4

# Go to the directory from which the script was called
cd $PBS_O_WORKDIR
cmd[1]="module load homer;findMotifsGenome.pl /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_2_SA_gp61-sfGFP_rep1.vs.SA_gp61-sfGFP_rep2.sig.bed /home/bay001/projects/stefan_eray_20221012/permanent_data/from_corbettlab/Pa_PA01_PhiPA3_combined.fasta /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/outputs/log2fc_2_SA_gp61-sfGFP_rep1.vs.SA_gp61-sfGFP_rep2.sig -bg /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_2_SA_gp61-sfGFP_rep1.vs.SA_gp61-sfGFP_rep2.sig.bg.bed -len 6 -float -rna"
cmd[2]="module load homer;findMotifsGenome.pl /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_2_SA_sfGFP_rep1.vs.SA_sfGFP_rep2.sig.bed /home/bay001/projects/stefan_eray_20221012/permanent_data/from_corbettlab/Pa_PA01_PhiPA3_combined.fasta /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/outputs/log2fc_2_SA_sfGFP_rep1.vs.SA_sfGFP_rep2.sig -bg /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_2_SA_sfGFP_rep1.vs.SA_sfGFP_rep2.sig.bg.bed -len 6 -float -rna"
cmd[3]="module load homer;findMotifsGenome.pl /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_3_SA_gp61-sfGFP_rep1.vs.SA_gp61-sfGFP_rep2.sig.bed /home/bay001/projects/stefan_eray_20221012/permanent_data/from_corbettlab/Pa_PA01_PhiPA3_combined.fasta /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/outputs/log2fc_3_SA_gp61-sfGFP_rep1.vs.SA_gp61-sfGFP_rep2.sig -bg /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_3_SA_gp61-sfGFP_rep1.vs.SA_gp61-sfGFP_rep2.sig.bg.bed -len 6 -float -rna"
cmd[4]="module load homer;findMotifsGenome.pl /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_3_SA_sfGFP_rep1.vs.SA_sfGFP_rep2.sig.bed /home/bay001/projects/stefan_eray_20221012/permanent_data/from_corbettlab/Pa_PA01_PhiPA3_combined.fasta /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/outputs/log2fc_3_SA_sfGFP_rep1.vs.SA_sfGFP_rep2.sig -bg /home/bay001/projects/stefan_eray_20221012/permanent_data/05_motif_analysis/inputs/log2fc_3_SA_sfGFP_rep1.vs.SA_sfGFP_rep2.sig.bg.bed -len 6 -float -rna"
eval ${cmd[$PBS_ARRAYID]}

