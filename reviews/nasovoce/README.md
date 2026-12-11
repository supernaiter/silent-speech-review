# NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction

Rekimoto, J., Nishimura, Y., Yang, B. · CHI '26 · 2026 · [DOI](https://doi.org/10.1145/3772318.3791397) · [arXiv:2603.10324](https://arxiv.org/abs/2603.10324)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read English corpus text | Recorded speech production |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Clean mic audio target; frozen-recognizer distillation | Paired clean-audio target |  | ● Standard (Distillation not ablated.) |
| M03 Train / calibrate | Pooled 45 speakers, 104 h; noise mixed -10 to 10 dB | Pooled training with simulated noise |  | ● Standard (Seeds and model selection not stated.) |
| M04 Use-time act | Normal and whispered speech | Overt or whispered speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mic plus vibration sensor on nose pad | Conducted sensor on the neck | 71 of 123 | ● Standard (Nose site with microphone switching since 2018 (normal speech); whispered input at the nose is new, one site only.) |
| M06 Decoding | Dual-input enhancer before recognizer | Two-channel fusion for recognition | 42 of 68 | ● Standard (Gain measured against raw single channels; vibration alone beats the fused output on normal-speech WER at 0 dB.) |
| M07 Runtime aids | Off-the-shelf Whisper Large-v2, frozen | Recognizer with lexicon or language model |  | ● Standard (Not fine-tuned; decoding settings not stated.) |
| M08 Output | Enhanced audio and recognized text | Audio or text |  | ● Standard (Unchanged.) |
| M09 Confirmation | Not described | None |  | – Not applicable (Offline study.) |
| M10 Correction | Not described | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Clean references stated; test transcripts not | Corpus transcripts as references |  | ✕ Not reported (Clean audio is the reference; test transcript source and item counts not stated.) |
| M12 Evaluation | Digital noise on mic only; field tests qualitative | Noise physically present | 44 of 123 | ▼ Behind (Vibration channel never exposed to noise; undoes the conclusion of reliable whispered recognition under noise.) |
| M13 Hardware & limits | Glasses prototype, not streaming | Laboratory prototype |  | ● Standard (Streaming and phone integration future work.) |

</details>

## Verdict

