# Unsupervised Clustering and Ensemble Learning for Classifying Lip Articulation in Fingerspelling

Amangeldy, Gazizova, Milosz, Kurmetbek, Nazyrova, Kassymova. Sensors 25(12): 3703, 2025. [doi:10.3390/s25123703](https://doi.org/10.3390/s25123703)

## Verdict

The headline 75% (Random Forest, Table 4) [[1]](#ref-1) is accuracy on five letter groups, not letters, under a random clip split with the test signers also in training and the largest group holding 38% of test clips<!--calc-->, so it has no shared measure with earlier work at publication or today: the nearest held-out-speaker letter result, 36.8% on English letters [[2]](#ref-2), and signer-independent fingerspelling at 64.85% letter accuracy from the hand alone [[3]](#ref-3) answer harder questions. The changed component, letter groups from DTW k-means on lip trajectories (M08), is standard: Hilder et al. built visual units the same way in 2010 [[4]](#ref-4), and 9 of 19 earlier grouped-class studies derive their groups from data (Appendix). Evaluation (M12) is behind: 7 of 22 earlier isolated-letter lip-reading studies test on held-out speakers (Appendix), so the claim of generalization across performers (§5) is untested here. The main overreach is the conclusion that lip cues help recognize dactylic letters (§6): no letter-level accuracy and no hand-only versus hand-plus-lip comparison is reported, although a mouth stream had been fused into fingerspelling recognition before [[5]](#ref-5).

## Against the field, component by component

### M08 Output units: letter groups from trajectory clustering

**Usual approach:** 10 of 19 earlier studies with grouped visual speech classes take a fixed phoneme-to-viseme map; 9 derive the grouping from data, 3 of them by clustering visual features or trajectories (Appendix). This paper is data-driven: four lip-landmark distances over 30 frames, DTW and SoftDTW k-means from 10 down to 4 clusters, then a manual split of the 24-letter cluster (§3.2).

**State of the art:** Signer-independent fingerspelling reaches 64.85% letter accuracy on ChicagoFSWild from the hand stream [[3]](#ref-3) (2024); a five-group lip result has no counterpart.

Hilder et al. [[4]](#ref-4) clustered lip and jaw trajectories with a DTW cost and picked k = 58 with the silhouette coefficient and two other indices; UniVPM [[6]](#ref-6) clusters visual features into viseme banks. The "novel methodology" (§1) is therefore not new against the Appendix population. The mean silhouette rose steadily as k fell, 0.38 at 10 clusters to 0.44 at 4 (Table 2), so the rule picks the smallest k tried, and the final five groups come from a manual split. The groups are fixed per letter in the code (cell 9), and no agreement with the 11 lip shapes identified by eye (§3.1) is reported. Verdict: standard.

### M12 Evaluation: test split and what is scored

**Usual approach:** 18 of 22 earlier isolated-letter lip-reading studies split by held-out repetitions or speakers, 7 by held-out speakers (Appendix). The main text states no split; the released notebook draws a random stratified split of 1,422 clips (356 test) from three of five recording sets (cells 8, 14, 15).

**State of the art:** 36.8% for visual-only isolated English letters on held-out speakers (AVLetters2, 5-fold) [[2]](#ref-2) (2020).

The rule for behind is met: 7 earlier studies hold out speakers, the best of them read [[2]](#ref-2), and the missing condition undoes the named claim that the pipeline generalizes "across different performers" (§5). The task is also easy relative to its wording: the largest class holds 136 of 356 test clips, macro-averaged recall is 0.70, and the A/AE/YA group reaches recall 0.48 (cell 22). Verdict: behind (best comparable work).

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
| M12 Evaluation | Random clip split, seen signers; group accuracy | Held-out repetitions or speakers (18) | 36.8% letters, held-out speakers (2019) [[2]](#ref-2) | behind |
| M13 Device and cost | Not reported | Not reported | – | not applicable |

## Where the claims outrun the evidence

- Lip cues "suitable for recognizing dactylic letters" (§6) and RQ3 (§2.4) rest on group accuracy: letters within a group are not separated and no hand-only baseline is run (Table 4).
- "This methodology not only improved recognition accuracy" (§3.3) has no baseline in Table 4.
- 4,000 clips entered clustering (§3.2) and the test clips are among them, so the test measures recovery of a partition chosen on the test clips themselves.
- The data described (4,200 clips, five interpreters, §3.1) is not the data scored (1,422 clips, three recording sets, cells 8 and 14).
- The Decision Tree is 63% "on the training dataset" in §3.3 but 62% in Table 4, a test value in the code; XGBoost "outperformed all other methods" (§3.3) yet scores below Random Forest; the re-clustered set is 24 letters, then 26 (§3.2).
- The authors note that interpreters open the lips "as widely as possible" (§3.1), which limits transfer to everyday signers.

## What the field needs next

1. M12: leave-one-signer-out letter accuracy on all five interpreters, with clustering refit inside each training fold.
2. M06: hand-only against hand-plus-lip fusion on the same split, the test RQ3 asks for.
3. M08: agreement between the manual lip-shape classes and the automatic groups, and group stability across signers and restarts.

## Questions for the authors

- Which clips form the Table 4 test set, and do its signers appear in training?
- Why does the released notebook use 1,422 clips from three recording sets rather than the 4,000 clustered clips?
- What letter-level accuracy is reached within each group, and what does a hand-only model reach?

## Appendix: literature search

**M08, lipreading data driven visual class grouping.** Inclusion rule: studies that recognise, or derive for recognition, grouped visual speech classes (visemes, groups of phonemes or letters, lip-shape classes) from lip video or lip-shape features, merged by real title; design compared: data-driven grouping (clustering of visual features, trajectories or recognizer confusions) against a fixed phoneme-to-viseme map. Excluded: synthesis and animation, analysis without a recognizer, non-video signals, reviews, and decoders whose classes are words, letters or sentences without grouping (all works the target cites). Counts: 3,261 studies slot-filled for output units; 45 unique studies by title keyword match (visem, lip shape, mouth shape, visual unit), every one decided: 19 prior, 2 [concurrent], 4 [later], 20 excluded. Usual design: fixed map, 10 of 19 prior (confirmed); data-driven 9 of 19, of which 3 cluster visual features or trajectories and 1 uses DTW on lip trajectories [[4]](#ref-4). Read in full: [[4]](#ref-4), [[6]](#ref-6) (prior), [[3]](#ref-3) (state of the art). Known-item recall 1.0 (3 of 3).

**M12, letter lipreading test split.** Topic table shared with an earlier review; this review adds its own dating and labels. Inclusion rule: isolated-letter lip-reading decoders (video input, one letter class per clip) reporting a letter-recognition result, merged by real title, plus every letter decoder the target cites (none). Counts: 6,960 studies slot-filled; 53 unique studies by keyword match, every one decided. Dated against 2025-06-13: 22 prior (19 with a record), 1 [concurrent], 1 [later]. Usual design: test split by held-out repetitions or speakers, 18 of 22 (confirmed); held-out speakers 7, held-out repetitions 11, random clip split 1, split not located 3. Read in full: [[2]](#ref-2) (prior and state of the art), [[3]](#ref-3). Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [unsupervised-clustering-and-ensemble-learning-for-classifying-lip-articulation-in-fingerspelling.bib](unsupervised-clustering-and-ensemble-learning-for-classifying-lip-articulation-in-fingerspelling.bib).

1. <a id="ref-1"></a>Amangeldy, N., Gazizova, N., Milosz, M., Kurmetbek, B., Nazyrova, A., Kassymova, A. “Unsupervised Clustering and Ensemble Learning for Classifying Lip Articulation in Fingerspelling.” *Sensors*, 2025, 25(12), 3703. doi:[10.3390/s25123703](https://doi.org/10.3390/s25123703). Target. Published 13 June 2025; code at https://github.com/NurzadaEnu/Lip-reading. [wiki: pmc-12196818-lipfinger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12196818-lipfinger/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-end visual speech recognition for small-scale datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Prior; best visual-only isolated-letter result on held-out speakers (AVLetters2). [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Papadimitriou, K., Potamianos, G. “Multimodal Continuous Fingerspelling Recognition via Visual Alignment Learning.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-1966](https://doi.org/10.21437/Interspeech.2024-1966). Prior; signer-independent fingerspelling recognition from the hand. [wiki: isca-papadimitriou24-fingerspell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou24-fingerspell/article.md)
4. <a id="ref-4"></a>Hilder, S., Theobald, B., Harvey, R. “In pursuit of visemes.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/hilder10_avsp.html> Prior; DTW clustering of lip trajectories into visual units, cluster count by silhouette. [wiki: isca-hilder10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder10_avsp/article.md)
5. <a id="ref-5"></a>Parelli, M., Papadimitriou, K., Potamianos, G., Pavlakos, G., Maragos, P. “Exploiting 3D Hand Pose Estimation in Deep Learning-Based Sign Language Recognition from RGB Videos.” *Computer Vision - ECCV 2020 Workshops, LNCS 12536*, 2020, 249-263. doi:[10.1007/978-3-030-66096-3_18](https://doi.org/10.1007/978-3-030-66096-3_18). Prior; hand and mouth streams for signer-independent fingerspelling (47.93% on ChicagoFSWild as tabulated by Papadimitriou and Potamianos 2024).
6. <a id="ref-6"></a>Hu, Y., Li, R., Chen, C., Qin, C., Zhu, Q., Chng, E. S. “Hearing Lips in Noise: Universal Viseme-Phoneme Mapping and Transfer for Robust Audio-Visual Speech Recognition.” *Proc. ACL 2023 (Volume 1: Long Papers)*, 2023. doi:[10.18653/v1/2023.acl-long.848](https://doi.org/10.18653/v1/2023.acl-long.848). arXiv:[2306.10563](https://arxiv.org/abs/2306.10563). Prior; viseme banks by online clustering of visual features. [wiki: acl-2023-848-univpm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2023-848-univpm/article.md) [wiki: arxiv-2306.10563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10563/article.md)
