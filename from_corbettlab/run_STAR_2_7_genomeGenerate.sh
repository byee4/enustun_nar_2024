module load star/2.7.6a;

STAR \
--runThreadN 8 \
--runMode genomeGenerate \
--genomeSAindexNbases 10 \
--genomeDir Pa_PA01_PhiPA3_combined \
--genomeFastaFiles /home/bay001/projects/stefan_eray_20221012/permanent_data/from_corbettlab/Pa_PA01_PhiPA3_combined.fasta