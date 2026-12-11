# Hierarchical Codec Diffusion for Video-to-Speech Generation

Ye, J., Cong, G., Wang, C., Wen, X.-C., Li, Z., Cao, B., Shan, H. · arXiv preprint · 2026 · [arXiv:2604.15923](https://arxiv.org/abs/2604.15923)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | VoxCeleb2 overt speech, 261.5 h | Recorded speech video |  | ● Standard (Lip encoder pretrained on LRS3.) |
| M02 Teacher signal | Codec tokens; GE2E identity loss | Paired audio targets |  | ● Standard (Acoustic conditions replace visual ones in training.) |
| M03 Train / calibrate | One run, 200k iterations | Training records |  | ● Standard (No seeds or selection data.) |
| M04 Use-time act | Overt speech, audio muted | Silent or overt speech |  | ● Standard (Test video only.) |
| M05 Sensing | AV-HuBERT lips, ArcFace, Poster2 | Camera video |  | ● Standard (Poster2, ArcFace and GE2E as in ImaginTalk [@ye2025shushing].) |
| M06 Decoding | Masked diffusion, codec levels split by cue | Continuous mel or latent decoders |  | ● Standard (Backbone in ImaginTalk; level split new.) |
| M07 Runtime aids | No language model; optional audio identity | No language model |  | ● Standard (Audio-guided rows are another condition.) |
| M08 Output | MaskGCT codec decoder | Waveform |  | ● Standard (Folded into M06.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2, LRS3, CinePile, test only | Corpus transcripts |  | ● Standard (Speaker overlap with VoxCeleb2 not stated.) |
| M12 Evaluation | 20 listeners; WER recognizer size unstated | ASR WER plus listener test |  | ● Standard (Baseline rows from Faces-to-Voices; one run.) |
| M13 Hardware & limits | No runtime; 64 steps | Runtime or hardware |  | ✕ Not reported (Efficiency claimed, not measured.) |

</details>

## Verdict

On LRS3 from video alone, HiCoDiT [[1]](#ref-1) stood level with the best prior systems at publication: 29.41% WER against 30.37% for Faces-to-Voices [[2]](#ref-2), with lower UTMOS (3.84 against 3.99), while V2SFlow-V reported 28.5% on the same speaker-disjoint split under its own recognizer [[3]](#ref-3); under one Auto-AVSR scoring those two swap order (29.14% against 29.61%) [[4]](#ref-4), so a one-run lead under one point is not a ranking. The decoder (M06) is standard: masked discrete diffusion over 12-level MaskGCT codec tokens from face video, with channel and temporal adaptive normalization, is already the uncited ImaginTalk [[5]](#ref-5) by the same first and last authors, contradicting the claim of a first (Sec. 2). The new element, lips and identity on codec levels 1-2 and emotion on 3-12, is absent from ImaginTalk, Metis [[6]](#ref-6) and the group's DEmoFace [[7]](#ref-7) (Appendix); its ablation lowers WER by 1.24 points on LRS3 and 4.58 on LRS2<!--calc-->, one run each, with conditioning placement changed at once (Sec. 5.4). Its real strength is a generator trained only on VoxCeleb2 that matches LRS3-trained systems, though the released AV-HuBERT lip encoders were pretrained on LRS3 [[8]](#ref-8). Leading intelligibility fails on LRS2, where Faces-to-Voices has the lower WER (38.09% against 39.99%, Table 2).

## Against the field, component by component

### M06 Decoder: masked diffusion over codec levels

**Usual approach:** Video-to-speech decoders generate mel spectrograms or continuous latents with diffusion or flow matching (V2SFlow [[3]](#ref-3), Faces-to-Voices [[2]](#ref-2), AlignDiT [[9]](#ref-9)); 2 earlier systems generate codec tokens from video, Metis [[6]](#ref-6) and ImaginTalk [[5]](#ref-5) (Appendix).

**State of the art:** Faces-to-Voices (CVPR 2025): 30.45% WER (Whisper Medium) and UTMOS 4.031 on LRS3 from video at 10 steps (Table 2) [[2]](#ref-2); HiCoDiT, at 64 steps, is about one point lower in WER and 0.19 lower in UTMOS<!--calc-->.

ImaginTalk [[5]](#ref-5) already masks MaskGCT codec tokens by forward diffusion, predicts "12 linear heads for 12 level tokens", uses a "Dual-adaLN across channel and temporal" dimensions, Poster2 expression and GE2E identity supervision. HiCoDiT claims its dual-scale normalization (Abstract), yet removing it moves LRS3 WER only from 29.41% to 29.60% and raises UTMOS from 3.84 to 3.92 (Table 5).

The level split is new (Appendix). Metis conditions only its SSL-token stage on video, with an audio prompt [[6]](#ref-6); ImaginTalk feeds the same lip features to every level, and DEmoFace injects identity and emotion into all levels through adaptive normalization [[7]](#ref-7). Removing the hierarchy raises WER from 29.41% to 30.65% on LRS3 and from 39.99% to 44.57% on LRS2 (Table 5), 4.0% and 10.3% relative<!--calc-->. The ablation also moves conditioning onto every token (Sec. 5.4); no run is repeated. Verdict: standard; a plausible gain, shown once per dataset, on an older backbone.

### M12 Evaluation: copied rows and one-run leads

**Usual approach:** Video-to-speech papers name the WER recognizer: Whisper Medium for Faces-to-Voices [[2]](#ref-2), Auto-AVSR in the [concurrent] re-scoring [[4]](#ref-4). HiCoDiT cites Whisper without model size, normalization or test-set size (Sec. 5.1).

**State of the art:** Watch Your Speech ([concurrent], 2026) scores all LRS3 baselines with one Auto-AVSR recognizer: Faces-to-Voices 29.14%, V2SFlow-V 29.61%; AlignDiT (29.67%) is a text-and-video generator and LipVoicer (22.2%) uses lip-reader text [[4]](#ref-4)<!--calc-->.

The LRS3 ground-truth, DiffV2S and Faces-to-Voices rows of Table 1 equal Faces-to-Voices' own Table 2 at 1000 steps [[2]](#ref-2), although the paper says the DiffV2S values are cited from its original publication (Sec. 5.1), which reports 39.2% rather than 41.07% [[10]](#ref-10). The claim of leading intelligibility (Sec. 5.2) rests on a 0.96-point LRS3 lead from one run, against lower UTMOS and an LRS2 reversal (Table 2)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | VoxCeleb2 overt speech, 261.5 h | Recorded speech video | – | standard |
| M02 Training-only supervision | Codec tokens; GE2E identity loss | Paired audio targets | – | standard |
| M03 Training and adaptation | One run, 200k iterations | Training records | – | standard |
| M04 Use-time action | Overt speech, audio muted | Silent or overt speech | – | standard |
| M05 Sensors | AV-HuBERT lips, ArcFace, Poster2 | Camera video | – | standard |
| M06 Processing and decoding | Masked diffusion, codec levels split by cue | Continuous mel or latent decoders | [[2]](#ref-2) (2025): 30.45% WER, UTMOS 4.031, 10 steps | standard |
| M07 Lexicon and LM | No language model; optional audio identity | No language model | – | standard |
| M08 Output | MaskGCT codec decoder | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS2, LRS3, CinePile, test only | Corpus transcripts | – | standard |
| M12 Evaluation | 20 listeners; WER recognizer size unstated | ASR WER plus listener test | [[4]](#ref-4) (2026): one Auto-AVSR scorer for all LRS3 baselines | standard |
| M13 Device and cost | No runtime; 64 steps | Runtime or hardware | – | not reported |

## Where the claims outrun the evidence

- "In contrast, HiCoDiT introduces the first discrete diffusion model for VTS trained from scratch, which explicitly integrates the speech hierarchy prior, bridging the gap between video and speech." (Sec. 2): ImaginTalk was such a model [[5]](#ref-5); only the hierarchy clause is new.
- "Similar trends are observed on LRS2" (Sec. 5.2): there Faces-to-Voices leads on WER, UTMOS (3.88 against 3.68) and speaker similarity (0.5368 against 0.5222) (Table 2).
- "Nearly indistinguishable from real speech" (Sec. 5.2) rests on a 53.9% to 45.5% A/B split (Table 4) from a 20-listener, 30-sample study whose A/B pairing is not described; ground truth itself gets naturalness 3.07 (Table 3).
- Efficiency (Sec. 1) is unmeasured: 64 steps (Sec. 5.1) against 10 for Faces-to-Voices, whose 10-step output is within about a point of HiCoDiT; the compared row is its 1000-step output [[2]](#ref-2)<!--calc-->.
- The authors concede lower speaker similarity and expressiveness than Faces-to-Voices (Sec. 5.2).

## What the field needs next

- M06: all cues on all codec levels against the level split in one backbone, three seeds each, with ImaginTalk under the same protocol.
- M12: all baselines regenerated and scored with one named recognizer on full LRS2 and LRS3 test sets, with confidence intervals.
- M05: the same generator with a lip encoder pretrained without LRS3.
- M13: wall-clock latency at 64 steps against 10-step flow matching.

## Questions for the authors

- Which Whisper model and normalization score WER, on how many utterances?
- Which AV-HuBERT checkpoint is used, and do VoxCeleb2 speakers appear in the test sets?
- Why is ImaginTalk neither cited nor compared?
- Were the Table 1 baseline rows copied from Faces-to-Voices, and what does ± in Table 3 denote?

## Appendix: literature search

- M06, video-to-speech-one-to-many-decoder (topic table). Inclusion rule: video-to-speech studies (speech synthesized from talking-face or lip video, audio muted at test), classified by how the decoder handles the one-to-many mapping; enhancement with noisy audio at test, talking-head generation and video-to-text-to-speech pipelines excluded; versions counted once. For this review, codec-token generation from silent video: a study is included when its generator outputs neural-codec tokens or latents from video alone; text-input dubbing and audio-visual enhancement excluded. Counts: 7,345 unique studies slot-filled for M06; 165 unique studies pattern match; usual design adversarial training 54 (pattern match). Codec screen: 8 keyword matches (main text, reference list removed), each labelled: prior codec generators from video 2 ([[6]](#ref-6) with an audio prompt, a target prefix in training and unrelated speech at test; [[5]](#ref-5) from video alone); [concurrent] codec generator from video 1 (SLD-L2S); [concurrent] text-input systems 2 and enhancement 2, excluded; the target. No prior study assigns different visual cues to different codec levels (read: [[5]](#ref-5), [[6]](#ref-6); also the same group's text-input DEmoFace [[7]](#ref-7), cited by the target and outside the codec screen). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7). Known-item recall 1.0 (6 of 6 systems the target compares that are in the collection).
- M12, video-to-speech-output-evaluation (topic table). Inclusion rule: the same video-to-speech population, counting the evaluation protocols each study names. Counts: 6,960 unique studies slot-filled for M12; 165 unique studies pattern match; listener test 83, ASR WER on output 38 (pattern match). Recognizer per compared system: Whisper Medium [[2]](#ref-2), Auto-AVSR [[4]](#ref-4), unnamed size for the target. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10). Known-item recall 1.0 (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ye, J., Cong, G., Wang, C., Wen, X., Li, Z., Cao, B., et al. “Hierarchical Codec Diffusion for Video-to-Speech Generation.” *arXiv preprint*, 2026. arXiv:[2604.15923](https://arxiv.org/abs/2604.15923). Target. Read as arXiv v1. [wiki: arxiv-2604.15923](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.15923/article.md)
2. <a id="ref-2"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Prior; baseline of the target (FTV); state of the art for M06. [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md) [wiki: cvf-kim25-facesvoices](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim25-facesvoices/article.md)
3. <a id="ref-3"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *ICASSP 2025 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Prior; not compared by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
4. <a id="ref-4"></a>Lee, G., Oh, Y., Han, Y. “Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning.” *arXiv preprint*, 2026. arXiv:[2610.01012](https://arxiv.org/abs/2610.01012). Re-scores video-to-speech baselines on LRS2 and LRS3 with one recognizer; state of the art for M12. [concurrent] [wiki: arxiv-2610.01012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012/article.md) [wiki: arxiv-2610.01012-wys](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012-wys/article.md)
5. <a id="ref-5"></a>Ye, J., Shan, H. “Shushing! Let's Imagine an Authentic Speech from the Silent Video.” *arXiv preprint*, 2025. arXiv:[2503.14928](https://arxiv.org/abs/2503.14928). Prior; deciding prior for M06 (ImaginTalk, masked discrete diffusion over codec tokens); not cited by the target. [wiki: arxiv-2503.14928](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.14928/article.md)
6. <a id="ref-6"></a>Wang, Y., Zheng, J., Zhang, J., Zhang, X., Liao, H., Wu, Z. “Metis: A Foundation Speech Generation Model with Masked Generative Pre-training.” *arXiv preprint*, 2025. arXiv:[2502.03128](https://arxiv.org/abs/2502.03128). Prior; deciding prior for M06 (codec tokens for lip-to-speech); not cited by the target. [wiki: arxiv-2502.03128](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.03128/article.md)
7. <a id="ref-7"></a>Ye, J., Cao, B., Shan, H. “Emotional Face-to-Speech.” *International Conference on Machine Learning (ICML)*, 2025. arXiv:[2502.01046](https://arxiv.org/abs/2502.01046). Prior; same group; cited by the target; text-input face-to-speech with discrete codec diffusion. Read as arXiv v1.
8. <a id="ref-8"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; lip front end of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
9. <a id="ref-9"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 10758-10767. doi:[10.1145/3746027.3754577](https://doi.org/10.1145/3746027.3754577). arXiv:[2504.20629](https://arxiv.org/abs/2504.20629). Prior; baseline of the target; generates speech from text, video and reference audio.
10. <a id="ref-10"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). Prior; baseline of the target. [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)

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
- [`components/M06/video-to-speech-one-to-many-decoder.csv`](../../components/M06/video-to-speech-one-to-many-decoder.csv): M06 topic "video-to-speech-one-to-many-decoder", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 54, 4 read in full)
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
