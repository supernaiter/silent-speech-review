# Beyond Intelligibility: Minute-Long Lip-to-Speech

Hayata Yuasa, Hiroki Nishizawa, Hirokatsu Kataoka, Shigeo Morishima. arXiv preprint (cs.CV), 2026. [arXiv:2612.12748](https://arxiv.org/abs/2612.12748)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Talking-face video | Voiced corpora |  | – Not applicable (No training-time action.) |
| M02 Teacher signal | LRS2, LRS3, VoxCeleb2, AVSpeech; LTTS on LRS3 | Paired audio and text |  | ● Standard (Baselines: LRS2 or LRS3.) |
| M03 Train / calibrate | USR2.0 as is; LTTS from F5-TTS, one seed | Supervised training |  | ● Standard (No seed spread.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Mouthing untested (Sec. 7).) |
| M05 Sensing | Face view, mouth crops, landmarks | RGB video |  | ● Standard (Same for all systems.) |
| M06 Decoding | Lip reader, LLM, lip-and-text TTS; 2-s streaming | Direct, offline; of 151 prior | 137 of 151 | ● Standard (Matches AlignDiT without the LLM.) |
| M07 Runtime aids | LLM corrects a minute from window decodes | No LM correction; of 151 prior | 151 of 151 | ● Standard (Predated in lip reading [@liu2025leveraging].) |
| M08 Output | Speech in another voice, plus text | Speech |  | ● Standard (Unchanged.) |
| M09 Confirmation | Commits never revised | Mostly absent |  | ● Standard (Authors advise confirmation.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (None.) |
| M11 Eval reference | 360 one-minute passages | Sentence items, GRID; of 151 prior | 55 of 151 | ● Standard (Long-form AV unit predates [@chen2025mispmeeting].) |
| M12 Evaluation | WER plus Fi, C, Fl (LLM judge) | Listener test; of 151 prior | 81 of 151 | ● Standard (Content scoring predates in ASR, NLP.) |
| M13 Hardware & limits | RTF 0.564, hosted LLM | Cost often reported |  | ● Standard (Delay not measured end to end.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes four lip-to-speech components: passage-level LLM correction of lip-read text (M07), a streaming recognizer-to-speech cascade (M06), one-minute test passages (M11) and LLM-judged content measures (M12). All four are standard: what is new to lip-to-speech (Appendix) predates it in lip reading, audio-visual recognition or speech evaluation. The LLM carries the results; without it the cascade matches AlignDiT, the closest prior design, reported only in the appendix. The headline ratios over the best existing system ("about half" in streaming, "a third" offline) omit AlignDiT. For naturalness, the content measures add to WER only on one-minute monologues and presentations, under one LLM judge.

## Against the field, component by component

### M07 Use-time language information: passage-level LLM correction

**Usual approach:** none of the 151 prior video-to-speech studies corrects lip-read text with a language model before synthesis (Appendix); LipVoicer [[2]](#ref-2) passes lip-read text on as is. In lip reading, LLM correction is named in at most 20 of 542 prior studies; one gives the LLM the text of the preceding 30 s [[3]](#ref-3), and EMG silent speech rescores beams with an LLM [[4]](#ref-4). C3LS feeds a minute and about eight window decodes.

**State of the art:** the best public-data LRS3 visual-only WER without an external LM is 17.6% (USR 2.0, 2026) [[5]](#ref-5); with an LLM, VALLR reaches 18.7% [[6]](#ref-6). C3LS's per-utterance N-best prompt to a hosted LLM reaches 15.53%, 2.59 points below its own reproduction (Tables 9, S16).

The evidence is strong: window decodes give 1.67 points over the transcript alone (Table 8), three hosted LLMs land at 12.70–13.09% and an open-weight 35B one far higher (Sec. G), and the reduction grows with context, C −47% on short segments against −70% on the same clips at one minute (Table 5). Verdict: standard, since the component predates in lip reading.

### M06 Decoder: recognizer-to-speech cascade in streaming

**Usual approach:** direct, offline video-to-speech; at least 137 of 151 prior studies name no lip-reading-to-TTS route and none synthesizes from silent video in streaming (Appendix). Real-time audio-visual systems take noisy audio [[7]](#ref-7); the lip-and-text flow-matching synthesizer follows AlignDiT [[8]](#ref-8).

**State of the art:** LipVoicer holds the lowest prior LRS3 WER of synthesized speech, 21.4% (2023) [[2]](#ref-2), 20.62% re-scored in 2026 [[9]](#ref-9). Under one scorer C3LS reaches 16.72% against 24.09% for the released LipVoicer (Table 7).

Without the LLM, C3LS trails AlignDiT offline in WER (17.34% against 16.11%) but not in Fi-loss (9.4 against 9.8; Tables 6, S31), and with AlignDiT's lip reader it leads (15.14%, Sec. M). Streaming is the real departure: 347 of 360 clips keep pace at RTF 0.564, AlignDiT runs at RTF 1.50 (Sec. M). Verdict: standard, as streaming predates it in enhancement; one benchmark, unrepeated runs (Sec. F).

### M12 Evaluation: content measures

**Usual approach:** a listener test (81 of 151 prior studies) and ASR WER (59); one study scores meaning-level similarity and none tests a content measure against listener ratings (Appendix).

**State of the art:** SLD-L2S (2026) adds SpeechBERTScore (best 0.8306, V2SFlow, on LRS3) to WER and listeners [[9]](#ref-9). Fi, C and Fl separate error kinds and explain 11.6% of naturalness variance against 7.1% for WER on one-minute monologues and presentations (CI [+2.1, +7.9]), but 4.3% against 6.0% on short clips and about the same as WER in dialogues (Sec. 6.5). Verdict: standard, as content scoring predates it in ASR and NLP (Table 4); the gain over WER holds in one of three conditions.

### M11 Reference construction: one-minute test passages

**Usual approach:** sentence-level items, GRID named in 55 and LRS3 in 33 of 151 prior studies; none scores items of 30 s or more (Appendix).

**State of the art:** MISP-Meeting (2025) scores long-form audio-visual meetings with manual references, 20.27% CER with audio input [[10]](#ref-10). AVOLA-360 brings that unit to silent-video synthesis (360 speakers, Sec. B.3). Verdict: standard, as MISP-Meeting predates the unit.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Talking-face video | Voiced corpora | – | not applicable |
| M02 Training-only supervision | LRS2, LRS3, VoxCeleb2, AVSpeech; LTTS on LRS3 | Paired audio and text | – | standard |
| M03 Training and adaptation | USR2.0 as is; LTTS from F5-TTS, one seed | Supervised training | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Face view, mouth crops, landmarks | RGB video | – | standard |
| M06 Processing and decoding | Lip reader, LLM, lip-and-text TTS; 2-s streaming | Direct, offline; of 151 prior (137) | LipVoicer in [[9]](#ref-9) 20.62% LRS3 WER | standard |
| M07 Lexicon and LM | LLM corrects a minute from window decodes | No LM correction; of 151 prior (151) | [[5]](#ref-5) 17.6% LRS3 VSR WER | standard |
| M08 Output | Speech in another voice, plus text | Speech | – | standard |
| M09 Confirmation | Commits never revised | Mostly absent | – | standard |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | 360 one-minute passages | Sentence items, GRID; of 151 prior (55) | [[10]](#ref-10) 20.27% CER, audio input | standard |
| M12 Evaluation | WER plus Fi, C, Fl (LLM judge) | Listener test; of 151 prior (81) | V2SFlow in [[9]](#ref-9) SpeechBERTScore 0.8306 | standard |
| M13 Device and cost | RTF 0.564, hosted LLM | Cost often reported | – | standard |

## Where the claims outrun the evidence

- The headline ratios (Sec. 1) omit AlignDiT, which meets the baseline rule of Sec. 6.1: offline Fi-loss 9.8 against 5.3 is a ratio of 0.54, not a third<!--calc-->; streaming sets it aside as late (Sec. M), yet the 18.4% comparator also misses the deadline (Table 6).
- "Short utterances overestimate existing systems" (Sec. 6.3) compares listener ratings on LRS3 with AVOLA-360, confounding length with corpus; content errors fall at one minute for every system (Table 5; Sec. B.7).
- USR2.0 trains on four corpora, the baselines on LRS2 or LRS3 (Table 9; Sec. B.3), so the no-LLM gap mixes data with design (as Appendix M notes).
- Settings were chosen on 30 or 90 of the 360 test clips (Table 8; Sec. F); 60 held-out clips confirm the LLM gain (17.48% to 11.99%, Table S15).
- One LLM judge scores all three measures, validated on LLM-written edits (Sec. 6.2; Sec. D).

## What the field needs next

- M07: run the corrector on AlignDiT's and LipVoicer's text with one recognizer.
- M11: rate AVOLA-short and the same one-minute clips in one listener test; add mouthed speech.
- M12: a second judge and human-labelled errors in real outputs.

## Questions for the authors

- Would the abstract's ratios hold with AlignDiT in Table 6?
- Do Fi, C and Fl rank systems the same under another judge?

## Appendix: literature search

Target first public 2026-12; prior means first public before 2026-06, [concurrent] 2026-06 to 2027-06; month from the arXiv id, else year. Keyword matches use the text with the reference list removed, related-work mentions included (upper bounds), versions once.

- M07, lip-reader-text-guidance-for-video-to-speech (topic table, appended). Inclusion rule: the video-to-speech population, classified by whether a language model corrects lip-read text at use time before synthesis; text used only as a training loss or reference does not count. Counts: slot-filled 119; keyword matches 165 unique studies (151 prior, 3 [concurrent], 11 date unresolved). LLM text correction: 1 prior match, an EMG system, excluded after the design check, so 0 of 151. Lip-reading population (633 unique studies, 542 prior): LLM error correction 20 prior matches, 2 [concurrent], before a design check; the review of Read My Lips ([concurrent]) gives 7 of 539 after its check, and the llm-transcript-correction table 50 of 382 non-acoustic text decoders. Read in full: [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4), [[2]](#ref-2). Known-item recall 1.0.
- M06, video-to-speech-synthesis (topic table, appended). Inclusion rule: systems synthesizing speech from talking-face or lip video, classified by a text interface and a streaming regime; enhancement with noisy audio, talking heads and text-only lip reading excluded. Counts: slot-filled 7,345; keyword matches 165 unique studies, 151 prior. Lip-reading-to-TTS route: 14 prior keyword matches (pids in the appended entry); FlexLTS, cited by the target, also routes lip-read text and is [concurrent]; streaming terms 7 prior matches, 0 after the design check. Read in full: [[9]](#ref-9), [[7]](#ref-7). Known-item recall 1.0.
- M12, video-to-speech-output-evaluation (topic table, appended). Inclusion rule: the same population, classified by how the content of synthesized speech is scored. Counts: slot-filled 6,960; keyword matches 165 unique studies, 151 prior: listener test 81, ASR WER 59, STOI 53, SyncNet 20, DNSMOS 9, UTMOS 9, meaning-level similarity 2 matches (1 after the design check), measure against listener ratings 5 matches (0 after the design check). Known-item recall 1.0.
- M11, conversational-av-speech-test-corpus (topic table, appended). Inclusion rule: test sets scoring video-to-speech output, plus the conversational (59 unique studies, 42 prior) and in-the-wild (271, 226 prior) audio-visual benchmark populations, classified by a test unit of 30 s or more with checked references. Counts: slot-filled 234; video-to-speech: GRID 55, LRS3 33, LRS2 21, long-form 2 matches, 0 after the design check; conversational long-form 3 matches, 1 study (MISP-Meeting); in-the-wild 8 matches, 0. Read in full: [[10]](#ref-10). Known-item recall 1.0.
- Same-group priors: three earlier designs from Morishima's group, lip reading of silent against voiced speech [[11]](#ref-11), audio-visual enhancement (2023) and audio-visual ASR data selection (2025); none is lip-to-speech, and none for Kataoka.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yuasa, H., Nishizawa, H., Kataoka, H., Morishima, S. “Beyond Intelligibility: Minute-Long Lip-to-Speech.” *arXiv preprint (cs.CV)*, 2026. arXiv:[2612.12748](https://arxiv.org/abs/2612.12748).
2. <a id="ref-2"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
3. <a id="ref-3"></a>Liu, Z., Li, X., Guo, L., Li, L., Wang, D. “Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing.” *arXiv preprint*, 2025. arXiv:[2506.02012](https://arxiv.org/abs/2506.02012). [wiki: arxiv-2506.02012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02012/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *arXiv preprint*, 2025. arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md)
7. <a id="ref-7"></a>Ma, T., Yin, S., Yang, L., Zhang, S. “Real-Time Audio-Visual Speech Enhancement Using Pre-trained Visual Representations.” *arXiv preprint*, 2025. arXiv:[2507.21448](https://arxiv.org/abs/2507.21448). [wiki: arxiv-2507.21448](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.21448/article.md)
8. <a id="ref-8"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 10758-10767. doi:[10.1145/3746027.3754577](https://doi.org/10.1145/3746027.3754577). arXiv:[2504.20629](https://arxiv.org/abs/2504.20629).
9. <a id="ref-9"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
10. <a id="ref-10"></a>Chen, H., Yang, C. H., Gu, J., Siniscalchi, S. M., Du, J. “MISP-Meeting: A Real-World Dataset with Multimodal Cues for Long-form Meeting Transcription and Summarization.” *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2025, 15479-15492. doi:[10.18653/v1/2025.acl-long.753](https://doi.org/10.18653/v1/2025.acl-long.753). [wiki: acl-2025acl753-misp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025acl753-misp/article.md)
11. <a id="ref-11"></a>Kashiwagi, S., Tanaka, K., Feng, Q., Morishima, S. “Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning.” *arXiv preprint*, 2023. arXiv:[2305.14203](https://arxiv.org/abs/2305.14203). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning) [wiki: arxiv-2305.14203](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14203/article.md)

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
- [`components/M06/video-to-speech-synthesis.csv`](../../components/M06/video-to-speech-synthesis.csv): M06 topic "video-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 49, 3 read in full)
- [`components/M07/lip-reader-text-guidance-for-video-to-speech.csv`](../../components/M07/lip-reader-text-guidance-for-video-to-speech.csv): M07 topic "lip-reader-text-guidance-for-video-to-speech", every candidate paper with its decision (119 slot-filled, 165 pattern match, usual design in 150, 7 read in full)
- [`components/M11/conversational-av-speech-test-corpus.csv`](../../components/M11/conversational-av-speech-test-corpus.csv): M11 topic "conversational-av-speech-test-corpus", every candidate paper with its decision (234 slot-filled, 59 pattern match, usual design in 16, 2 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
