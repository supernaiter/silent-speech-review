# Exploring ROI size in deep learning based lipreading

Alexandros Koumparoulis, Gerasimos Potamianos, Youssef Mroueh, Steven J. Rennie. Proc. AVSP 2017, pp. 64–69, 2017. doi: [10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | IBM studio digit video | Recorded speech video |  | ● Standard (Unchanged; corpus from the group's earlier work.) |
| M02 Teacher signal | CTC phoneme targets | Text-derived labels |  | ● Standard (Unchanged; phoneme error is optimised, not WER.) |
| M03 Train / calibrate | Corpus training; landmark CNN | Training on the target corpus |  | ● Standard (Unchanged; scope of normalisation statistics not stated.) |
| M04 Use-time act | Voiced digits, video only | Voiced speech video |  | ● Standard (Unchanged.) |
| M05 Sensing | +40/+80/+120 px or lower half face; 16-90 px | Mouth or lip RoI (mentions), of 178 prior | 147 of 178 | ● Standard (Coverage and resolution compared before; one corpus, no spread reported.) |
| M06 Decoding | CNN + residual BLSTM, CTC | CNN-LSTM end to end |  | ● Standard (Unchanged; authors concede the decoder does not scale (Sec. 3.3).) |
| M07 Runtime aids | 11-word phoneme tree, no LM | Closed lexicon |  | ● Standard (Unchanged.) |
| M08 Output | Digit word strings | Word strings |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus labels |  | ● Standard (Unchanged.) |
| M12 Evaluation | Multi-speaker, no held-out set, no spread | SI named (mentions), of 178 prior | 74 of 178 | ● Standard (Multi-speaker only; no selection set described.) |
| M13 Hardware & limits | Studio camera, offline | Offline benchmark |  | – Not applicable (Offline study.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the region of interest (M05), sweeping coverage and resolution for a CNN-LSTM; the authors credit their HMM-era ROI work [[2]](#ref-2), [[3]](#ref-3) (§1) and confine the gap to deep learning. This is standard: coverage [[4]](#ref-4), [[5]](#ref-5) and CNN input resolution [[6]](#ref-6) had been compared, and the grid rests on one corpus and split, with no spread reported. The headline 27% gain over the lower half face crosses resolutions; at matched 90×90 it is 15% (inference). Within each row, 5 of 7 gaps between rank-adjacent coverages fall below a roughly 0.5-point sampling threshold scaled from the group's significance figure [[3]](#ref-3) (inference). The evaluation (M12) is standard multi-speaker testing with no selection set described, although the corpus has a speaker-independent partition [[7]](#ref-7).

## Against the field, component by component

### M05 Sensors: ROI coverage and input resolution

**Usual approach:** a mouth or lip RoI, named by 147 of 178 prior decoders (pattern match, mention count, Appendix); the group's HMM front end on this corpus used a 64×64 mouth ROI that may include cheeks and jaw [[3]](#ref-3).

**State of the art:** on this corpus (11 words, multi-speaker split, no LM) 5.07% WER remains the best visual-only figure; 0 of 44 studies naming connected digits (mention count, all periods) report a later one (Appendix). For coverage, the best [later] evidence: LRS3 (2022, 433 h, same targets): face 34.6% WER against 40.3% for the lip RoI after AV-HuBERT pretraining, 57.1% against 57.8% from scratch [[8]](#ref-8).

Two prior HMM studies compared coverage, both favouring the mouth: whole-face AAM against mouth DCT features in noisy-audio lattice rescoring (64.00% against 58.14% WER, feature type confounded) [[4]](#ref-4); full-face against mouth-only AAMs [[5]](#ref-5). Three prior studies compared resolution (Appendix): with HMMs, down to about four pixels of lip height [[9]](#ref-9); with a CNN, mean phoneme rate rose from 43.15% to 47.91% from 16×16 to 64×64 mouth crops, the word-level effect "not prominent" [[6]](#ref-6). The paper omits [[9]](#ref-9) and cites [[6]](#ref-6) only as a CNN lipreader (§1), so "little or no attention" (Abstract) holds for coverage inside a CNN recognizer (0 of 178 prior decoders, Appendix), not for resolution; CNN video-to-speech had favoured the face [[10]](#ref-10).

The authors explain the +120px 90×90 advantage as focus on central parts at the best +80px scale (§4.2). At 90×90, +120px is best and LHF worst by 1.46 points at similar width ratios (2.12, 2.18; §2.2), a placement-and-height contrast from one cell pair, not a settled ranking (inference). Resolution agrees in direction with [[6]](#ref-6) at phoneme level: +80px rises from 5.072% at 60×60 to 8.702% at 16×16, 72% relative (inference), though cells of 32 px or less change pooling (§3.1), only 90×90 and 60×60 are inner crops (§2.2), and 60×60, called optimal, beats 90×90 (5.913%; §4.2). [Concurrent] work adds none (Appendix); [later] work added whole-face and extraoral inputs [[11]](#ref-11). Verdict: standard; coverage inside a CNN is new but shown once, unrepeated.

### M12 Evaluation: test partition and spread

**Usual approach:** speaker-independent testing named by 74 of 178 prior decoders, speaker-dependent by 55 (pattern match, mention counts, Appendix); on this corpus the earlier study reports SI, multi-speaker and adapted WER (37.3%, 29.5%, 17.6%), with a check set for fusion weights [[7]](#ref-7). The paper keeps only multi-speaker testing, a 77.4/22.6% split without held-out set (§4.1); test speakers are seen by the earlier definition (inference).

**State of the art:** [later] lipreading reports seed spread: LRW (500 words, no word boundaries) top-1 accuracy 93.2 ± 0.1% over three seeds (2024) [[12]](#ref-12).

No selection set is described (§4.1–4.2), so the reported best cell is the best test cell. On this corpus, a 1.6-point WER difference was significant at the 5% level for 623 test utterances [[3]](#ref-3). Scaled from its best WERs near 30% to about 1,514 test utterances near 6%, that threshold is roughly 0.5 points, before training-run variance (inference). Thus +120px over +80px at 90×90 (0.41) and the 48×48 spread (0.38) are not separable; +80px over +40px at 60×60 (0.80) and the LHF gap are (inference). "Significantly" (§4.2) rests on no test. Verdict: standard: fewer than half of prior decoders name SI testing (74 of 178) or spread (56).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | IBM studio digit video | Recorded speech video | – | standard |
| M02 Training-only supervision | CTC phoneme targets | Text-derived labels | – | standard |
| M03 Training and adaptation | Corpus training; landmark CNN | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced digits, video only | Voiced speech video | – | standard |
| M05 Sensors | +40/+80/+120 px or lower half face; 16-90 px | Mouth or lip RoI (mentions), of 178 prior (pattern match 147) | [[8]](#ref-8) (2022): LRS3 34.6% vs 40.3% | standard |
| M06 Processing and decoding | CNN + residual BLSTM, CTC | CNN-LSTM end to end | – | standard |
| M07 Lexicon and LM | 11-word phoneme tree, no LM | Closed lexicon | – | standard |
| M08 Output | Digit word strings | Word strings | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus labels | – | standard |
| M12 Evaluation | Multi-speaker, no held-out set, no spread | SI named (mentions), of 178 prior (pattern match 74) | [[12]](#ref-12) (2024): LRW 93.2 ± 0.1%, 3 seeds | standard |
| M13 Device and cost | Studio camera, offline | Offline benchmark | – | not applicable |

## Where the claims outrun the evidence

- "27% relative error reduction compared to employing the entire lower face" (Abstract): LHF was run only at 90×90 (Table 3); at matched 90×90, +80px is 15% and +120px 21% lower (inference), so part of the 27% is resolution.
- "Large part of the lower face" (Abstract) rests on one 60×60 cell; at 48×48 the narrowest ROI wins (Table 3).
- The 29.5% GMM-HMM comparison (§4.2) uses another study's test split [[7]](#ref-7); not controlled.
- "Very accurate" landmarks (§1): mouth-box F-score 0.838 on a frame-level split (§4.1–4.2).

## What the field needs next

- M05: coverage by resolution on a speaker-independent benchmark, three or more seeds, coverage scaled to mouth width (§2.2).
- M05: one fixed network across resolutions, locating where word error rises against the four-pixel threshold [[9]](#ref-9).
- M12: the corpus's speaker-independent partition and check set [[7]](#ref-7), with significance tests.

## Questions for the authors

- Are any test speakers unseen in training, and how were utterances assigned to the split?
- How many test utterances were scored, and how many training runs per cell?
- Which data chose the best cell and the stopping point, and were pixel statistics fitted on training data only?
- Was LHF run at 60×60 and 48×48, and are cells below 60×60 cropped?

## Appendix: literature search

Population (both topics): decoders with camera input and lip reading, VSR or AVSR as task or title, plus decoders whose records lack those terms (a wider filter than the published RoI-selection review, hence 178 before 2017-02 against 172 before 2019-09); perception, neuroimaging, synthesis, enhancement, separation, corpora without decoders and reviews removed; versions merged; every prior decoder of the published RoI-selection population dated before 2017-02 included. 178 prior (first public before 2017-02), 20 [concurrent] (2017-02 to 2018-02), 667 [later], 3 date unresolved; target first public 2017-08.

- M05 / visual-speech-roi-selection (published topic reused, counts appended). Inclusion rule: decoders classified by the facial region fed to the front end (mouth or lip RoI, lower face with jaw or cheeks, whole face), by whether they compare region coverage, and by whether they compare input resolution of one region; full-face tracking followed by a mouth crop counts as a mouth RoI; one input size throughout, or DCT block sizes over one window, is not a resolution comparison; mentions are not designs. Counts: slot-filled 7329 unique; pattern match 1108 unique (published usual design: mouth or lip RoI, 133 of 172 at the 2019-09 cutoff). Dated against 2017-08: mouth or lip RoI named by 147 of 178 prior (pattern match, mention count), 17 of 20 [concurrent], 438 of 667 [later]. Whole face named by 29 prior, fed to the decoder by 3, including [[5]](#ref-5), [[4]](#ref-4); lower-face RoI with jaw or cheeks 3, including [[3]](#ref-3); region-coverage comparison 2 [[4]](#ref-4), [[5]](#ref-5), 0 with a CNN front end; input-resolution comparison 3 (designs classified from 12 pattern matches), 1 with a CNN [[6]](#ref-6), plus [[9]](#ref-9) and a pixel-averaging block study; a DCT-block comparison over one window is not counted. Same-group ROI prior cited by the target (§1), design not classified: [[2]](#ref-2). Cross-task prior outside the population: CNN video-to-speech with face against mouth input [[10]](#ref-10). [Concurrent]: 0 new coverage or resolution designs. [Later]: 28 coverage and 29 resolution mentions, including [[11]](#ref-11) and [[8]](#ref-8). Same corpus (described in [[7]](#ref-7)): 0 of 44 studies naming connected digits (mention count, all periods) report a later result on it. Read in full: [[6]](#ref-6), [[9]](#ref-9), [[5]](#ref-5), [[4]](#ref-4), [[10]](#ref-10), [[8]](#ref-8). Known-item recall 1.0 (published).
- M12 / lipreading-speaker-dependence-protocol (published topic reused, counts appended). Inclusion rule: the same population classified by the evaluation partition named (speaker-independent, speaker-dependent, multi-speaker), by spread or significance reporting, and by a named held-out validation, development or check set; mentions count (upper bound). Counts: slot-filled 6960 unique; pattern match 975 unique (published). Dated against 2017-08 over the 178 prior: speaker-independent named 74, speaker-dependent 55, multi-speaker 37, spread or significance 56, held-out set 22 (mention counts); [concurrent] 20: speaker-independent 9, spread 10; [later] 667: speaker-independent 217, spread 231. Read in full: [[7]](#ref-7), [[3]](#ref-3), [[12]](#ref-12). Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Koumparoulis, A., Potamianos, G., Mroueh, Y., Rennie, S. J. “Exploring ROI size in deep learning based lipreading.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 64–69. doi:[10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13). Target. [wiki: isca-koumparoulis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis17_avsp/article.md)
2. <a id="ref-2"></a>Potamianos, G., Neti, C. “Improved ROI and within frame discriminant features for lipreading.” *Proc. IEEE International Conference on Image Processing (ICIP 2001)*, 2001, vol. 3, 250–253. doi:[10.1109/ICIP.2001.958098](https://doi.org/10.1109/ICIP.2001.958098). Prior; same group; cited by the target as [28] in Sec. 1 for ROI effects with HMMs; its design is not classified here and it is outside the coverage count.
3. <a id="ref-3"></a>Potamianos, G., Scanlon, P. “Exploiting lower face symmetry in appearance-based automatic speechreading.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005, 79–84. <https://www.isca-archive.org/avsp_2005/potamianos05_avsp.html> Prior; same group and same studio corpus; 64x64 ROI with cheeks and jaw; significance threshold for its test set. Cited by the target as [29]. [wiki: isca-potamianos05-sym](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05-sym/article.md) [wiki: isca-potamianos05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05_avsp/article.md)
4. <a id="ref-4"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; deciding prior for M05 (whole-face AAM features against mouth DCT features, face worse). Same senior author as the target. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
5. <a id="ref-5"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; deciding prior for M05 (full-face against mouth-only AAM features, mouth better). [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
6. <a id="ref-6"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42(4), 722–737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Prior; deciding prior for M05 (CNN input resolution 16x16 to 64x64 on mouth crops). Cited by the target as a CNN lipreader only. Published online 2014-12-20. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C. “Audio-visual speech recognition in challenging environments.” *Proc. Eurospeech 2003*, 2003, 1293–1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; same group; corpus description and the 29.5% multi-speaker WER the target cites as [30]. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
8. <a id="ref-8"></a>Zhang, J., Wan, G., Pan, J. “Is Lip Region-of-Interest Sufficient for Lipreading?.” *arXiv preprint*, 2022. arXiv:[2205.14295](https://arxiv.org/abs/2205.14295). Later; face versus lip RoI with and without self-supervised pretraining on LRS3. [later] [wiki: arxiv-2205.14295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.14295/article.md)
9. <a id="ref-9"></a>Bear, H. L., Harvey, R., Theobald, B., Lan, Y. “Resolution limits on visual speech recognition.” *2014 IEEE International Conference on Image Processing (ICIP)*, 2014, 1371–1375. doi:[10.1109/ICIP.2014.7025274](https://doi.org/10.1109/ICIP.2014.7025274). arXiv:[1710.01073](https://arxiv.org/abs/1710.01073). Prior; deciding prior for M05 (18 degraded resolutions, AAM features with HMMs, two talkers). Not cited by the target. [wiki: doi-10.1109-icip.2014.7025274](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icip.2014.7025274/article.md) [wiki: arxiv-1710.01073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01073/article.md)
10. <a id="ref-10"></a>Ephrat, A., Peleg, S. “Vid2speech: Speech Reconstruction from Silent Video.” *arXiv preprint*, 2017. arXiv:[1701.00495](https://arxiv.org/abs/1701.00495). Prior; cross-task prior for M05 (CNN with face against mouth input, video-to-speech, one GRID speaker). Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vid2speech-speech-reconstruction-from-silent-video) [wiki: arxiv-1701.00495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.00495/article.md)
11. <a id="ref-11"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356–363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Later; extends the region comparison to the whole face and extraoral regions with deep front ends. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
12. <a id="ref-12"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *arXiv preprint*, 2024. arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; LRW result averaged over three seeds with spread. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)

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
- [`components/M05/visual-speech-roi-selection.csv`](../../components/M05/visual-speech-roi-selection.csv): M05 topic "visual-speech-roi-selection", every candidate paper with its decision (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM (M06), which became the field default, and per-step training (M03) are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units (M08) and DNN-HMM (M06) are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features (M06) are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.
- [Generating Intelligible Audio Speech From Visual Speech](../generating-intelligible-audio-speech-from-visual-speech/) (2017). Codebook classification (M06) and training-mean excitation (M08) are standard; the controlled gain over windowed regression is 7.2 points, untested, on two speaker-dependent GRID speakers.
- [Improved Speech Reconstruction from Silent Video](../improved-speech-reconstruction-from-silent-video/) (2017). Optical-flow tower (M05) and mel-to-linear post-net (M06) are standard: no flow gain in Table 5; trails Le Cornu on S3; no listener test (M12); Lip2Wav's re-run: 27.83% vs 14.08% WER.
- [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../improving-speaker-independent-lipreading-with-domain-adversarial-training/) (2017). Adversarial speaker removal (M03) is ahead for non-acoustic decoders and repeats over 10 speakers; the 40% headline is a development figure, multi-speaker 15-20 s gains are not significant.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
