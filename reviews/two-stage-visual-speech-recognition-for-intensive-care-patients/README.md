# Two-stage visual speech recognition for intensive care patients

Hendrik Laux, Ahmed Hallawa, Julio Cesar Sevarolli Assis, Anke Schmeink, Lukas Martin, Arne Peine. Scientific Reports 13, 928, 2023. [doi:10.1038/s41598-022-26155-5](https://doi.org/10.1038/s41598-022-26155-5)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 238 ICU sentences read aloud by 6 healthy speakers; GRID | Read sentences from public corpora |  | ● Standard (Lip-reading app trialled in NHS hospitals by 2022 [@ma2022vsrml].) |
| M02 Teacher signal | Ground-truth MFCCs as training-only target | Video-text pairs |  | ● Standard |
| M03 Train / calibrate | Supervised training per dataset; frame augmentation | Supervised training on the benchmark's training set |  | ● Standard |
| M04 Use-time act | Voiced reading by healthy young adults; no patient | Voiced speech video |  | ● Standard (No patient (authors' caveat).) |
| M05 Sensing | Two near-frontal webcams; dlib mouth crop | Mouth-region crop video |  | ● Standard |
| M06 Decoding | Video to predicted MFCCs, then CTC recognizer fine-tuned on predictions | One network from video to characters [@assael2016lipnet] |  | ● Standard (GRID 5.1% WER without LM vs LipSound's 4.215%; different test draws.) |
| M07 Runtime aids | Unigram edit-distance spell model over the whole corpus | Word-level language model or lexicon from training text |  | ● Standard (Corpus includes test sentences.) |
| M08 Output | Characters: 26 English letters, space, pad, blank | Characters |  | ● Standard (Half the corpus is German.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Scripted sentence text | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Random 10% video test split on both datasets; one seed | No held-out-speaker GRID test | 13 of 25 | ▼ Behind (No held-out speaker or sentence.) |
| M13 Hardware & limits | Offline; hardware prototype planned | Offline evaluation |  | ● Standard |

</details>

## Verdict

The headline 6.3% WER is on the authors' own corpus with no earlier comparator; on GRID with speakers seen in training, its 4.6% WER [[1]](#ref-1) trailed the best prior 1.011% [[2]](#ref-2); today about 1% remains the floor ([later] LinProVSR 0.99% WER, speaker condition unnamed [[3]](#ref-3); [later] SIFLip 0.79 under a CER label [[4]](#ref-4)). The changed decoder, a recognizer reading audio features predicted from video (M06), is standard: LipSound took the same route on GRID in 2019, reaching 4.215% WER without a language model [[5]](#ref-5) against 5.1% here, a comparison the paper omits. Evaluation (M12) is behind and undoes the main conclusion: the system is meant for patients, all unseen speakers, yet both datasets are split at random by video, whereas 12 of 25 earlier GRID decoders report a held-out-speaker result (Appendix). On the new corpus the 6.3% almost certainly measures sentences and faces seen in training, not "free-text lip-reading".

## Against the field, component by component

### M06 Decoding: text recognized from audio features predicted from video

**Usual approach:** GRID lip readers map video to characters in one network, as LipNet does [[6]](#ref-6); this paper predicts MFCCs and decodes them with a CTC recognizer fine-tuned on the predictions. LipSound had already trained its recognizer on mel spectrograms generated from GRID video [[5]](#ref-5), and LipSound2 added pre-training [[7]](#ref-7).

**State of the art:** with GRID speakers seen in training, Jeon et al. reach 1.011% WER end to end (2021) [[2]](#ref-2); through generated speech, LipSound2 reaches 1.9% WER without and 1.5% with a language model, using a LibriSpeech-pretrained recognizer (2021) [[7]](#ref-7) and LipSound 2.525% [[5]](#ref-5). The paper's 4.6% trails all three.

The closest comparison is LipSound without external audio: GRID only, no language model, seen speakers, but other random test draws (255 sentences per speaker there, 10% of videos here) and no spread. It reaches 4.215% WER [[5]](#ref-5); this paper 5.1% (Table 2) [[1]](#ref-1). Internally, MFCC targets beat Mel targets, 5.5% against 13% average CER, and the system beats the authors' LipNet reimplementation on VSRICU, 6.3% against 12.7% WER, untested for significance (Results). Verdict: standard, the route of LipSound [[5]](#ref-5), and no better than it on GRID.

### M12 Evaluation: random video splits for a system meant for unseen patients

**Usual approach:** 13 of 25 earlier GRID decoders test only speakers seen in training (Appendix), as this paper does on both datasets with a random video split (Methods); the other 12 hold speakers out, most often LipNet's four [[6]](#ref-6).

**State of the art:** on held-out GRID speakers, 5.059% WER against 1.011% on seen speakers (2021) [[2]](#ref-2); LipNet 11.4% against 4.8% [[6]](#ref-6).

The conclusion concerns patients: "The fully trained system achieves a word error rate of 6.3%, which we assume to be sufficient to restore the essential patient-to-clinician communication for speech-impaired patients" (Conclusion). Patients are unseen speakers, and on GRID the unseen-speaker error is 2.4 to 5 times the seen-speaker error in both read papers<!--calc-->. On VSRICU, six speakers read 238 sentences "multiple times" each, about 4.8 videos per speaker and sentence, likely 2.4 takes filmed from two views (Table 1)<!--calc-->, so a random 10% test set almost certainly holds no unseen sentence or speaker, and often the other view of a training take<!--calc-->. The spell model picks words from "the entire corpus of the current dataset" (Methods), test sentences included. Verdict: behind against the best comparable work, Jeon et al. [[2]](#ref-2), one of the 12.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 238 ICU sentences read aloud by 6 healthy speakers; GRID | Read sentences from public corpora | – | standard |
| M02 Training-only supervision | Ground-truth MFCCs as training-only target | Video-text pairs | – | standard |
| M03 Training and adaptation | Supervised training per dataset; frame augmentation | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced reading by healthy young adults; no patient | Voiced speech video | – | standard |
| M05 Sensors | Two near-frontal webcams; dlib mouth crop | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Video to predicted MFCCs, then CTC recognizer fine-tuned on predictions | One network from video to characters [[6]](#ref-6) | GRID seen speakers: LipSound2 1.9% WER without LM, 1.5% with (2021) [[7]](#ref-7) | standard |
| M07 Lexicon and LM | Unigram edit-distance spell model over the whole corpus | Word-level language model or lexicon from training text | – | standard |
| M08 Output | Characters: 26 English letters, space, pad, blank | Characters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Scripted sentence text | Corpus transcripts | – | standard |
| M12 Evaluation | Random 10% video test split on both datasets; one seed | No held-out-speaker test: 13 of 25 earlier GRID decoders (12 hold speakers out) (13) | GRID held-out speakers 5.059% WER, seen 1.011% (2021) [[2]](#ref-2) | behind |
| M13 Device and cost | Offline; hardware prototype planned | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Free text.** "Free-text lip-reading" (Introduction) is tested on the 238 training sentences with a corpus-bound spell model [[1]](#ref-1); the authors concede a "bias towards these sentences" (Conclusion).
- **Patients.** No patient was recorded (Ethics); the speakers "are young and healthy adults" (Conclusion) [[1]](#ref-1), as the authors state.
- **Firsts.** The two-stage framework is the first listed contribution (Introduction) [[1]](#ref-1), though LipSound, its reference 17, decoded GRID text this way with a lower error [[5]](#ref-5). The Abstract's "first approach to bring visual speech recognition into an intensive care setting" meets a lip-reading app for speech-impaired people "currently being trialled in UK NHS hospitals" by early 2022 [[8]](#ref-8)
- **Inconsistencies.** 6900 videos in the text, 6916 in Table 1; half the sentences are German, but the alphabet has "26 characters of the English alphabet" (Methods).

## What the field needs next

- M12: VSRICU with speakers and sentences held out; GRID on held-out speakers.
- M04: silent articulation by ventilated patients at the bedside.
- M06: MFCC against spectrogram routes on one GRID split, with a pre-trained recognizer, as the authors propose (Conclusion).

## Questions for the authors

- How many recordings exist per speaker and sentence, and does any test video carry a sentence or speaker absent from training?
- Is each camera view a separate video, and can two views of one take fall on both sides of the split?
- What is the VSRICU WER with the spell model's word list built from training videos only?
- How are German umlauts and the sharp s written with a 26-letter alphabet?

## Appendix: literature search

- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: GRID text-output decoders taking lip or face video, first public before 2022-07 (target 2023-01, Scientific Reports online 2023-01-17, no preprint; [concurrent] 2022-07 to 2023-07); per-study split labels kept from the topic's 2023-02 dating, which includes earlier unseen-speaker results listed in read papers' tables and LipSound2; LipSound added because the target uses the same route; lip readers cited by the target without a GRID result are excluded. Counts: slot-filled 6,960 unique studies; keyword matches 93 unique studies. Audio-visual separation systems, word classification on GRID subsets and decoders whose text states no split are excluded. Population: 25 prior decoders; held-out-speaker result 12 (8 on LipNet's speakers 1, 2, 20 and 22), no held-out-speaker test 13. Tier: confirmed (design labels per study). Read: [[6]](#ref-6), [[2]](#ref-2), [[5]](#ref-5), [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3). Known-item recall: 1.0 (3 of 3: the target's references 17, 22 and 23).
- **M06 recognition through predicted audio features.** No topic tally; deciding priors read: [[5]](#ref-5), [[7]](#ref-7); for the intensive-care claim, [[8]](#ref-8) at the matching passage.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Laux, H., Hallawa, A., Assis, J. C. S., Schmeink, A., Martin, L., Peine, A. “Two-stage visual speech recognition for intensive care patients.” *Scientific Reports*, 2023, 13, 928. doi:[10.1038/s41598-022-26155-5](https://doi.org/10.1038/s41598-022-26155-5). Target. Received 2022-03-09, published 2023-01-17. [wiki: doi-10.1038-s41598-022-26155-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-26155-5/article.md) [wiki: pmc-9844948-vsricu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-vsricu/article.md) [wiki: pmc-9844948-icuvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-icuvsr/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior; online 2021-12-23. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40(14), 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). Later; GRID 0.99% WER, speaker condition not named. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition) [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
4. <a id="ref-4"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Later; GRID seen 0.79, unseen 6.23 on LipNet's division (columns labelled CER, text names WER). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-speaker-invariant-visual-features-for-lipreading) [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
5. <a id="ref-5"></a>Qu, L., Weber, C., Wermter, S. “LipSound: Neural Mel-Spectrogram Reconstruction for Lip Reading.” *Proc. Interspeech 2019*, 2019, 2768-2772. doi:[10.21437/Interspeech.2019-1393](https://doi.org/10.21437/Interspeech.2019-1393). Prior; the target's reference 17. GRID text through a recognizer trained on mel spectrograms generated from video. [wiki: isca-qu19-lipsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19-lipsound/article.md) [wiki: isca-qu19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19_interspeech/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's reference 22 and its end-to-end baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; arXiv v1 2021-12-09. Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading) [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; arXiv v1 2022-02. Reports a lip-reading app for speech-impaired people trialled in UK NHS hospitals. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)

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
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
