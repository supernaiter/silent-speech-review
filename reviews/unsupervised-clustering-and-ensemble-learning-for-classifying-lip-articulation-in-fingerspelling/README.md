# Unsupervised Clustering and Ensemble Learning for Classifying Lip Articulation in Fingerspelling

Amangeldy, Gazizova, Milosz, Kurmetbek, Nazyrova, Kassymova. Sensors 25(12): 3703, 2025. [doi:10.3390/s25123703](https://doi.org/10.3390/s25123703)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Own corpus, five interpreters, 42 letters | Public letter benchmark |  | ● Standard (Code released.) |
| M02 Teacher signal | Protocol letter labels | Corpus labels |  | ● Standard |
| M03 Train / calibrate | Supervised; grid search on training clips | Supervised training on the corpus |  | ● Standard |
| M04 Use-time act | Interpreter mouthing during fingerspelling | Voiced or silent speech |  | ● Standard (Exaggerated mouthing (Sec. 3.1).) |
| M05 Sensing | RGB face-mesh landmarks | Mouth-region video |  | ● Standard |
| M06 Decoding | Four lip distances; tree ensembles | Learned front end on mouth crops |  | ● Standard |
| M07 Runtime aids | None | None or language model |  | – Not applicable |
| M08 Output | Five letter groups by DTW k-means | Fixed phoneme-to-viseme map | 10 of 20 | ● Standard (DTW cost and silhouette count used in 2010.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Protocol letter labels | Corpus labels |  | ● Standard |
| M12 Evaluation | Random clip split, seen signers; group accuracy | Seen-speaker split | 13 of 21 | ▼ Behind (Follows the majority; 5 earlier studies hold out speakers; generalization across performers untested.) |
| M13 Hardware & limits | Not reported | Not reported |  | – Not applicable |

</details>

## Verdict

The headline 75% (Random Forest, Table 4) [[1]](#ref-1) is accuracy on five letter groups, not letters, under a random clip split with the test signers also in training and the largest group holding 38% of test clips, so it has no shared measure with earlier work at publication or today: the nearest held-out-speaker letter result trained and tested on video only, 36.8% on English letters [[2]](#ref-2), and signer-independent fingerspelling at 64.85% letter accuracy from the hand alone [[3]](#ref-3) answer harder questions<!--calc-->. The changed component, letter groups from DTW k-means on lip trajectories (M08), is standard: Hilder et al. used the same two ingredients in 2010, a DTW cost on lip trajectories and a silhouette-based cluster count [[4]](#ref-4), and 9 of 20 earlier grouped-class studies derive their groups from data (Appendix). Evaluation (M12) is behind: the seen-speaker split follows 13 of 21 earlier isolated-letter lip-reading studies, but 5 of them test on held-out speakers (Appendix) and signer-independent viseme recognition of sign-language mouthing dates from 2014 [[5]](#ref-5), so the claim of generalization across performers (§5) is untested here. The main overreach is the conclusion that lip cues help recognize dactylic letters (§6): no letter-level accuracy and no hand-only versus hand-plus-lip comparison is reported, although mouthing had been recognised in sign language since 2014 [[5]](#ref-5) and a mouth stream fused into fingerspelling recognition ([[6]](#ref-6), as tabulated by [[3]](#ref-3)).

## Against the field, component by component

### M08 Output units: letter groups from trajectory clustering

**Usual approach:** 10 of 20 earlier studies with grouped visual speech classes take a fixed phoneme-to-viseme map; 9 derive the grouping from data, 3 of them by clustering visual features or trajectories (Appendix). This paper is data-driven: DTW and SoftDTW k-means on four lip distances over 30 frames, 10 down to 4 clusters, then a manual split of the 24-letter cluster (§3.2).

**State of the art:** none comparable as of 2025: no study in the Appendix population scores grouped letter classes from mouthing.

Hilder et al. [[4]](#ref-4) graph-clustered one speaker's lip and jaw gestures by DTW cost and picked k = 58 with the silhouette coefficient and two other indices, without a recognizer; UniVPM [[7]](#ref-7) clusters visual features into viseme banks. The "novel methodology" (§1) is therefore not new against the Appendix population, and its claimed accuracy gain (§3.3) has no baseline in Table 4. The mean silhouette rose steadily as k fell, 0.38 at 10 clusters to 0.44 at 4 (Table 2), so the rule picks the smallest k tried, and the final five groups come from a manual split. The groups are fixed per letter in the code (cell 9; notebook cells counted from 0), and no agreement with the 11 lip shapes identified by eye (§3.1) is reported. Verdict: standard.

### M12 Evaluation: test split and what is scored

**Usual approach:** 13 of 21 earlier isolated-letter lip-reading studies test on seen speakers (held-out repetitions or random clips) and 5 hold out speakers (Appendix). The target follows the majority: the main text states no split, and the released notebook draws a random stratified split of 1,422 clips (356 test) from three of five recording sets (cells 8, 14, 15), apparently two interpreters by the set names (cell 7).

**State of the art:** for isolated English letters on held-out speakers, trained and tested on video only, 36.8% (AVLetters2, 5-fold) [[2]](#ref-2) (arXiv 2019; journal 2020); DMF's 75.87% uses audio in training and one held-out speaker [[8]](#ref-8).

The rule for behind is met on the speaker-independent yardstick: 5 earlier letter studies hold out speakers, the best video-only one read [[2]](#ref-2), and the missing condition undoes the named claim that the pipeline generalizes "across different performers" (§5). The task is easy relative to its wording: the largest class holds 136 of 356 test clips, macro-averaged recall is 0.70, and the A/AE/YA group reaches recall 0.48 (cell 22). Verdict: behind (best comparable work).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own corpus, five interpreters, 42 letters | Public letter benchmark | – | standard |
| M02 Training-only supervision | Protocol letter labels | Corpus labels | – | standard |
| M03 Training and adaptation | Supervised; grid search on training clips | Supervised training on the corpus | – | standard |
| M04 Use-time action | Interpreter mouthing during fingerspelling | Voiced or silent speech | – | standard |
| M05 Sensors | RGB face-mesh landmarks | Mouth-region video | – | standard |
| M06 Processing and decoding | Four lip distances; tree ensembles | Learned front end on mouth crops | – | standard |
| M07 Lexicon and LM | None | None or language model | – | not applicable |
| M08 Output | Five letter groups by DTW k-means | Fixed phoneme-to-viseme map (10) | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Protocol letter labels | Corpus labels | – | standard |
| M12 Evaluation | Random clip split, seen signers; group accuracy | Seen-speaker split (13) | – | behind |
| M13 Device and cost | Not reported | Not reported | – | not applicable |

## Where the claims outrun the evidence

- Lip cues "suitable for recognizing dactylic letters" (§6) and RQ3 (§2.4) rest on group accuracy: letters within a group are not separated and no hand-only baseline is run (Table 4).
- If, as §3.2 implies, the scored clips are among the 4,000 clustered, the grouping was chosen with the test clips. The cluster count was also set partly on classification results (Table 3 note), and Table 3 says quality declines at 5 clusters although Table 2 gives 5 clusters a higher silhouette (0.43) than 6 (0.42).
- The data described (4,200 clips, five interpreters, §3.1) is not the data scored (1,422 clips, three recording sets, cells 8 and 14), and the code drops a third letter, I2, beyond the two signs excluded in §3.2 (cell 9).
- §3.3 gives the Decision Tree both 63% and 62% "on the training" data, while the 62% in Table 4 is a test-clip value in the code (cell 18); XGBoost "outperformed all other methods" (§3.3) yet scores below Random Forest; the re-clustered set is 24 letters, then 26 (§3.2).
- The authors note that interpreters open the lips "as widely as possible" (§3.1), limiting transfer to everyday signers.

## What the field needs next

1. M12: leave-one-signer-out letter accuracy, clustering refit inside each fold.
2. M06: hand-only against hand-plus-lip fusion on one split, as RQ3 asks.
3. M08: agreement between manual and automatic groups, and their stability across signers.

## Questions for the authors

- Why does the notebook score 1,422 clips from three recording sets, not the 4,000 clustered?
- What letter-level and hand-only accuracies do the same clips give?

## Appendix: literature search

**M08, lipreading data driven visual class grouping.** Inclusion rule: studies that recognise, or derive for recognition, grouped visual speech classes (visemes, groups of phonemes or letters, lip-shape classes) from lip video or lip-shape features, merged by real title; design compared: data-driven grouping (clustering of visual features, trajectories or recognizer confusions) against a fixed phoneme-to-viseme map. Excluded: synthesis and animation, analysis without a recognizer, non-video signals, reviews, and decoders whose classes are words, letters or sentences without grouping (all works the target cites). Counts: 3,261 studies slot-filled for output units; 49 unique studies by title keyword match (visem, lip shape, mouth shape, visual unit; synonyms lip gesture, mouth gesture, mouthing, visual phoneme, lip pattern, articulatory class added 4, none included), plus one cited study without a record [[5]](#ref-5); every one decided: 20 prior, 2 [concurrent], 4 [later], 24 excluded. Usual design: fixed map, 10 of 20 prior (confirmed); data-driven 9 of 20, of which 3 cluster visual features or trajectories and 1 uses DTW on lip trajectories [[4]](#ref-4); 1 design not located (no record). Read in full: [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9) (prior or [concurrent]), [[3]](#ref-3). Known-item recall 1.0 (3 of 3).

**M12, letter lipreading test split.** Topic table shared with an earlier review; this review adds its own dating and labels. Inclusion rule: isolated-letter lip-reading decoders (video input, one letter class per clip) reporting a letter-recognition result, merged by real title, plus every letter decoder the target cites (none). Counts: 6,960 studies slot-filled; 53 unique studies by keyword match, every one decided. Dated against 2025-06-13: 21 prior (18 with a record; one earlier-listed record excluded as a CUAVE digit and phone study), 1 [concurrent], 1 [later]. Usual design: seen-speaker split, 13 of 21 (confirmed): held-out repetitions 12 (one study runs letters only under a speaker semi-dependent protocol), random clip split 1; held-out speakers 5; split not located 3. Read in full: [[2]](#ref-2) (prior and state of the art), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Amangeldy, N., Gazizova, N., Milosz, M., Kurmetbek, B., Nazyrova, A., Kassymova, A. “Unsupervised Clustering and Ensemble Learning for Classifying Lip Articulation in Fingerspelling.” *Sensors*, 2025, 25(12), 3703. doi:[10.3390/s25123703](https://doi.org/10.3390/s25123703). Target. Published 13 June 2025; code at https://github.com/NurzadaEnu/Lip-reading. [wiki: pmc-12196818-lipfinger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12196818-lipfinger/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-end visual speech recognition for small-scale datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Prior; best isolated-letter result on held-out speakers trained and tested on video only (AVLetters2, 5-fold). [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Papadimitriou, K., Potamianos, G. “Multimodal Continuous Fingerspelling Recognition via Visual Alignment Learning.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-1966](https://doi.org/10.21437/Interspeech.2024-1966). Prior; signer-independent fingerspelling recognition from the hand. [wiki: isca-papadimitriou24-fingerspell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou24-fingerspell/article.md)
4. <a id="ref-4"></a>Hilder, S., Theobald, B., Harvey, R. “In pursuit of visemes.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/hilder10_avsp.html> Prior; DTW clustering of lip trajectories into visual units, cluster count by silhouette. [wiki: isca-hilder10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder10_avsp/article.md)
5. <a id="ref-5"></a>Koller, O., Ney, H., Bowden, R. “Read My Lips: Continuous Signer Independent Weakly Supervised Viseme Recognition.” *Computer Vision - ECCV 2014, LNCS*, 2014, 281-296. doi:[10.1007/978-3-319-10590-1_19](https://doi.org/10.1007/978-3-319-10590-1_19). Prior; signer-independent viseme recognition of sign-language mouthing, as described by Pham and Avramidis 2025.
6. <a id="ref-6"></a>Parelli, M., Papadimitriou, K., Potamianos, G., Pavlakos, G., Maragos, P. “Exploiting 3D Hand Pose Estimation in Deep Learning-Based Sign Language Recognition from RGB Videos.” *Computer Vision - ECCV 2020 Workshops, LNCS 12536*, 2020, 249-263. doi:[10.1007/978-3-030-66096-3_18](https://doi.org/10.1007/978-3-030-66096-3_18). Prior; hand and mouth streams for signer-independent fingerspelling, as tabulated by Papadimitriou and Potamianos 2024 (47.93% on ChicagoFSWild).
7. <a id="ref-7"></a>Hu, Y., Li, R., Chen, C., Qin, C., Zhu, Q., Chng, E. S. “Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition.” *Proc. ACL 2023 (Volume 1: Long Papers)*, 2023. doi:[10.18653/v1/2023.acl-long.848](https://doi.org/10.18653/v1/2023.acl-long.848). arXiv:[2306.10563](https://arxiv.org/abs/2306.10563). Prior; viseme banks by online clustering of visual features. [wiki: acl-2023-848-univpm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2023-848-univpm/article.md) [wiki: arxiv-2306.10563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10563/article.md)
8. <a id="ref-8"></a>Hu, D., Wang, C., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *Proc. ICASSP 2019*, 2019, 3941-3945. doi:[10.1109/ICASSP.2019.8683898](https://doi.org/10.1109/ICASSP.2019.8683898). arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). Prior; AVLetters2 with one held-out speaker, audio used in training. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
9. <a id="ref-9"></a>Pham, D. N., Avramidis, E. “Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language.” *2025 IEEE 19th International Conference on Automatic Face and Gesture Recognition (FG)*, 2025, 1-6. doi:[10.1109/FG61629.2025.11099322](https://doi.org/10.1109/FG61629.2025.11099322). arXiv:[2505.13784](https://arxiv.org/abs/2505.13784). Concurrent; mouthing word classification with a random 8:1:1 clip split. [concurrent] [wiki: arxiv-2505.13784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13784/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M08/lipreading-data-driven-visual-class-grouping.csv`](../../components/M08/lipreading-data-driven-visual-class-grouping.csv): M08 topic "lipreading-data-driven-visual-class-grouping", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/letter-lipreading-test-split.csv`](../../components/M12/letter-lipreading-test-split.csv): M12 topic "letter-lipreading-test-split", every candidate paper with its decision (6960 slot-filled, 53 pattern match, usual design in 17, 4 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
