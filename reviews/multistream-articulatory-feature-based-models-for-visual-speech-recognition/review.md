# Multistream Articulatory Feature-Based Models for Visual Speech Recognition

Kate Saenko, Karen Livescu, James Glass, Trevor Darrell. IEEE Transactions on Pattern Analysis and Machine Intelligence 31(9):1700-1707, 2009 (online December 2008). doi:[10.1109/TPAMI.2008.303](https://doi.org/10.1109/TPAMI.2008.303)

## Verdict

The paper improves on the authors' own 2005 figures for the same data and split, the only earlier results on either task: mean correct-word rank 125.6 against 149.4 for one hand-labelled AVTIMIT speaker (70 test words, 1,793-word vocabulary) [[1]](#ref-1), [[2]](#ref-2), and 79% against 65.8% on the same 20 phrases from two speakers [[3]](#ref-3); the [later] LRW benchmark (93.2% top-1, 500 words [[4]](#ref-4)) is a different task. The changed component, feature classifiers driving feature streams allowed to drift out of step (M06), is standard: 63 of 68 classified earlier lip-reading decoders use no feature intermediate, four of the five that do are by the same authors (Appendix), and the 2005 papers already had the multistream feature decoder, whole-word models and the observation-model comparison, while the independent system decoded loosely synchronized visual feature streams [[5]](#ref-5). The gains over 2005 come from a teeth feature (64% to 78%) and retrained classifiers (149.4 to 125.6), on one or two speakers with no significance test for either step. The claim of better results "on both tasks" (Sec. 6) holds on the word task only with hand labels for one speaker or for the five speakers kept by classifier accuracy (Sec. 5.2.2).

## Against the field, component by component

### M06 Processing and decoding: articulatory-feature streams instead of viseme states

**Usual approach:** Of 68 classified lip-reading and audio-visual decoders first public before mid-2008, 63 decode viseme, phone or word units with no articulatory-feature intermediate (Appendix), such as word HMMs with "between 3 and 9 independent states" [[6]](#ref-6); the paper's baseline is the conventional viseme HMM of its ref. 10 (Sec. 5). The departure: lip opening, rounding, labiodental closure and teeth position each get a hidden state sequence fed by SVM outputs, with up to one state of drift (Secs. 3, 5.1.2).

**State of the art:** Visual word recognition now uses end-to-end networks with no feature units: a [later] 2024 model reaches 93.2% top-1 on 500 LRW words, speaker-independent, mean of three runs [[4]](#ref-4); vocabulary, speakers and data differ, so the gap has no number.

The design was in place by 2005. The ICASSP paper ran the multistream feature model with SVM soft evidence on the same speaker and 70-word test set (Table 2) [[2]](#ref-2); the ICCV paper added whole-word feature models with Gaussians over SVM scores and compared them with soft-evidence and dictionary models on the same phrases (Sec. 4.4) [[3]](#ref-3). The 3-feature columns of Table 3 (31, 34, 43, 52, 64, 66) are its Table 6 averages rounded (30.8, 34.2, 43.3, 51.6, 64.1, 65.8). New here are the teeth feature (78% and 79%), the 8-viseme and PCA baselines, the multi-speaker word experiment (Sec. 5.2) and retrained word-task classifiers. Gan et al. output "a sequence of loosely synchronized hidden words" from per-feature recognizers, two on video [[5]](#ref-5).

With manual labels the synchronous feature model cuts the mean rank by 42%<!--calc-->; across eight speakers with canonic labels the cut is about 3.5%<!--calc-->, and 19% on the five selected speakers<!--calc-->. A phrase test fold holds 40 recordings, so one recording is 2.5 points<!--calc-->. Verdict: standard. The best figures on these tasks beat only the authors' 2005 numbers, through a teeth feature and retrained classifiers shown once on one or two speakers without a test; the design is their 2005 work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences and phrases on video | Read speech on video | – | standard |
| M02 Training-only supervision | Feature labels from audio alignment, or manual | Labels from transcripts and alignment | – | standard |
| M03 Training and adaptation | Speaker-dependent; settings by cross-validation on training data | Speaker-dependent training | – | standard |
| M04 Use-time action | Voiced read speech; video only at test | Voiced speech | – | standard |
| M05 Sensors | Grayscale frontal mouth video | Frontal mouth video | – | standard |
| M06 Processing and decoding | SVM feature classifiers feeding a multistream DBN with drift | No feature intermediate, of 68 earlier decoders (63) | – | standard |
| M07 Lexicon and LM | 1,793-word dictionary or 20 phrases; no language model | Closed vocabulary | – | standard |
| M08 Output | Word rank; phrase identity | Word or phrase label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Transcripts, audio alignment, hand feature labels | Transcripts, alignment | – | standard |
| M12 Evaluation | Mean rank with paired t-tests; phrase accuracy over three folds | Accuracy on a held-out split | – | standard |
| M13 Device and cost | Offline; lip detection initialized manually | Not reported | – | not reported |

## Where the claims outrun the evidence

- In Table 2 the claim that feature classifiers "always" improve the ranks (Sec. 5.1.2) rests, for the canonic synchronous row, on 232.7 against 232.8 with p 0.5, and on the three poorly classified speakers feature classifiers are worse, 210.5 against 218.4 (Sec. 5.2.2).
- The retrained classifiers removed the canonic-label gain of 2005, 216.9 against 281.6 with p .03 [[2]](#ref-2), unmentioned in footnote 4.
- Of ten speakers, two are dropped for near-chance classifiers (Sec. 5.2.1); over the other eight the authors report the gain, 123.3 to 119.0, as not significant, and the significant five-speaker result uses classifier accuracies that Fig. 7 reports after the even/odd train/test split (Secs. 5.2.1-5.2.2).
- The 4-feature model's 78% over the 69% PCA baseline (Table 3) sets SVMs on 100 PCA coefficients with extra hand-labelled frames (Secs. 4, 5.3.1) against an HMM on 5 coefficients without frame labels (Sec. 5.3.3), with no significance test; the 3-feature model stays below it, 64 against 69.
- In 2005 the viseme baseline beat both 3-feature whole-word models on the fold trained on faster speech and tested on slow speech, 27 against 25 and 24 of 40, as the authors noted then (Table 6) [[3]](#ref-3); Table 3 reports only averages.
- The authors note that drift may not help with labels from "inherently synchronous phoneme labels" (Sec. 5.2.2).

## What the field needs next

- M06: feature-stream and viseme decoders trained from the same labels on a shared multi-speaker benchmark.
- M02: the authors' proposed iterative retranscription (Sec. 5.1.2), tested on whether refined automatic labels close the gap between 232.7 and 135.8.
- M12: speaker or data selection fixed on held-out data before any test-set scoring.

## Questions for the authors

- Did the per-speaker accuracies behind the 50% cut (Sec. 5.2.2) come from the odd-numbered test utterances?
- How many word tokens are scored for the eight speakers (Sec. 5.2.2)?
- What are the per-fold accuracies of the 4-feature models, and are 78% against 64% and 79% against 69% significant?

## Appendix: literature search

- Topic M06 articulatory-intermediate (topic table, append-only under this review's keys). Inclusion rule: lip-reading, visual and audio-visual speech recognition decoders with mouth or face video and a recognition result, one filtered population (the record names optical-camera input and a lip-reading, visual or audio-visual speech recognition term, or the title names one), every decoder the target cites added, the topic's earlier candidates from other signals screened, versions merged by real title, perception, neuroimaging, synthesis, enhancement, tracking-only, corpus and toolbox papers excluded, target excluded; dated against 2008-12: prior before 2008-06, [concurrent] 2008-06 to 2009-06, [later] after 2009-06, listed but not counted. Each prior decoder is labelled for an articulatory-feature intermediate between the visual signal and the word decision and for drift between feature streams.
- Counts: processing slot filled in 7,345 unique studies (slot-filled); the topic keyword matches 12 unique studies (pattern match); 2,125 candidates given an include or exclude decision.
- Prior population 72: 62 in the collection and 10 known only from the target's reference list (its ref. 34, frame classification without a recognition result, excluded). Classified 68 (confirmed, per-study labels): no articulatory-feature intermediate 63; articulatory-feature intermediate 5, of which 4 are by the target's authors (refs. 12, 21, 35, 36 of the target) and 1 is independent [[5]](#ref-5); drift between feature streams in 3 (the two 2005 papers and Gan et al.). Unclassified 4: cited audio-visual recognizers whose units the target does not describe (its refs. 11, 13, 25, 28).
- Main-text keyword matches for articulatory-feature terms among the 62 prior decoders in the collection: 3, of which 1 has the design (Gan et al.); the other two cite the target group or use consonant place groups as classes.
- Deciding priors read: [[5]](#ref-5), [[2]](#ref-2) and [[3]](#ref-3) (the last two from open author copies; same speaker, split and test set, and same phrases and speakers, as the target); usual-approach example: [[6]](#ref-6); later work read for the state of the art: [[4]](#ref-4). The target's refs. 12 and 21 are labelled from its Sec. 6.
- Known-item recall 0.0: the one cited decoder held by the collection (Krone et al. 1997, target ref. 18) is recorded with microphone input only and was added by citation tracking.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Saenko, K., Livescu, K., Glass, J., Darrell, T. “Multistream Articulatory Feature-Based Models for Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2009, 31(9), 1700–1707. doi:[10.1109/TPAMI.2008.303](https://doi.org/10.1109/TPAMI.2008.303). Target. [wiki: rs-19574628-saenko](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-19574628-saenko/article.md)
2. <a id="ref-2"></a>Saenko, K., Livescu, K., Glass, J., Darrell, T. “Production Domain Modeling of Pronunciation for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 2005)*, 2005, v/473–v/476. doi:[10.1109/ICASSP.2005.1416343](https://doi.org/10.1109/ICASSP.2005.1416343). Prior; same group; target ref. 35.
3. <a id="ref-3"></a>Saenko, K., Livescu, K., Siracusa, M., Wilson, K., Glass, J., Darrell, T. “Visual Speech Recognition with Loosely Synchronized Feature Streams.” *Tenth IEEE International Conference on Computer Vision (ICCV 2005)*, 2005, 1424–1431. doi:[10.1109/ICCV.2005.251](https://doi.org/10.1109/ICCV.2005.251). Prior; same group; target ref. 36.
4. <a id="ref-4"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; LRW word-level state of the art. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
5. <a id="ref-5"></a>Gan, T., Menzel, W., Yang, S. “An Audio-Visual Speech Recognition Framework Based on Articulatory Features.” *Auditory-Visual Speech Processing (AVSP 2007), Hilvarenbeek*, 2007. <https://www.isca-archive.org/avsp_2007/gan07_avsp.html> Prior; visual articulatory-feature recognizers, loosely synchronized. [wiki: isca-gan07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gan07_avsp/article.md) [wiki: isca-gan07-af](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gan07-af/article.md) [wiki: isca-gan07-afavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gan07-afavsr/article.md)
6. <a id="ref-6"></a>Dupont, S., Luettin, J. “Using the Multi-Stream Approach for Continuous Audio-Visual Speech Recognition: Experiments on the M2VTS Database.” *International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; typical word HMMs with separate audio and video streams. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
