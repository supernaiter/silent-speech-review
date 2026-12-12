# Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition

Pingchuan Ma, Stavros Petridis, Maja Pantic. Interspeech 2019. [doi:10.21437/Interspeech.2019-2726](https://doi.org/10.21437/Interspeech.2019-2726) · [arXiv:1906.02112](https://arxiv.org/abs/1906.02112)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Lombard-only, plain-only and plain plus 25% or 50% Lombard training | No Lombard or noise-produced training speech named, 161 of 166 prior recognizers (keyword classification) |  | ● Standard (Lombard training of lip readers predates it; the share sweep adds data rather than replacing it.) |
| M02 Teacher signal | Character transcripts | Transcripts |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | Streams trained separately, then fused and fine-tuned | End-to-end training of each stream (same group) |  | ● Standard (Taken from the group's earlier end-to-end recognizer.) |
| M04 Use-time act | Tests on Lombard speech (80 dB SPL noise in headphones), 12 held-out speakers, two views | No Lombard or noise-produced speech named, 161 of 166 prior recognizers (keyword classification) |  | ▲ Ahead (Earliest held-out-speaker test on Lombard speech; the style-mismatch protocol comes from the group's 2018 study; the sign of the plain-trained visual result is misstated.) |
| M05 Sensing | Microphone and frontal or profile camera (Lombard GRID) | Frontal mouth video |  | ● Standard (Profile view much worse, attributed by the authors to less information and tracking errors.) |
| M06 Decoding | ResNet-18 and 1-D convolutional streams, BGRU fusion, CTC, from [@petridis2018end] | End-to-end convolutional and recurrent audio-visual recognizers |  | ● Standard (Adapted from [@petridis2018end] with a CTC loss.) |
| M07 Runtime aids | Character CTC, no language model stated | Closed GRID grammar |  | ● Standard (Six-word grid sentences.) |
| M08 Output | Character sequence of six-word sentences | Word or character sequence |  | ● Standard (Sentence-level output.) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (Prompted grid sentences.) |
| M12 Evaluation | WER, one run per condition; audio-visual results as curves | One run per condition |  | ● Standard (Visual gaps of 0.14 to 0.46 points reported without spread.) |
| M13 Hardware & limits | Not reported | – |  | ✕ Not reported (No runtime or model size.) |

</details>

## Verdict

First of its kind: with 12 held-out speakers of the Lombard GRID corpus it gives the first speaker-independent lip-reading results on Lombard speech, 25.00% frontal video-only WER after Lombard training against 27.84% after plain training [[1]](#ref-1); the only earlier recognition study on this corpus scored 51.0% keyword accuracy with every test speaker seen in training [[2]](#ref-2), and the closest later video-only figure, 64.88% WER, comes from a model trained on other data [[3]](#ref-3). Testing on Lombard speech from held-out speakers (M04) is ahead: of the four earlier Lombard recognition tests, the two read hold no speakers out and a third used four and three speakers (Appendix); adding Lombard speech to training (M01) is standard. The Lombard-training gain points the same way as the earlier study, with relative error reductions of about 10% in WER here and about 9% in keyword errors there, on different metrics and speaker splits<!--calc-->. The text calls the multi-speaker visual mismatch an improvement (§5.1), but plain-trained lip readers are worse on Lombard speech in all three table comparisons, by 0.14 to 0.46 points with no run spread (Tables 1-2)<!--calc-->.

## Against the field, component by component

### M04 Use-time condition: lip reading tested on Lombard speech from held-out speakers

**Usual approach:** 161 of 166 earlier lip-reading and audio-visual recognizers in the Appendix population name no Lombard or otherwise noise-produced speech in training or test data, broadcast corpora included; four record in moving cars, where Lombard production is not separated from noise [[4]](#ref-4); one tests on Lombard speech [[5]](#ref-5). The paper tests on Lombard speech of 12 unseen speakers, frontal and profile (§5.2).

**State of the art:** this paper, 2019: 25.00% frontal and 39.45% profile video-only WER on Lombard speech of held-out speakers (Table 2) [[1]](#ref-1); later figures are unmatched: 64.88% frontal for a model trained on other data and scored on the whole corpus [[3]](#ref-3) [later], and 4.93% audio-visual WER on another split [[6]](#ref-6) [later].

Four earlier studies test recognizers on Lombard speech (Appendix): [[7]](#ref-7); Heracleous et al. with two speakers [[5]](#ref-5) and with four and three [[8]](#ref-8); and Marxer et al., trained on 54 x 49 utterances of the same 54 speakers they tested [[2]](#ref-2). The two read test only seen speakers, and [[8]](#ref-8) used at most four (Appendix). The closest design is the group's own 2018 study, which tested held-out subjects across speech modes and found 3.3- and 8.3-point drops for whispered and silent speech [[9]](#ref-9); the paper does not cite it. Deep enhancement had already used Lombard GRID with unseen speakers [[10]](#ref-10), so the "first" claim (Abstract) holds for recognition only. Verdict: ahead, by design: the earliest held-out-speaker test on Lombard speech, repeated over 12 test speakers and two camera views; the style-mismatch protocol itself is from [[9]](#ref-9).

Plain-trained lip readers here lose 0.46, 0.18 and 0.14 WER points on Lombard speech (Tables 1-2)<!--calc-->, against a gain from 41.3% to 45.9% keyword accuracy in Marxer et al. [[2]](#ref-2), who score letters and digits rather than all six words (§2).

### M01 Training-time action: Lombard speech in the training set

**Usual approach:** 161 of 166 earlier recognizers in the Appendix population name no Lombard or noise-produced training speech, four train on in-car recordings; Heracleous et al. added Lombard utterances to clean training [[5]](#ref-5) and Marxer et al. trained separate Lombard systems [[2]](#ref-2). The paper adds Lombard shares of 25% and 50% to plain training (Fig. 4).

**State of the art:** this paper, 2019: Lombard training cuts WER on Lombard speech of held-out speakers from 27.84% to 25.00% (frontal) and from 47.61% to 39.45% (profile) (Table 2) [[1]](#ref-1); the later in-domain model trains on the mixed corpus without a share sweep [[6]](#ref-6) [later].

The L-L against NL-L comparison is label-matched, 50 utterances per speaker each (§2). The relative gain, 10.2% frontal and 17.1% profile<!--calc-->, points the same way as the 9.4% keyword error reduction Marxer et al. obtained with seen speakers, on another metric<!--calc--> [[2]](#ref-2). "NL, 0.25L" trains on 125% of the plain set<!--calc-->, so part of the halved gap (§5.2) is more data. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Lombard-only, plain-only and plain plus 25% or 50% Lombard training | No Lombard or noise-produced training speech named, 161 of 166 prior recognizers (keyword classification) | – | standard |
| M02 Training-only supervision | Character transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Streams trained separately, then fused and fine-tuned | End-to-end training of each stream (same group) | – | standard |
| M04 Use-time action | Tests on Lombard speech (80 dB SPL noise in headphones), 12 held-out speakers, two views | No Lombard or noise-produced speech named, 161 of 166 prior recognizers (keyword classification) | 25.00% frontal video-only WER, held-out speakers [[1]](#ref-1) | ahead |
| M05 Sensors | Microphone and frontal or profile camera (Lombard GRID) | Frontal mouth video | – | standard |
| M06 Processing and decoding | ResNet-18 and 1-D convolutional streams, BGRU fusion, CTC, from [[11]](#ref-11) | End-to-end convolutional and recurrent audio-visual recognizers | – | standard |
| M07 Lexicon and LM | Character CTC, no language model stated | Closed GRID grammar | – | standard |
| M08 Output | Character sequence of six-word sentences | Word or character sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, one run per condition; audio-visual results as curves | One run per condition | – | standard |
| M13 Device and cost | Not reported | – | – | not reported |

## Where the claims outrun the evidence

- **"A slight improvement of 0.45%" (§5.1).** Table 1 gives 26.05% WER for NL-L and 25.59% for NL-NL: Lombard test speech is 0.46 points worse<!--calc-->. Table 2 shows the same sign (27.84% against 27.66%; 47.61% against 47.47%).
- **Unreconciled contradiction (§5.1).** Marxer et al. found plain-trained lip readers significantly better on Lombard speech (+4.6 keyword points, t = 3.97, p < 0.001) [[2]](#ref-2); the paper's plain-trained models are slightly worse on it in all three comparisons, and the paper says only "not entirely consistent".
- **A small Lombard share "significantly" helps (Abstract).** The mixtures add Lombard utterances to the full plain set (Fig. 4), with no plain-only model of equal size.

## What the field needs next

- M04: score the same models on GRID letters and digits to settle the sign disagreement with the earlier keyword study.
- M01: replace, rather than add, plain utterances with Lombard ones at fixed training size.

## Questions for the authors

- Which noise type and SNRs were used at test time (§4.2)?

## Appendix: literature search

Topic M04, lombard-speech-in-visual-speech-recognition (topic table extended for this review). Inclusion rule: automatic lip-reading or audio-visual speech recognizers among the topic-table candidates, merged by title and dated against 2019-06 (prior before 2018-12; [concurrent] 2018-12 to 2019-12; empty years resolved from arXiv ids or first pages); design of interest is a test on visual speech produced while the talker hears noise, and whether test speakers are held out; human lip-reading, perception, neural, corpus-only, synthesis, enhancement, detection and survey studies excluded; in-car recordings count as noise-produced speech but not as an isolated Lombard test. Counts: slot-filled 5595 unique studies; pattern match 1075 unique studies; merged candidates 1147; prior recognizers 166 (257 prior candidates excluded); [concurrent] recognizers besides the target 24, none tested on Lombard speech. Usual design: no Lombard-elicited or otherwise noise-produced speech named in training or test data, 161 of 166 (pattern match, main-text keyword classification; broadcast and in-the-wild corpora included); in-car 4 of 166; Lombard test 1 of 166 [[5]](#ref-5). Prior Lombard recognition tests not in the collection: [[7]](#ref-7) (speaker split not reported), [[8]](#ref-8) (four and three speakers, split not reported), [[2]](#ref-2); Lombard tests read: 2 ([[5]](#ref-5), [[2]](#ref-2)), held-out speakers in them: 0. Main-text keyword "lombard" with lip reading or audio-visual recognition named, whole collection: 70 texts, all among the candidates; recall sample of 30 drawn with seed 1. Excluded from the count and named: [[10]](#ref-10) (enhancement). Known-item recall on six visual Lombard studies: 6 of 6 (1.0).

Topic M01, lombard-speech-in-recognizer-training-data (topic table extended for this review). Inclusion rule: the same 166 prior recognizers, classified by whether training contains speech produced while the talker hears noise and whether Lombard and plain speech are mixed at set shares; noise added to recorded audio is not Lombard training. Counts: slot-filled 3882 unique studies; pattern match 1075 unique studies. Usual design: no Lombard-elicited or noise-produced training speech named, 161 of 166 (pattern match, keyword classification), plus 4 in-car; Lombard training 1 of 166 [[5]](#ref-5), one fixed share; outside the collection [[2]](#ref-2), [[8]](#ref-8). Known-item recall: 6 of 6 (1.0) in this population; 0.83 when dated against 2010-09.

Papers read in full or at the matching passage: [[2]](#ref-2), [[5]](#ref-5), [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10) (prior); [[3]](#ref-3), [[6]](#ref-6) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ma, P., Petridis, S., Pantic, M. “Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition.” *Interspeech*, 2019, 4090-4094. doi:[10.21437/Interspeech.2019-2726](https://doi.org/10.21437/Interspeech.2019-2726). arXiv:[1906.02112](https://arxiv.org/abs/1906.02112). Target. [wiki: isca-ma19b-lombard](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b-lombard/article.md) [wiki: arxiv-1906.02112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.02112/article.md) [wiki: isca-ma19b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b_interspeech/article.md)
2. <a id="ref-2"></a>Marxer, R., Barker, J., Alghamdi, N., Maddock, S. “The impact of the Lombard effect on audio and visual speech recognition systems.” *Speech Communication*, 2018, 100, 58-68. doi:[10.1016/j.specom.2018.04.006](https://doi.org/10.1016/j.specom.2018.04.006). Prior; Lombard GRID with GMM-HMM recognizers, every test speaker seen in training; cited by the target as ref. [13].
3. <a id="ref-3"></a>Jain, R., Harte, N. “AVSRBench: A Multi-Condition AVSR Benchmark.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.10366](https://doi.org/10.48550/arXiv.2609.10366). arXiv:[2609.10366](https://arxiv.org/abs/2609.10366). Later; Auto-AVSR trained on other audio-visual data, scored on the whole Lombard GRID corpus. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/avsrbench-a-multi-condition-avsr-benchmark) [wiki: arxiv-2609.10366-avsrbench](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.10366-avsrbench/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Eurospeech 2003*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; in-car audio-visual recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
5. <a id="ref-5"></a>Heracleous, P., Sato, M., Ishi, C. T., Hagita, N. “Investigating the role of the Lombard reflex in visual and audiovisual speech recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html> Prior; two speakers, Lombard utterances added to training. [wiki: isca-heracleous10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_avsp/article.md)
6. <a id="ref-6"></a>Huang, Y., Xue, J., Liu, J., Li, D., Zhang, T., Yi, Z., et al. “When AVSR Meets Video Conferencing: Dataset, Degradation, and the Hidden Mechanism Behind Performance Collapse.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2026)*, 2026. <https://openaccess.thecvf.com/content/CVPR2026/papers/Huang_When_AVSR_Meets_Video_Conferencing_Dataset_Degradation_and_the_Hidden_CVPR_2026_paper.pdf> Later; audio-visual recognizer trained on Lombard GRID, own split. [later] [wiki: cvpr26-huang-mldvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr26-huang-mldvc/article.md)
7. <a id="ref-7"></a>Huang, F. J., Chen, T. “Consideration of Lombard effect for speechreading.” *2001 IEEE Fourth Workshop on Multimedia Signal Processing*, 2001, 613-618. doi:[10.1109/MMSP.2001.962800](https://doi.org/10.1109/MMSP.2001.962800). Prior; not cited by the target.
8. <a id="ref-8"></a>Heracleous, P., Ishi, C. T., Sato, M., Ishiguro, H., Hagita, N. “Analysis of the visual Lombard effect and automatic recognition experiments.” *Computer Speech & Language*, 2013, 27(1), 288-300. doi:[10.1016/j.csl.2012.06.003](https://doi.org/10.1016/j.csl.2012.06.003). Prior; cited by the target as ref. [16].
9. <a id="ref-9"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Prior; same group; subject-independent speaking-mode mismatch; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
10. <a id="ref-10"></a>Michelsanti, D., Tan, Z., Sigurdsson, S., Jensen, J. “Effects of Lombard Reflex on the Performance of Deep-learning-based Audio-visual Speech Enhancement Systems.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2019)*, 2019, 6615-6619. doi:[10.1109/ICASSP.2019.8682713](https://doi.org/10.1109/ICASSP.2019.8682713). arXiv:[1811.06250](https://arxiv.org/abs/1811.06250). Prior; enhancement on Lombard GRID; cited by the target as ref. [17]. [wiki: arxiv-1811.06250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.06250/article.md)
11. <a id="ref-11"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; same group; architecture the target adapts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)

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
- [`components/M01/lombard-speech-in-recognizer-training-data.csv`](../../components/M01/lombard-speech-in-recognizer-training-data.csv): M01 topic "lombard-speech-in-recognizer-training-data", every candidate paper with its decision (3882 slot-filled, 1075 pattern match, usual design in 41, 2 read in full)
- [`components/M04/lombard-speech-in-visual-speech-recognition.csv`](../../components/M04/lombard-speech-in-visual-speech-recognition.csv): M04 topic "lombard-speech-in-visual-speech-recognition", every candidate paper with its decision (5595 slot-filled, 1075 pattern match, usual design in 41, 2 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/) (2019). Level with the best only by repeating the authors' 2016 result (0.09-0.10 word correctness, 12 RMAV speakers); its larger phoneme-network gain mixes phoneme and word scores.
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images](../lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks/) (2019). Not above the best earlier result: 90.9% on the OuluVS2 phrases against 91.8% for an uncited 2017 model; its landmark-patch gain rests on choices tuned on reported test accuracies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
