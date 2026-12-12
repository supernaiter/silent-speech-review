# Multistream Articulatory Feature-Based Models for Visual Speech Recognition

Kate Saenko, Karen Livescu, James Glass, Trevor Darrell. IEEE Transactions on Pattern Analysis and Machine Intelligence 31(9):1700-1707, 2009 (online December 2008). doi:[10.1109/TPAMI.2008.303](https://doi.org/10.1109/TPAMI.2008.303)

## Verdict

The headline results, a mean correct-word rank of 135.8 against 232.6 for viseme classifiers over 1,793 words for one hand-labelled AVTIMIT speaker and 79% against 69% for a PCA-feature HMM on 20 phrases from two speakers [[1]](#ref-1), are on in-house tasks whose only earlier numbers are the authors' own 2005 versions, not restated (Table 2, footnote 4) [[2]](#ref-2): no shared measure then or today, as the [later] LRW benchmark (93.2% top-1, 500 words [[3]](#ref-3)) is a different task. The changed component, feature classifiers driving feature streams allowed to drift out of step (M06), is standard: 63 of 69 classified earlier lip-reading decoders use no feature intermediate, and five of the six that do are by the same authors (Appendix), including the 2005 papers it unifies [[4]](#ref-4), and the independent one already decoded loosely synchronized visual feature streams [[5]](#ref-5). The large single-speaker gain needs hand-labelled frames: with labels from audio forced alignment the synchronous feature model ties the viseme model, 232.7 against 232.8 (Table 2). Over eight speakers the gain, 123.3 to 119.0, is not significant; significance (64.6 to 52.1, p 0.02) appears only for the five speakers kept by classifier accuracy above 50% (Sec. 5.2.2), so the claim of better results "on both tasks" (Sec. 6) is not established for the word task.

## Against the field, component by component

### M06 Processing and decoding: articulatory-feature streams instead of viseme states

**Usual approach:** Of 69 classified lip-reading and audio-visual decoders first public before mid-2008, 63 decode viseme, phone or word units with no articulatory-feature intermediate (Appendix), for example word HMMs with "between 3 and 9 independent states" per stream [[6]](#ref-6); the paper's baseline is the conventional viseme HMM of its ref. 10 (Sec. 5). The departure: lip opening, rounding, labiodental closure and teeth position each get a hidden state sequence fed by SVM outputs, with up to one state of drift (Secs. 3, 5.1.2).

**State of the art:** Visual word recognition now uses end-to-end networks with no feature units: a [later] 2024 model reaches 93.2% top-1 on 500 LRW words, speaker-independent, mean of three runs [[3]](#ref-3); vocabulary, speakers and training data differ, so the gap has no number.

The design was not new in December 2008: the authors report preliminary versions in 2005 [[2]](#ref-2), [[4]](#ref-4) (Sec. 1), their 2004 paper set frame-level feature classifiers against viseme classifiers [[7]](#ref-7), and Gan et al. trained per-feature recognizers, two on video, whose output is "a sequence of loosely synchronized hidden words" [[5]](#ref-5). The authors' claim (Sec. 2.1) to be "the first to develop multistream DBNs for visual-only data streams" rests on their own 2005 work (Appendix). New here are a whole-word feature model, a teeth feature and the observation-model comparison.

With manual labels the synchronous feature model cuts the mean rank by 42%<!--calc-->; with canonic labels it changes nothing (p 0.5) and the drifting model reaches 200.1 against 232.8, p 0.1 (Table 2); across eight speakers it is about 3.5%<!--calc-->, and 19% on the five selected speakers<!--calc-->. On phrases the whole-word feature models beat matched viseme baselines, 64 against 52 with three features and 78 against 58 with four (Table 3); a test fold holds 40 recordings, so one recording is 2.5 points<!--calc-->. Drift is not significant on either task (Secs. 5.1.2, 5.3.3). Verdict: standard; the lineage is the authors' own, and the large gains need hand labels or a selected speaker subset.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read sentences and phrases on video | Read speech on video | – | standard |
| M02 Training-only supervision | Feature labels from audio alignment, or manual | Labels from transcripts and alignment | – | standard |
| M03 Training and adaptation | Speaker-dependent; settings by cross-validation on training data | Speaker-dependent training | – | standard |
| M04 Use-time action | Voiced read speech; video only at test | Voiced speech | – | standard |
| M05 Sensors | Grayscale frontal mouth video | Frontal mouth video | – | standard |
| M06 Processing and decoding | SVM feature classifiers feeding a multistream DBN with drift | No feature intermediate, of 69 earlier decoders (63) | LRW 500 words, 93.2% top-1 [[3]](#ref-3); different task | standard |
| M07 Lexicon and LM | 1,793-word dictionary or 20 phrases; no language model | Closed vocabulary | – | standard |
| M08 Output | Word rank; phrase identity | Word or phrase label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Transcripts, audio alignment, hand feature labels | Transcripts, alignment | – | standard |
| M12 Evaluation | Mean rank with paired t-tests; phrase accuracy over three folds | Accuracy on a held-out split | – | standard |
| M13 Device and cost | Offline; lip detection initialized manually | Not reported | – | not reported |

## Where the claims outrun the evidence

- Table 2 contradicts "using feature classifiers always improves the word ranks" (Sec. 5.1.2): the canonic synchronous rows give 232.7 against 232.8.
- The five speakers behind the one significant multi-speaker result are kept by classifier accuracy that Fig. 7 reports after the even/odd train/test split (Sec. 5.2.1); on the other three, feature classifiers are worse, 210.5 against 218.4 (Sec. 5.2.2).
- The 4-feature model's 78% over the 69% PCA baseline (Table 3) sets SVMs on 100 PCA coefficients with extra hand-labelled frames (Secs. 4, 5.3.1) against an HMM on 5 coefficients without frame labels (Sec. 5.3.3), with no significance test; the 3-feature model stays below it, 64 against 69.
- The text gives the viseme dictionary baseline as 30% (Sec. 5.3.3); Table 3 shows 31.
- The authors themselves note that drift may not help because labels come from "inherently synchronous phoneme labels" (Sec. 5.2.2).

## What the field needs next

- M06: feature-stream and viseme decoders trained from the same labels on a shared multi-speaker benchmark, reported for all speakers.
- M02: the authors' proposed iterative retranscription (Sec. 5.1.2), tested on whether refined automatic labels close the gap between 232.7 and 135.8.
- M12: speaker or data selection fixed on held-out data before any test-set scoring.

## Questions for the authors

- Did the per-speaker accuracies behind the 50% cut (Sec. 5.2.2) come from the odd-numbered test utterances?
- How many word tokens are scored for speaker 03 (Table 2) and for the eight speakers (Sec. 5.2.2)?
- What are the per-fold accuracies on the phrase task, and is the 78 or 79 against 69 difference significant?
- Is the viseme dictionary baseline 30% or 31%?

## Appendix: literature search

- Topic M06 articulatory-intermediate (topic table, append-only under this review's keys). Inclusion rule: lip-reading, visual and audio-visual speech recognition decoders with mouth or face video and a recognition result, one filtered population (the record names optical-camera input and a lip-reading, visual or audio-visual speech recognition term, or the title names one), every decoder the target cites added, the topic's earlier candidates from other signals screened, versions merged by real title, perception, neuroimaging, synthesis, enhancement, tracking-only, corpus and toolbox papers excluded, target excluded; dated against 2008-12: prior before 2008-06, [concurrent] 2008-06 to 2009-06, [later] after 2009-06, listed but not counted. Each prior decoder is labelled for an articulatory-feature intermediate between the visual signal and the word decision and for drift between feature streams.
- Counts: processing slot filled in 7,345 unique studies (slot-filled); the topic keyword matches 12 unique studies (pattern match); 2,125 candidates given an include or exclude decision.
- Prior population 73: 62 in the collection and 11 known only from the target's reference list. Classified 69 (confirmed, per-study labels): no articulatory-feature intermediate 63; articulatory-feature intermediate 6, of which 5 are by the target's authors (refs. 12, 21, 34, 35, 36 of the target) and 1 is independent [[5]](#ref-5); drift between feature streams in 3 (the two 2005 papers and Gan et al.). Unclassified 4: cited audio-visual recognizers whose units the target does not describe (its refs. 11, 13, 25, 28).
- Main-text keyword matches for articulatory-feature terms among the 62 prior decoders in the collection: 3, of which 1 has the design (Gan et al.); the other two cite the target group or use consonant place groups as classes.
- Deciding prior read: [[5]](#ref-5); usual-approach example: [[6]](#ref-6); later work read for the state of the art: [[3]](#ref-3). The target's 2004 and 2005 papers are absent from the collection and labelled from the target's Secs. 1 and 6.
- Known-item recall 0.0: the one cited decoder held by the collection (Krone et al. 1997, target ref. 18) is recorded with microphone input only and was added by citation tracking.

## References

Numbered by first citation. BibTeX in the same order and keys: [multistream-articulatory-feature-based-models-for-visual-speech-recognition.bib](multistream-articulatory-feature-based-models-for-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Saenko, K., Livescu, K., Glass, J., Darrell, T. “Multistream Articulatory Feature-Based Models for Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2009, 31(9), 1700–1707. doi:[10.1109/TPAMI.2008.303](https://doi.org/10.1109/TPAMI.2008.303). Target. [wiki: rs-19574628-saenko](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-19574628-saenko/article.md)
2. <a id="ref-2"></a>Saenko, K., Livescu, K., Glass, J., Darrell, T. “Production Domain Modeling of Pronunciation for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 2005)*, 2005, v/473–v/476. doi:[10.1109/ICASSP.2005.1416343](https://doi.org/10.1109/ICASSP.2005.1416343). Prior; same group; target ref. 35.
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; LRW word-level state of the art. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
4. <a id="ref-4"></a>Saenko, K., Livescu, K., Siracusa, M., Wilson, K., Glass, J., Darrell, T. “Visual Speech Recognition with Loosely Synchronized Feature Streams.” *Tenth IEEE International Conference on Computer Vision (ICCV 2005)*, 2005, 1424–1431. doi:[10.1109/ICCV.2005.251](https://doi.org/10.1109/ICCV.2005.251). Prior; same group; target ref. 36.
5. <a id="ref-5"></a>Gan, T., Menzel, W., Yang, S. “An Audio-Visual Speech Recognition Framework Based on Articulatory Features.” *Auditory-Visual Speech Processing (AVSP 2007), Hilvarenbeek*, 2007. <https://www.isca-archive.org/avsp_2007/gan07_avsp.html> Prior; visual articulatory-feature recognizers, loosely synchronized. [wiki: isca-gan07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gan07_avsp/article.md) [wiki: isca-gan07-af](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gan07-af/article.md) [wiki: isca-gan07-afavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gan07-afavsr/article.md)
6. <a id="ref-6"></a>Dupont, S., Luettin, J. “Using the Multi-Stream Approach for Continuous Audio-Visual Speech Recognition: Experiments on the M2VTS Database.” *International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; typical word HMMs with separate audio and video streams. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
7. <a id="ref-7"></a>Saenko, K., Darrell, T., Glass, J. “Articulatory Features for Robust Visual Speech Recognition.” *Proceedings of the 6th International Conference on Multimodal Interfaces (ICMI 2004)*, 2004, 152–158. doi:[10.1145/1027933.1027960](https://doi.org/10.1145/1027933.1027960). Prior; same group; target ref. 34.
