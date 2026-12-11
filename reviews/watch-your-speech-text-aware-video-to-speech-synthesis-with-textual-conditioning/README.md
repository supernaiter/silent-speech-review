# Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning

Lee, G., Oh, Y., Han, Y. · arXiv preprint · 2026 · [arXiv:2610.01012](https://arxiv.org/abs/2610.01012)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2, LRS3 overt speech video | Recorded speech video |  | ● Standard (Benchmark corpora.) |
| M02 Teacher signal | Paired-audio mel targets | Paired-audio targets |  | ● Standard (Lip-reader text in training doubles WER (Table 7(b)).) |
| M03 Train / calibrate | Runs and seeds not stated | Training records |  | ● Standard (Checkpoint selection not stated.) |
| M04 Use-time act | Overt speech, audio removed | Silent or overt |  | ● Standard (Benchmark setting.) |
| M05 Sensing | Mouth video plus a face frame | Camera video |  | ● Standard (Face frame raises speaker similarity (Table 4).) |
| M06 Decoding | Text-video attention fusion, conditional flow matching | Attention alignment of text and video | 6 of 6 | ● Standard (AlignDiT already paired this attention with flow matching.) |
| M07 Runtime aids | Lip-reader text as learned input, no classifier | Video only, no lip-reader text | 154 of 158 | ● Standard (AlignDiT (2025) and Hegde et al. (2023) did the same; WER trails LipVoicer.) |
| M08 Output | 16 kHz waveform via HiFi-GAN | Waveform |  | ● Standard (Standard vocoder.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts and splits | Corpus references |  | ● Standard (Test items and speaker overlap not stated.) |
| M12 Evaluation | WER, LSE-C/D, STOI-Net, DNSMOS, MOS | ASR WER plus lip-sync scores plus listener test |  | ● Standard (WER scorer and lip reader both from Auto-AVSR.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (Real-time use not tested.) |

</details>

## Verdict

In October 2026, WYS [[1]](#ref-1) was level with the best video-to-speech systems in its own Table 1, not ahead: on LRS3 its word error rate of 23.73% trails LipVoicer's 22.24% [[2]](#ref-2) and its LSE-C of 7.01 trails the 7.10 of Faces-to-Voices [[3]](#ref-3), while it leads LRS2 synchronization (LSE-C 7.50 against 7.19 for V2SFlow-V); no later study changes this. It changes two components: lip-reader text as a learned input trained with ground-truth text, without a guiding classifier (M07), and a text-video attention fusion feeding a flow-matching decoder (M06). Both are standard: AlignDiT [[4]](#ref-4), a plain baseline in WYS, trained a flow-matching synthesizer on ground-truth transcripts with classifier-free guidance and video queries over text, and fed it Auto-AVSR lip-reader text in 2025; Hegde et al. [[5]](#ref-5), uncited, did so in 2023. The abstract's synchronization "state-of-the-art" holds on LRS2 for both measures and on LRS3 only for LSE-D. The strongest confound is the scorer: the lip reader that writes the input text and the ASR that grades the output both come from Auto-AVSR (Secs. 3.1, 4.3).

## Against the field, component by component

### M07 Lexicon and LM: lip-reader text as a learned condition

**Usual approach:** 154 of 158 earlier video-to-speech studies synthesize from video alone (Appendix). Of the four that use lip-reader text at use time, LipVoicer [[2]](#ref-2) and LipSody [[6]](#ref-6) steer a diffusion sampler with an ASR classifier; Hegde et al. [[5]](#ref-5) and AlignDiT [[4]](#ref-4) feed the text in as an input.

**State of the art:** As of 2026, LipVoicer remains the most intelligible system in WYS's Table 1 (LRS3 WER 22.24%, LRS2 18.90%, against 23.73% and 20.13%); SLD-L2S [[7]](#ref-7) re-scores it with Auto-AVSR at 20.62% on LRS3, a spread between re-scorings (1.62 points) larger than WYS's gap (1.49 points)<!--calc-->. AlignDiT reports 19.51% against LipVoicer's 21.16% on LRS3 with Whisper-large-v3 and same-speaker reference speech (Table 6, Secs. 4.1-4.2), not WYS's condition.

Conditioning "without relying on external classifier guidance" (Sec. 1) is new against LipVoicer, not against AlignDiT, which adopted "the same lip reading model" as LipVoicer for this task (Sec. 5.4). WYS lists AlignDiT as a "Diffusion transformer based model" (Sec. 4.3). LipSody, sharing an author with WYS, is not compared.

WYS adds evidence on where the words come from: lip-reader text in training doubles LRS2 WER (40.86% against 20.13%, Table 7(b)); ground-truth text at inference halves it (9.98%, Table 7(a)). Output WER exceeds the lip reader's benchmark WER on LRS2 (20.13% against 14.60%) and LRS3 (23.73% against 19.10%, Table S3), a gap the paper does not discuss; the authors name only reliance on lip-reading accuracy as a limitation (Conclusion). Its strongest result beats cascades fed the same text: 20.13% against 29.43% (CosyVoice) and 31.40% (XTTS-V2) (Table 7(c)). Verdict: standard.

### M06 Processing and decoding: text-video attention with flow matching

**Usual approach:** The six earlier systems in this topic table (Appendix) align text and video by attention, video queries over text in Hegde et al. and AlignDiT, and decode with a non-autoregressive, diffusion or flow model; AlignDiT already pairs that attention with flow matching and classifier-free guidance [[4]](#ref-4).

**State of the art:** On LRS3, LipVoicer (2024) leads WER (22.24% against 23.73%) and Faces-to-Voices (2025) leads LSE-C (7.10 against 7.01) in WYS's Table 1.

The LRS2 fusion ablation (Table 3) gives 50.65% WER for raw concatenation, 21.06% for video-query-to-text cross-attention alone and 20.13% for the full fusion, so the prior direction carries about 97% of the gain and the new parts add 0.93 points<!--calc-->, with no seeds or repeated runs reported (Sec. 4.2). Concatenation has the highest LSE-C (7.63 against 7.50), so the fusion does not carry the sync lead. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3 overt speech video | Recorded speech video | – | standard |
| M02 Training-only supervision | Paired-audio mel targets | Paired-audio targets | – | standard |
| M03 Training and adaptation | Runs and seeds not stated | Training records | – | standard |
| M04 Use-time action | Overt speech, audio removed | Silent or overt | – | standard |
| M05 Sensors | Mouth video plus a face frame | Camera video | – | standard |
| M06 Processing and decoding | Text-video attention fusion, conditional flow matching | Attention alignment, non-autoregressive, diffusion or flow decoder (6) | [[2]](#ref-2): LRS3 WER 22.24%; [[3]](#ref-3): LSE-C 7.10 | standard |
| M07 Lexicon and LM | Lip-reader text as learned input, no classifier | Video only, no lip-reader text (154) | [[2]](#ref-2): LRS3 WER 22.24% (Auto-AVSR scorer) | standard |
| M08 Output | 16 kHz waveform via HiFi-GAN | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts and splits | Corpus references | – | standard |
| M12 Evaluation | WER, LSE-C/D, STOI-Net, DNSMOS, MOS | ASR WER plus lip-sync scores plus listener test | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- Synchronization "state-of-the-art" (Abstract): Faces-to-Voices has the higher LRS3 LSE-C in Table 1. On LRS2, WYS beats ground-truth audio (LSE-C 7.50 against 6.98), where the measure no longer tracks fidelity. Hegde et al. report LSE-C 8.083 on LRS2 and 7.886 on LRS3 with another implementation (Tables 1, 3, [[5]](#ref-5)); WYS names no SyncNet checkpoint (Sec. 4.3).
- The AlignDiT row (29.67% LRS3 WER, Table 1) is far from AlignDiT's own 19.51% (other scorer and reference condition); whether it received lip-reader text is not stated.
- "Text-guided models significantly outperform text-free baselines" (Sec. 5.3) is scored by an ASR from the same Auto-AVSR work as the lip reader (Secs. 3.1, 4.3); no second recognizer is used.
- "Significantly outperforms all baseline methods across every perceptual criterion" (Sec. 5.1): no test is named, ten samples per dataset were rated (Sec. 4.3), and the 95% intervals overlap V2SFlow-V on LRS2 quality (3.92±0.19 against 3.73±0.19) (Table 2).

## What the field needs next

- M07: one lip reader and test list feeding classifier guidance, a learned text input and a cascade.
- M12: WER from a recognizer independent of the lip reader.
- M06: the Table 3 ablation over seeds, to test whether the 0.93-point gain exceeds run spread<!--calc-->.

## Questions for the authors

- Why is AlignDiT described only as a diffusion transformer, and was it given lip-reader text in Table 1? Why is Hegde et al. (ACM MM 2023) not cited?
- Which test items and train-test speaker overlap underlie Tables 1 to 8 (Sec. 4.1 gives corpus totals only)?
- Which seeds, runs, validation data, ASR and SyncNet checkpoints produced the scores?

## Appendix: literature search

**M07 lip-reader-text-guidance-for-video-to-speech.** Inclusion rule: the 165-study video-to-speech population of this topic table, classified by whether text predicted from the video by a lip reader is used at inference to condition or guide speech synthesis; text used only as a training loss or as an evaluation reference does not count; versions once. Counts: 119 unique studies slot-filled, 165 unique studies by pattern match, plus AlignDiT, which the target cites and the pattern missed. Dated against the target (first public 2026-10; prior before 2026-04): 158 prior, 6 [concurrent], 2 date unresolved (candidates with an empty index year resolved from their first page). Keyword matches over the main text (a sentence naming a lip reader, lip-to-text or VSR model together with text or transcripts and the words predicted, noisy, estimated, pseudo, inferred or recognized): 16 unique studies, each given an include or exclude decision; included prior designs: LipVoicer (2023-06, classifier guidance), Hegde et al. (2023-10, learned input), AlignDiT (2025-04, learned input, added from the target's references), LipSody (2026-02, classifier guidance); [concurrent]: LipAdapter [[8]](#ref-8). Usual design: video only, no lip-reader text at use time, 154 of 158 prior studies (pattern match, upper bound). Known-item recall of the topic table's own pattern: 1.0; of the keyword rule above: 3 of 4 (LipAdapter missed and added). Read: [[4]](#ref-4) (prior), [[5]](#ref-5) (prior), [[6]](#ref-6) (prior), [[7]](#ref-7) (LipVoicer re-score), [[2]](#ref-2) (prior), the target.

**M06 text-and-video-to-speech-decoder.** Inclusion rule: studies that synthesize a speech waveform from talking-face or lip video together with text, either a given script or text predicted by a lip reader; plain video-to-speech with no text conditioning, talking-head generation and recognition are excluded. Counts: 9 unique studies by pattern match, 7 included after merging versions, plus AlignDiT from the target's references; 6 prior to the target, 1 [concurrent], plus the target. Four dubbing systems named by the topic keywords (Neural Dubber, HPMDubbing, StyleDubber, EmoDubber) are counted as prior with no source text in the collection. Usual design: attention alignment of text and video feeding a non-autoregressive, diffusion or flow decoder, 6 of 6 prior studies with source text (pattern match); 3 of the 6 use lip-reader text rather than a script. Read: [[4]](#ref-4) (prior, audio-video queries over text, flow matching), [[5]](#ref-5) (prior, video-query-to-text attention).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, G., Oh, Y., Han, Y. “Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.01012](https://doi.org/10.48550/arXiv.2610.01012). arXiv:[2610.01012](https://arxiv.org/abs/2610.01012). Target. arXiv v1, 1 Oct 2026. [wiki: arxiv-2610.01012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012/article.md) [wiki: arxiv-2610.01012-wys](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012-wys/article.md)
2. <a id="ref-2"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Prior; lip-reader text through classifier guidance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
3. <a id="ref-3"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Prior; baseline FTV in the target's Table 1. [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md)
4. <a id="ref-4"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM '25)*, 2025, 10758-10767. arXiv:[2504.20629](https://arxiv.org/abs/2504.20629). Prior; ground-truth transcripts in training, Auto-AVSR lip-reader text for video-to-speech, flow matching with classifier-free guidance; cited by the target as a baseline.
5. <a id="ref-5"></a>Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. “Towards Accurate Lip-to-Speech Synthesis in-the-Wild.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023. doi:[10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787). arXiv:[2403.01087](https://arxiv.org/abs/2403.01087). Prior; lip-reader text and lip features condition a visual TTS, video queries attend over text; not cited by the target. [wiki: arxiv-2403.01087](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01087/article.md)
6. <a id="ref-6"></a>Lee, J., Oh, Y., Lee, K. “LipSody: Lip-to-Speech Synthesis with Enhanced Prosody Consistency.” *arXiv preprint (accepted to ICASSP 2026)*, 2026. doi:[10.48550/arXiv.2602.01908](https://doi.org/10.48550/arXiv.2602.01908). arXiv:[2602.01908](https://arxiv.org/abs/2602.01908). Prior; same-group work keeping classifier guidance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsody-lip-to-speech-synthesis-with-enhanced-prosody-consistency) [wiki: arxiv-2602.01908](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01908/article.md)
7. <a id="ref-7"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). Prior; re-scores LipVoicer with AUTO-AVSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md)
8. <a id="ref-8"></a>Ghosh, S., Jawahar, C. V., Namboodiri, V. “LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-518](https://doi.org/10.21437/Interspeech.2026-518). Concurrent; predicted text aligned to video into a frozen TTS. [concurrent] [wiki: isca-ghosh26b-lipadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b-lipadapt/article.md) [wiki: isca-ghosh26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b_interspeech/article.md)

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
- [`components/M06/text-and-video-to-speech-decoder.csv`](../../components/M06/text-and-video-to-speech-decoder.csv): M06 topic "text-and-video-to-speech-decoder", every candidate paper with its decision (7345 slot-filled, 9 pattern match, usual design in 5, 4 read in full)
- [`components/M07/lip-reader-text-guidance-for-video-to-speech.csv`](../../components/M07/lip-reader-text-guidance-for-video-to-speech.csv): M07 topic "lip-reader-text-guidance-for-video-to-speech", every candidate paper with its decision (119 slot-filled, 165 pattern match, usual design in 150, 7 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
