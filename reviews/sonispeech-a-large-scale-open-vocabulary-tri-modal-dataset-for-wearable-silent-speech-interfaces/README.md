# SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces

Zhang, R., Liu, J., Guimbretière, F., Zhang, C. · Proc. Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-1625](https://doi.org/10.21437/Interspeech.2026-1625) · [arXiv:2608.00803](https://arxiv.org/abs/2608.00803)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced and silent reading | Recorded production |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts as CTC targets | Text or audio targets |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Pooled voiced and silent | Paired audio | 31 of 138 | ● Standard (No spread.) |
| M04 Use-time act | Voiced-only model on silent | Overt speech |  | ● Standard (78.4% vs 16.9% WER.) |
| M05 Sensing | FMCW echoes on glasses | Continuous-wave carrier | 5 of 11 | ▲ Ahead (First open vocabulary from echoes.) |
| M06 Decoding | ResNet-34, CTC, greedy | Neural encoder |  | ● Standard (Unchanged.) |
| M07 Runtime aids | No language model | Language model |  | ● Standard (Deliberate lower bound.) |
| M08 Output | Subword text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | Not described | None |  | – Not applicable (Offline.) |
| M10 Correction | Not described | None |  | – Not applicable (Offline.) |
| M11 Eval reference | One-speaker paired corpus | One-speaker paired EMG corpus |  | ● Standard (EMG benchmark design, new sensor.) |
| M12 Evaluation | Held-out sessions, one speaker | User held out (closed sets) | 5 of 11 | ● Standard (One speaker, as in open-vocabulary corpora.) |
| M13 Hardware & limits | Glasses, Teensy back-end, laptop camera | Wearable prototype |  | ✕ Not reported (No latency or power.) |

</details>

## Verdict

When it appeared, the paper [[1]](#ref-1) gave, as its authors claim (§5.1), the first open-vocabulary word error rate for naturally articulated silent speech sensed by inaudible acoustic echoes: 26.3% on 1,000 silent test sentences from one speaker without a language model, where earlier acoustic sensing reached 8.4% WER on 54 sentences built from 29 words [[2]](#ref-2); today the same test set stands at 23.6% with the same training sessions plus synthetic pretraining and at 14.9% with language-model decoding and ensembling [[3]](#ref-3). The advance sits in one component, taking eyewear echo sensing (M05) from command sets to open sentences, which is ahead: none of the 11 earlier acoustic-sensing decoders (Appendix) recognizes open-vocabulary words or sentences. The corpus (M11) follows the one-speaker paired design of the EMG benchmark, and the voiced-to-silent transfer gap (M04) and voiced-data gain (M03) repeat silent EMG results from 2020 [[4]](#ref-4); these, and the one-speaker test (M12), are standard.

## Against the field, component by component

### M05 Sensors: echo sensing at open vocabulary

**Usual approach:** Of 11 earlier studies that decode speech or articulatory state from an emitted acoustic signal (Appendix), 5 use a continuous-wave carrier (Doppler or phase), 4 FMCW, chirp or echo profiles and 1 OFDM. The largest vocabulary among them is 54 sentences from 29 words (8.1% WER on held-out sentences) [[2]](#ref-2). The paper takes FMCW echo profiles from the 31-command EchoSpeech [[5]](#ref-5) (§3.5) and departs by decoding open sentences.

**State of the art:** At publication its 26.3% on 1,684 test word types (Table 2, Table 3) was the only open-vocabulary result for acoustic sensing. On the same test set a [concurrent] system from the same group reaches 23.6% at the paper's 140 sessions with 104 h of synthetic pretraining and 14.9% with language-model decoding and ensembling (2026) [[3]](#ref-3). The closest earlier open-sentence result from a non-contact sensor, Wi-Fi backscatter, is 36.87% WER (15 participants, 340 sentences, random 80/20 split) [[6]](#ref-6), neither acoustic nor worn.

Verdict: ahead, as a first demonstration; the command-set systems the target cites [[5]](#ref-5), [[7]](#ref-7) and the earbud systems that spell words [[8]](#ref-8), [[9]](#ref-9) stop short of open-vocabulary natural articulation.

### M11 Corpus: one-speaker paired voiced and silent sentences

**Usual approach:** Of 64 earlier non-review studies with silent sentence material and a WER (Appendix), 42 mention video, 32 surface EMG, 11 ultrasound tongue imaging and 20 a single speaker. One speaker reading parallel voiced and silent open sentences is the EMG benchmark's design (3.6 hours silent, 9,828 word types) [[4]](#ref-4), which the authors follow (§6); the new element is the sensor, credited under M05.

**State of the art:** The EMG benchmark stands at 22.2% WER with a 4-gram language model and 12.2% with LLM rescoring (2024) [[10]](#ref-10); this corpus stands at 18.8% and 14.9% under similar decoding (2026) [[3]](#ref-3), with sensor, speaker and text all different.

SSR7000 released 7,484 silent utterances from one speaker [[11]](#ref-11). SoniSpeech's 9,000 silent utterances (Table 2) are 1.2 times that and, at 5.41 s each, about 13.5 hours, 3.8 times the EMG silent data, with fewer word types<!--calc-->. Larger, but the same design with a new sensor. Verdict: standard.

### M03 Training: pooling voiced and silent data

**Usual approach:** Among 354 unique studies naming overt and silent production (Appendix), paired audio is the most frequent supervision (31 of 138, text prompts 23); the paper pools both modes with no cross-mode term (§4.2).

**State of the art:** A [concurrent] silent-voiced alignment loss lowers the ASR WER of speech synthesized from silent EMG from 26.75% to 25.14%, over 10 seeds, p = 0.002 (2026) [[12]](#ref-12).

Adding voiced data cuts silent WER from 33.7% to 26.3% (Table 3; 22% relative)<!--calc-->, but the pooled model trains on 280 sessions against 140 and the silent-only curve had not saturated at 140 (§5.2): the gain is not separated from more data. In silent EMG, dropping vocalized-only data raised ASR WER on synthesized audio from 68.0% to 71.6% in 2020 [[4]](#ref-4). The voiced-only model's 78.4% silent WER (Table 3) repeats the transfer gap known from silent EMG [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced and silent reading | Recorded production | – | standard |
| M02 Training-only supervision | Transcripts as CTC targets | Text or audio targets | – | standard |
| M03 Training and adaptation | Pooled voiced and silent | Paired audio (31) | 25.14% EMG-to-speech ASR WER, 10 seeds [[12]](#ref-12) | standard |
| M04 Use-time action | Voiced-only model on silent | Overt speech | – | standard |
| M05 Sensors | FMCW echoes on glasses | Continuous-wave carrier (5) | 23.6% (140 sessions); 14.9% with LM [[3]](#ref-3) | ahead |
| M06 Processing and decoding | ResNet-34, CTC, greedy | Neural encoder | – | standard |
| M07 Lexicon and LM | No language model | Language model | 18.8% with lexicon and 4-gram [[3]](#ref-3) | standard |
| M08 Output | Subword text | Text | – | standard |
| M09 Confirmation | Not described | None | – | not applicable |
| M10 Correction | Not described | None | – | not applicable |
| M11 Reference construction | One-speaker paired corpus | One-speaker paired EMG corpus | 14.9% here [[3]](#ref-3); 12.2% EMG [[10]](#ref-10) | standard |
| M12 Evaluation | Held-out sessions, one speaker | User held out (closed sets) (5) | 14.22–19.05% cross-user, 41 words, per-user fine-tuning [[13]](#ref-13) | standard |
| M13 Device and cost | Glasses, Teensy back-end, laptop camera | Wearable prototype | – | not reported |

## Where the claims outrun the evidence

- §6 calls open-vocabulary wearable silent speech tractable on the strength of one speaker, an author (§3.3), in one quiet room with sessions, not users, held out; the authors state this scope (§6), so it holds for that wearer, while 5 of the 11 earlier acoustic-sensing decoders hold users out (Appendix) [[14]](#ref-14), [[2]](#ref-2), [[13]](#ref-13).
- The abstract's 34 hours is session time (34.1 h, Table 2); valid utterances total 26.7 hours (§3.4).
- Baselines use 140 of 160 training sessions per mode: one microphone channel was noisy in the last 20 silent and last 11 voiced sessions (§3.3).
- §5.1 reads the 16.9% voiced WER as articulatory information "even without any audible components", yet says voiced speech puts energy into the 18–39 kHz sensing band.
- No WER is given on the 242 unseen test word types (Table 2, Table 3).
- Robustness to walking and noise is cited from EchoSpeech (§6), not measured.

## What the field needs next

- M12: held-out speakers and re-worn sessions on this hardware.
- M03: a cross-mode alignment loss [[12]](#ref-12) against pooling on the paired data.
- M05: echo, video and fused models on one split.

## Questions for the authors

- How many seeds, and what spread per Table 3 value?
- Which data selected the checkpoint?
- How is text normalized before WER scoring?

## Appendix: literature search

- M05 active-acoustic-speech-sensing (topic table, appended). Inclusion rule: studies that emit an acoustic signal and decode speech, words or articulatory state from its reflection; B-mode ultrasound, RF radar, Wi-Fi and laser excluded; versions once. Counts: 7,329 slot-filled, 22 pattern match (unique studies); the topic table held 28 studies. Removing reviews, imaging, radar or laser, EMG, triboelectric and passive-microphone studies, studies without speech decoding (voice activity, head gesture, perception) and the target leaves 11 earlier decoders, by the design each describes: continuous-wave carrier 5, FMCW, chirp or echo profile 4, OFDM 1, other 1. EchoSpeech, EarCommand and ReHEarSSE are cited by the target and not in the count. Read in full: [[2]](#ref-2), [[14]](#ref-14), [[9]](#ref-9), [[6]](#ref-6), [[1]](#ref-1), [[3]](#ref-3).
- M11 open-vocabulary-silent-speech-corpus (new). Inclusion rule: silent speech, sentence-level or open-vocabulary material and a WER, any signal; imagined speech and silent reading stay in the upper-bound count; closed command sets excluded; versions once. Counts: 234 slot-filled, 110 pattern match (unique studies); 64 remain after removing reviews and work first public from 2026-02 on or with an unresolved date. Signal and speaker counts are keyword matches in the main text: video 42, surface EMG 32, ultrasound tongue imaging 11, single speaker 20; acoustic sensing 3, of which only [[2]](#ref-2) uses it (the others are depth sensing and ultrasound tongue imaging). Read in full: [[10]](#ref-10), [[4]](#ref-4), [[11]](#ref-11), [[2]](#ref-2), [[6]](#ref-6). Known-item recall 0.75 (3 of 4).
- M03 overt-silent-joint-training (topic table, appended). Inclusion rule: how overt recordings enter the training of a silent-speech decoder (pooled, fine-tuned, target transfer, adversarial, explicit cross-mode distance). Counts: 1,526 slot-filled, 354 pattern match (unique studies); population 138. Usual design: paired audio supervision, 31 (slot-filled). Read in full: [[4]](#ref-4), [[12]](#ref-12). Known-item recall 1.0.
- M12 acoustic-sensing-test-split (topic table, appended). Inclusion rule: the 11 earlier decoders of the M05 entry; design compared is a user-held-out, session-held-out or random test split. Counts before filtering: 6,960 slot-filled, 22 pattern match (unique studies). User-held-out test: 5 of 11 (keyword matches). Read in full: [[14]](#ref-14), [[2]](#ref-2), [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, R., Liu, J., Guimbretière, F., Zhang, C. “SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces.” *Proc. Interspeech 2026*, 2026, 849–854. doi:[10.21437/Interspeech.2026-1625](https://doi.org/10.21437/Interspeech.2026-1625). arXiv:[2608.00803](https://arxiv.org/abs/2608.00803). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces) [wiki: arxiv-2608.00803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.00803/article.md) [wiki: isca-zhang26y-sonispeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang26y-sonispeech/article.md)
2. <a id="ref-2"></a>Luo, J., Wang, J., Cheng, N., Jiang, G., Xiao, J. “End-to-End Silent Speech Recognition with Acoustic Sensing.” *2021 IEEE Spoken Language Technology Workshop (SLT)*, 2021. doi:[10.1109/SLT48900.2021.9383622](https://doi.org/10.1109/SLT48900.2021.9383622). arXiv:[2011.11315](https://arxiv.org/abs/2011.11315). Prior; deciding prior for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing) [wiki: arxiv-2011.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.11315/article.md)
3. <a id="ref-3"></a>Liu, J., Zhang, R., Guimbretière, F., Zhang, C. “Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2610.15671](https://arxiv.org/abs/2610.15671). Concurrent, same group; current results on the SoniSpeech silent test set. [concurrent]
4. <a id="ref-4"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521–5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Prior; one-speaker paired corpus design and voiced-data findings (M03, M04, M11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
5. <a id="ref-5"></a>Zhang, R., Li, K., Hao, Y., Wang, Y., Lai, Z., Guimbretière, F., et al. “EchoSpeech: Continuous Silent Speech Recognition on Minimally-Obtrusive Eyewear Powered by Acoustic Sensing.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*, 2023. doi:[10.1145/3544548.3580801](https://doi.org/10.1145/3544548.3580801). Prior; source of the echo-profile front end (cited by the target). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic)
6. <a id="ref-6"></a>Tian, Y., Du, H., Gu, C., Zhang, J., Wang, S., Zhou, H., et al. “Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter.” *arXiv preprint*, 2026. arXiv:[2601.18177](https://arxiv.org/abs/2601.18177). Prior; closest earlier open-sentence result from a non-contact sensor. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter) [wiki: arxiv-2601-18177-lipsiri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601-18177-lipsiri/article.md)
7. <a id="ref-7"></a>Jin, Y., Gao, Y., Xu, X., Choi, S., Li, J., Liu, F., et al. “EarCommand: "Hearing" Your Silent Speech Commands in Ear.” *Proc. ACM Interact. Mob. Wearable Ubiquitous Technol.*, 2022, 6(2). doi:[10.1145/3534613](https://doi.org/10.1145/3534613). Prior; acoustic-sensing command set (cited by the target). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/earcommand-hearing-your-silent-speech-commands-in-ear)
8. <a id="ref-8"></a>Dong, X., Chen, Y., Nishiyama, Y., Sezaki, K., Wang, Y., Christofferson, K., et al. “ReHEarSSE: Recognizing Hidden-in-the-Ear Silently Spelled Expressions.” *Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems (CHI '24)*, 2024. doi:[10.1145/3613904.3642095](https://doi.org/10.1145/3613904.3642095). Prior; spelling-based acoustic sensing (cited by the target).
9. <a id="ref-9"></a>Dong, X., Xu, L., He, L., Han, Z., Christofferson, K., Chen, Y., et al. “Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning.” *arXiv preprint*, 2025. arXiv:[2512.16518](https://arxiv.org/abs/2512.16518). Prior; spelling-based acoustic sensing. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult) [wiki: arxiv-2512.16518](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.16518/article.md)
10. <a id="ref-10"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; state of the art for M11 (EMG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
11. <a id="ref-11"></a>Kimura, N., Su, Z., Saeki, T., Rekimoto, J. “SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition.” *Proceedings of the 13th Language Resources and Evaluation Conference (LREC 2022)*, 2022, 6866–6873. doi:[10.63317/2b659u3p6oeh](https://doi.org/10.63317/2b659u3p6oeh). Prior; one-speaker silent corpus compared for M11. [wiki: lrec22-ssr7000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-ssr7000/article.md) [wiki: doi-10.63317-2b659u3p6oeh](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.63317-2b659u3p6oeh/article.md)
12. <a id="ref-12"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. INTERSPEECH 2026*, 2026. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). Concurrent; state of the art for M03. [concurrent] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
13. <a id="ref-13"></a>Zhou, M., Chen, Y., Xue, G. “M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces.” *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)*, 2025. doi:[10.1145/3706598.3714174](https://doi.org/10.1145/3706598.3714174). Prior; acoustic-sensing decoder with a cross-user test. [wiki: doi-10.1145-3706598.3714174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3706598.3714174/article.md)
14. <a id="ref-14"></a>Zhu, B., Hazen, T. J., Glass, J. R. “Multimodal Speech Recognition with Ultrasonic Sensors.” *Proc. INTERSPEECH 2007*, 2007. doi:[10.21437/Interspeech.2007-284](https://doi.org/10.21437/Interspeech.2007-284). Prior; acoustic-sensing decoder with a user-held-out test. [wiki: isca-zhu07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhu07_interspeech/article.md)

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
- [`components/M03/overt-silent-joint-training.csv`](../../components/M03/overt-silent-joint-training.csv): M03 topic "overt-silent-joint-training", every candidate paper with its decision (1526 slot-filled, 354 pattern match, usual design in 31, 5 read in full)
- [`components/M05/active-acoustic-speech-sensing.csv`](../../components/M05/active-acoustic-speech-sensing.csv): M05 topic "active-acoustic-speech-sensing", every candidate paper with its decision (7329 slot-filled, 22 pattern match, usual design in 16, 3 read in full)
- [`components/M11/open-vocabulary-silent-speech-corpus.csv`](../../components/M11/open-vocabulary-silent-speech-corpus.csv): M11 topic "open-vocabulary-silent-speech-corpus", every candidate paper with its decision (234 slot-filled, 110 pattern match, usual design in 62, 4 read in full)
- [`components/M12/acoustic-sensing-test-split.csv`](../../components/M12/acoustic-sensing-test-split.csv): M12 topic "acoustic-sensing-test-split", every candidate paper with its decision (6960 slot-filled, 22 pattern match, usual design in 7, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment](../brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation/) (2026). Earlier work on these recordings decodes sentences, not envelopes; no listener shows envelope tracking (best |r| 0.19, not tracking); the online conformal exit is new but needs true labels.
- [Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics](../efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/) (2026). No matched result exists for its 92.30% on 100 silent words with five face and neck accelerometers; the subset search is standard and its five-sensor coverage test is confounded.
- [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/) (2026). Decoder acoustic loss and joint WER/EMA scoring are standard; best EMA r 0.291 matches the reimplemented baseline 0.289, and the trade-off rests on one seed.
- [Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval](../interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d/) (2026). No shared measure: 39.75% top-1 among 1,005 MEG-MASC windows vs a prior 41.3% on another bank. First source-mapped deep front end for this task; which speech features it uses stays unranked.
- [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../nasovoce/) (2026). No shared measure with earlier whisper wearables: about 14% whispered word error at 0 dB SNR, but noise was added to the microphone only, so robustness in real noise is unmeasured.
- [Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise](../soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise/) (2026). A camera-tracked strain choker reaches 85.8% on 26 words, below earlier wearables (95.25% on 20, 97.4% on 93); its subject-independent split cannot be reproduced from the paper.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
