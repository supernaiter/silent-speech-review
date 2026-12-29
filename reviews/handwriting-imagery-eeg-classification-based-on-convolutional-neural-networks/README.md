# Handwriting Imagery EEG Classification based on Convolutional Neural Networks

Yang H, Ouyang G. arXiv preprint, 2025. [arXiv:2509.03111](https://arxiv.org/abs/2509.03111)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued trials, 26 letters in random order, 10 sessions | Cued imagery trials |  | ● Standard (300 trials per letter per participant.) |
| M02 Teacher signal | None | None |  | ● Standard (Cue is the label.) |
| M03 Train / calibrate | One model per participant, 10-fold | Supervised training per participant |  | ● Standard (No pooling across participants.) |
| M04 Use-time act | Imagined writing of 26 capital letters in random order; letter cue is the go signal | Executed writing of letters, 5 of 6 | 5 of 6 | ▲ Ahead (Ahead by design against prior work; cue response not separated.) |
| M05 Sensing | 24-channel scalp EEG, 250 Hz | Scalp EEG |  | ● Standard (Unchanged.) |
| M06 Decoding | Four existing CNNs, shorter kernels | CNN on EEG epochs |  | ● Standard (Changes chosen on held-out accuracy.) |
| M07 Runtime aids | None | None |  | ● Standard (Autospell proposed only.) |
| M08 Output | One of 26 letters per trial | Single label |  | ● Standard (Unchanged.) |
| M09 Confirmation | No online session | None |  | – Not applicable (Offline study.) |
| M10 Correction | No online session | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued letter as label | Cue as label |  | ● Standard (No check that imagery took place.) |
| M12 Evaluation | Best epoch on held-out fold; Table 1 maxima; fold means in Fig. 4 | Mean over folds or participants, 4 of 6 | 4 of 6 | ● Standard (Small upward bias; does not undo above-chance decoding.) |
| M13 Hardware & limits | Offline analysis | Offline decoding |  | – Not applicable (No device claim.) |

</details>

## Verdict

At first public (September 2025) its fold means of about 20% over 26 imagined letters for 2 of 5 participants and about 7 to 10% for the other 3 (Fig. 4; best fold 22.44%, chance 3.85%) [[1]](#ref-1) had no earlier imagined-handwriting result to compare with; earlier scalp EEG letter decoders used executed writing, 44.04% for 26 air-written letters [[2]](#ref-2) and 33.10% Top-1 for 26 stylus-written letters [[3]](#ref-3), or visual imagery, 95.2% for 26 letters [[4]](#ref-4), a different task. Two [concurrent] studies appeared earlier in calendar time: 28.758% over 4 imagined letters at 25% chance with the cue separated [[5]](#ref-5), and 89.83% over 26 imagined letters plus rest from a block design [[6]](#ref-6) that a [later] assessment judges confounded by recording time [[7]](#ref-7); no random-order 26-letter result exceeds this paper's today. The paradigm (M04) is ahead by design against prior work: none of 6 earlier scalp EEG letter decoders classifies letters from motor imagery of writing (Appendix). The CNNs (M06) and the evaluation (M12) are standard. The decoding result does not yet show imagery content, because the classifier window contains the visual response to the letter cue and no post-cue control is reported (Sec. 2.1, Sec. 2.2).

## Against the field, component by component

### M04 Use-time action: motor imagery of writing 26 letters

**Usual approach:** Executed writing: 5 of 6 earlier scalp EEG letter decoders record letters written with a pen, a finger or in the air [[8]](#ref-8), [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3); the sixth uses visual imagery [[4]](#ref-4) (Appendix). Here participants imagine writing each letter in random order for 3 s after a 200-ms letter cue (Sec. 2.1).

**State of the art:** With the letter cue separated from the writing cue, 28.758% over 4 imagined letters at 25% chance (2025, [concurrent]) [[5]](#ref-5); no matched 26-letter random-order result exists (Appendix).

Ahead by design, as a random-order 26-letter imagined-writing paradigm: no earlier study in the population classifies a letter set from imagined handwriting with scalp EEG (Appendix), and imagined writing appeared before only as one class of a binary motor-imagery command [[11]](#ref-11), [[12]](#ref-12). The gain over executed writing is the absence of movement, not accuracy. The two [concurrent] studies came first in calendar time, so the priority holds against prior work only. A [later] assessment calls this design "potentially free of confounds" [[7]](#ref-7), and random order does rule out the block confound that affects the 89.83% figure [[6]](#ref-6).

The design does not separate imagery from perception. The letter cue doubles as the go signal: imagery starts when the 200-ms letter disappears, and the epoch runs from 0 to 1600 ms after letter onset (Sec. 2.1, Sec. 2.2), so letter-specific visual responses lie inside every window. The same [later] assessment names this cue structure as a visual confound in other designs [[7]](#ref-7). The authors concede "the technical possibility of contamination from sensory processing" and cite similarity persisting after 300 ms (Sec. 4), but no classifier was trained on that later window. A prior semantic-decoding study found categories decodable during cue presentation at up to 71.3% but not during the mental task [[13]](#ref-13).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials, 26 letters in random order, 10 sessions | Cued imagery trials | – | standard |
| M02 Training-only supervision | None | None | – | standard |
| M03 Training and adaptation | One model per participant, 10-fold | Supervised training per participant | – | standard |
| M04 Use-time action | Imagined writing of 26 capital letters in random order; letter cue is the go signal | Executed writing of letters, 5 of 6 (5) | – | ahead |
| M05 Sensors | 24-channel scalp EEG, 250 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Four existing CNNs, shorter kernels | CNN on EEG epochs | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | One of 26 letters per trial | Single label | – | standard |
| M09 Confirmation | No online session | None | – | not applicable |
| M10 Correction | No online session | None | – | not applicable |
| M11 Reference construction | Cued letter as label | Cue as label | – | standard |
| M12 Evaluation | Best epoch on held-out fold; Table 1 maxima; fold means in Fig. 4 | Mean over folds or participants, 4 of 6 (4) | – | standard |
| M13 Device and cost | Offline analysis | Offline decoding | – | not applicable |

## Where the claims outrun the evidence

- "This study marks the first attempt to decode non-invasive EEG associated with handwriting imagery" (Abstract) holds against prior work (Appendix) but not in calendar time: a study posted six months earlier decoded imagined handwriting of 4 letters [[5]](#ref-5) and is not cited. Sec. 1 also presents refs. 14 and 23 as attempts "to decode handwriting imagery using non-invasive scalp recording"; ref. 14 is executed writing from the same senior author [[8]](#ref-8) and ref. 23 is visual imagery [[4]](#ref-4).
- "The first one that lays down the foundation of non-invasive EEG-based brain-to-text BCI" (Sec. 4) ignores the P300 and SSVEP spellers the paper itself calls brain-to-text BCIs (Sec. 1) and earlier scalp EEG letter decoders [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3).
- The figure offered as "a baseline for future research" (Abstract) is biased upward by an amount the paper does not estimate: each fold's result is the best epoch on its held-out bin (Sec. 2.4), the epoch window and band were partly "exploratory" (Sec. 2.2), and Table 1 leads with maxima over folds, while 4 of 6 earlier decoders lead with means (Appendix). The bias is small against the margin over chance: fold means near 20% are still more than five times 3.85%<!--calc-->, as the paper states (Sec. 4). Only NeuroAiR holds validation data apart from the test fold, and its 44.04% is itself the best cell of a feature, band and model grid [[2]](#ref-2).

## What the field needs next

- M04: a delayed go cue after the letter disappears, as the authors propose (Sec. 4) and as [[5]](#ref-5) uses, with a cue-period-only control [[13]](#ref-13).
- M12: the preprocessed data the authors link (Data availability) re-scored with selection inside the training folds, whole sessions held out, and mean ± SD per participant.

## Questions for the authors

- What is the mean accuracy per participant and model at an epoch chosen without the held-out bin?
- Which epoch windows and filter bands were tried before 0 to 1600 ms and 0.1 to 45 Hz were called optimal (Sec. 3.1)?
- How much accuracy remains when the epoch starts after 300 ms, or when whole sessions are held out?

## Appendix: literature search

Dating: target first public 2025-09 (arXiv 2509.03111 v1, 2025-09-03); prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03.

**M04, eeg-imagined-handwriting-letter-decoder.** Inclusion rule: decoders that classify letters or characters from scalp EEG recorded while a person writes them (stylus, finger or air), imagines writing them, or visually imagines them, first public before 2025-03; design compared: motor imagery of writing a letter set versus executed writing or visual imagery. Imagined writing of one character used as a binary motor-imagery command is not a character decoder; intracortical and ECoG handwriting decoders, speech imagery of letters, perception of displayed letters, fMRI, datasets without a decoder and reviews are excluded; versions count once. Counts: 5,595 slot-filled (unique studies); 38 keyword matches (unique studies) plus 28 records found only by a main-text search for handwriting, air-writing or writing-imagery terms with EEG, and 9 records added by citation search, each with a decision. Population: 6 prior decoders [[8]](#ref-8), [[4]](#ref-4), [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10) (a reanalysis of the Pei and Ouyang recordings), [[3]](#ref-3); [concurrent] [[5]](#ref-5), [[6]](#ref-6) (Research Square 2025-08-27) and a Chinese Pinyin speller (doi:10.1016/j.eswa.2025.129999); [later] [[14]](#ref-14), [[7]](#ref-7) and a 2026 Chinese stroke and Pinyin data set; excluded as binary command paradigms [[12]](#ref-12), [[11]](#ref-11). Usual design: executed writing, 5 of 6 (confirmed, read at the paradigm passage, [[10]](#ref-10) from its abstract); visual imagery 1 of 6; motor imagery of writing 0 of 6. Read: [[3]](#ref-3) Experimental protocol, [[12]](#ref-12) Sec. 2.2, [[2]](#ref-2) Sec. II, [[9]](#ref-9) Experimental Paradigm, [[8]](#ref-8), [[4]](#ref-4) and [[10]](#ref-10) abstracts, [[13]](#ref-13) Abstract (prior); [[5]](#ref-5) Sec. 2.1 and Sec. 3.1 (state of the art, [concurrent]); [[6]](#ref-6) Abstract ([concurrent]); [[7]](#ref-7) Sec. 1.1 and App. A ([later]). Known-item recall: 1.0 (5 of 5 seeds).

**M12, eeg-letter-decoder-accuracy-reporting.** Inclusion rule: the M04 population; design compared: a mean over folds, sessions or participants (or every participant) with selection data kept apart from the test data, versus the maximum over folds of the best-epoch accuracy on the held-out fold. Counts: 6,960 slot-filled (unique studies); 38 keyword matches (unique studies). Usual design: a mean or every participant, 4 of 6 (confirmed): [[2]](#ref-2) Sec. II, [[3]](#ref-3) Results, [[4]](#ref-4) Abstract, [[8]](#ref-8) Abstract; [[9]](#ref-9) and [[10]](#ref-10) unclassified on this point. Selection data apart from the test fold: 1 of 6 [[2]](#ref-2), whose 44.04% is the best cell of a grid scored on test folds (Sec. IV-C). Known-item recall: 1.0 (4 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, H., Ouyang, G. “Handwriting Imagery EEG Classification based on Convolutional Neural Networks.” *arXiv preprint*, 2025. arXiv:[2509.03111](https://arxiv.org/abs/2509.03111). arXiv 2509.03111 v1 (2025-09-03) [wiki: arxiv-2509.03111](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.03111/article.md)
2. <a id="ref-2"></a>Tripathi, A., Gupta, A., Prathosh, A. P., Muthukrishnan, S. P., Kumar, L. “NeuroAiR: Deep Learning Framework for Airwriting Recognition From Scalp-Recorded Neural Signals.” *IEEE Transactions on Instrumentation and Measurement*, 2024, 73, 1-13. doi:[10.1109/TIM.2024.3381720](https://doi.org/10.1109/TIM.2024.3381720). arXiv:[2308.03555](https://arxiv.org/abs/2308.03555). First public as arXiv 2308.03555 v1 (2023-08-07)
3. <a id="ref-3"></a>Jiang, X., Zhou, J., Duan, Y., Zhao, Z., Chang, Y., Do, T., et al. “Neural Spelling: A Spell-Based BCI System for Language Neural Decoding.” *IEEE Transactions on Biomedical Engineering*, 2026. doi:[10.1109/TBME.2026.3691322](https://doi.org/10.1109/TBME.2026.3691322). arXiv:[2501.17489](https://arxiv.org/abs/2501.17489). First public as arXiv 2501.17489 v1 (2025-01-29) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-spelling-a-spell-based-bci-system-for-language-neural-decoding) [wiki: doi-10.1109-tbme.2026.3691322](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tbme.2026.3691322/article.md)
4. <a id="ref-4"></a>Ullah, S., Halim, Z. “Imagined character recognition through EEG signals using deep convolutional neural network.” *Medical & Biological Engineering & Computing*, 2021, 59(5), 1167-1183. doi:[10.1007/s11517-021-02368-0](https://doi.org/10.1007/s11517-021-02368-0).
5. <a id="ref-5"></a>Ravishankar, S., Zajzon, N., de Sa, V. “Decoding Imagined Handwriting from EEG.” *arXiv preprint*, 2025. arXiv:[2503.11202](https://arxiv.org/abs/2503.11202). [concurrent]
6. <a id="ref-6"></a>Sen, O., Soni, R., Virmani, D., Parekh, A., Lehman, P., Jena, S., et al. “A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device.” *Scientific Reports*, 2025, 15, 41040. doi:[10.1038/s41598-025-24972-y](https://doi.org/10.1038/s41598-025-24972-y). arXiv:[2510.19832](https://arxiv.org/abs/2510.19832). First public as Research Square preprint doi:10.21203/rs.3.rs-7330202/v1 (2025-08-27); arXiv 2510.19832 v1 (2025-10-07) [concurrent] [wiki: doi-10.1038-s41598-025-24972-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-24972-y/article.md) [wiki: arxiv-2510.19832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.19832/article.md) [wiki: pmc-12635066-eeg-handwrite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeg-handwrite/article.md) [wiki: pmc-12635066-eeghandw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeghandw/article.md) [wiki: pmc-12635066-lowlat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-lowlat/article.md)
7. <a id="ref-7"></a>Ravishankar, S., Ghosh, I., Zajzon, N., Fei, T., de Sa, V. “Handwriting decoding as a challenging motor task for EEG Foundation Models.” *arXiv preprint*, 2026. arXiv:[2605.15698](https://arxiv.org/abs/2605.15698). [later]
8. <a id="ref-8"></a>Pei, L., Ouyang, G. “Online recognition of handwritten characters from scalp-recorded brain activities during handwriting.” *Journal of Neural Engineering*, 2021, 18(4), 046070. doi:[10.1088/1741-2552/ac01a0](https://doi.org/10.1088/1741-2552/ac01a0).
9. <a id="ref-9"></a>Crell, M. R., Müller-Putz, G. R. “Handwritten character classification from EEG through continuous kinematic decoding.” *Computers in Biology and Medicine*, 2024, 182, 109132. doi:[10.1016/j.compbiomed.2024.109132](https://doi.org/10.1016/j.compbiomed.2024.109132). First public as bioRxiv 10.1101/2024.04.26.591369 (2024-04)
10. <a id="ref-10"></a>Kim, J., Kim, D., Lee, S. “Towards Scalable Handwriting Communication via EEG Decoding and Latent Embedding Integration.” *arXiv preprint*, 2024. arXiv:[2411.09170](https://arxiv.org/abs/2411.09170).
11. <a id="ref-11"></a>Qiu, Z., Allison, B. Z., Jin, J., Zhang, Y., Wang, X., Li, W., et al. “Optimized Motor Imagery Paradigm Based on Imagining Chinese Characters Writing Movement.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2017, 25(7), 1009-1017. doi:[10.1109/TNSRE.2017.2655542](https://doi.org/10.1109/TNSRE.2017.2655542).
12. <a id="ref-12"></a>Tong, J., Xing, Z., Wei, X., Yue, C., Dong, E., Du, S., et al. “Towards Improving Motor Imagery Brain-Computer Interface Using Multimodal Speech Imagery.” *Journal of Medical and Biological Engineering*, 2023, 43(3), 216-226. doi:[10.1007/s40846-023-00798-9](https://doi.org/10.1007/s40846-023-00798-9). [wiki: doi-10.1007-s40846-023-00798-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40846-023-00798-9/article.md)
13. <a id="ref-13"></a>Rybář, M., Poli, R., Daly, I. “Using data from cue presentations results in grossly overestimating semantic BCI performance.” *Scientific Reports*, 2024, 14, 28003. doi:[10.1038/s41598-024-79309-y](https://doi.org/10.1038/s41598-024-79309-y). [wiki: doi-10.1038-s41598-024-79309-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-79309-y/article.md) [wiki: pmc-11564751-semover](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-semover/article.md) [wiki: pmc-11564751-cue-inflation](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-cue-inflation/article.md)
14. <a id="ref-14"></a>Soni, R., Sen, O., Chatterjee, B. “Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10911750/v1](https://doi.org/10.21203/rs.3.rs-10911750/v1). [later] [wiki: rs-10911750-xsadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-xsadapt/article.md) [wiki: rs-10911750-eeg-handwriting-trie](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-eeg-handwriting-trie/article.md) [wiki: rs-10911750-handwrieeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-handwrieeg/article.md)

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
- [`components/M04/eeg-imagined-handwriting-letter-decoder.csv`](../../components/M04/eeg-imagined-handwriting-letter-decoder.csv): M04 topic "eeg-imagined-handwriting-letter-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/eeg-letter-decoder-accuracy-reporting.csv`](../../components/M12/eeg-letter-decoder-accuracy-reporting.csv): M12 topic "eeg-letter-decoder-accuracy-reporting", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
