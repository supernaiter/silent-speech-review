# From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech

Kim, J.-H., Choi, J., Kim, J., Jung, C., Chung, J. S. · CVPR 2025 · [doi:10.1109/CVPR52734.2025.01480](https://doi.org/10.1109/CVPR52734.2025.01480) · [arXiv:2503.16956](https://arxiv.org/abs/2503.16956)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3 recordings, overt speech | Recorded speech video |  | ● Standard (No new action.) |
| M02 Teacher signal | HuBERT units, HuBERT timbre vector, pitch and energy | Mel-spectrogram target |  | ● Standard (Let There Be Sound targets plus a timbre vector.) |
| M03 Train / calibrate | Supervised training on LRS3; guidance scale chosen on validation; no seeds | Supervised paired training |  | ● Standard (No adaptation.) |
| M04 Use-time act | Silent face video | Silent or muted face video |  | ● Standard (Offline clips; 10 sampling steps.) |
| M05 Sensing | Lip, face-identity and facial-expression streams, staged | Mouth or lip crop |  | ● Standard (Expression stream new; gain small and shown once.) |
| M06 Decoding | Flow-matching U-Net decoder with guidance | Adversarial training |  | ▲ Ahead (Ahead by design; system-level lead over DiffV2S not decoder-specific.) |
| M07 Runtime aids | None (no lexicon or language model) | None for video-to-speech |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Neural vocoder waveform | Neural vocoder |  | ● Standard (Vocoder checkpoint not stated.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 and LRS2 audio, transcripts | Corpus audio and transcripts |  | ● Standard (LRS2 speaker overlap with LRS3 training not stated.) |
| M12 Evaluation | Listener MOS, UTMOS, DNSMOS, Whisper WER, speaker similarity; no seeds | Listener test |  | ● Standard (Lip-reader-guided systems left out of the comparison.) |
| M13 Hardware & limits | Offline research prototype | Offline prototype |  | – Not applicable (No device.) |

</details>

## Verdict

At release (March 2025) From Faces to Voices [[1]](#ref-1) gave the most natural speech yet on the speaker-disjoint LRS3 split with the voice from video, UTMOS 4.031 against 3.058 for DiffV2S [[2]](#ref-2) (listeners 4.49 against 2.97), though its 30.45% WER trailed Intelligible's 29.60% with reference audio [[3]](#ref-3); today its UTMOS stays above HiCoDiT [later] (3.84) [[4]](#ref-4) and V2SFlow-V [concurrent] (3.780) [[5]](#ref-5), but HiCoDiT has lower WER (29.41% against 30.37%), and SLD-L2S [later] reports 4.2096 with reference audio [[6]](#ref-6). The flow-matching decoder (M06) is ahead by design: none of 38 earlier video-to-speech systems names flow matching (Appendix), though the system-level lead over DiffV2S does not isolate the decoder. The visual encoder (M05) is standard: identity-to-voice predates it [[7]](#ref-7), and the expression stream, absent from the 38 earlier systems (Appendix), moves pitch error by 2.8% in one run<!--calc-->. "Comparable to real utterances" holds for naturalness only (intelligibility MOS 4.01 against 4.84), and the WER comparison omits the cited, lip-reader-guided LipVoicer.

## Against the field, component by component

### M06 Decoder: conditional flow matching with guidance

**Usual approach:** Of 38 video-to-speech systems public before September 2024, 23 name adversarial training, 6 a normalizing flow (the post-net of [[8]](#ref-8) among them), 3 diffusion, among them [[2]](#ref-2) and [[7]](#ref-7) and 1 classifier-free guidance [[7]](#ref-7); none names flow matching (Appendix).

**State of the art:** The target itself (2025), UTMOS 4.031 with LRS3 training and the voice from video; HiCoDiT (2026) [later], trained on VoxCeleb2, reaches 3.84 [[4]](#ref-4); SLD-L2S (2026) [later] reports 4.2096 with a reference-audio speaker embedding on the official partition [[6]](#ref-6).

DiffV2S shares the AV-HuBERT Large features and unseen-speaker split [[2]](#ref-2). The lead over DiffV2S is 0.973 UTMOS on LRS3 and 0.976 on unseen LRS2, and listeners agree (4.49±0.11 against 2.97±0.17, Table 1)<!--calc-->. Removing the whole hierarchy still leaves 3.737 (Table 4), 0.679 above DiffV2S, but that variant keeps the face cues, targets and guidance, so the residual is not the decoder alone<!--calc-->. No ablation here swaps the decoder under a fixed encoder (Table 4); in V2SFlow [concurrent], replacing rectified flow with DDIM under one encoder costs only 0.184 UTMOS (3.596 against 3.780) and 0.4 WER points [[5]](#ref-5), so the sampler explains a small part of the lead<!--calc-->. ReVISE does not infer the speaker [[9]](#ref-9), so it is no matched prior. Verdict: ahead, by design (Appendix).

### M05 Visual encoder: lip, face-identity and expression streams

**Usual approach:** 27 of the 38 earlier systems name a mouth or lip crop, 13 a face-identity cue for the voice and 0 a facial-expression stream (Appendix). Face images already set the voice in [[7]](#ref-7), [[10]](#ref-10) and [[11]](#ref-11).

**State of the art:** No matched comparison of expression streams exists; ImaginTalk (2025) [concurrent] and HiCoDiT (2026) [later] also use a facial-expression recognizer [[12]](#ref-12), [[4]](#ref-4).

The new cues carry little: without the expression stream pitch error rises from 39.013 to 40.115; without face identity it rises to 40.751 and GE2E similarity falls from 0.650 to 0.640 (Table 4), one run each on LRS3<!--calc-->. Staging matters more: without it WER rises to 33.64%. A new design shown once with a 2.8% effect is not enough to credit<!--calc-->. Verdict: standard.

### M02 Training targets: units, timbre, pitch and energy

**Usual approach:** 27 of the 38 earlier systems name a mel-spectrogram target; 5 name units, pitch and a speaker embedding together, among them Let There Be Sound [[8]](#ref-8) (Appendix).

**State of the art:** V2SFlow-V (2024) [concurrent], voice from video, 28.5% LRS3 WER with its own recognizer [[5]](#ref-5); HiCoDiT (2026) [later] 29.41%, trained on VoxCeleb2 [[4]](#ref-4). Intelligible (29.60%) uses reference audio [[3]](#ref-3).

The targets are LTBS's plus a HuBERT timbre vector. Removing the prosody stage raises WER to 35.03% (Table 4); V2SFlow removed only the pitch input and kept WER at 28.5%; the ablations differ, so the cost of prosody modelling is unresolved. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 recordings, overt speech | Recorded speech video | – | standard |
| M02 Training-only supervision | HuBERT units, HuBERT timbre vector, pitch and energy | Mel-spectrogram target | 28.5% LRS3 WER, voice from video, V2SFlow-V [[5]](#ref-5) | standard |
| M03 Training and adaptation | Supervised training on LRS3; guidance scale chosen on validation; no seeds | Supervised paired training | – | standard |
| M04 Use-time action | Silent face video | Silent or muted face video | – | standard |
| M05 Sensors | Lip, face-identity and facial-expression streams, staged | Mouth or lip crop | – | standard |
| M06 Processing and decoding | Flow-matching U-Net decoder with guidance | Adversarial training | UTMOS 4.031, LRS3 speaker-disjoint split, voice from video, 10 steps [[1]](#ref-1) | ahead |
| M07 Lexicon and LM | None (no lexicon or language model) | None for video-to-speech | – | not applicable |
| M08 Output | Neural vocoder waveform | Neural vocoder | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 audio, transcripts | Corpus audio and transcripts | – | standard |
| M12 Evaluation | Listener MOS, UTMOS, DNSMOS, Whisper WER, speaker similarity; no seeds | Listener test | – | standard |
| M13 Device and cost | Offline research prototype | Offline prototype | – | not applicable |

## Where the claims outrun the evidence

- "Comparable to real utterances" (Abstract): naturalness MOS 4.49 against 4.54, but intelligibility 4.01 against 4.84 and WER 30.45% against 2.29% (Tables 1-2)<!--calc-->. The authors attribute UTMOS above ground truth to noisy recordings (§5.2).
- "Outperforming existing methods by a significant margin" (Abstract): true for listener MOS and UTMOS, not for LRS3 WER (30.45% against Intelligible's 29.60% with reference audio) and by 0.16 points on LRS2 (39.37% against 39.53%)<!--calc-->. LipVoicer, cited (§1-2) but not compared, reported 21.4% LRS3 WER with lip-reader text and its own recognizer [[7]](#ref-7); under one AUTO-AVSR scorer it reaches 20.62% against 27.73% for Intelligible [[6]](#ref-6).
- No objective metric has intervals or repeated runs (Tables 2-4), so the small ablation steps cannot be ranked. To its credit, the guidance scale was chosen on validation data (§5.5).

## What the field needs next

- M06: diffusion and flow matching under one fixed encoder and recognizer, with repeated runs.
- M05: the expression stream tested on emotional speech, with F0 correlation.

## Questions for the authors

- How many test utterances and speakers enter Tables 2-3, and do LRS2 test speakers appear in LRS3 training?
- Why are LipVoicer and V2SFlow absent from Tables 1-3?

## Appendix: literature search

Target first public 2025-03 (arXiv v1, 21 March 2025; CVPR 2025; the open-access version has the same Tables 1-5); prior means first public before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after 2025-09; month from the arXiv id or earliest version; versions merged by real title. One population for all topics: 189 candidate entries of the video-to-speech topic tables (keyword matches 165 unique studies), each decided: 80 included and merged into 54 video-to-speech systems (38 prior, the target, 9 [concurrent], 6 [later]); 109 excluded (face or lip motion generation, audio input at test, other sensors, other tasks, recognition applications, datasets, reviews). The target cites 19 video-to-speech systems: 16 are in the population (known-item recall 1.0 in every topic below); the variational-autoencoder system of Yadav et al. (ICASSP 2021), GlowLTS (AAAI 2022) and Uni-Dubbing (ACL 2024) have no source text and are prior, unclassified, so 41 prior systems of which 38 are classified<!--calc-->. Priors sharing authors with the target: [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3); [concurrent] [[5]](#ref-5). Design counts are keyword matches in the main text, mentions included (upper bounds).

- M06, video-to-speech-flow-matching-decoder. Inclusion rule: the 54 systems classified by how the decoder models the one-to-many mapping (flow matching or rectified flow, normalizing flow, diffusion, adversarial discriminator, classifier-free guidance). Counts: slot-filled 7,345; keyword matches 165 unique studies. Prior (38 classified): adversarial training 23, normalizing flow 6, diffusion 3, classifier-free guidance 1, flow matching 0. Whole-collection search for flow matching or rectified flow with video-to-speech terms: earliest match V2SFlow (2024-11), [concurrent]. Known-item recall 1.0 (16 of 16). Read: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6).
- M05, video-to-speech-visual-input-stream. Inclusion rule: the same 54 systems classified by the visual streams named (mouth or lip crop, full face, face-identity cue for the voice, facial-expression stream). Counts: slot-filled 7,329; keyword matches 165 unique studies. Prior (38 classified): mouth or lip crop 27, face-identity cue 13, full face 12, facial-expression stream 4 keyword matches of which 0 a stream used by the system (three cite emotion recognition to justify an MFCC loss, one names facial expressions as future work). Concurrent and later expression streams: [[12]](#ref-12), LipSody, [[4]](#ref-4). Known-item recall 1.0. Read: [[7]](#ref-7), [[10]](#ref-10), [[11]](#ref-11).
- M02, video-to-speech-decomposed-speech-targets. Inclusion rule: the same 54 systems classified by training targets derived from the paired audio (mel-spectrogram, speech units, pitch or F0, speaker embedding). Counts: slot-filled 31; keyword matches 165 unique studies. Prior (38 classified): mel-spectrogram 27, pitch or F0 named 19, speaker embedding named 19, speech units 7, units, pitch and speaker embedding together 5. Known-item recall 1.0. Read: [[8]](#ref-8), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. doi:[10.1109/CVPR52734.2025.01480](https://doi.org/10.1109/CVPR52734.2025.01480). arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Target. arXiv v1 21 Mar 2025; the CVF open-access version has the same Tables 1-5. [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md) [wiki: cvf-kim25-facesvoices](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim25-facesvoices/article.md)
2. <a id="ref-2"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 7778-7787. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). Shares the second author of the target. [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
3. <a id="ref-3"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Shares the second author of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
4. <a id="ref-4"></a>Ye, J., Cong, G., Wang, C., Wen, X., Li, Z., Cao, B., et al. “Hierarchical Codec Diffusion for Video-to-Speech Generation.” *arXiv preprint*, 2026. arXiv:[2604.15923](https://arxiv.org/abs/2604.15923). Trained on VoxCeleb2; lists the target at its 1,000-step values (Table 1). [later] [wiki: arxiv-2604.15923](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.15923/article.md)
5. <a id="ref-5"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Shares the first two authors (in swapped order) with the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
6. <a id="ref-6"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). Official LRS3 partition, AUTO-AVSR WER, reference-audio speaker embedding (Table 1). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
7. <a id="ref-7"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Lip-reader text guidance at inference; cited by the target, not compared. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
8. <a id="ref-8"></a>Kim, J., Kim, J., Chung, J. S. “Let There Be Sound: Reconstructing High Quality Speech from Silent Videos.” *Proc. AAAI Conference on Artificial Intelligence*, 2024, 2759-2767. doi:[10.1609/aaai.v38i3.28055](https://doi.org/10.1609/aaai.v38i3.28055). arXiv:[2308.15256](https://arxiv.org/abs/2308.15256). Three authors shared with the target (LTBS). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos) [wiki: arxiv-2308.15256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.15256/article.md)
9. <a id="ref-9"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18796-18806. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). Proceedings title ends in Speech Regeneration. [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
10. <a id="ref-10"></a>Sheng, Z., Ai, Y., Ling, Z. “Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control.” *arXiv preprint*, 2023. arXiv:[2305.14359](https://arxiv.org/abs/2305.14359). Face image controls the voice. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control) [wiki: arxiv-2305.14359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14359/article.md)
11. <a id="ref-11"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *arXiv preprint*, 2023. arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Face-recognition embedding of the first frame for the voice. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
12. <a id="ref-12"></a>Ye, J., Shan, H. “Shushing! Let's Imagine an Authentic Speech from the Silent Video.” *arXiv preprint*, 2025. arXiv:[2503.14928](https://arxiv.org/abs/2503.14928). ImaginTalk; facial-expression recognizer for emotion and prosody. [concurrent] [wiki: arxiv-2503.14928](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.14928/article.md)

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
- [`components/M02/video-to-speech-decomposed-speech-targets.csv`](../../components/M02/video-to-speech-decomposed-speech-targets.csv): M02 topic "video-to-speech-decomposed-speech-targets", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M05/video-to-speech-visual-input-stream.csv`](../../components/M05/video-to-speech-visual-input-stream.csv): M05 topic "video-to-speech-visual-input-stream", every candidate paper with its decision (7329 slot-filled, 165 pattern match, usual design in 76, 4 read in full)
- [`components/M06/video-to-speech-flow-matching-decoder.csv`](../../components/M06/video-to-speech-flow-matching-decoder.csv): M06 topic "video-to-speech-flow-matching-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
