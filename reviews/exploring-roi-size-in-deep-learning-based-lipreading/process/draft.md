# Exploring ROI size in deep learning based lipreading

Alexandros Koumparoulis, Gerasimos Potamianos, Youssef Mroueh, Steven J. Rennie. Proc. AVSP 2017, pp. 64–69, 2017. doi: [10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13)

## Verdict

The paper [[1]](#ref-1) changes the region of interest (M05), sweeping coverage and resolution for a CNN-LSTM; this is standard: coverage had been compared with HMMs [[2]](#ref-2), [[3]](#ref-3) and CNN input resolution by [[4]](#ref-4), and the grid rests on one corpus and split, with no spread reported. The headline 27% gain over the lower half face sets LHF at 90×90 against +80px at 60×60 (Table 3); at matched 90×90 it shrinks to 15% and the wider +120px ROI is best (inference). Coverage rankings change from row to row, and most neighbouring cells differ by less than the roughly 0.5-point sampling threshold implied by the group's own significance figure on this corpus [[5]](#ref-5) (inference). The evaluation (M12) is standard multi-speaker testing on seen speakers with no held-out selection set, although the corpus has a speaker-independent partition [[6]](#ref-6).

## Against the field, component by component

### M05 Sensors: ROI coverage and input resolution

**Usual approach:** a mouth or lip RoI, named by 147 of 178 prior decoders (pattern match, mention count, Appendix); the group's HMM front end on this corpus already used a 64×64 ROI of mouth and nearby lower face [[5]](#ref-5). The paper sweeps coverage and resolution in one network.

**State of the art:** on this corpus (11 words, seen speakers, no LM) 5.07% WER remains the best visual-only figure; none of the 44 studies naming connected digits reports a later one (Appendix). For coverage, the best [later] evidence is LRS3 (2022, 433 h labelled, same targets): face 34.6% WER against 40.3% for the lip RoI after AV-HuBERT pretraining, 57.1% against 57.8% from scratch [[7]](#ref-7).

Two prior AAM-HMM studies compared coverage, both for the mouth: 64.00% WER for whole-face against 58.14% for mouth-RoI features [[2]](#ref-2); mouth-only models always won [[3]](#ref-3) (Appendix). Four prior studies compared resolution (Appendix): with HMMs, recognition held down to about four pixels of lip height [[8]](#ref-8); with a CNN on 16×16 to 64×64 mouth crops, mean phoneme rate over six speakers rose from 43.15% to 47.91%, the word-level effect "not prominent" [[4]](#ref-4). The paper cites [[4]](#ref-4) only as a CNN lipreader (§1) and omits [[8]](#ref-8), so its "little or no attention" (Abstract) holds for coverage inside a CNN recognizer, where none of the 178 prior decoders compares regions (Appendix), not for resolution; CNN video-to-speech had favoured the face [[9]](#ref-9).

Placement matters more than size: +120px and LHF have nearly equal width relative to the mouth (2.12, 2.18; §2.2) yet differ by 1.46 points at 90×90 (inference). Resolution agrees with [[4]](#ref-4): +80px rises from 5.072% at 60×60 to 8.702% at 16×16, 72% relative (inference), though cells of 32 pixels or less use different pooling (§3.1) and 90×90 (5.913%) is worse than 60×60, against the stated "benefits of high-resolution video input" (§4.2). [Concurrent] work adds none (0 of 20, Appendix); [later] work added whole-face and extraoral inputs [[10]](#ref-10). Verdict: standard; coverage inside a CNN is new but shown once, without repetition over seeds, splits or datasets.

### M12 Evaluation: test partition and spread

**Usual approach:** both partitions: speaker-independent testing named by 74 of 178 prior decoders, speaker-dependent by 55 (pattern match, mention counts, Appendix); on this corpus the earlier study reports speaker-independent, multi-speaker and adapted WER (37.3%, 29.5%, 17.6%) with a held-out check set [[6]](#ref-6). The paper keeps only multi-speaker testing (same subjects, separate data), a 77.4/22.6% split without held-out set (§4.1).

**State of the art:** [later] lipreading reports seed spread: three seeds, 93.2 ± 0.1% on LRW (2024) [[11]](#ref-11).

The best cell is chosen on test results; no validation set is described (§4.1–4.2). On this corpus, a 1.6-point WER difference was significant at the 5% level for 623 test utterances at WERs near 30% [[5]](#ref-5). Scaled to about 1,514 test utterances and WERs near 6%, that threshold is roughly 0.5 points, before training-run variance (inference). Thus the +120px lead at 90×90 (0.41 points over +80px) and the three coverages at 48×48 (within 0.38 points) are not separable; the +80px lead at 60×60 (0.80 over +40px) and the LHF gap are (inference). "Significantly" (§4.2) rests on no test. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | IBM studio digit video | Recorded speech video | – | standard |
| M02 Training-only supervision | CTC phoneme targets | Text-derived labels | – | standard |
| M03 Training and adaptation | Corpus training; landmark CNN | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced digits, video only | Voiced speech video | – | standard |
| M05 Sensors | +40/+80/+120 px or lower half face; 16-90 px | Mouth or lip RoI (mentions), of 178 prior (pattern match 147) | [[7]](#ref-7) (2022): LRS3 34.6% vs 40.3% | standard |
| M06 Processing and decoding | CNN + residual BLSTM, CTC | CNN-LSTM end to end | – | standard |
| M07 Lexicon and LM | 11-word phoneme tree, no LM | Closed lexicon | – | standard |
| M08 Output | Digit word strings | Word strings | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus labels | – | standard |
| M12 Evaluation | Multi-speaker, no held-out set, no spread | SI and SD both named, of 178 prior (pattern match 74) | [[11]](#ref-11) (2024): 3 seeds, ±0.1 | standard |
| M13 Device and cost | Studio camera, offline | Offline benchmark | – | not applicable |

## Where the claims outrun the evidence

- "27% relative error reduction compared to employing the entire lower face" (Abstract): LHF was run only at 90×90 (Table 3); at matched 90×90, +80px is 15% and +120px 21% lower (inference), so part of the 27% is resolution.
- "Large part of the lower face" (Abstract) rests on one 60×60 cell; at 48×48 the narrowest ROI wins (Table 3).
- The 29.5% GMM-HMM figure (§4.2) comes from the earlier study's 623-utterance test split [[6]](#ref-6); the gap is large but not controlled.
- "Very accurate" landmarks (§1): mouth-box F-score 0.838, frame-level split, no speaker separation stated (§4.1–4.2).

## What the field needs next

- M05: coverage by resolution on a speaker-independent benchmark, three or more seeds per cell, coverage relative to mouth width (the authors' remedy, §2.2).
- M05: a fixed network across resolutions, locating where word error rises, against the four-pixel HMM threshold [[8]](#ref-8).
- M12: the corpus's speaker-independent partition and check set [[6]](#ref-6), with significance tests between cells.

## Questions for the authors

- Are any test speakers unseen in training, and how were utterances assigned to the split?
- How many test utterances were scored, and how many training runs stand behind each cell?
- Which data chose the best cell and the stopping point, and were pixel statistics fitted on training data only?
- Was LHF run at 60×60 and 48×48?

## Appendix: literature search

Population (both topics): lip-reading, VSR and AVSR decoders with camera input named in the record or title; perception, neuroimaging, synthesis, enhancement, separation, corpora without decoders and reviews removed; versions merged; every prior decoder of the published RoI-selection population dated before 2017-02 included. 178 prior (first public before 2017-02), 20 [concurrent] (2017-02 to 2018-02), 667 [later], 3 date unresolved; target first public 2017-08.

- M05 / visual-speech-roi-selection (topic table reused, counts appended). Inclusion rule: decoders classified by the facial region fed to the front end (mouth or lip RoI, lower face with jaw or cheeks, whole face), by whether they compare region coverage, and by whether they compare input resolution of one region; full-face tracking followed by a mouth crop counts as a mouth RoI; one input size throughout is not a resolution comparison; mentions are not designs. Counts: slot-filled 7329 unique; pattern match 1108 unique (published usual design: mouth or lip RoI, 133 of 172 at the 2019-09 cutoff). Dated against 2017-08: mouth or lip RoI named by 147 of 178 prior (pattern match, mention count), 17 of 20 [concurrent], 438 of 667 [later]. Whole face named by 29 prior, fed to the decoder by 3 [[3]](#ref-3), [[2]](#ref-2); lower-face RoI with jaw or cheeks 3, including [[5]](#ref-5); region-coverage comparison 2 [[2]](#ref-2), [[3]](#ref-3), 0 with a CNN front end; input-resolution comparison 4, 1 with a CNN [[4]](#ref-4), plus [[8]](#ref-8) and two DCT-window studies. Cross-task prior outside the population: CNN video-to-speech with face against mouth input [[9]](#ref-9). [Concurrent]: 0 new coverage or resolution designs. [Later]: 28 coverage and 29 resolution mentions, including [[10]](#ref-10) and [[7]](#ref-7). Same corpus (introduced in [[6]](#ref-6)): 0 of the 44 studies naming connected digits report a later result on it. Read in full: [[4]](#ref-4), [[8]](#ref-8), [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9), [[7]](#ref-7). Known-item recall 1.0 (published).
- M12 / lipreading-speaker-dependence-protocol (topic table reused, counts appended). Inclusion rule: the same population classified by the evaluation partition named (speaker-independent, speaker-dependent, multi-speaker), by spread or significance reporting, and by a named held-out validation, development or check set; mentions count (upper bound). Counts: slot-filled 6960 unique; pattern match 975 unique (published). Dated against 2017-08 over the 178 prior: speaker-independent named 74, speaker-dependent 55, multi-speaker 37, spread or significance 56, held-out set 22 (mention counts); [concurrent] 20: speaker-independent 9, spread 10; [later] 667: speaker-independent 217, spread 231. Read in full: [[6]](#ref-6), [[5]](#ref-5), [[11]](#ref-11). Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [exploring-roi-size-in-deep-learning-based-lipreading.bib](exploring-roi-size-in-deep-learning-based-lipreading.bib).

1. <a id="ref-1"></a>Koumparoulis, A., Potamianos, G., Mroueh, Y., Rennie, S. J. “Exploring ROI size in deep learning based lipreading.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 64–69. doi:[10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13). Target. [wiki: isca-koumparoulis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis17_avsp/article.md)
2. <a id="ref-2"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; deciding prior for M05 (whole-face AAM features against mouth DCT features, face worse). Same senior author as the target. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
3. <a id="ref-3"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; deciding prior for M05 (full-face against mouth-only AAM features, mouth better). [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
4. <a id="ref-4"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42(4), 722–737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Prior; deciding prior for M05 (CNN input resolution 16x16 to 64x64 on mouth crops). Cited by the target as a CNN lipreader only. Published online 2014-12-20. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
5. <a id="ref-5"></a>Potamianos, G., Scanlon, P. “Exploiting lower face symmetry in appearance-based automatic speechreading.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005, 79–84. <https://www.isca-archive.org/avsp_2005/potamianos05_avsp.html> Prior; same group and same studio corpus; 64x64 ROI with cheeks and jaw; significance threshold for its test set. Cited by the target as [29]. [wiki: isca-potamianos05-sym](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05-sym/article.md) [wiki: isca-potamianos05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05_avsp/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Audio-visual speech recognition in challenging environments.” *Proc. Eurospeech 2003*, 2003, 1293–1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; same group; source of the studio corpus and of the 29.5% multi-speaker WER the target cites as [30]. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
7. <a id="ref-7"></a>Zhang, J., Wan, G., Pan, J. “Is Lip Region-of-Interest Sufficient for Lipreading?.” *arXiv preprint*, 2022. arXiv:[2205.14295](https://arxiv.org/abs/2205.14295). Later; face versus lip RoI with and without self-supervised pretraining on LRS3. [later] [wiki: arxiv-2205.14295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.14295/article.md)
8. <a id="ref-8"></a>Bear, H. L., Harvey, R., Theobald, B., Lan, Y. “Resolution limits on visual speech recognition.” *2014 IEEE International Conference on Image Processing (ICIP)*, 2014, 1371–1375. doi:[10.1109/ICIP.2014.7025274](https://doi.org/10.1109/ICIP.2014.7025274). arXiv:[1710.01073](https://arxiv.org/abs/1710.01073). Prior; deciding prior for M05 (18 degraded resolutions, AAM features with HMMs, two talkers). Not cited by the target. [wiki: doi-10.1109-icip.2014.7025274](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icip.2014.7025274/article.md) [wiki: arxiv-1710.01073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01073/article.md)
9. <a id="ref-9"></a>Ephrat, A., Peleg, S. “Vid2speech: Speech Reconstruction from Silent Video.” *arXiv preprint*, 2017. arXiv:[1701.00495](https://arxiv.org/abs/1701.00495). Prior; cross-task prior for M05 (CNN with face against mouth input, video-to-speech, one GRID speaker). Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vid2speech-speech-reconstruction-from-silent-video) [wiki: arxiv-1701.00495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.00495/article.md)
10. <a id="ref-10"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356–363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Later; extends the region comparison to the whole face and extraoral regions with deep front ends. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
11. <a id="ref-11"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *arXiv preprint*, 2024. arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; LRW result averaged over three seeds with spread. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
