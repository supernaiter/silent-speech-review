# LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech

Ghosh, S., Jawahar, C. V., Namboodiri, V. · Proc. Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-518](https://doi.org/10.21437/Interspeech.2026-518)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3 overt speech video (30 h) | Recorded speech video |  | ● Standard (Benchmark corpus.) |
| M02 Teacher signal | Paired-audio speech-unit targets | Paired-audio targets |  | ● Standard (Targets from the TTS lineage.) |
| M03 Train / calibrate | Aligner on 30 h; other parts pre-trained | Full LRS3 training |  | ● Standard (The 30 h excludes the pre-trained parts; no seeds or runs stated.) |
| M04 Use-time act | Overt speech, audio removed | Silent or overt video |  | ● Standard (Benchmark setting.) |
| M05 Sensing | Lip video, VTP lip features | Camera video |  | ● Standard (Standard input.) |
| M06 Decoding | Lip-reader phonemes timed by lip alignment into pre-trained ZMM-TTS | Generator trained or jointly fine-tuned for the task | 6 of 7 | ● Standard (DiFlowDubber (2026) put MAS lip-phoneme durations into a partly frozen pre-trained TTS from a script; Hegde et al. (2023) used lip-reader text.) |
| M07 Runtime aids | Unnamed lip reader's text | Video only, no lip-reader text |  | ● Standard (LipVoicer (2023), Hegde et al. (2023) and AlignDiT (2025) used lip-reader text.) |
| M08 Output | Waveform via ZMM-TTS Vec2Wav | Waveform |  | ● Standard (Standard output.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts and test splits | Corpus references |  | ● Standard (Benchmark references.) |
| M12 Evaluation | Whisper-Large WER beside other papers' scores; LSE, MOS | One named recognizer scores every row | 5 of 5 | ▼ Behind (7 of 8 LRS3 rows carry values from the baselines' own papers.) |
| M13 Hardware & limits | 6 s per 5 s of audio, one GPU | Offline, cost rarely reported |  | ● Standard (Inference time on one GPU only.) |

</details>

## Verdict

In September 2026 LipAdapter [[1]](#ref-1) was level with LipVoicer [[2]](#ref-2) on LRS3, not ahead of it: its 21.2% word error rate (WER), scored with Whisper-Large, sits 0.2 points under the 21.4% LipVoicer reported with another recognizer, and SLD-L2S [[3]](#ref-3) re-scores LipVoicer at 20.62%; AlignDiT [[4]](#ref-4) reported 19.513% with Whisper-large-v3 in 2025, on a cross-speaker split with same-speaker reference speech, conditions LipAdapter does not match or does not state. Its changed component, synthesis (M06), is standard: DiFlowDubber [[5]](#ref-5) had already turned lip-phoneme attention into durations for a partly frozen pre-trained TTS, from a script, and the same group's 2023 system [[6]](#ref-6) already synthesized from lip-reader text. With the TTS fully frozen WER is 23.6% (Table 5), behind the 23.1% the paper measures for that 2023 system (Table 1). The evaluation (M12) is behind: the paper says it evaluated its baselines itself (Sec. 4.1), yet seven of eight LRS3 rows in Table 1 carry values from the baselines' own papers, so the state-of-the-art WER claim (Sec. 4.2) compares across scorers and splits. The 15-fold data saving counts only the aligner's 30 hours.

## Against the field, component by component

### M06 Processing and decoding: lip-timed durations into a pre-trained TTS

**Usual approach:** 6 of the 7 earlier text-and-video synthesizers with source text train or jointly fine-tune their speech generator end to end; 4 take lip-reader text (LipVoicer, Hegde et al., AlignDiT, LipSody [[7]](#ref-7)); DiFlowDubber adapts a partly frozen pre-trained TTS from a script; 9 dubbing systems known only by name start from a script (Appendix).

**State of the art:** LipVoicer (2024) leads the matched LRS3 comparison at 21.4% in its own Table 4 (20.62% re-scored by SLD-L2S, 2026); AlignDiT (2025) reports 19.513% under the different conditions above (Table 6 of [[4]](#ref-4)).

DiFlowDubber's Synchronizer replaces the duration predictor of a pre-trained TTS, converts lip-phoneme attention into durations by monotonic alignment search and freezes parts of the TTS (Secs. 1, 3.4.2, 3.4.3); it speaks a given transcript (Sec. 3.2) and is not cited. VSpeechLM [[8]](#ref-8) froze its decoder and adapted only the aligner, at 829% WER against 12.5% jointly trained (Table 3); the same group's cascade ran a TTS on lip-to-text output without timing (LRS2 LSE-D 19.012, Table 3 of [[9]](#ref-9)). LipAdapter's addition is lip-reader text in place of the script; its frozen route works with two backbones (Table 6). Verdict: standard. The frozen variant, "comparable to end-to-end training" (Sec. 4.4), is 2.4 points, 11% relative, above the fine-tuned 21.2% (Table 5)<!--calc-->.

### M12 Evaluation: one WER column, several sources

**Usual approach:** All 5 earlier LRS3 lip-to-speech studies with source text that tabulate baseline WER score every row with one named recognizer (Appendix); LipVoicer flagged "variability in the choice of the ASRs" across papers (Sec. 5 of [[2]](#ref-2)).

**State of the art:** SLD-L2S (2026) re-scores LipVoicer at 20.62% LRS3 WER with AUTO-AVSR on one recognizer for all rows.

The authors write that for V2SFlow, DiffV2S and Intelligible L2S "we directly use the generated samples available in the V2SFlow GitHub repository" and that LipVoicer and Accurate L2S were run on the 1321-sample test set (Sec. 4.1), with Whisper-Large as scorer (Sec. 4.5). Yet the WER, STOI-Net and DNSMOS of LipVoicer (21.4%, 0.92, 3.11), VCA-GAN and Multitask L2S equal LipVoicer's Table 4; the WER alone of Intelligible L2S (29.8%), DiffV2S (39.2%) and V2SFlow (28.5%) equals V2SFlow's Table I [[10]](#ref-10), scored on SVTS's unseen-speaker split (Sec. III-A); and the Accurate L2S LSE-C and LSE-D (7.886, 6.850) equal Hegde et al.'s Table 1, while its 23.1% WER has no source there. These identities contradict the stated re-evaluation<!--calc-->. Only the MultiVSR test (34.44% against 35.95%, Table 1; 500 samples, Sec. 3) compares under one stated protocol, without run spread. Verdict: behind, against the best comparable work, LipVoicer.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 overt speech video (30 h) | Recorded speech video | – | standard |
| M02 Training-only supervision | Paired-audio speech-unit targets | Paired-audio targets | – | standard |
| M03 Training and adaptation | Aligner on 30 h; other parts pre-trained | Full LRS3 training | – | standard |
| M04 Use-time action | Overt speech, audio removed | Silent or overt video | – | standard |
| M05 Sensors | Lip video, VTP lip features | Camera video | – | standard |
| M06 Processing and decoding | Lip-reader phonemes timed by lip alignment into pre-trained ZMM-TTS | Generator trained or jointly fine-tuned for the task (6) | [[2]](#ref-2): LRS3 WER 21.4% (own scorer); 20.62% re-scored [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Unnamed lip reader's text | Video only, no lip-reader text | – | standard |
| M08 Output | Waveform via ZMM-TTS Vec2Wav | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts and test splits | Corpus references | – | standard |
| M12 Evaluation | Whisper-Large WER beside other papers' scores; LSE, MOS | One named recognizer scores every row (5) | – | behind |
| M13 Device and cost | 6 s per 5 s of audio, one GPU | Offline, cost rarely reported | – | standard |

## Where the claims outrun the evidence

- "15× less training data" (Abstract; 30 h against 430 h, Sec. 1) excludes the lip reader, VTP extractor (Sec. 2), XPhoneBERT and ZMM-TTS, all trained on other data.
- The lip reader is not named and its LRS3 WER not given (Fig. 2 caption, Secs. 2-4). In LipVoicer, WER falls from 21.4% with a 19.1%-WER lip reader to 5.4% with ground-truth text (Table 7 of [[2]](#ref-2)), so the lip reader alone can decide a 0.2-point lead.
- "Stable zero-shot multilingual transfer" (Sec. 4.3) is French WER 62.09% when the transcription module errs on 23.6% and the scoring ASR on 25.72% of ground-truth audio (Table 7), against LipVoicer at 108.4% (Table 3). The authors call this WER conservative (Sec. 4.5).
- Sync: LSE-C 6.165 trails V2SFlow's 7.752 (Table 1).

## What the field needs next

- M12: all LRS3 baselines re-scored from released samples with one recognizer on one split.
- M07: LipAdapter, LipVoicer and Hegde et al. on one lip reader and on ground-truth text.
- M06: the frozen-TTS aligner against DiFlowDubber on a scripted dubbing benchmark, over several seeds.

## Questions for the authors

- Which lip reader produced the transcripts, and what is its LRS3 WER?
- Where does the speaker embedding fed to ZMM-TTS (Fig. 2) come from: reference audio of the same speaker, or video?
- Why do the baseline rows of Table 1 equal the values of earlier papers, and on which split were the V2SFlow repository samples generated?

## Appendix: literature search

**M06 pretrained-tts-adaptation-for-video-to-speech.** Inclusion rule: studies that synthesize a speech waveform from lip or face video together with text (a given script or lip-reader text), from the text-and-video-to-speech topic table plus systems that the read priors cite, labelled per study for a pre-trained speech generator kept frozen or adapted, durations from lip-text alignment, and lip-reader text; video-only synthesizers, talking heads, recognition and cascades without video timing are excluded; versions once. Counts: 7,345 unique studies slot-filled for M06, 9 unique studies by pattern match for text-and-video synthesis. Dated against 27 Sep 2026 (±6 months): 16 prior, 7 with source text (LipVoicer, Hegde et al. 2023, AlignDiT, VSpeechLM, FunCineForge, LipSody, DiFlowDubber, arXiv v1 15 Mar 2026) and 9 dubbing or voice-over systems known by name, all script-based (Neural Dubber, VisualTTS, HPMDubbing, DSU-AVO, StyleDubber, Speaker2Dubber, ProDubber, EmoDubber, VoiceCraft-Dub); 1 [concurrent] (Watch Your Speech [[11]](#ref-11)). Usual design: speech generator trained or jointly fine-tuned end to end, 6 of 7 (confirmed); partly frozen pre-trained TTS with lip-phoneme durations from a script 1 of 7 (DiFlowDubber); lip-reader text 4 of 7; pre-trained TTS driven by lip-reader text 0 of 7. Keyword scan of the 205-candidate video-to-speech population (main text; frozen, kept fixed, off-the-shelf or pre-trained next to TTS, decoder, vocoder or speech generator): 18 unique matches, each decided; besides the target only VSpeechLM and DiFlowDubber adapt a pre-trained generator. Known-item recall 1.0 (2 of 2). Cited by the target and excluded as video-only: V2SFlow, DiffV2S, Intelligible L2S, VCA-GAN, Multitask L2S. Read: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[9]](#ref-9), [[2]](#ref-2) (prior), [[3]](#ref-3) (state of the art), the target.

**M12 text-and-video-to-speech-evaluation.** Inclusion rule: prior lip-to-speech studies with source text that report LRS3 WER for their own system and for baselines in one table, classified by whether one named recognizer scores every row; studies without a speech WER column or on other benchmarks only are excluded. Counts: 9 unique studies by pattern match in the topic table; for this rule 5 included (LipVoicer, V2SFlow, AlignDiT, LipSody, SLD-L2S); Hegde et al. 2023 excluded (no speech WER column); VSpeechLM, FunCineForge and DiFlowDubber excluded (other benchmarks). Usual design: one named recognizer for every row, 5 of 5 (confirmed). Read: [[2]](#ref-2), [[10]](#ref-10), [[3]](#ref-3), [[7]](#ref-7), [[4]](#ref-4) (prior), the target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ghosh, S., Jawahar, C. V., Namboodiri, V. “LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech.” *Proc. Interspeech 2026*, 2026, 3548-3552. doi:[10.21437/Interspeech.2026-518](https://doi.org/10.21437/Interspeech.2026-518). Target. ISCA archive, published 27 Sep 2026. [wiki: isca-ghosh26b-lipadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b-lipadapt/article.md) [wiki: isca-ghosh26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b_interspeech/article.md)
2. <a id="ref-2"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Prior; lip-reader text through classifier guidance; one ASR scores all rows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
3. <a id="ref-3"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). Prior; re-scores LipVoicer with AUTO-AVSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md)
4. <a id="ref-4"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM '25)*, 2025, 10758-10767. arXiv:[2504.20629](https://arxiv.org/abs/2504.20629). Prior; lip-reader text at inference, synthesizer trained for the task; not cited by the target.
5. <a id="ref-5"></a>Nguyen, N., Tran, T. V. T., Choi, J., Huynh-Nguyen, H., Hy, T., Nguyen, V. “DiFlowDubber: Discrete Flow Matching for Automated Video Dubbing via Cross-Modal Alignment and Synchronization.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.14267](https://doi.org/10.48550/arXiv.2603.14267). arXiv:[2603.14267](https://arxiv.org/abs/2603.14267). Prior (arXiv v1, 15 Mar 2026, 6 months 12 days before the target); pre-trained TTS adapted for scripted dubbing with MAS durations; not cited by the target. [wiki: arxiv-2603.14267](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14267/article.md)
6. <a id="ref-6"></a>Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. “Towards Accurate Lip-to-Speech Synthesis in-the-Wild.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 5523-5531. doi:[10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787). arXiv:[2403.01087](https://arxiv.org/abs/2403.01087). Prior, same group; lip-reader text into a visual TTS trained for the task. [wiki: arxiv-2403.01087](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01087/article.md)
7. <a id="ref-7"></a>Lee, J., Oh, Y., Lee, K. “LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency.” *arXiv preprint (accepted to ICASSP 2026)*, 2026. doi:[10.48550/arXiv.2602.01908](https://doi.org/10.48550/arXiv.2602.01908). arXiv:[2602.01908](https://arxiv.org/abs/2602.01908). Prior; lip-reader text through classifier guidance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsody-lip-to-speech-synthesis-with-enhanced-prosody-consistency) [wiki: arxiv-2602.01908](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01908/article.md)
8. <a id="ref-8"></a>Wang, Y., Cheng, X., Wu, Y., Wang, X., Tian, J., Song, R. “VSpeechLM: A Visual Speech Language Model for Visual Text-to-Speech Task.” *ACM Multimedia Asia (MMAsia '25)*, 2025. doi:[10.1145/3743093.3771012](https://doi.org/10.1145/3743093.3771012). arXiv:[2511.22229](https://arxiv.org/abs/2511.22229). Prior; frozen-decoder ablation with only the aligner adapted; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vspeechlm-a-visual-speech-language-model-for-visual-text-to-speech-task) [wiki: arxiv-2511.22229](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.22229/article.md)
9. <a id="ref-9"></a>Hegde, S. B., Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild.” *Proceedings of the 30th ACM International Conference on Multimedia (MM '22)*, 2022, 6250-6258. doi:[10.1145/3503161.3548081](https://doi.org/10.1145/3503161.3548081). arXiv:[2209.00642](https://arxiv.org/abs/2209.00642). Prior, same group; lip-to-text plus TTS cascade baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild) [wiki: arxiv-2209.00642](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.00642/article.md)
10. <a id="ref-10"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Prior; source of three WER rows in the target's Table 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
11. <a id="ref-11"></a>Lee, G., Oh, Y., Han, Y. “Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.01012](https://doi.org/10.48550/arXiv.2610.01012). arXiv:[2610.01012](https://arxiv.org/abs/2610.01012). Concurrent; lip-reader text as learned input, Auto-AVSR scorer. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-your-speech-text-aware-video-to-speech-synthesis-with-textual-conditioning) [wiki: arxiv-2610.01012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012/article.md) [wiki: arxiv-2610.01012-wys](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012-wys/article.md)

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
- [`components/M06/pretrained-tts-adaptation-for-video-to-speech.csv`](../../components/M06/pretrained-tts-adaptation-for-video-to-speech.csv): M06 topic "pretrained-tts-adaptation-for-video-to-speech", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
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
