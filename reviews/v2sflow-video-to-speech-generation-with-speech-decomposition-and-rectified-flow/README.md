# V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow

Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. · ICASSP 2025 · [doi:10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780) · [arXiv:2411.19486](https://arxiv.org/abs/2411.19486)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3 recordings, overt speech | Recorded speech video |  | ● Standard (No new action.) |
| M02 Teacher signal | HuBERT units, pitch tokens, GE2E embedding | Mel-spectrogram target | 27 of 38 | ● Standard (Decomposition predates it; pitch ablation shows no effect.) |
| M03 Train / calibrate | Encoders and decoder trained separately; no seeds | Supervised paired training |  | ● Standard (No adaptation.) |
| M04 Use-time act | Silent face video; optional reference audio | Silent or muted face video |  | ● Standard (Offline clips.) |
| M05 Sensing | Frozen AV-HuBERT Large, 25 fps | Camera video, lip crop |  | ● Standard (Same front end as its baselines.) |
| M06 Decoding | Rectified-flow Transformer with guidance | Adversarial training | 23 of 38 | ▲ Ahead (Naturalness lead over matched baselines on LRS3 and LRS2.) |
| M07 Runtime aids | Speaker embedding from video, or from reference audio | Speaker embedding from audio or video |  | ● Standard (Both variants reported separately.) |
| M08 Output | HiFi-GAN waveform | Neural vocoder |  | ● Standard (No change.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 and LRS2 audio, transcripts | Corpus audio and transcripts |  | ● Standard (LRS2 split not stated.) |
| M12 Evaluation | Listener test, UTMOS, WER, SECS | Listener test | 30 of 38 | ● Standard (Ground-truth comparison overstated.) |
| M13 Hardware & limits | Offline research prototype | Offline prototype |  | – Not applicable (No device.) |

</details>

## Verdict

At release (November 2024) V2SFlow [[1]](#ref-1) gave the most natural speech yet measured on the SVTS unseen-speaker split of LRS3, UTMOS 3.780 against 2.989 for DiffV2S [[2]](#ref-2), with WER level with Intelligible [[3]](#ref-3) (28.5% against 29.8%, Table I); with the speaker also from video, From Faces to Voices [concurrent] now reaches 4.031 [[4]](#ref-4). The decoder (M06) is ahead by result: on its baselines' front end, training data and split it reaches UTMOS 3.534 even without decomposition (Table III), and none of 38 earlier video-to-speech systems names flow matching (Appendix). The decomposition (M02) is standard after Let There Be Sound, by two of the authors, which predicted HuBERT units, pitch and energy from video [[5]](#ref-5); here the pitch stream changes nothing (WER 28.5% with and without it, Table III). "Surpassing the naturalness of ground truth" is, by the authors' own reading, clean output against noisy recordings (§IV-A), and the WER lead over Intelligible is 1.3 points from one run each<!--calc-->.

## Against the field, component by component

### M06 Decoder: rectified-flow Transformer with guidance

**Usual approach:** Of 38 video-to-speech systems first public before May 2024, 23 name adversarial training, 6 a normalizing flow (a post-net in [[5]](#ref-5)), 3 diffusion ([[2]](#ref-2) among them) and 1 classifier-free guidance ([[6]](#ref-6)); none names flow matching (Appendix).

**State of the art:** From Faces to Voices (2025) [concurrent]: UTMOS 4.031 at 10 flow-matching steps on a speaker-disjoint LRS3 split, speaker from video [[4]](#ref-4). SLD-L2S (2026) [later], on the official LRS3 partition with reference audio: 4.2096 against 3.6939 for V2SFlow-A [[7]](#ref-7).

Intelligible, DiffV2S and V2SFlow share the front end (frozen AV-HuBERT Large), training data and split [[3]](#ref-3), [[2]](#ref-2). V2SFlow-V leads DiffV2S on LRS3 (3.780 against 2.989) and on LRS2, unused in training (3.648 against 2.877), and with listeners (4.60±0.10 against 3.28±0.16, Table II). The row without decomposition still scores 3.534 (Table III), so at least 0.545 of the 0.791 gap is the decoder's<!--calc-->. Guidance matters more than the flow: scale 1 gives 3.365 (Table V), and DDIM gives 3.596 (Table IV), so rectified flow itself adds 0.184, one run each<!--calc-->. ReVISE [[8]](#ref-8), cited but absent from Table I, reached 4.13±0.02 against 4.38±0.02 for target audio on LRS3, but it does not reproduce the speaker's voice and used another listener test, so it is no matched prior. Verdict: ahead, by a matched result repeated on LRS2 and by listeners.

### M02 Training targets: content, pitch and speaker

**Usual approach:** Of the 38 earlier systems, 27 name a mel-spectrogram target and 7 speech units (Appendix). Let There Be Sound predicted quantised HuBERT units (cross-entropy), pitch and energy, with a speaker-table embedding [[5]](#ref-5); VCVTS predicted only content units from video, taking speaker and F0 from voice conversion [[9]](#ref-9).

**State of the art:** No later decomposed-target system beats it under this condition: From Faces to Voices (2025) [concurrent] reports 30.45% LRS3 WER against 29.60% for Intelligible [[4]](#ref-4).

The decomposition as a whole helps (without it UTMOS 3.534 and WER 30.4%, Table III), through content and speaker: without content tokens WER reaches 106.4%; without the speaker embedding SECS falls from 0.664 to 0.587. Without pitch tokens WER stays at 28.5%, UTMOS rises to 3.796 and F0 error moves only from 0.251 to 0.255, against the claim of three contributions (§IV-B.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 recordings, overt speech | Recorded speech video | – | standard |
| M02 Training-only supervision | HuBERT units, pitch tokens, GE2E embedding | Mel-spectrogram target (27) | – | standard |
| M03 Training and adaptation | Encoders and decoder trained separately; no seeds | Supervised paired training | – | standard |
| M04 Use-time action | Silent face video; optional reference audio | Silent or muted face video | – | standard |
| M05 Sensors | Frozen AV-HuBERT Large, 25 fps | Camera video, lip crop | – | standard |
| M06 Processing and decoding | Rectified-flow Transformer with guidance | Adversarial training (23) | UTMOS 4.031, LRS3 speaker-disjoint split, speaker from video, 10 steps [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | Speaker embedding from video, or from reference audio | Speaker embedding from audio or video | – | standard |
| M08 Output | HiFi-GAN waveform | Neural vocoder | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 audio, transcripts | Corpus audio and transcripts | – | standard |
| M12 Evaluation | Listener test, UTMOS, WER, SECS | Listener test (30) | – | standard |
| M13 Device and cost | Offline research prototype | Offline prototype | – | not applicable |

## Where the claims outrun the evidence

- "Even surpassing the naturalness of ground truth" (Abstract): the authors attribute it to background noise in the recordings (§IV-A); V2SFlow-A is rated below ground truth (4.38 against 4.42), and the V2SFlow-V margin of 0.18 lies within ± ranges whose meaning the paper does not state (Table II)<!--calc-->.
- "Significantly outperforms" (Abstract) has no significance test or repeated run. On LRS3's official test partition with AUTO-AVSR, the reference-audio V2SFlow-A leads Intelligible by 0.18 WER points (27.55% against 27.73%), lowest in that table without a lip reader trained on transcripts; LipVoicer, with one and cited but not compared (§I), reaches 20.62% [[7]](#ref-7), [[6]](#ref-6)<!--calc-->.
- Guidance scale 2 is chosen on LRS3 test results (§IV-B.3); scale 1 already beats DiffV2S (3.365 against 2.989)<!--calc-->.

## What the field needs next

- M06: rectified flow, DDIM and 10-step flow matching on one LRS3 split and recognizer, with repeated runs and validation-tuned guidance.
- M02: a pitch ablation on expressive speech with F0 correlation, since LRS3 shows no effect.
- M12: naturalness scored against denoised references before claiming to exceed ground truth.

## Questions for the authors

- Were the Table I baselines regenerated? Their WERs equal their own papers' (29.8% [[3]](#ref-3), 39.2% [[2]](#ref-2)).
- What do the ± values in Table II denote, and how were the 40 clips assigned to the 30 raters?

## Appendix: literature search

Target first public 2024-11 (arXiv v1, 29 November 2024; v1 and v2 give the same Table I-V values); prior means first public before 2024-05, [concurrent] 2024-05 to 2025-05, [later] after 2025-05; month from the arXiv id or earliest version, or the first page for two 2024 systems; versions merged by real title. One population for all topics: 189 candidate entries of the video-to-speech topic tables (keyword matches 165 unique studies, slot-filled 7,345), each decided: 80 included and merged into 54 video-to-speech systems (38 prior, the target, 7 [concurrent], 8 [later]); 109 excluded (42 face or lip motion generation, 25 audio input at test, 17 other sensors, 12 other tasks, 6 recognition applications, 6 datasets, reviews or perception studies, 1 audio-visual coding). The target cites 16 video-to-speech systems: 14 are in the population (known-item recall 1.0 in every topic below); GlowLTS (He et al., AAAI 2022, ref. 13) has no source text: prior, unclassified, so 39 prior systems of which 38 are classified<!--calc-->; Uni-Dubbing (ACL 2024, ref. 8) has no source text and is [concurrent]. Priors sharing authors with the target: [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5). Design counts are keyword matches in the main text, mentions included (upper bounds).

- M06, video-to-speech-flow-matching-decoder. Inclusion rule: the 54 systems classified by how the decoder models the one-to-many mapping (flow matching or rectified flow, normalizing flow, diffusion, adversarial discriminator, classifier-free guidance). Counts: slot-filled 7,345; keyword matches 165 unique studies. Prior (38 classified): adversarial training 23, normalizing flow 6, diffusion 3, classifier-free guidance 1, flow matching 0. Whole-collection search for flow matching or rectified flow with video-to-speech terms: 11 unique studies, the earliest the target; [concurrent] [[4]](#ref-4) and Metis; recall sample 1, an EMG study outside the population. Known-item recall 1.0 (14 of 14). Read: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3), [[7]](#ref-7), [[4]](#ref-4).
- M02, video-to-speech-decomposed-speech-targets. Inclusion rule: the same 54 systems classified by training targets derived from the paired audio (mel-spectrogram, speech units, pitch or F0, speaker embedding). Counts: slot-filled 31; keyword matches 165 unique studies. Prior (38 classified): mel-spectrogram 27, pitch or F0 named 19, speaker embedding named 19, speech units 7, units, pitch and speaker embedding together 5. Known-item recall 1.0. Read: [[9]](#ref-9), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7).
- M12, video-to-speech-output-evaluation (topic table). Inclusion rule: the 38 classified prior systems by evaluation of the synthesized speech. Counts: slot-filled 6,960; keyword matches 165 unique studies in the table (all years: listener test 83). Prior (38 classified): listener test 30, unseen-speaker test 24, ASR WER 23, LRS3 results 11, reference-free quality predictor 1 ([[6]](#ref-6)), repeated runs or seeds 0. Known-item recall 1.0. Read: [[8]](#ref-8), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Target. arXiv v1 29 Nov 2024; v2 30 May 2025 has the same Table I-V values. [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
2. <a id="ref-2"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 7778-7787. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). Same first author as the target. [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
3. <a id="ref-3"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Same first author as the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
4. <a id="ref-4"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. doi:[10.1109/CVPR52734.2025.01480](https://doi.org/10.1109/CVPR52734.2025.01480). arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Same group as the target. [concurrent] [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md) [wiki: cvf-kim25-facesvoices](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim25-facesvoices/article.md)
5. <a id="ref-5"></a>Kim, J., Kim, J., Chung, J. S. “Let There Be Sound: Reconstructing High Quality Speech from Silent Videos.” *Proc. AAAI Conference on Artificial Intelligence*, 2024, 38(3), 2759-2767. doi:[10.1609/aaai.v38i3.28055](https://doi.org/10.1609/aaai.v38i3.28055). arXiv:[2308.15256](https://arxiv.org/abs/2308.15256). Two authors shared with the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos) [wiki: arxiv-2308.15256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.15256/article.md)
6. <a id="ref-6"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Lip-reader text guidance at inference. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
7. <a id="ref-7"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). Re-scores V2SFlow, Intelligible and LipVoicer with AUTO-AVSR (Table 1). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
8. <a id="ref-8"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18796-18806. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). Proceedings title ends in Speech Regeneration. [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
9. <a id="ref-9"></a>Wang, D., Yang, S., Su, D., Liu, X., Yu, D., Meng, H. “VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 7252-7256. doi:[10.1109/ICASSP43922.2022.9747427](https://doi.org/10.1109/ICASSP43922.2022.9747427). arXiv:[2202.09081](https://arxiv.org/abs/2202.09081). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion) [wiki: arxiv-2202.09081-vcvts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.09081-vcvts/article.md)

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
- [`components/M06/video-to-speech-flow-matching-decoder.csv`](../../components/M06/video-to-speech-flow-matching-decoder.csv): M06 topic "video-to-speech-flow-matching-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
