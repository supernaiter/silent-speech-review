# Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction

Jihwan Lee, Tiantian Feng, Aditya Kommineni, Sudarsana Reddy Kadiri, Shrikanth Narayanan. ICASSP 2025 (first public January 2025). DOI: [10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915); arXiv: [2501.04844](https://arxiv.org/abs/2501.04844)

## Verdict

At release this was the best listened-speech decoder on the N400 EEG set, 10.18 dB MCD and 27.10 Mel-Corr on held-out sentences (Table II) [[1]](#ref-1) against 11.45 dB and 14.71 for the best FESDE configurations [[2]](#ref-2); today SENSE [later] reaches 10.44 dB and 31.18 on held-out sentences and subjects over five seeds, against 10.52 and 28.29 for its rerun of this model [[3]](#ref-3). The gain comes from the training-only phoneme head (M02), ahead: the five-seed rerun keeps a 1.28 dB lead over FESDE, and removing the CTC loss from SENSE costs 0.57 dB<!--calc-->. The parallel phoneme output (M08) is standard, with earlier text-plus-acoustic decoders on EEG [[4]](#ref-4) and ECoG [[5]](#ref-5). Evaluation (M12) is behind: phoneme scores use the reference prefix, while all 6 earlier listened-speech text decoders score their own output (Appendix); MAD measured that inflation as 6.86 BLEU-1 free-running against 12.93 teacher-forced [[6]](#ref-6). With no noise-input control and decoded speech that a rerun transcribes at 116% word error rate [[3]](#ref-3)<!--calc-->, "decoding in both modalities" rests on spectral similarity and reference-conditioned phoneme guesses.

## Against the field, component by component

### M02 Training-only supervision: auxiliary phoneme loss

**Usual approach:** None of the 5 earlier listened-speech synthesis decoders from EEG or MEG adds phoneme supervision (Appendix); FESDE trains its speech module on mel, KL and adversarial losses [[2]](#ref-2). On other signals the design is older: ultrasound [[7]](#ref-7) and EMG [[8]](#ref-8).

**State of the art:** SENSE (2026) [later] keeps this paper's CTC head: 10.44 dB, 31.18 Mel-Corr and 1.0186 Whisper word error rate on held-out sentences and subjects, five seeds [[3]](#ref-3).

The sides share data, splits, modules and iterations (Sec. 3.B); the phoneme labels come from the stimulus text (Sec. 3.A). Against FESDE's published best the lead is 1.27 dB and 12.39 Mel-Corr on held-out sentences, with intervals near ±0.1 dB<!--calc-->; SENSE's reruns give 10.52 against 11.80 dB and 28.29 against 19.87 (Table 1) [[3]](#ref-3). Ahead on a matched result. The gain is spectral: MindVoice [later] finds that "lower spectral error does not necessarily translate into better speech intelligibility" [[9]](#ref-9).

### M08 Output: parallel speech and phoneme sequence

**Usual approach:** 9 of 10 earlier listened-speech decoders from EEG or MEG produce one output modality (Appendix); Krishna et al. 2019 decoded transcripts and MFCC with separate models [[4]](#ref-4), absent from Table I.

**State of the art:** SENSE (2026) [later] keeps the phoneme head as a training loss only and reports speech [[3]](#ref-3).

"The first approach to achieve parallel decoding in this setting" (Sec. 1) holds for a shared scalp-EEG encoder only (Appendix); Metzger et al., whom the paper cites, decoded "text, speech audio and facial-avatar animation" [[5]](#ref-5). No configuration leads on both: CB-0 has the best speech but 33.17% top-1 on held-out sentences, below both EEG2TEXT variants (43.12%, 42.96%); CB-2 leads on phonemes (49.45%) with the weakest speech, 11.21 dB (Tables II-III). Standard.

### M12 Evaluation: reference-conditioned phoneme scores, no input controls

**Usual approach:** All 6 earlier listened-speech text decoders from EEG or MEG score output made without reference tokens (Appendix); MAD adds Gaussian-noise MEG [[6]](#ref-6), and NeuSpeech had called teacher-forced decoding "impractical" [[10]](#ref-10).

**State of the art:** SENSE (2026) [later] reruns the N400 models over five seeds and scores the speech with Whisper-large: 1.0186 word error rate, 1.1610 for this paper's model [[3]](#ref-3).

Table III scores the next phoneme "given the EEG signals and previous phoneme inputs" (Sec. 4.B), and the released next_topk routine feeds the reference phoneme at every step (conformer/conformer/decoder.py). The text states this, citing error accumulation without a language model (Sec. 4.B), but the phoneme baseline is the authors' EEG2TEXT variant without its language model (Sec. 3.B), and no prefix-only control shows what EEG adds. Behind on the best comparable work: 6 earlier text decoders meet the condition, MAD read in full.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to synthesized sentences | Listening to speech stimuli | – | standard |
| M02 Training-only supervision | G2P phoneme labels, CTC loss on the shared encoder | Acoustic targets only; of 5 prior (5) | SENSE 10.44 dB, 31.18 Mel-Corr, 2026 [[3]](#ref-3) | ahead |
| M03 Training and adaptation | From scratch, 100k iterations | Supervised training from scratch | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 128-channel scalp EEG | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | FESDE modules plus ASR-style phoneme head | Neural encoder with decoder or vocoder | – | standard |
| M07 Lexicon and LM | None | Beam search, often with a language model | – | standard |
| M08 Output | Speech and phonemes from one encoder | One output modality; of 10 prior (9) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus audio; G2P of stimulus text | Stimulus audio or text | – | standard |
| M12 Evaluation | Next-phoneme top-k with reference prefix; no input control | Output without reference tokens; of 6 prior (6) | SENSE rerun, WER 1.0186 vs 1.1610, 2026 [[3]](#ref-3) | behind |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- "Outperforms previous methods in both modalities" (Abstract): the speech lead is CB-0's and the phoneme lead CB-2's (Sec. 4, Tables II-III).
- The held-out-subject overlap is flagged for phonemes only (Sec. 4.B), yet the best waveform scores, 9.58 dB and 32.03 (Table II), come from that regime, whose sentences were heard in training.

## What the field needs next

- M12: free-running phoneme error rate and ASR word error rate on held-out sentences and subjects, with shuffled-EEG and noise inputs, over seeds [[6]](#ref-6).
- M12: a phoneme decoder given only the reference prefix, the floor for Table III.
- M02: the phoneme-loss weight swept against FESDE with a plain CTC head, over seeds and held-out subject pairs [[3]](#ref-3).

## Questions for the authors

- Are the previous phonemes in Table III reference or predicted, and what is the free-running phoneme error rate?
- Which FESDE configuration does Table II reproduce, and why is it below the published 11.45 dB?
- What do both outputs score on shuffled EEG or noise?
- train.py applies the CTC loss to the attention decoder's step outputs with input length equal to target length: is this the objective behind Tables II-III?

## Appendix: literature search

Window: prior = first public before 2024-07; [concurrent] 2024-07 to 2025-07; [later] after 2025-07 (target first public 2025-01, arXiv v1). One population for all three topics. Inclusion rule: decoders of listened speech from scalp EEG or MEG whose output is generated language (word, character or phoneme sequence) or acoustic speech (mel spectrogram, MFCC, waveform); closed-set classification or retrieval, envelope-only reconstruction, attention and match-mismatch tasks, reading, production or imagery tasks, intracranial and fMRI recordings, datasets, reviews and neurophysiology studies are excluded; versions merged; works the target cites screened by the same rule. Records screened: 245 (109 records, 95 unique studies, from keyword matches on the M08 slot text; 136 added by screening the collection and the target's reference list); excluded 205; included 40 records, 28 unique studies: prior 10, [concurrent] 6, [later] 12; unclassified 0. Keyword recall against the include set 0.47 (18 of 38 records in the collection). Prior studies: Krishna et al. 2019 [[4]](#ref-4), Krishna et al. 2019-12 [[11]](#ref-11), Krishna et al. 2020 [[12]](#ref-12), Clayton et al. 2020, the MEG semantic decoder 2023 [[13]](#ref-13), ConvConcatNet 2024 and the ICASSP 2024 challenge mel decoder (both cited by the target, the first with no source text in the collection), NeuSpeech 2024 [[10]](#ref-10), MAD 2024 [[6]](#ref-6), FESDE 2024 [[2]](#ref-2). Excluded but cited by the target: EEG2TEXT, DeWave and Wang and Ji (reading), the Defossez et al. retrieval decoder, Willett et al. and Metzger et al. (intracortical, ECoG), and VLAAI (envelope). Same-group prior: FESDE. Read in full besides the target: [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9), [[14]](#ref-14), [[6]](#ref-6), [[10]](#ref-10), [[13]](#ref-13), [[4]](#ref-4), [[11]](#ref-11), [[8]](#ref-8), [[7]](#ref-7), [[5]](#ref-5).

- M02, auxiliary-phoneme-loss-in-speech-synthesis (topic table, appended). Inclusion rule: the population above for the setting count; across signals, speech synthesis from a non-acoustic signal whose training adds a phoneme, phone-state or CTC loss on a shared encoder (the topic's rule). Slot-filled: 31 unique studies; keyword matches over the whole collection 34 unique studies, 10 of them synthesis with such a loss (all years). Setting at the target's time: acoustic targets only in 5 of 5 prior acoustic-output decoders (FESDE read). Deciding priors on other signals, read: [[7]](#ref-7), [[8]](#ref-8). Ahead under the matched-result rule: CB-0 against FESDE on the same splits (Table II; FESDE Table 1), repeated by a five-seed rerun [[3]](#ref-3). State of the art [[3]](#ref-3); a 2026 thesis on the same splits reports 10.19 dB and 57.20 Mel-Corr on held-out sentences and subjects, with a 102.50% word error rate [[14]](#ref-14).
- M08, listened-speech-noninvasive-text-and-speech-output. Inclusion rule: the population above; design compared: number of output modalities and whether they share one encoder. Slot-filled: 3,268 unique studies; keyword matches 95 unique studies. Prior (of 10): text only 5, acoustic only 4, both 1 (separate models, [[4]](#ref-4)); one model with a shared encoder 0. Usual design: one output modality, 9 of 10 (confirmed). Outside the population by signal: [[5]](#ref-5). State of the art [[3]](#ref-3). Known-item recall 0.47.
- M12, listened-speech-noninvasive-decoder-test-controls. Inclusion rule: the population above; design compared: test decoding with or without reference tokens, and input null or noise controls. Slot-filled: 3,268 unique studies; keyword matches 95 unique studies. Prior text decoders 6 of 10: output without reference tokens 6 of 6 (confirmed, each read at the passage that states the decoding), teacher-forced 0, input null or noise control 2 of 6 ([[6]](#ref-6), [[13]](#ref-13)); acoustic decoders with a noise or null control 0 of 5. Behind: 6 comparable earlier works meet the condition; best comparable work [[6]](#ref-6), read in full. State of the art [[3]](#ref-3). Known-item recall 0.47.

## References

Numbered by first citation. BibTeX in the same order and keys: [enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction.bib](enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction.bib).

1. <a id="ref-1"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). First public as arXiv:2501.04844v1 (8 Jan 2025); ICASSP 2025. [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
2. <a id="ref-2"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Prior; same group; FESDE. [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
3. <a id="ref-3"></a>Park, J., Lee, S., Park, H., Kwon, J. “SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding.” *arXiv preprint*, 2026. arXiv:[2609.37601](https://arxiv.org/abs/2609.37601). N400 reruns of FESDE and this paper with five seeds. [later] [wiki: arxiv-2609.37601-sense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.37601-sense/article.md)
4. <a id="ref-4"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
5. <a id="ref-5"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Prior; ECoG, attempted speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
6. <a id="ref-6"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
7. <a id="ref-7"></a>Tóth, L., Gosztolya, G., Grósz, T., Markó, A., Csapó, T. G. “Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces.” *Interspeech*, 2018, 3172-3176. doi:[10.21437/Interspeech.2018-1078](https://doi.org/10.21437/Interspeech.2018-1078). Prior. [wiki: isca-toth18-multitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18-multitask/article.md)
8. <a id="ref-8"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Annual Meeting of the Association for Computational Linguistics (ACL), Short Papers*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; EMG-to-speech with auxiliary phoneme loss. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md)
9. <a id="ref-9"></a>Bao, G., Zeng, T., Feng, J., Xue, X. “MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors.” *arXiv preprint*, 2026. arXiv:[2605.31173](https://arxiv.org/abs/2605.31173). [later] [wiki: arxiv-2605.31173-mindvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.31173-mindvoice/article.md) [wiki: arxiv-2605-31173-mindvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-31173-mindvoice/article.md)
10. <a id="ref-10"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
11. <a id="ref-11"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2019. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
12. <a id="ref-12"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). Prior. [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
13. <a id="ref-13"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
14. <a id="ref-14"></a>Kapoor, A. “Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models.” *Master's thesis, University of Eastern Finland*, 2026. <https://urn.fi/urn:nbn:fi:uef-20261375> same N400 splits, baseline numbers copied from this paper. [later] [wiki: uef-20261375-listenss](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-20261375-listenss/article.md) [wiki: uef-kapoor26_thesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-kapoor26_thesis/article.md)
