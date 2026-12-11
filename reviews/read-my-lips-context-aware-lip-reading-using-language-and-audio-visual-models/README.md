# Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models

Amir Razlighi, Zhuo Ning, Naomi Ken Korem, Nisarg Patel, Yiorgos Chrysanthou, Daniel Cohen-Or, Ali Mahdavi Amiri. arXiv preprint, 2026. [arXiv:2611.33117](https://arxiv.org/abs/2611.33117)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | In-the-wild talking-face video | Voiced speech corpora |  | – Not applicable (No participant action at training time.) |
| M02 Teacher signal | Reference transcripts and clean audio | Text labels and paired audio |  | ● Standard (Training only.) |
| M03 Train / calibrate | LoRA on pretrained LLM and generator, about 12 h | Supervised fine-tuning |  | ● Standard (Lip readers frozen.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | RGB video plus one audio track | RGB face video |  | ● Standard (Unchanged.) |
| M06 Decoding | Diffusion regeneration conditioned on a transcript; six-way vote | Mask or filter most named; of 84 prior | 54 of 84 | ● Standard (Span regeneration from a transcript predates it [@choi2025aligndit].) |
| M07 Runtime aids | LLM edits a 10-best lip-reading list using audible context | Neural LM most named; of 539 prior | 70 of 539 | ● Standard (Priors [@kim2025dualhyp] [@ghosh2024lipger].) |
| M08 Output | Restored speech plus transcript | Text or speech |  | ● Standard (Output marked as a reconstruction by the authors.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | WhisperX references; Whisper-verified cuts | No field count |  | ● Standard (Whisper builds the context.) |
| M12 Evaluation | Whisper-scored recovery and WER; bootstrap intervals; listeners | ASR WER; of 5 prior | 5 of 5 | ● Standard (No LRS2/LRS3; no spread over generator seeds.) |
| M13 Hardware & limits | Six passes of about 11 s per window on one H100 | Cost often reported |  | ● Standard (Offline, as the authors state.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the use-time language stage (M07), where an LLM edits a lip reader's N-best list using the audible speech of the same window, and the decoder (M06), where a diffusion generator regenerates the window from video, damaged audio and that transcript. Both are standard, as the authors' own positioning implies (Sec. 3): LLM correction of joint audio and visual N-best lists [[2]](#ref-2), [[3]](#ref-3) and transcript-conditioned span regeneration [[4]](#ref-4), [[5]](#ref-5) predate it. The context's increment over context-free N-best correction is never measured; only on the hard set does context alone match the full list (Table 24), and no LRS3 number places the R→L transcript. The authors check the scores' Whisper dependence (Parakeet, unfiltered cuts, listeners); Whisper still builds the context and the selection evidence.

## Against the field, component by component

### M07 Use-time language information: LLM correction with audible context

**Usual approach:** a neural language model, the most frequently named design (70 of 539 prior sentence-level lip-reading studies, Appendix); LLM correction of N-best lists in 7, among them DualHyp, which composes ASR and VSR lists with per-segment reliability prompts [[2]](#ref-2), and LipGER [[3]](#ref-3). The paper's gap placeholder is the nearest analogue to those prompts; none of the 539 fills a silenced span from audible context (Appendix).

**State of the art:** the best LRS3 visual-only WER from public data is 17.6% (2026), USR 2.0 Huge, no external language model, 656 h labelled, 2,649 h unlabelled; the same table lists 12.8% for a model trained on 100,000 h of non-public data [[6]](#ref-6). The paper's reader, Auto-AVSR (2023), reports 19.1% with 3,448 h and an external language model [[7]](#ref-7).

The language stage raises pooled exact recovery from 30.7% to 36.2% (Table 24), 18% relative<!--calc-->, and from 30.7% to 33.7% on Spanish and French (Table 5b); context alone gives 3.2%. The authors find the LLM chooses among and edits the candidates (App. D.9), the priors' design. Verdict: standard.

### M06 Decoder: generative restoration and test-time selection

**Usual approach:** a mask or filter on the noisy mixture, the most frequently named design (54 of 84 prior , upper bound, Appendix); generative resynthesis in 26; speech-gap inpainting in 3 [[8]](#ref-8), [[9]](#ref-9), none of the 84 conditioned on a transcript. Outside that set, AlignDiT regenerates a marked span from video and transcript [[4]](#ref-4), and SpeechPainter from audio and transcript [[5]](#ref-5), as the authors cite (Sec. 3).

**State of the art:** audio-visual inpainting of 160 to 1600 ms gaps on GRID reaches PESQ 2.21 (2023) [[9]](#ref-9), with no word-recovery measure.

Given the same transcript plus the span, AlignDiT recovers 35.7% of spans against 39.3% (Table 2); with the true transcript the generator reaches 96.6% (Sec. 5.6). The vote adds little over fixed R→L→G on silenced cuts (39.3% against 38.6%, Table 5a), and its noisy lead over fixed R→G shrinks under Parakeet to 28.8% against 29.3% WER, interval including zero (Table 20), as the authors state. Verdict: standard.

### M12 Evaluation and reference construction (M11)

**Usual approach:** in the 84 prior restoration studies, PESQ or STOI (66) rather than ASR WER (17), with an interval in 2; in 5 prior text-and-video-to-speech studies, ASR WER in 5, a listener test in 5, an interval in none (Appendix).

**State of the art:** inpainting is scored by PESQ, STOI and MAE without word recovery [[9]](#ref-9) (2023). The paper adds word recovery, bootstrap intervals over videos, a second recognizer and listener agreement (Spearman 0.71, App. E.1); intervals appear in 2 restoration studies (Appendix), so: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | In-the-wild talking-face video | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Reference transcripts and clean audio | Text labels and paired audio | – | standard |
| M03 Training and adaptation | LoRA on pretrained LLM and generator, about 12 h | Supervised fine-tuning | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | RGB video plus one audio track | RGB face video | – | standard |
| M06 Processing and decoding | Diffusion regeneration conditioned on a transcript; six-way vote | Mask or filter most named; of 84 prior (54) | [[9]](#ref-9) PESQ 2.21, GRID, 160-1600 ms gaps | standard |
| M07 Lexicon and LM | LLM edits a 10-best lip-reading list using audible context | Neural LM most named; of 539 prior (70) | [[6]](#ref-6) 17.6% LRS3, public data, no LM | standard |
| M08 Output | Restored speech plus transcript | Text or speech | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | WhisperX references; Whisper-verified cuts | No field count | – | standard |
| M12 Evaluation | Whisper-scored recovery and WER; bootstrap intervals; listeners | ASR WER; of 5 prior (5) | [[9]](#ref-9) PESQ/STOI, no word measure | standard |
| M13 Device and cost | Six passes of about 11 s per window on one H100 | Cost often reported | – | standard |

## Where the claims outrun the evidence

- Sec. 5.1 claims "the best results across all word-accuracy and span-recovery metrics"; the authors concede the Auto-AVSR version only matches USR 2.0 (Sec. 5.1, App. D.1). With USR 2.0 the gain is 8 points (43.8% against 35.8%, Table 2), 22% relative<!--calc-->, with no interval in the main text.
- The noisy average (25.5% against 52.0%, Table 3) is inflated by the competing talker (104.3% for USR 2.0 with audio); over the other four conditions the means are 26.6% and 38.9%<!--calc-->. The authors' own ties with VisualVoice and at −5 dB babble (Sec. 5.2) undercut "outperforming all baselines".
- The Parakeet check holds context and evidence fixed (Appendix D.6), leaving Whisper's in-pipeline role untested.
- Hard set (Sec. 5.4): 16 of 44 windows are films or animation, where context alone recovers 23.3% against 8.6% (Table 24); LLM pre-training overlap with film dialogue is not discussed<!--calc-->.
- The generator uses a fixed seed (Appendix B.1): no spread over generator seeds.

## What the field needs next

- M07: an N-best-only LLM arm and an LRS3 test of the R→L transcript against 17.6% [[6]](#ref-6).
- M11 and M12: context and evidence from a recognizer other than the scorer; human-transcribed references; speaker-disjoint splits.
- M06: a shared benchmark with real damage (packet loss, codecs), scored by word recovery and PESQ [[9]](#ref-9).

## Questions for the authors

- Are TalkVid test speakers absent from training?
- Does the lip reader's beam search use an external language model?
- What does the LLM recover from the N-best list alone?
- Was LLM pre-training overlap with TalkVid or film transcripts checked?

## Appendix: literature search

Target first public 2026-11; prior means first public before 2026-05, [concurrent] 2026-05 to 2027-05; month from the arXiv id, else year.

- M06, audio-visual-speech-restoration (new table). Inclusion rule: studies that restore a target speaker's speech from talking-face or lip video together with damaged input audio (noise, competing talkers, missing segments); designs compared are mask or filter, generative resynthesis, gap inpainting and transcript conditioning; video-to-speech without input audio, text-only recognition and talking-head generation excluded; versions once by ledger key. Ledger counts: slot-filled 7,345; pattern match 92 unique studies (84 prior, 5 [concurrent], 3 date unresolved), with no include or exclude decisions (upper bound; at least one off-rule study). Usual design: mask or filter, 54 of 84 prior; generative resynthesis 26; speech-gap inpainting 6 pattern matches, 3 studies after the design check; transcript conditioning 1 pattern match, 0 after the design check. Read in full: [[9]](#ref-9), [[8]](#ref-8). Known-item recall 1.0.
- M07, use-time-language-model-visual-speech (published table, appended). Inclusion rule: the sentence-level lip-reading population, classified by the use-time language information its full text names. Ledger counts: slot-filled 119; pattern match 633 unique studies (539 prior, 34 [concurrent], 60 date unresolved). Usual design: neural language model, the most frequently named, 70 of 539 prior (pattern match); LLM named 69; LLM correction of N-best lists 7 unique studies (10 pattern matches, 2 false matches and one study under two keys); audible-context gap filling 0. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7). Known-item recall 1.0.
- M12, text-and-video-to-speech-evaluation (published table, appended). Inclusion rule: studies synthesizing speech from talking-face or lip video together with text, classified by how the synthesized speech is evaluated. Ledger counts: slot-filled 6,960; pattern match 9 unique studies, of which the table includes 7 (5 prior, 1 [concurrent], 1 date unresolved). Usual design over the 5 included prior studies: ASR WER 5, listener test 5, SyncNet scores 4, confidence interval 0 (pattern match). Because the paper restores damaged audio, evaluation practice is also counted on the M06 restoration set: PESQ or STOI 66 of 84 prior, ASR WER 17, listener test 31, interval or bootstrap 2.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Razlighi, A., Ning, Z., Korem, N. K., Patel, N., Chrysanthou, Y., Cohen-Or, D., et al. “Read My Lips: Context-aware Lip Reading Using Language and Audio-Visual Models.” *arXiv preprint*, 2026. arXiv:[2611.33117](https://arxiv.org/abs/2611.33117).
2. <a id="ref-2"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026, 544-564. doi:[10.18653/v1/2026.findings-acl.26](https://doi.org/10.18653/v1/2026.findings-acl.26). arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md) [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md)
3. <a id="ref-3"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech 2024*, 2024, 1920-1924. doi:[10.21437/Interspeech.2024-1918](https://doi.org/10.21437/Interspeech.2024-1918). [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
4. <a id="ref-4"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 10758-10767. doi:[10.1145/3746027.3754577](https://doi.org/10.1145/3746027.3754577). arXiv:[2504.20629](https://arxiv.org/abs/2504.20629). Described through the target citation (Sec. 3, Table 2, Table 7).
5. <a id="ref-5"></a>Borsos, Z., Sharifi, M., Tagliasacchi, M. “SpeechPainter: Text-conditioned Speech Inpainting.” *Interspeech 2022*, 2022, 431-435. doi:[10.21437/Interspeech.2022-194](https://doi.org/10.21437/Interspeech.2022-194). arXiv:[2202.07273](https://arxiv.org/abs/2202.07273). Described through the target citation (Sec. 3).
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
7. <a id="ref-7"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
8. <a id="ref-8"></a>Morrone, G., Michelsanti, D., Tan, Z., Jensen, J. “Audio-Visual Speech Inpainting with Deep Learning.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 6653-6657. doi:[10.1109/ICASSP39728.2021.9413488](https://doi.org/10.1109/ICASSP39728.2021.9413488). arXiv:[2010.04556](https://arxiv.org/abs/2010.04556). [wiki: arxiv-2010.04556](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.04556/article.md)
9. <a id="ref-9"></a>Montesinos, J. F., Michelsanti, D., Haro, G., Tan, Z., Jensen, J. “Speech inpainting: Context-based speech synthesis guided by video.” *Interspeech 2023*, 2023, 4459-4463. doi:[10.21437/Interspeech.2023-1020](https://doi.org/10.21437/Interspeech.2023-1020). arXiv:[2306.00489](https://arxiv.org/abs/2306.00489). [wiki: arxiv-2306.00489](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.00489/article.md) [wiki: isca-montesinos23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-montesinos23_interspeech/article.md)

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
- [`components/M06/audio-visual-speech-restoration.csv`](../../components/M06/audio-visual-speech-restoration.csv): M06 topic "audio-visual-speech-restoration", every candidate paper with its decision (7345 slot-filled, 92 pattern match, usual design in 54, 2 read in full)
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)
- [`components/M12/text-and-video-to-speech-evaluation.csv`](../../components/M12/text-and-video-to-speech-evaluation.csv): M12 topic "text-and-video-to-speech-evaluation", every candidate paper with its decision (6960 slot-filled, 9 pattern match, usual design in 6, 4 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
