# Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control

Scheck, K. · University of Bremen (dissertation) · 2026 · [doi:10.26092/elib/5498](https://doi.org/10.26092/elib/5498)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted reading, audible and hybrid sessions | Prompted reading |  | ● Standard (Hybrid sessions as in earlier silent-EMG corpora.) |
| M02 Teacher signal | Wearer's audio, DTW-aligned | Wearer's own audio |  | ● Standard (Text-to-speech targets appear only in the reprinted DiffMV-ETS study.) |
| M03 Train / calibrate | One model pooled over 17 speakers; session sweep 2 to 10 | One speaker's data | 22 of 28 | ● Standard (Pooled EMG-to-speech training predates it, including the group's 2024 study [@scheck2024cross].) |
| M04 Use-time act | Silent or audible articulation, voice prompt | Silent or audible articulation |  | ● Standard (Voice prompt taken from the wearer's own audible recording.) |
| M05 Sensing | 8 bipolar channels; channel-drop analysis | Facial sEMG montage |  | ● Standard (Channel subsets evaluated without retraining.) |
| M06 Decoding | CNN-Transformer to soft units, channel and time masking | Encoder to spectral or unit targets |  | ● Standard (Lower CER than retrained baselines, but augmentation and encoder changes are not separated from run spread.) |
| M07 Runtime aids | Open vocabulary, no LM | Open vocabulary, no LM |  | ● Standard (Book sentences, disjoint test set.) |
| M08 Output | Reference-audio voice, causal decoder | One output voice | 23 of 28 | ● Standard (Voice selection from reference audio dates from 2023 [@scheck2023su].) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Book sentences, disjoint test set | Prompted transcripts |  | ● Standard (Test sentences excluded from training.) |
| M12 Evaluation | 17 speakers; ASR CER, speaker similarity | Per-speaker test |  | ● Standard (The same model is reported with CERs up to 1.1 points apart across tables.) |
| M13 Hardware & limits | Causal, 32 ms algorithmic, selectable voice | Offline, one voice | 16 of 28 | ▲ Ahead (The authors claim the first multi-voice low-latency model; no earlier system combines causal synthesis and voice selection (Appendix).) |

</details>

## Verdict

The MyoSound manuscript in this dissertation [[1]](#ref-1) (pp. 161-175) gives the first causal, streamable silent-EMG synthesizer with a selectable voice (0 of 28 earlier systems, Appendix): 32 ms algorithmic latency and .837 similarity to unseen voices with 17 speakers, where the lowest earlier latency, under 20 ms, is one voice on audible EMG only [[2]](#ref-2); no later study reports on MyoSound. The reprinted DiffMV-ETS study is reviewed separately [[3]](#ref-3). The price is intelligibility: silent-speech character error rates (CER) of 60.1% and 68.6% for high- and low-resource speakers against 49.9% and 59.3% offline (Table II, p. 167). Causal synthesis with voice selection is ahead; pooled cross-speaker training scales up the group's 2024 result [[4]](#ref-4) and is standard, as is voice selection, which dates from 2023 [[5]](#ref-5). The headline low-resource gain, 81.0% to 38.9% audible CER (Table III, p. 168), sets about 25 hours of pooled data against as little as 16 minutes trained from scratch, with no fine-tuned baseline. Voice similarity is in-corpus and every speaker could phonate, so voice restoration is untested.

## Against the field, component by component

### M13 Device and cost: causal synthesis with a selectable voice

**Usual approach:** 16 of the 28 earlier surface-EMG synthesis systems run offline in one voice (Appendix), e.g. [[6]](#ref-6); the 6 causal ones all speak in one voice, and the 2 selectable-voice ones run offline [[5]](#ref-5), [[7]](#ref-7).

**State of the art:** this system (2026), 32 ms with a selectable voice; lowest latency remains Stream-ETS (2023), under 20 ms in one voice [[2]](#ref-2). The [concurrent] emg2speech has "a 1s causal receptive field" in one voice [[8]](#ref-8); the [later] MyoCodec uses 100 ms lookahead [[9]](#ref-9).

The authors claim "the first multi-voice, low-latency sEMG-to-Speech model" (Sec. I), and none of the 28 earlier systems contradicts it (Appendix). Causality costs little similarity (.840 to .837 to unseen voices, Table II) but much intelligibility; six look-ahead frames cut audible CER from 40.06% to 29.4% at 120 ms more latency<!--calc-->. Stream-ETS "was not applicable to silent speech" (Sec. II-B); the streaming brain-to-voice decoder of [[10]](#ref-10), 90 ms on intracranial signals, was also applied to the Gaddy EMG corpus (74% WER, as reported by [[8]](#ref-8)). Verdict: ahead, a first demonstration. The 32 ms adds a 20 ms frame to about 12 ms of processing on unstated hardware, and speed was measured "using single-forward pass inference, i.e., non-streaming" (Sec. V-E).

### M03 Training: one model pooled over speakers

**Usual approach:** 22 of the 28 earlier systems train on one speaker's data, 10 as per-speaker models on multi-speaker corpora and 12 on one-speaker corpora [[11]](#ref-11), [[6]](#ref-6); 4 pool several speakers: four [[4]](#ref-4), 8 [[12]](#ref-12), 3 with mixed results [[13]](#ref-13) and 11 [[14]](#ref-14) (Appendix).

**State of the art:** as of 2026 no other study reports on MyoSound or EMG-Vox (Appendix); the largest earlier pool, 11 speakers in 2025 [[14]](#ref-14), uses another corpus and metric.

Pooling helps on average (p < 0.01) but by about 3 points for high-resource speakers, two of whom miss significance in some conditions (Sec. VI-C). The authors attribute the 2024 gain "to the increased amount of training data" (Ch. 4.2.3). Verdict: standard; the session sweep (Fig. 10) is the new finding.

### M08 Output: voice selection in a causal decoder

**Usual approach:** 23 of the 28 earlier systems speak in one voice (Appendix); voices come from reference audio [[5]](#ref-5) or a face image [[7]](#ref-7).

**State of the art:** the non-causal DiffMV-ETS decoder (2025) retrained on MyoSound: .848 to unseen voices against .840 for MyoVoicer (Table II).

Verdict: standard; the credited conditioning gain (Sec. VI-A) is confounded, as below.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted reading, audible and hybrid sessions | Prompted reading | – | standard |
| M02 Training-only supervision | Wearer's audio, DTW-aligned | Wearer's own audio | – | standard |
| M03 Training and adaptation | One model pooled over 17 speakers; session sweep 2 to 10 | One speaker's data (22) | – | standard |
| M04 Use-time action | Silent or audible articulation, voice prompt | Silent or audible articulation | – | standard |
| M05 Sensors | 8 bipolar channels; channel-drop analysis | Facial sEMG montage | – | standard |
| M06 Processing and decoding | CNN-Transformer to soft units, channel and time masking | Encoder to spectral or unit targets | – | standard |
| M07 Lexicon and LM | Open vocabulary, no LM | Open vocabulary, no LM | – | standard |
| M08 Output | Reference-audio voice, causal decoder | One output voice (23) | .848, DiffMV-ETS decoder retrained on MyoSound (Table II [[1]](#ref-1)) | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Book sentences, disjoint test set | Prompted transcripts | – | standard |
| M12 Evaluation | 17 speakers; ASR CER, speaker similarity | Per-speaker test | – | standard |
| M13 Device and cost | Causal, 32 ms algorithmic, selectable voice | Offline, one voice (16) | This paper, 32 ms algorithmic with voice selection (2026); Stream-ETS under 20 ms, one voice [[2]](#ref-2) | ahead |

## Where the claims outrun the evidence

- The FiLM-only row uses the baseline encoder [[1]](#ref-1), so the .804 to .834 gain mixes encoder and decoder changes.
- The same non-causal model is reported at 22.8%, 22.6% and 23.7% high-resource audible CER across Tables II-IV [[1]](#ref-1), a 1.1-point spread<!--calc-->; the channel-drop half of the claim that for causal models "both augmentations improved sEMG model performance" rests on 0.6 to 0.8-point differences<!--calc-->, inside it; time masking (1.7 to 3.9 points<!--calc-->) clears it.
- Voice similarity is in-corpus [[1]](#ref-1): the wearer prompt is an audible utterance of the same session, the decoder trained on up to 15 minutes of each speaker's audio, and the unseen voices are LibriTTS-R test speakers of the corpus the decoder trained on (Secs. V-C, V-E).
- Intelligibility is ASR CER alone: Sec. V-E announces "objective and subjective metrics" [[1]](#ref-1), but no listening test is reported.
- The low-resource comparison omits the fine-tuned baseline that the reprinted 2024 study found better than training from scratch [[4]](#ref-4).

## What the field needs next

- M13: streaming latency measured on named hardware, with listener tests and a look-ahead curve for silent EMG.
- M03: pooled pretraining plus per-speaker fine-tuning against from-scratch models.
- M08: the conditioned and FiLM-only decoders on the same encoder, trained without the test corpus, prompted with pre-impairment recordings.

## Questions for the authors

- On which hardware, and in streaming mode, was the 12 ms per 20 ms frame measured?
- Why do Tables II-IV give different CERs for the same non-causal model, and how many training runs stand behind each?
- When will MyoSound be released, with which splits?

## Appendix: literature search

- Population for M03, M08 and M13: surface-EMG speech synthesis systems (EMG to audible speech, or to speech features or units for a synthesizer) first public before 2025-07 (target first public 2026-01); versions merged by title; studies the dissertation cites or reprints without a separate entry in the collection added by DOI ([[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[10]](#ref-10), [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), Lam et al. 2005, Ren et al. 2023, Hou et al. 2024, Sualiheen and Kim 2025); 28 included, 20 labelled from their own text and 8 from the citing text. The population is broader than the 16 of the DiffMV-ETS review because studies cited by the dissertation are added. [Concurrent], 2025-07 to 2026-07: DiffMV-ETS [[3]](#ref-3), emg2speech [[8]](#ref-8) and three offline systems; [later]: MyoCodec [[9]](#ref-9) and two offline systems. Search for the corpus and model names over all source texts: 1 text, the target.
- M03 emg-to-speech-cross-speaker-pooled-training. Inclusion rule: surface-EMG speech synthesis systems classified by training pool, per- or single-speaker models versus one model on pooled real EMG of several speakers, with or without adaptation; recognition-only, speech-to-EMG, other signals and reviews excluded; synthetic extra-speaker EMG with one real speaker counts as single-speaker. Slot-filled 1,526 unique studies; keyword matches 13 unique studies (main text). Labels over the 28 prior systems: per-speaker 10, single-speaker 12, pooled 4, unclassified 2 (confirmed). Read: target, [[4]](#ref-4) (reprinted), [[7]](#ref-7). Known-item recall 1.0 (6 of 6 cited systems in the collection).
- M13 streaming-voice-selectable-emg-to-speech. Inclusion rule: surface-EMG speech synthesis systems classified by causal (real-time, streaming or online) versus offline synthesis and by selectable versus single output voice; fast offline synthesis counts as offline. Slot-filled 6,075 unique studies; keyword matches 7 unique studies (main text). Labels over the 28 prior systems: causal 6, all one voice; offline 19, of which one voice 16; unclassified 3; selectable voice 2, both offline; causal with a selectable voice 0 (confirmed). Main-text keyword check for EMG synthesis with streaming and voice-selection terms over all source texts: 43 texts, none other than the target with both. Read: target, [[2]](#ref-2) (reprinted), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0 (5 of 5).
- M08 biosignal-to-speech-voice-control (topic table). Inclusion rule: speech synthesis from a non-acoustic speech signal with the output voice set by a speaker representation; single-voice systems, text-to-speech after text decoding and acoustic-input conversion excluded. Slot-filled 3,268 unique studies; keyword matches 93 unique studies; all-years usual design speaker label or reference-audio embedding, 48 (all signals). Surface-EMG subset at the target's time: one voice 23 of 28, selectable 2, unclassified 3 (confirmed). Topic-table known-item recall 1.0. Read: target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen (dissertation)*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). Target. [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
2. <a id="ref-2"></a>Scheck, K., Ivucic, D., Ren, Z., Schultz, T. “Stream-ETS: Low-latency End-to-end Speech Synthesis from Electromyography Signals.” *Speech Communication; 15th ITG Conference*, 2023, 200–204. doi:[10.30420/456164039](https://doi.org/10.30420/456164039). Prior; reprinted in the target.
3. <a id="ref-3"></a>Scheck, K., Dombeck, T., Ren, Z., Wu, P., Wand, M., Schultz, T. “DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets.” *Proc. Interspeech 2025*, 2025, 5573–5577. doi:[10.21437/Interspeech.2025-1914](https://doi.org/10.21437/Interspeech.2025-1914). Reprinted in the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe) [wiki: isca-scheck25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scheck25_interspeech/article.md)
4. <a id="ref-4"></a>Scheck, K., Ren, Z., Dombeck, T., Sonnert, J., van Gogh, S., Hou, Q., et al. “Cross-Speaker Training and Adaptation for Electromyography-to-Speech Conversion.” *Proc. IEEE EMBC 2024*, 2024. doi:[10.1109/EMBC53108.2024.10781707](https://doi.org/10.1109/EMBC53108.2024.10781707). Prior; reprinted in the target.
5. <a id="ref-5"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Prior; SU-E2S, reprinted in the target.
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
7. <a id="ref-7"></a>Lee, J., Oh, Y., Lee, K. “Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025. doi:[10.1109/ICASSP49660.2025.10890579](https://doi.org/10.1109/ICASSP49660.2025.10890579). arXiv:[2602.01879](https://arxiv.org/abs/2602.01879). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only) [wiki: arxiv-2602.01879](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01879/article.md)
8. <a id="ref-8"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: Synthesizing speech from electromyography using self-supervised speech models.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.23969](https://doi.org/10.48550/arXiv.2510.23969). arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models) [wiki: arxiv-2510.23969](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.23969/article.md)
9. <a id="ref-9"></a>Lee, J., Avramidis, K., Lee, J., Feng, T., Dehak, N., Narayanan, S. “MyoCodec: A Streaming Neural Codec for Electromyography.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.36687](https://doi.org/10.48550/arXiv.2609.36687). arXiv:[2609.36687](https://arxiv.org/abs/2609.36687). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/myocodec-a-streaming-neural-codec-for-electromyography) [wiki: arxiv-2609-36687-myocodec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-36687-myocodec/article.md) [wiki: arxiv-2609.36687-myocodec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.36687-myocodec/article.md)
10. <a id="ref-10"></a>Littlejohn, K. T., Cho, C. J., Liu, J. R., Silva, A. B., Yu, B., Anderson, V. R., et al. “A streaming brain-to-voice neuroprosthesis to restore naturalistic communication.” *Nature Neuroscience*, 2025, 28(4), 902–912. doi:[10.1038/s41593-025-01905-6](https://doi.org/10.1038/s41593-025-01905-6). Prior; cited by the target.
11. <a id="ref-11"></a>Janke, M., Diener, L. “EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2375–2385. doi:[10.1109/TASLP.2017.2738568](https://doi.org/10.1109/TASLP.2017.2738568). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals) [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
12. <a id="ref-12"></a>Ullah, S., Kim, D. “Multiaccent EMG-to-Speech Optimized Transduction With PerFL and MAML Adaptations.” *IEEE Transactions on Instrumentation and Measurement*, 2024, 73, 1–17. doi:[10.1109/TIM.2024.3449948](https://doi.org/10.1109/TIM.2024.3449948). Prior; cited by the target.
13. <a id="ref-13"></a>Del Blanco, E., Salomons, I., García, V., Navas, E., Hernáez, I. “Comparative Analysis of Mono-speaker and Multi-speaker Models for EMG-to-Speech Conversion.” *Proc. IberSPEECH 2024*, 2024, 81–85. doi:[10.21437/IberSPEECH.2024-17](https://doi.org/10.21437/IberSPEECH.2024-17). Prior; cited by the target.
14. <a id="ref-14"></a>Zeng, X., Zhu, B., Liu, Y., Xie, L. “A Cross-Subject sEMG-to-Speech Conversion System Using Content Features and Model Calibration.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 2215–2224. doi:[10.1109/TNSRE.2025.3576860](https://doi.org/10.1109/TNSRE.2025.3576860). Prior; cited by the target.
15. <a id="ref-15"></a>Diener, L., Herff, C., Janke, M., Schultz, T. “An Initial Investigation into the Real-Time Conversion of Facial Surface EMG Signals to Audible Speech.” *Proc. IEEE EMBC 2016*, 2016, 888–891. doi:[10.1109/EMBC.2016.7590843](https://doi.org/10.1109/EMBC.2016.7590843). Prior; cited by the target.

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
- [`components/M03/emg-to-speech-cross-speaker-pooled-training.csv`](../../components/M03/emg-to-speech-cross-speaker-pooled-training.csv): M03 topic "emg-to-speech-cross-speaker-pooled-training", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 22, 2 read in full)
- [`components/M08/biosignal-to-speech-voice-control.csv`](../../components/M08/biosignal-to-speech-voice-control.csv): M08 topic "biosignal-to-speech-voice-control", every candidate paper with its decision (3268 slot-filled, 93 pattern match, usual design in 48, 4 read in full)
- [`components/M13/streaming-voice-selectable-emg-to-speech.csv`](../../components/M13/streaming-voice-selectable-emg-to-speech.csv): M13 topic "streaming-voice-selectable-emg-to-speech", every candidate paper with its decision (6075 slot-filled, 7 pattern match, usual design in 16, 4 read in full)


## More reviews in Other sensors

- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/) (2026). No earlier match: speech decoded from the MRI of four held-out speakers reaches 4.5-11.1% dWER on read speech, but the speaker path is never ablated and voice similarity barely separates gender.
- [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/) (2026). Lowest reported tongue-only error on the TaL speaker (15.93% vs 27.9% earlier), but scored by another recognizer without a natural-speech reference, and three of six baselines failed.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
