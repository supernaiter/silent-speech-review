# Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning

Wenjie Tian, Mingchen Shao, Bingshen Mu, Xuelong Geng, Chengyou Wang, Yujie Liao, Zhixian Zhao, Ziyu Zhang, Jingbin Hu, Mengqi Wei, Lei Xie. arXiv preprint, 2026. [doi:10.48550/arXiv.2603.07263](https://doi.org/10.48550/arXiv.2603.07263) [arXiv:2603.07263](https://arxiv.org/abs/2603.07263)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in media clips | Voiced speech |  | ● Standard (Ordinary voiced speech.) |
| M02 Teacher signal | Transcripts plus Gemini-written reasoning | Transcripts only |  | ✕ Not reported (Transcript source not stated (Sec. 3.1, 4.1).) |
| M03 Train / calibrate | LoRA on Qwen2.5-Omni-7B, about 230 h | Fine-tuning a pre-trained recogniser |  | ● Standard (Backbone recipe.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Same as training.) |
| M05 Sensing | Audio plus full video, no lip stream | Audio plus video |  | ● Standard (Frame rate too low for lips (Sec. 5).) |
| M06 Decoding | Trained trace: description, Pinyin, disambiguation | Direct transcript; trained trace in 0 of 12 | 12 of 12 | ▲ Ahead (Ablation 2.65 to 1.80 (Table 3).) |
| M07 Runtime aids | Raw video into a multimodal model | Whole-frame fusion (7 of 12); text prompts (5 of 12) | 7 of 12 | ● Standard (No audio-only fine-tuned control.) |
| M08 Output | Mandarin transcript | Text |  | ● Standard (Text output.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M11 Eval reference | Chinese-LiPS test; new 1,981-utterance set | Held-out human-transcribed test sets |  | ✕ Not reported (Separation from training not stated (Sec. 3.2).) |
| M12 Evaluation | CER, one run each | One run per system |  | ● Standard (Dataset baselines omitted (Table 2).) |
| M13 Hardware & limits | 7B model, 16 A800 GPUs | Not a reported constraint |  | ● Standard (No latency reported.) |

</details>

## Verdict

On the speaker-disjoint Chinese-LiPS test set VASR reaches 1.80% CER [[1]](#ref-1), 30% below the best earlier result, 2.58% from Whisper-Flamingo (Whisper large-v2 with gated cross-attention trained on the 85.37-hour training set) with lips and slide text, 2.99% with slide prompts alone [[2]](#ref-2)<!--calc-->; the [concurrent] VAPO, the same backbone trained to write slide text before the transcript, reports 1.30% with the split not stated [[3]](#ref-3). The gain sits in the trained reasoning trace (M06), ahead by design: none of the 12 classified earlier recognisers using visual context beyond the lips trains one model to reason in text before the transcript (Appendix), and removing it costs 0.85 and 1.64 CER points on two test sets<!--calc-->. The visual input (M07) is standard, whole-frame features as in 7 of those 12 studies; with no audio-only model fine-tuned on the same 230 hours, the visual share of the drop from the untuned backbone's 22.45%, a figure from the authors' own scoring, is unmeasured. The 11.02% against 11.81% lead over Gemini 2.5 Pro on the authors' own test set carries little weight: Gemini helped select that set, wrote the training reasoning, and no separation from training is stated.

## Against the field, component by component

### M06 Decoding: a trained reasoning trace before the transcript

**Usual approach:** the recogniser emits the transcript directly, as all 12 classified earlier recognisers with non-lip visual context do (Appendix); the closest 5 turn the image into text outside the recogniser and pass it as a prompt or bias list [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2). VASR trains that step inside one model on Gemini-written reasoning (Sec. 3.1).

**State of the art:** the [concurrent] VAPO [[3]](#ref-3) (2025), Qwen2.5-Omni-7B trained by reinforcement learning to write slide OCR in a think block before the transcript, 1.30% CER on Chinese-LiPS (split not stated); VASR 1.80%; the best earlier result is 2.58% [[2]](#ref-2) (Table III).

Elsewhere chain-of-thought prompts a frozen model, as for cued-speech hand shapes [[7]](#ref-7) (Sec. 3.3), or rewrites after decoding (Appendix); untrained, it hurts here: Qwen3-Omni-Thinking scores 7.56% and 12.39% against 4.41% and 11.97% for its Instruct sibling [[1]](#ref-1) (Table 2). Removing only the trace from training gives 2.65% and 12.66% against 1.80% and 11.02% (Table 3), a 32% and 13% relative cut<!--calc-->. VAPO shares the design family, with rewards instead of supervised traces and no phonetic stage; the Pinyin stage (Sec. 2.3) is not ablated on its own. Verdict: ahead by design against prior work (Appendix); the ablation (Table 3, one run each) shows the trace contributes.

### M07 Auxiliary input: visual context beyond the lips

**Usual approach:** fuse whole-frame or scene features into the recogniser, as 7 of the 12 classified earlier studies do (Appendix) [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12). VASR feeds the whole video to Qwen2.5-Omni at a frame rate the authors call too low for lip reading (Sec. 5).

**State of the art:** on Chinese-LiPS, the [concurrent] VAPO's 1.30% CER (2025, split not stated) [[3]](#ref-3) and VASR's 1.80% (2026); the [concurrent] Donut-Whisper [[13]](#ref-13) (2026) shares no test set.

The authors say earlier context work ([17-21] in the paper) fails on "homophone-rich languages" and set Chinese-LiPS aside as "highly constrained" (Sec. 1), though it is Mandarin and reached 2.99% CER with slides alone [[2]](#ref-2) (Table III). Blank or random frames raise CER to 4.19% and 5.29% (Table 3), so the frames are used, but that is no audio-only baseline. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in media clips | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts plus Gemini-written reasoning | Transcripts only | – | not reported |
| M03 Training and adaptation | LoRA on Qwen2.5-Omni-7B, about 230 h | Fine-tuning a pre-trained recogniser | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Audio plus full video, no lip stream | Audio plus video | – | standard |
| M06 Processing and decoding | Trained trace: description, Pinyin, disambiguation | Direct transcript; trained trace in 0 of 12 (12) | [[3]](#ref-3) [concurrent] 1.30% CER (split not stated) | ahead |
| M07 Lexicon and LM | Raw video into a multimodal model | Whole-frame fusion (7 of 12); text prompts (5 of 12) (7) | [[3]](#ref-3) [concurrent] 1.30% CER (split not stated) | standard |
| M08 Output | Mandarin transcript | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Chinese-LiPS test; new 1,981-utterance set | Held-out human-transcribed test sets | – | not reported |
| M12 Evaluation | CER, one run each | One run per system | – | standard |
| M13 Device and cost | 7B model, 16 A800 GPUs | Not a reported constraint | – | standard |

## Where the claims outrun the evidence

- "state-of-the-art performance in CAVSR" (Abstract) is shown against untuned general models; the dataset's baselines, 2.99% and 2.58% [[2]](#ref-2) (Table III), are absent from Table 2. VASR still beats them, by 0.78 points<!--calc-->.
- "maintains stable performance even when visual information is corrupted" (Sec. 4.5): with random video CER rises to 5.29% on Chinese-LiPS, above Doubao ASR (3.47%) and Gemini 2.5 Pro (4.59%), and to 18.94% against Doubao's 17.17% on the authors' set (Tables 2-3).
- Table 2 scores untuned Qwen2.5-Omni-7B at 11.71% audio-only on Chinese-LiPS; the [concurrent] VAPO measures 2.24% for the same model without context and 1.94% for the 3B model [[3]](#ref-3) (Table 6, split not stated). If the scoring is comparable, most of VASR's gain there is fine-tuning or text normalisation, and its lead over the untuned 3B model is 0.14 points<!--calc-->.
- The VASR test set keeps clips where Gemini 2.5 Pro and Whisper-Large-V3 disagree (0 < CER < 1), shows GPT reasons to annotators and samples "from the used datasets" (Sec. 3.1-3.2), with no speaker or source-video separation stated.

## What the field needs next

- M07: an audio-only Qwen2.5-Omni-7B fine-tuned on the same 230 hours, to isolate what the video adds.
- M06: separate ablations of the description, Pinyin and disambiguation stages, and a trace written by an open model.
- M11: a context-aware test set split by speaker and source video, with transcripts independent of every compared system.

## Questions for the authors

- Which Chinese-LiPS stream (slides, lips or both) does VASR receive, and was its test set filtered?
- Are VASR test clips separated from the training data by source video and speaker?
- What text normalisation and prompt give 11.71% for untuned Qwen2.5-Omni-7B in Table 2?
- How many runs underlie Tables 2 and 3, and what is their spread?

## Appendix: literature search

Window: first public 2026-03 (arXiv v1); prior before 2025-09, [concurrent] 2025-09 to 2026-09, [later] after 2026-09. One population serves both topics.

**M07 non-lip-visual-context-speech-recognition.** Inclusion rule: speech recognisers with text output that feed visual information other than the speaker's mouth or face (whole frames or scenes, objects, slides, on-screen text, a visual description) into transcription; lip- or face-only systems, text-only context, gaze or other non-camera cues, retrieval, captioning, dubbing and enhancement are excluded; datasets count only with a reported recogniser that uses the visual context; versions merged by real title. Counts: slot-filled M07 119 unique studies; keyword matches in the study records 50 unique studies, plus 53 further records from keyword matches in the main text; all 105 candidate records decided. Population: 15 earlier studies (12 given a design label from their own text; How2, SlideSpeech and AVNS, cited by the target, have no source text and stay unclassified), 3 [concurrent] (Donut-Whisper, video-guided post-correction, and VAPO [[3]](#ref-3), which has no source text), 0 [later]. Usual design (confirmed per study): whole-frame or scene features fused into the recogniser, 7 of 12 [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12); image turned into text and given as a prompt or bias list, 5 of 12 [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5), [[2]](#ref-2). Read at the matching passage: [[2]](#ref-2) (state of the art and prior), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4). Known-item recall 1.0 (8 of 8).

**M06 reasoning-trace-before-transcript.** Inclusion rule: within the population above, recognisers trained to generate intermediate text (a visual description, a phonetic sequence or a reasoning trace) before the transcript inside one model; external two-stage pipelines are counted separately; chain-of-thought prompting of a frozen model and rewriting after decoding are not the design. Counts: slot-filled M06 7,345 unique studies; keyword matches in the study records 6 unique studies, plus 29 further records from keyword matches in the main text; all 41 candidate records decided. Trained trace 0 of 12 classified earlier studies and 1 [concurrent] (VAPO); external visual-to-text step 5 of 12. Whole-collection check of chain-of-thought wording: 10 studies examined; it appears as prompting of a frozen model for cued-speech hand shapes [[7]](#ref-7), transcript-then-translation fine-tuning, and prompting after decoding in neural or sensor decoders; none of the earlier studies trains a trace before the transcript. Read: [[2]](#ref-2), [[5]](#ref-5), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tian, W., Shao, M., Mu, B., Geng, X., Wang, C., Liao, Y., et al. “Seeing the Context: Rich Visual Context-Aware Speech Recognition via Multimodal Reasoning.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.07263](https://doi.org/10.48550/arXiv.2603.07263). arXiv:[2603.07263](https://arxiv.org/abs/2603.07263). First public as arXiv:2603.07263v1 (7 Mar 2026). [wiki: arxiv-2603-07263-cavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-07263-cavsr/article.md) [wiki: arxiv-2603-07263-ctxavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-07263-ctxavsr/article.md) [wiki: arxiv-2603.07263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.07263/article.md)
2. <a id="ref-2"></a>Zhao, J., Jia, Y., Wang, S., Zhou, J., Wang, H., Qin, Y. “Chinese-LiPS: A Chinese Audio-Visual Speech Recognition Dataset with Lip-Reading and Presentation Slides.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2025. arXiv:[2504.15066](https://arxiv.org/abs/2504.15066). Prior; best earlier result on the Chinese-LiPS test set. [wiki: arxiv-2504.15066](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.15066/article.md)
3. <a id="ref-3"></a>Hu, R., Qiu, D., Wang, Y., Liu, S., Sang, J. “VAPO: End-to-end Slide-Enhanced Speech Recognition with Omni-modal Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.08618](https://arxiv.org/abs/2510.08618). [concurrent]; lower Chinese-LiPS CER, split not stated. [concurrent]
4. <a id="ref-4"></a>Peng, P., Yan, B., Watanabe, S., Harwath, D. “Prompting the Hidden Talent of Web-Scale Speech Models for Zero-Shot Task Generalization.” *Interspeech*, 2023. arXiv:[2305.11095](https://arxiv.org/abs/2305.11095). [wiki: arxiv-2305.11095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.11095/article.md)
5. <a id="ref-5"></a>Wang, H., Kurita, S., Shimizu, S., Kawahara, D. “SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition.” *3rd Workshop on Advances in Language and Vision Research (ALVR)*, 2024. arXiv:[2401.09759](https://arxiv.org/abs/2401.09759). [wiki: arxiv-2401.09759](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09759/article.md)
6. <a id="ref-6"></a>Yu, F., Wang, H., Shi, X., Zhang, S. “LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. arXiv:[2401.06390](https://arxiv.org/abs/2401.06390). [wiki: arxiv-2401.06390](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.06390/article.md)
7. <a id="ref-7"></a>Huang, G., Tsang, D. H. K., Liu, L. “Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication.” *arXiv preprint*, 2025. arXiv:[2503.21785](https://arxiv.org/abs/2503.21785). [wiki: arxiv-2503.21785](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21785/article.md)
8. <a id="ref-8"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Interspeech*, 2016. <https://www.isca-archive.org/interspeech_2016/miao16_interspeech.html> [wiki: isca-miao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16_interspeech/article.md) [wiki: isca-miao16-opendomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16-opendomain/article.md)
9. <a id="ref-9"></a>Gabeur, V., Seo, P. H., Nagrani, A., Sun, C., Alahari, K., Schmid, C. “AVATAR: Unconstrained Audiovisual Speech Recognition.” *Interspeech*, 2022. arXiv:[2206.07684](https://arxiv.org/abs/2206.07684). [wiki: arxiv-2206.07684](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07684/article.md) [wiki: isca-gabeur22-avatar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22-avatar/article.md) [wiki: isca-gabeur22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22_interspeech/article.md)
10. <a id="ref-10"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
11. <a id="ref-11"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *arXiv preprint*, 2024. arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
12. <a id="ref-12"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
13. <a id="ref-13"></a>Chen, J., Tang, C., Li, Y., Sun, G., Zhang, C. “OCR-Enhanced Multimodal ASR Can Read While Listening.” *arXiv preprint*, 2026. arXiv:[2601.18393](https://arxiv.org/abs/2601.18393). [concurrent] [wiki: arxiv-2601.18393](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.18393/article.md)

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
- [`components/M06/reasoning-trace-before-transcript.csv`](../../components/M06/reasoning-trace-before-transcript.csv): M06 topic "reasoning-trace-before-transcript", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M07/non-lip-visual-context-speech-recognition.csv`](../../components/M07/non-lip-visual-context-speech-recognition.csv): M07 topic "non-lip-visual-context-speech-recognition", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
