# MindVoice: Reconstructing Intelligible Speech from Non-invasive Neural Signals with Pretrained Priors

Guangyin Bao, Taiping Zeng, Jianfeng Feng, Xiangyang Xue. arXiv preprint, 2026. [arXiv:2605.31173](https://arxiv.org/abs/2605.31173)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening (corpora) | Passive listening |  | ● Standard (Corpus recordings.) |
| M02 Teacher signal | Transcripts and speech features | Transcripts and audio |  | ● Standard (As earlier Whisper-route decoders.) |
| M03 Train / calibrate | Frozen Whisper-base, codec and TTS | Pretrained speech models |  | ● Standard (Whisper frozen, not adapted.) |
| M04 Use-time act | Passive listening | Passive listening |  | ● Standard (Overt and imagined speech untested.) |
| M05 Sensing | Brennan EEG; 208-channel MEG | Scalp EEG or MEG |  | ● Standard (Filters as BrainECHO.) |
| M06 Decoding | Speech codebook into frozen Whisper-base | Whisper route, 3 of 6 prior | 3 of 6 | ● Standard (BrainECHO recipe; no text-decoder baseline.) |
| M07 Runtime aids | Beam 5, repetition penalty 5.0 | Beam search, pretrained decoder |  | ● Standard (Settings as BrainECHO.) |
| M08 Output | Decoded text voiced by voice-cloning TTS | Acoustic or text only, 18 of 19 prior | 18 of 19 | ▲ Ahead (First scalp EEG/MEG voice-predicted TTS; ECoG precedent uncited.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts; cohort size unstated | Corpus annotations |  | ● Standard (Retained Brennan participants not given.) |
| M12 Evaluation | Random and sentence splits; automatic MOS | Held-out data, one score per system |  | ● Standard (Noise input keeps automatic MOS 3.98.) |
| M13 Hardware & limits | Offline corpora | Laboratory |  | ● Standard (No latency test.) |

</details>

## Verdict

On held-out sentences of the Gwilliams MEG corpus, MindVoice's speech [[1]](#ref-1) scores 0.324 baseline-scaled ASR-BERTScore-F1 against 0.188 for the earlier FESDE design [[2]](#ref-2) re-run by the authors on the same split (EEG: 0.120 against 0.103), the only published system evaluated for speech output on these corpora and above the re-run baseline, at release and today (Appendix). The output stage (M08) carries the gain and is ahead as the first scalp EEG or MEG system to voice decoded text in a voice predicted from the recording (Appendix), though the same dual pathway was posted for ECoG eight months earlier [[3]](#ref-3), uncited. The semantic stream (M06) is standard, BrainECHO's recipe on the same corpora [[4]](#ref-4), and no text decoder serves as a baseline. Perceived quality is not evidence of decoding: fed Gaussian noise, the model still scores automatic MOS 3.98 (Table 2), above every baseline on real recordings (at most 1.44, Table 1). No listener- or session-held-out test is reported (Appendix A.1).

## Against the field, component by component

### M08 Output: speech through decoded text and a voice-cloning TTS

**Usual approach:** Of 19 earlier listened-speech EEG/MEG decoders, 11 output text, 7 regress acoustic features for a vocoder, as FESDE does [[2]](#ref-2), and one produced both with separate models [[5]](#ref-5); none voices decoded text or predicts the voice from the signal (Appendix). MindVoice does both (§3.4).

**State of the art:** No study up to 2026 reports speech output on these corpora (Appendix); on ECoG the same dual pathway reached 18.9% WER in 2025 [[3]](#ref-3).

The parts exist elsewhere. Scalp EEG systems outside listening voiced their output with a plain TTS [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8); Li et al. merge acoustic and word-token TTS pathways "via voice cloning" in ECoG [[3]](#ref-3); Geng et al. predict a voice-conversion speaker embedding from stereotactic EEG [[9]](#ref-9); Metzger et al. personalise decoded speech from a recorded clip [[10]](#ref-10); the [concurrent] EEG-to-Voice uses a cloning TTS [[11]](#ref-11). MindVoice is ahead as the first scalp EEG/MEG demonstration of a recording-predicted voice prompt (Appendix) and by its matched MEG result, not as a new architecture.

The semantic gain over FESDE is 72% relative on MEG held-out sentences but 17% (0.017 absolute) on EEG, from three-seed means without spread (Table 1)<!--calc-->. The voice prompt adds little: without it WavLM falls only from 0.777 to 0.732 (Table 2), which suggests the timbre gain comes from decoded content rendered by the TTS, not from the predicted voice.

### M06 Semantic stream: Whisper route with a speech codebook

**Usual approach:** Of 6 earlier text decoders on these corpora, 3 use a pretrained Whisper encoder-decoder [[12]](#ref-12) [[13]](#ref-13) [[4]](#ref-4) (Appendix); MindVoice too, frozen behind a 2,048-entry speech codebook (Appendix A.4).

**State of the art:** No study up to 2026 scores text carried by synthesised speech on these corpora; earlier decoders report BLEU or WER, a different measure.

BrainECHO (2024) already feeds a vector-quantised stage into Whisper-base on both corpora, with a 2,048-entry codebook, beam 5, repetition penalty 5.0, no-repeat 2-gram and the same EEG preprocessing (60 Hz notch, 0.5–99 Hz band-pass, 200 Hz; Appendix A.1, A.4). MindVoice differs by freezing Whisper. The design is BrainECHO's. In MindVoice's favour, its sentence split is stricter than BrainECHO's (BrainECHO Appendix C).

### M12 Evaluation: metrics the TTS satisfies without the brain

**Usual approach:** BrainECHO adds subject- and session-based splits on these corpora [[4]](#ref-4); MindVoice reports random and sentence splits and an automatic MOS predictor (Table 1, Appendix A.3).

**State of the art:** – (no later work up to 2026 tests speech output on these corpora).

This undoes the claimed perceptual-quality gain (§5.1): with Gaussian noise as input the model keeps MOS 3.98 (Table 2), against 1.41 for FESDE on real MEG; the authors concede quality is "mainly guaranteed by the pretrained TTS models" (§5.4). Every other metric separates signal from prior (WavLM 0.319, HuBERT 0.243, ASR-BERTScore 0.110 under noise), but the control runs only on the random split, where training sentences recur in the test set. The MEG targets are themselves text-to-speech audio [[14]](#ref-14), which favours a TTS output on MOS and WavLM.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening (corpora) | Passive listening | – | standard |
| M02 Training-only supervision | Transcripts and speech features | Transcripts and audio | – | standard |
| M03 Training and adaptation | Frozen Whisper-base, codec and TTS | Pretrained speech models | – | standard |
| M04 Use-time action | Passive listening | Passive listening | – | standard |
| M05 Sensors | Brennan EEG; 208-channel MEG | Scalp EEG or MEG | – | standard |
| M06 Processing and decoding | Speech codebook into frozen Whisper-base | Whisper route, 3 of 6 prior (3) | – | standard |
| M07 Lexicon and LM | Beam 5, repetition penalty 5.0 | Beam search, pretrained decoder | – | standard |
| M08 Output | Decoded text voiced by voice-cloning TTS | Acoustic or text only, 18 of 19 prior (18) | – | ahead |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Corpus transcripts; cohort size unstated | Corpus annotations | – | standard |
| M12 Evaluation | Random and sentence splits; automatic MOS | Held-out data, one score per system | – | standard |
| M13 Device and cost | Offline corpora | Laboratory | – | standard |

## Where the claims outrun the evidence

- The "new state-of-the-art baseline" (§6) faces only acoustic regressors; the missing control is an existing text decoder [[4]](#ref-4) [[13]](#ref-13) voiced by the same TTS.
- The sentence split shows new sentences from the same listeners only (§5.1); the Brennan cohort after exclusions is not counted (Appendix A.1), whereas BrainECHO kept 33 of 49.
- The authors report hallucination and fixed-phrase collapse (§6, Appendix B.1). Since outputs are fluent (mean automatic MOS 4.35 on MEG) while the best ASR-BERTScore is 0.441 (§6), a listener cannot separate decoded from filled-in content.

## What the field needs next

- M06/M08: BrainECHO or MAD text voiced by the same TTS on the same splits.
- M12: noise controls on held-out sentences, listener word identification, new listeners and sessions.
- M08: on MEG-MASC, whose voices change every 5–20 sentences [[14]](#ref-14), test whether the predicted voice identifies the voice heard.

## Questions for the authors

- How many Brennan participants were analysed, by which thresholds?
- Which voice does the TTS use without the acoustic stream?
- What do the three seeds control, what is each cell's spread, and how many test segments per split?
- How does MindVoice differ from the ECoG dual pathway of Li et al.?

## Appendix: literature search

One population serves both topics: decoders of listened speech from scalp EEG or MEG that generate text or acoustic speech. Prior means first public before 2025-11-29; [concurrent] 2025-11-29 to 2026-11-29; [later] after (target arXiv v1, 2026-05-29).

**M08, listened-speech-noninvasive-text-and-speech-output.** Inclusion rule: decoders of listened speech from scalp EEG or MEG whose output is generated language or acoustic speech; retrieval, classification, envelope, attention, reading, production, imagery, intracranial and fMRI studies, datasets and reviews excluded; versions merged; works the target cites screened by the same rule. The topic table's screen (3,268 slot-filled unique studies; 95 pattern match, unique studies; 245 records screened) was re-dated to this target and extended with the target's references (BrainECHO included; SHINE, LibriBrain, Jo et al. 2024 and the envelope, attention, imagery and intracranial references excluded). Prior: 19 unique studies. Design among them (confirmed, one label per study): text only 11; acoustic output 7; text and acoustic from separate models 1 [[5]](#ref-5); speech synthesised from decoded text with a pretrained TTS 0; output voice predicted from the signal 0. Novelty check, any signal, whole collection: papers naming voice cloning or zero-shot TTS or voice conversion together with EEG, MEG, ECoG or intracranial recordings, 36 records, all read at the matching passage: same dual-pathway design 1 study [[3]](#ref-3); voice predicted from neural features 1, stereotactic EEG [[9]](#ref-9); recorded voice clips for personalisation [[10]](#ref-10); [concurrent] [[11]](#ref-11). Plain text-to-speech output from scalp EEG outside listening: 3 earlier systems, none with a predicted voice [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5) (prior). Known-item recall of the keyword pattern: 0.35 (8 of 23 records of the 19 prior studies); 0.47 over the topic table's own included set.

**M06, listened-speech-noninvasive-text-decoder-pretrained-speech-model.** Inclusion rule: text-generating decoders of listened speech from the Brennan EEG or Gwilliams MEG-MASC corpora; other corpora, acoustic-only output, retrieval and classification excluded. Counts: 7,345 slot-filled unique studies; 78 pattern match (unique studies), each decided; 6 prior studies included, plus the target and 1 [concurrent]. Usual design (confirmed): Whisper encoder-decoder 3 of 6 [[12]](#ref-12), [[13]](#ref-13), [[4]](#ref-4); pretrained text language model 2 of 6 [[15]](#ref-15), [[16]](#ref-16); contrastive word-level decoding 1 of 6 [[17]](#ref-17); speech codebook before Whisper 1 of 6 [[4]](#ref-4). Read in full: [[4]](#ref-4), [[12]](#ref-12), [[13]](#ref-13) (prior).

**Unchanged slots.** M01 to M05, M07 and M09 to M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bao, G., Zeng, T., Feng, J., Xue, X. “MindVoice: Reconstructing intelligible speech from non-invasive neural signals with pretrained priors.” *arXiv preprint*, 2026. arXiv:[2605.31173](https://arxiv.org/abs/2605.31173). arXiv v1 [wiki: arxiv-2605-31173-mindvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-31173-mindvoice/article.md) [wiki: arxiv-2605.31173-mindvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.31173-mindvoice/article.md)
2. <a id="ref-2"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward fully-end-to-end listened speech decoding from EEG signals.” *Proc. Interspeech 2024*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md) [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md)
3. <a id="ref-3"></a>Li, J., Guo, C., Zhang, C., Chang, E. F., Li, Y. “High-fidelity neural speech reconstruction through an efficient acoustic-linguistic dual-pathway framework.” *eLife*, 2026. doi:[10.7554/eLife.109400](https://doi.org/10.7554/eLife.109400). bioRxiv preprint 10.1101/2025.09.24.678428 (September 2025); eLife reviewed preprint [wiki: pmc-12962650-hiresrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-hiresrecon/article.md) [wiki: pmc-12962650-dualpath](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12962650-dualpath/article.md) [wiki: doi-10.7554-elife.109400](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-elife.109400/article.md)
4. <a id="ref-4"></a>Li, J., Song, Z., Wang, J., Zhang, M., Liu, H., Zhang, M., et al. “BrainECHO: Semantic brain signal decoding through vector-quantized spectrogram reconstruction for Whisper-enhanced text generation.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025, 2762-2778. doi:[10.18653/v1/2025.findings-acl.142](https://doi.org/10.18653/v1/2025.findings-acl.142). arXiv:[2410.14971](https://arxiv.org/abs/2410.14971). arXiv v1, October 2024
5. <a id="ref-5"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art speech recognition using EEG and towards decoding of speech spectrum from EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
6. <a id="ref-6"></a>El Gedawy, M., Nabil, O., Mamdouh, O., Nady, M., Adel, N. A., Fares, A. “Bridging brain signals and language: A deep learning approach to EEG-to-text decoding.” *arXiv preprint*, 2025. arXiv:[2502.17465](https://arxiv.org/abs/2502.17465). [wiki: arxiv-2502.17465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17465/article.md)
7. <a id="ref-7"></a>Meunier, A., Žák, M. R., Munz, L., Garkot, S., Eder, M., Xu, J., et al. “A conversational brain-artificial intelligence interface.” *arXiv preprint*, 2024. arXiv:[2402.15011](https://arxiv.org/abs/2402.15011). [wiki: arxiv-2402.15011](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15011/article.md)
8. <a id="ref-8"></a>Mohanchandra, K., Saha, S. “A communication paradigm using subvocalized speech: Translating brain signals into speech.” *Augmented Human Research*, 2016, 1, 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech) [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
9. <a id="ref-9"></a>Geng, Y., Fu, W., Lu, Q., Bai, B., Wang, C., Gao, Y., et al. “EEG-based voice conversion: Hearing the voice of your brain.” *Proc. Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-656](https://doi.org/10.21437/Interspeech.2025-656). [wiki: isca-geng25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-geng25b_interspeech/article.md) [wiki: isca-geng25b-eegvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-geng25b-eegvc/article.md)
10. <a id="ref-10"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
11. <a id="ref-11"></a>Park, H., Cho, Y., Kim, H. “EEG-to-Voice decoding of spoken and imagined speech using non-invasive EEG.” *arXiv preprint*, 2025. arXiv:[2512.22146](https://arxiv.org/abs/2512.22146). arXiv v1 [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg) [wiki: arxiv-2512.22146](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.22146/article.md) [wiki: arxiv-2512-22146-eegvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eegvoice/article.md) [wiki: arxiv-2512-22146-eeg2voice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eeg2voice/article.md) [wiki: arxiv-2512.22146-e2voice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.22146-e2voice/article.md)
12. <a id="ref-12"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode neural signal as speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
13. <a id="ref-13"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-alignment MEG-to-text decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
14. <a id="ref-14"></a>Gwilliams, L., Flick, G., Marantz, A., Pylkkänen, L., Poeppel, D., King, J. “Introducing MEG-MASC a high-quality magneto-encephalography dataset for evaluating natural speech processing.” *Scientific Data*, 2023, 10, 862. doi:[10.1038/s41597-023-02752-5](https://doi.org/10.1038/s41597-023-02752-5). [wiki: pmc-10695966-megmasz](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10695966-megmasz/article.md)
15. <a id="ref-15"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
16. <a id="ref-16"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking non-invasive brain-to-text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
17. <a id="ref-17"></a>Auster, Q., Shapovalenko, K., Ma, C., Sun, D. “A penny for your thoughts: Decoding speech from inexpensive brain signals.” *arXiv preprint*, 2025. arXiv:[2511.04691](https://arxiv.org/abs/2511.04691). [wiki: arxiv-2511.04691](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.04691/article.md)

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
- [`components/M06/listened-speech-noninvasive-text-decoder-pretrained-speech-model.csv`](../../components/M06/listened-speech-noninvasive-text-decoder-pretrained-speech-model.csv): M06 topic "listened-speech-noninvasive-text-decoder-pretrained-speech-model", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M08/listened-speech-noninvasive-text-and-speech-output.csv`](../../components/M08/listened-speech-noninvasive-text-and-speech-output.csv): M08 topic "listened-speech-noninvasive-text-and-speech-output", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
