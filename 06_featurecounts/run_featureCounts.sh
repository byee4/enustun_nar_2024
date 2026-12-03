featureCounts \
-a /home/bay001/projects/stefan_eray_20221012/permanent_data/06_featurecounts/inputs/Pa_PA01_PhiPA3_combined_features.SAF \
-F SAF \
-o outputs/counts.txt \
-s 1 \
-R BAM \
inputs/*.bam

featureCounts \
-a /home/bay001/projects/stefan_eray_20221012/permanent_data/06_featurecounts/inputs/Pa_PA01_PhiPA3_combined_features.SAF \
-F SAF \
-M \
-R BAM \
-o outputs/counts.multimapping.txt \
-s 1 \
inputs/*.bam