At first public (March 2026) the headline had no shared measure with earlier whisper wearables, and has none today (Appendix): about 14% whispered word error rate (WER) at 0 dB SNR (Fig. 7; English, Whisper Large-v2 not fine-tuned, four speakers, noise mixed into the microphone only) [[1]](#ref-1) stands beside about 49% character accuracy for the authors' own English whisper mask with white noise played at 80 dB [[2]](#ref-2) and mostly below 10% WER for a Japanese in-ear earbud at about 80 dB(A), 15 phrases, one speaker [[3]](#ref-3). Both changed components are standard: a 2018 glasses system already paired a nose-pad vibration sensor with a microphone, switching between them by noise (M05) [[4]](#ref-4), and fusing air and conducted channels for recognition dates from 2004 (M06) [[5]](#ref-5); the §2 claim of no prior nasal fusion for recognition holds only because V-Speech switched rather than fused. The evaluation (M12) is behind the best comparable work and undoes the §5.1 conclusion of reliable whispered recognition under noise, because the vibration channel never receives the noise (Eq. 1). Fusion also costs accuracy in mild noise: at 10 dB SNR, inside the training range, whispered WER nearly doubles, about 5.5% to 10.5%<!--calc--> (Fig. 7).

## Against the field, component by component

### M05 Sensors: conducted sensor site and whispered input

**Usual approach:** Of 123 studies pairing a conducted sensor with an air microphone (Appendix), 71 place it on the neck and 23 at the ear, and 82 name whispered or murmured input; none names a nose pad, but V-Speech (2018) did: nose-pad vibration plus microphone switching, 30 speakers, 145 phrases, off-the-shelf recognizers, normal speech only [[4]](#ref-4).

**State of the art:** None of the earlier whispered-recognition studies shares the paper's protocol (Appendix); the closest is the English whisper mask [[2]](#ref-2) (2024).

A throat microphone recognized soft whisper at 32.9% WER after adaptation [[6]](#ref-6), and a NAM microphone held around 90% word accuracy on Japanese dictation with noise in the room [[7]](#ref-7), against the §1 claim that throat or skull sensors miss whisper; the authors expect the pair to work on the throat too (§6). New is whispered input at the nose, at one site only. Verdict: standard.

### M06 Processing: fusion of air and conducted channels

**Usual approach:** Of 68 studies feeding both channels into one model (Appendix), 42 name recognition and 32 enhancement or conversion; the paper takes the enhancement branch.

**State of the art:** The closest recognition result under the same noise condition, noise added to the air microphone only at 0 dB SNR, is from 2004: 95.6% to 52.6% WER with a throat microphone, 45% relative<!--calc--> [[5]](#ref-5). The paper's normal-speech WER at 0 dB falls from about 29% to 17.5%, but its vibration channel alone reaches about 12.5% there (Fig. 7).

The enhancer, trained on 104 hours (§4.1), is compared only with raw single channels (Secs. 5.1-5.3), so the gain mixes fusion with enhancement. Under the strongest noise the raw vibration channel is rated above the fused output on MUSHRA (41.5 versus 35.1, Fig. 9). The adaptive gating that §6 proposes was built into V-Speech as switching [[4]](#ref-4). Verdict: standard.

### M12 Evaluation: noise protocol

**Usual approach:** Of the same 123 studies, 44 name noise physically present while recording and 15 noise added digitally (Appendix).

**State of the art:** Noise played around the wearer with recognition per level: up to 80 dB with Whisper large [[2]](#ref-2) (2024) and about 80 dB(A) at the ear [[3]](#ref-3) (2025).

The authors concede artificially superimposed noise (§5.4), but not that it reaches only the microphone (Eq. 1, Fig. 6), so the flat vibration-channel WER and the floor under the fused output are set by the test design, and that test noise comes from the training corpus (§5.1). A 2015 murmur study recorded played noise through both sensors and added it to each channel [[8]](#ref-8); conducted sensors do pick up loud noise [[5]](#ref-5), [[7]](#ref-7). Verdict: behind the best comparable work: three earlier whisper or murmur wearables measured recognition with noise in the room [[3]](#ref-3), [[2]](#ref-2), [[7]](#ref-7), one of them the authors' own mask.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read English corpus text | Recorded speech production | – | standard |
| M02 Training-only supervision | Clean mic audio target; frozen-recognizer distillation | Paired clean-audio target | – | standard |
| M03 Training and adaptation | Pooled 45 speakers, 104 h; noise mixed -10 to 10 dB | Pooled training with simulated noise | – | standard |
| M04 Use-time action | Normal and whispered speech | Overt or whispered speech | – | standard |
| M05 Sensors | Mic plus vibration sensor on nose pad | Conducted sensor on the neck (71) | – | standard |
| M06 Processing and decoding | Dual-input enhancer before recognizer | Two-channel fusion for recognition (42) | 0 dB SNR, noise on air mic only: WER 95.6% to 52.6% with throat mic [[5]](#ref-5) (2004) | standard |
| M07 Lexicon and LM | Off-the-shelf Whisper Large-v2, frozen | Recognizer with lexicon or language model | – | standard |
| M08 Output | Enhanced audio and recognized text | Audio or text | – | standard |
| M09 Confirmation | Not described | None | – | not applicable |
| M10 Correction | Not described | None | – | not applicable |
| M11 Reference construction | Clean references stated; test transcripts not | Corpus transcripts as references | – | not reported |
| M12 Evaluation | Digital noise on mic only; field tests qualitative | Noise physically present (44) | – | behind |
| M13 Device and cost | Glasses prototype, not streaming | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- "Reliably recognize whispered speech even under noisy conditions" (§5.1) rests on digital noise with no point values, dispersion or test (Fig. 7).
- §5.4 claims higher accuracy than the microphone "under diverse noise conditions", against the authors' own §5.1 bound; §6 calls low-noise accuracy "comparable" where whispered and normal WER rise at 10 dB (Fig. 7).
- §5.2 says the vibration channel beats the fused output on PESQ and STOI under very strong noise; Fig. 8 shows the fused output ahead on PESQ (about 1.6 versus 1.25) and a tie on STOI.

## What the field needs next

- M12: whispered WER with noise played around the wearer and recorded by both sensors, beside an in-ear earbud [[3]](#ref-3).
- M05: nose, throat and ear canal on the same speakers.
- M06: microphone-only and vibration-only enhancers trained on the same 104 hours.

## Questions for the authors

- How do the 1,000 items relate to the 800 test utterances, and how many were whispered?
- Were the DEMAND recordings used at test disjoint from those used in training?
- Do the dB labels in Figs. 7 to 9 denote SNR or noise level?

## Appendix: literature search

Target first public 2026-03 (arXiv 2603.10324 v1); prior means first public before 2025-09, [concurrent] 2025-09 to 2026-09. Target values are read from the plotted points of Fig. 7 (to about half a point); those of [[2]](#ref-2) from its Fig. 14. Standing compares the target with the whispered or murmur studies below; none shares its language, speakers, recognizer and noise protocol. V-Speech [[4]](#ref-4) is characterised from its abstract. Counts cover all years in unique studies (versions merged); the year is unresolved for 36 of the 134 entries<!--calc-->. Of the topic studies first public after 2026-03, none reports whispered recognition from a worn conducted sensor.

- M05, body-conducted-sensor-with-air-microphone. Inclusion rule: speech studies that record a skin-, bone- or tissue-conducted sensor from the talker together with an air microphone; design compared is the body site and whether whispered or murmured input is used; sensors only named in related work still match (upper bound); versions count once. Counts: slot-filled 7,329 unique studies for M05; keyword matches 123 unique studies (134 entries). Designs: body site neck 71, ear 23, face 20 (slot-filled); whispered or murmured input 82, neck or throat 61, ear 38, nose pad or nasal bridge 0 (keyword matches, main text). Read in full: [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7). Known-item recall 0.83 (5 of 6 seeds).
- M06, air-and-body-conducted-channel-fusion. Inclusion rule: speech studies that feed an air-microphone channel and a conducted channel from the same talker into one model or feature mapping; voice-activity-only use counts by keyword only; versions count once. Counts: slot-filled 7,345 unique studies for M06; keyword matches 68 unique studies (72 entries). Designs (keyword matches, main text): whispered or murmured wording 43, recognition 42, enhancement or conversion 32, deep-network fusion 23. Read in full: [[5]](#ref-5), [[8]](#ref-8). Known-item recall 0.75 (3 of 4 seeds).
- M12, body-conducted-sensor-noise-test-protocol. Inclusion rule: the M05 population; design compared is whether quantitative noise tests expose the conducted sensor to the noise or add noise digitally to the air channel only; a paper naming both is counted under each; qualitative field recordings do not count. Counts: slot-filled 6,960 unique studies for M12; keyword matches 123 unique studies. Designs (keyword matches, main text): noise physically present 44, statistical test or dispersion named 37, noise added digitally 15. Read in full: [[5]](#ref-5), [[8]](#ref-8), [[3]](#ref-3), [[2]](#ref-2), [[7]](#ref-7). Known-item recall 0.75 (3 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rekimoto, J., Nishimura, Y., Yang, B. “NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction.” *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)*, 2026. doi:[10.1145/3772318.3791397](https://doi.org/10.1145/3772318.3791397). arXiv:[2603.10324](https://arxiv.org/abs/2603.10324). Target. Read as arXiv v1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/nasovoce) [wiki: arxiv-2603.10324](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.10324/article.md)
2. <a id="ref-2"></a>Hiraki, H., Kanazawa, S., Miura, T., Yoshida, M., Mochimaru, M., Rekimoto, J. “WhisperMask: A Noise Suppressive Mask-Type Microphone for Whisper Speech.” *Proceedings of the Augmented Humans International Conference (AHs 2024)*, 2024. doi:[10.1145/3652920.3652925](https://doi.org/10.1145/3652920.3652925). arXiv:[2408.12500](https://arxiv.org/abs/2408.12500). Prior; same senior author as the target; deciding prior for M12. [wiki: arxiv-2408.12500](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.12500/article.md)
3. <a id="ref-3"></a>Fukumoto, M. “Whisphone: Whispering Input Earbuds.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.01636](https://doi.org/10.48550/arXiv.2501.01636). arXiv:[2501.01636](https://arxiv.org/abs/2501.01636). Prior; closest whispered result for M05; state of the art for M12. [wiki: arxiv-2501.01636](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.01636/article.md)
4. <a id="ref-4"></a>Cordourier Maruri, H. A., Lopez-Meyer, P., Huang, J., Beltman, W. M., Nachman, L., Lu, H. “V-Speech: Noise-Robust Speech Capturing Glasses Using Vibration Sensors.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2018, 2(4), 180. doi:[10.1145/3287058](https://doi.org/10.1145/3287058). Prior; nose-pad vibration sensor with microphone switching; conditions from its abstract.
5. <a id="ref-5"></a>Graciarena, M., Franco, H., Myers, G., Cowan, C., Cesari, F., Abrash, V. “Combination of Standard and Throat Microphones for Robust Speech Recognition in Highly Noisy Environments.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-302](https://doi.org/10.21437/Interspeech.2004-302). Prior; deciding prior for M06 and M12; state of the art for M06. [wiki: isca-graciarena04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-graciarena04_interspeech/article.md)
6. <a id="ref-6"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. INTERSPEECH 2004 - ICSLP*, 2004. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; deciding prior for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md)
7. <a id="ref-7"></a>Nakajima, Y., Kashioka, H., Campbell, N., Shikano, K. “Non-Audible Murmur (NAM) Recognition.” *IEICE Transactions on Information and Systems*, 2006, E89-D(1), 1–8. doi:[10.1093/ietisy/e89-d.1.1](https://doi.org/10.1093/ietisy/e89-d.1.1). Prior; deciding prior for M05 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-nam-recognition) [wiki: ieice-e89d-nakajima-nam-2006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieice-e89d-nakajima-nam-2006/article.md)
8. <a id="ref-8"></a>Tajiri, Y., Tanaka, K., Toda, T., Neubig, G., Sakti, S., Nakamura, S. “Non-Audible Murmur Enhancement based on Statistical Conversion using Air- and Body-Conductive Microphones in Noisy Environments.” *Proc. INTERSPEECH 2015*, 2015, 2769–2773. doi:[10.21437/Interspeech.2015-583](https://doi.org/10.21437/Interspeech.2015-583). Prior; deciding prior for M06 and M12. [wiki: doi-10.21437-interspeech.2015-583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-583/article.md)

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
- [`components/M05/body-conducted-sensor-with-air-microphone.csv`](../../components/M05/body-conducted-sensor-with-air-microphone.csv): M05 topic "body-conducted-sensor-with-air-microphone", every candidate paper with its decision (7329 slot-filled, 123 pattern match, usual design in 71, 2 read in full)
- [`components/M06/air-and-body-conducted-channel-fusion.csv`](../../components/M06/air-and-body-conducted-channel-fusion.csv): M06 topic "air-and-body-conducted-channel-fusion", every candidate paper with its decision (7345 slot-filled, 68 pattern match, usual design in 42, 2 read in full)
- [`components/M12/body-conducted-sensor-noise-test-protocol.csv`](../../components/M12/body-conducted-sensor-noise-test-protocol.csv): M12 topic "body-conducted-sensor-noise-test-protocol", every candidate paper with its decision (6960 slot-filled, 123 pattern match, usual design in 44, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment](../brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation/) (2026). Earlier work on these recordings decodes sentences, not envelopes; no listener shows envelope tracking (best |r| 0.19, not tracking); the online conformal exit is new but needs true labels.
- [Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics](../efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/) (2026). No matched result exists for its 92.30% on 100 silent words with five face and neck accelerometers; the subset search is standard and its five-sensor coverage test is confounded.
- [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/) (2026). Decoder acoustic loss and joint WER/EMA scoring are standard; best EMA r 0.291 matches the reimplemented baseline 0.289, and the trade-off rests on one seed.
- [Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval](../interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d/) (2026). No shared measure: 39.75% top-1 among 1,005 MEG-MASC windows vs a prior 41.3% on another bank. First source-mapped deep front end for this task; which speech features it uses stays unranked.
- [Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise](../soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise/) (2026). A camera-tracked strain choker reaches 85.8% on 26 words, below earlier wearables (95.25% on 20, 97.4% on 93); its subject-independent split cannot be reproduced from the paper.
- [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/) (2026). First open-vocabulary silent speech result from acoustic-sensing glasses (26.3% WER, one speaker); the same test set now reaches 14.9% with a language model and ensembling.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
