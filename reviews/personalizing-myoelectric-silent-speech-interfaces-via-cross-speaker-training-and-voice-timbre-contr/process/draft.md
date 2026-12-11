# Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control

Scheck, K. · University of Bremen (dissertation) · 2026 · [doi:10.26092/elib/5498](https://doi.org/10.26092/elib/5498)

## Verdict

The dissertation [[1]](#ref-1) contains the first streaming silent-EMG synthesizer with a selectable voice (0 of 28 earlier systems, Appendix): 32 ms algorithmic latency and .837 similarity to unseen voices on its new 17-speaker MyoSound corpus, where the nearest priors run under 20 ms in one voice on audible EMG only [[2]](#ref-2) or at 90 ms in one voice [[3]](#ref-3); no later study reports on MyoSound. The price is intelligibility: silent-speech character error rates (CER) of 60.1% and 68.6% for high- and low-resource speakers against 49.9% and 59.3% offline (Table II). Streaming with voice selection is ahead; pooled cross-speaker training departs from the per-speaker default but scales up the group's own 2024 result [[4]](#ref-4) and is standard, as is voice selection, which dates from 2023 [[5]](#ref-5). The headline low-resource gain, 81.0% to 38.9% audible CER (Table III), sets about 25 hours of pooled data against as little as 16 minutes trained from scratch, with no fine-tuned baseline. Wearer-voice similarity is measured in-domain and every speaker could phonate, so voice restoration stays untested.

## Against the field, component by component

### M13 Device and latency: streaming synthesis with a selectable voice

**Usual approach:** 16 of the 28 earlier surface-EMG synthesis systems run offline in one voice (Appendix), e.g. [[6]](#ref-6); the 6 causal ones all speak in one voice, and the 2 selectable-voice ones run offline [[5]](#ref-5), [[7]](#ref-7).

**State of the art:** this system (2026), 32 ms. The [concurrent] emg2speech is causal with "a 1s causal receptive field" in one voice [[8]](#ref-8); the [later] MyoCodec trains causal EMG models with 100 ms lookahead [[9]](#ref-9).

Streaming costs little similarity (.837 against .843 for the retrained diffusion decoder, Table II) but much intelligibility; six look-ahead frames cut audible CER from 40.06% to 29.4% at 120 ms more latency<!--calc-->. Stream-ETS [[2]](#ref-2) "was not applicable to silent speech" (Sec. II-B), and the 90 ms transducer used a speaker-specific vocoder and scored 74% WER on the Gaddy corpus [[8]](#ref-8). Verdict: ahead, a first demonstration of selectable-voice synthesis from silent EMG at 32 ms. That figure adds a 20 ms frame to about 12 ms of processing on unstated hardware; speed was measured "using single-forward pass inference, i.e., non-streaming" (Sec. V-E).

### M03 Training: one model pooled over speakers

**Usual approach:** 22 of the 28 earlier systems train per speaker [[10]](#ref-10), [[6]](#ref-6); 4 pool several speakers: four [[4]](#ref-4), 8 [[11]](#ref-11), 3 with mixed results [[12]](#ref-12) and 11 [[13]](#ref-13) (Appendix).

**State of the art:** as of 2026 no other study reports on MyoSound or EMG-Vox (Appendix); the largest earlier pool, 11 speakers in 2025 [[13]](#ref-13), uses another corpus and metric.

Pooling helps on average (p < 0.01) but by about 3 points for high-resource speakers, two of whom miss significance in some conditions (Sec. VI-C). The authors themselves note that with balanced data "cross-speaker models" underperformed in 2024 (Sec. VI-C) and attribute that gain "to the increased amount of training data" (Ch. 4.2.3). Verdict: standard; the session sweep, gain largest at two sessions (Fig. 10), is the new finding.

### M08 Output: voice selection in a streaming decoder

**Usual approach:** 23 of the 28 earlier systems speak in one voice (Appendix); voices come from reference audio [[5]](#ref-5) or a face image [[7]](#ref-7).

**State of the art:** the non-causal DiffMV-ETS decoder (2025) [[14]](#ref-14) retrained on MyoSound: .848 to unseen voices against .840 for MyoVoicer (Table II).

Verdict: standard. The credited conditioning gain, .804 to .834 wearer similarity against a FiLM-only decoder (Sec. VI-A), compares rows with different encoders (Sec. V-D).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted reading, audible and hybrid sessions | Prompted reading | – | standard |
| M02 Training-only supervision | Wearer's audio, DTW-aligned to silent EMG | Wearer's own audio | – | standard |
| M03 Training and adaptation | One model pooled over 17 speakers; session sweep 2 to 10 | Per- or single-speaker model (22) | – | standard |
| M04 Use-time action | Silent or audible articulation, voice prompt | Silent or audible articulation | – | standard |
| M05 Sensors | 8 bipolar channels; channel-drop analysis | Facial sEMG montage | – | standard |
| M06 Processing and decoding | CNN-Transformer to soft units, channel and time masking | Encoder to spectral or unit targets | – | standard |
| M07 Lexicon and LM | Open vocabulary, no LM | Open vocabulary, no LM | – | standard |
| M08 Output | Reference-audio voice, causal decoder | One output voice (23) | .848 to unseen voices, DiffMV-ETS decoder [[14]](#ref-14) | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Book sentences, disjoint test set | Prompted transcripts | – | standard |
| M12 Evaluation | 17 speakers; ASR CER, speaker similarity | Per-speaker test | – | standard |
| M13 Device and cost | Causal, 32 ms, selectable voice | Offline, one voice (16) | This paper, 32 ms (2026) | ahead |

## Where the claims outrun the evidence

- The FiLM-only row pairs its decoder with the baseline encoder trained without augmentation [[1]](#ref-1), so the .804 to .834 gain mixes encoder and decoder changes.
- The same non-causal model is reported at 22.8%, 22.6% and 23.7% high-resource audible CER across the three result tables [[1]](#ref-1), a 1.1-point spread<!--calc-->; the claim that for causal models "both augmentations improved sEMG model performance" rests on 0.6 to 0.8-point channel-drop differences<!--calc-->, inside it.
- Wearer similarity is in-domain [[1]](#ref-1): the prompt is an audible utterance of the same session, and the voice-conversion decoder trained on up to 15 minutes of each speaker's audio.
- Intelligibility is ASR CER alone, with no listening test [[1]](#ref-1).
- The low-resource comparison omits the fine-tuned baseline that the reprinted 2024 study found better than training from scratch [[4]](#ref-4).

## What the field needs next

- M13: end-to-end streaming latency measured on named hardware, with listener intelligibility and a look-ahead curve for silent EMG.
- M03: pooled pretraining plus per-speaker fine-tuning against from-scratch models with matched speaker data.
- M08: a decoder trained without the test speakers' audio, prompted with pre-impairment recordings of speakers who no longer phonate.

## Questions for the authors

- On which hardware, and in streaming mode, was the 12 ms per 20 ms frame measured?
- Why do the three result tables give different CERs for the same non-causal model, and how many training runs stand behind each?
- Was the FiLM-only decoder paired with the MyoVoicer encoder?
- When, and with which splits, will MyoSound be released?

## Appendix: literature search

- Population for M03, M08 and M13: surface-EMG speech synthesis systems (EMG to audible speech, or to speech features or units for a synthesizer) first public before 2025-07 (target first public 2026-01); versions merged by title; studies the dissertation cites or reprints without a separate entry in the collection added by DOI and labelled from the citing text ([[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[15]](#ref-15), Lam et al. 2005, Ren et al. 2023, Hou et al. 2024, Sualiheen and Kim 2025); 28 included. [Concurrent], 2025-07 to 2026-07: DiffMV-ETS [[14]](#ref-14), emg2speech [[8]](#ref-8) and three offline systems; [later]: MyoCodec [[9]](#ref-9) and two offline systems. Search for the corpus and model names over all source texts: 1 text, the target.
- M03 emg-to-speech-cross-speaker-pooled-training. Inclusion rule: surface-EMG speech synthesis systems classified by training pool, per- or single-speaker models versus one model on pooled real EMG of several speakers, with or without adaptation; recognition-only, speech-to-EMG, other signals and reviews excluded; synthetic extra-speaker EMG with one real speaker counts as single-speaker. Slot-filled 1,526 unique studies; keyword matches 13 unique studies (main text). Labels over the 28 prior systems: per- or single-speaker 22, pooled 4, unclassified 2 (confirmed). Read: target, [[4]](#ref-4) (reprinted), [[7]](#ref-7). Known-item recall 1.0 (6 of 6 cited systems in the collection).
- M13 streaming-voice-selectable-emg-to-speech. Inclusion rule: surface-EMG speech synthesis systems classified by causal (real-time, streaming or online) versus offline synthesis and by selectable versus single output voice; fast offline synthesis counts as offline. Slot-filled 6,075 unique studies; keyword matches 7 unique studies (main text). Labels over the 28 prior systems: causal 6, all one voice; offline 19, of which one voice 16; unclassified 3; selectable voice 2, both offline; causal with a selectable voice 0 (confirmed). Main-text keyword check for EMG synthesis with streaming and voice-selection terms over all source texts: 43 texts, none other than the target with both. Read: target, [[2]](#ref-2) (reprinted), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0 (5 of 5).
- M08 biosignal-to-speech-voice-control (topic table). Inclusion rule: speech synthesis from a non-acoustic speech signal with the output voice set by a speaker representation; single-voice systems, text-to-speech after text decoding and acoustic-input conversion excluded. Slot-filled 3,268 unique studies; keyword matches 93 unique studies; all-years usual design speaker label or reference-audio embedding, 48 (all signals). Surface-EMG subset at the target's time: one voice 23 of 28, selectable 2, unclassified 3 (confirmed). Topic-table known-item recall 1.0. Read: target.

## References

Numbered by first citation. BibTeX in the same order and keys: [personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr.bib](personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr.bib).

1. <a id="ref-1"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen (dissertation)*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). Target. [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
2. <a id="ref-2"></a>Scheck, K., Ivucic, D., Ren, Z., Schultz, T. “Stream-ETS: Low-latency End-to-end Speech Synthesis from Electromyography Signals.” *Speech Communication; 15th ITG Conference*, 2023, 200–204. doi:[10.30420/456164039](https://doi.org/10.30420/456164039). Prior; reprinted in the target.
3. <a id="ref-3"></a>Littlejohn, K. T., Cho, C. J., Liu, J. R., Silva, A. B., Yu, B., Anderson, V. R., et al. “A streaming brain-to-voice neuroprosthesis to restore naturalistic communication.” *Nature Neuroscience*, 2025, 28(4), 902–912. doi:[10.1038/s41593-025-01905-6](https://doi.org/10.1038/s41593-025-01905-6). Prior; cited by the target.
4. <a id="ref-4"></a>Scheck, K., Ren, Z., Dombeck, T., Sonnert, J., van Gogh, S., Hou, Q., et al. “Cross-Speaker Training and Adaptation for Electromyography-to-Speech Conversion.” *Proc. IEEE EMBC 2024*, 2024. doi:[10.1109/EMBC53108.2024.10781707](https://doi.org/10.1109/EMBC53108.2024.10781707). Prior; reprinted in the target.
5. <a id="ref-5"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Prior; SU-E2S, reprinted in the target.
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
7. <a id="ref-7"></a>Lee, J., Oh, Y., Lee, K. “Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025. doi:[10.1109/ICASSP49660.2025.10890579](https://doi.org/10.1109/ICASSP49660.2025.10890579). arXiv:[2602.01879](https://arxiv.org/abs/2602.01879). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only) [wiki: arxiv-2602.01879](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01879/article.md)
8. <a id="ref-8"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: Synthesizing speech from electromyography using self-supervised speech models.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.23969](https://doi.org/10.48550/arXiv.2510.23969). arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models) [wiki: arxiv-2510.23969](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.23969/article.md)
9. <a id="ref-9"></a>Lee, J., Avramidis, K., Lee, J., Feng, T., Dehak, N., Narayanan, S. “MyoCodec: A Streaming Neural Codec for Electromyography.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.36687](https://doi.org/10.48550/arXiv.2609.36687). arXiv:[2609.36687](https://arxiv.org/abs/2609.36687). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/myocodec-a-streaming-neural-codec-for-electromyography) [wiki: arxiv-2609-36687-myocodec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-36687-myocodec/article.md) [wiki: arxiv-2609.36687-myocodec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.36687-myocodec/article.md)
10. <a id="ref-10"></a>Janke, M., Diener, L. “EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2375–2385. doi:[10.1109/TASLP.2017.2738568](https://doi.org/10.1109/TASLP.2017.2738568). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals) [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
11. <a id="ref-11"></a>Ullah, S., Kim, D. “Multiaccent EMG-to-Speech Optimized Transduction With PerFL and MAML Adaptations.” *IEEE Transactions on Instrumentation and Measurement*, 2024, 73, 1–17. doi:[10.1109/TIM.2024.3449948](https://doi.org/10.1109/TIM.2024.3449948). Prior; cited by the target.
12. <a id="ref-12"></a>Del Blanco, E., Salomons, I., García, V., Navas, E., Hernáez, I. “Comparative Analysis of Mono-speaker and Multi-speaker Models for EMG-to-Speech Conversion.” *Proc. IberSPEECH 2024*, 2024, 81–85. doi:[10.21437/IberSPEECH.2024-17](https://doi.org/10.21437/IberSPEECH.2024-17). Prior; cited by the target.
13. <a id="ref-13"></a>Zeng, X., Zhu, B., Liu, Y., Xie, L. “A Cross-Subject sEMG-to-Speech Conversion System Using Content Features and Model Calibration.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 2215–2224. doi:[10.1109/TNSRE.2025.3576860](https://doi.org/10.1109/TNSRE.2025.3576860). Prior; cited by the target.
14. <a id="ref-14"></a>Scheck, K., Dombeck, T., Ren, Z., Wu, P., Wand, M., Schultz, T. “DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets.” *Proc. Interspeech 2025*, 2025, 5573–5577. doi:[10.21437/Interspeech.2025-1914](https://doi.org/10.21437/Interspeech.2025-1914). Reprinted in the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe) [wiki: isca-scheck25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scheck25_interspeech/article.md)
15. <a id="ref-15"></a>Diener, L., Herff, C., Janke, M., Schultz, T. “An Initial Investigation into the Real-Time Conversion of Facial Surface EMG Signals to Audible Speech.” *Proc. IEEE EMBC 2016*, 2016, 888–891. doi:[10.1109/EMBC.2016.7590843](https://doi.org/10.1109/EMBC.2016.7590843). Prior; cited by the target.
