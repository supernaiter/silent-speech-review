# Hierarchical Codec Diffusion for Video-to-Speech Generation

Ye, J., Cong, G., Wang, C., Wen, X.-C., Li, Z., Cao, B., Shan, H. · arXiv preprint · 2026 · [arXiv:2604.15923](https://arxiv.org/abs/2604.15923)

## Verdict

On LRS3 from video alone, HiCoDiT [[1]](#ref-1) stood level with the best prior system at publication: 29.41% WER against 30.37% for Faces-to-Voices [[2]](#ref-2) in its own Table 1, with lower UTMOS (3.84 against 3.99), while V2SFlow-V reported 28.5% on another split [[3]](#ref-3); a [concurrent] one-recognizer table puts video-only systems at 29.14% to 29.67% [[4]](#ref-4), so no clear lead stands today<!--calc-->. The decoder (M06) is standard: masked discrete diffusion over 12-level MaskGCT codec tokens from face video, with channel and temporal adaptive normalization, is already ImaginTalk [[5]](#ref-5) by the same first and last authors, uncited, so the claim in Section 2 of the first such model trained from scratch does not hold. The new element, lips and identity on codec levels 1-2 and emotion on 3-12, is absent from ImaginTalk and Metis [[6]](#ref-6) (Appendix), and its ablation lowers WER by 1.24 points on LRS3 and 4.58 on LRS2<!--calc-->, one run each, with conditioning placement changed at once (Sec. 5.4). Matching LRS3-trained systems after training only on VoxCeleb2 is its real strength. Leading intelligibility fails on LRS2, where Faces-to-Voices has the lower WER (38.09% against 39.99%, Table 2).

## Against the field, component by component

### M06 Decoder: masked diffusion over codec levels

**Usual approach:** Video-to-speech decoders generate mel spectrograms or continuous latents with adversarial, diffusion or flow-matching decoders (V2SFlow [[3]](#ref-3), Faces-to-Voices [[2]](#ref-2), AlignDiT [[7]](#ref-7)); two earlier systems generate codec tokens from video, Metis [[6]](#ref-6) with an audio prompt and ImaginTalk [[5]](#ref-5) from video alone (Appendix). HiCoDiT follows ImaginTalk and splits the visual conditions by codec level.

**State of the art:** Faces-to-Voices (CVPR 2025): 30.45% WER (Whisper Medium) and UTMOS 4.031 on LRS3 from video at 10 flow-matching steps (Table 2) [[2]](#ref-2); HiCoDiT, at 64 steps, is about one point lower in WER and 0.15 lower in UTMOS<!--calc-->.

ImaginTalk [[5]](#ref-5) already masks MaskGCT codec tokens by forward diffusion, predicts "12 linear heads for 12 level tokens", uses a "Dual-adaLN across channel and temporal" dimensions, Poster2 expression features and GE2E identity supervision. HiCoDiT presents its dual-scale normalization as its own (Abstract), yet removing it moves LRS3 WER only from 29.41% to 29.60% and raises UTMOS from 3.84 to 3.92 (Table 5).

The level split is new (Appendix). Metis conditions only its SSL-token stage on video and adds a prompt cut from the target utterance [[6]](#ref-6); ImaginTalk feeds the same lip features to every level. Removing HiCoDiT's hierarchy raises WER from 29.41% to 30.65% on LRS3 and from 39.99% to 44.57% on LRS2 (Table 5), relative gains of 4.0% and 10.3%<!--calc-->. The ablation also moves all conditioning onto every token (Sec. 5.4), and no run is repeated. Verdict: standard; a plausible gain, shown once per dataset, on an older backbone.

### M12 Evaluation: WER rankings across recognizers

**Usual approach:** Video-to-speech papers pair ASR WER with listener tests and name the recognizer: Whisper Medium for Faces-to-Voices [[2]](#ref-2), Auto-AVSR in the [concurrent] re-scoring [[4]](#ref-4). HiCoDiT cites Whisper but gives no model size, normalization or test-set size, and mixes supplied, regenerated and copied baseline rows (Sec. 5.1).

**State of the art:** Watch Your Speech ([concurrent], 2026), LRS3 with Auto-AVSR: Faces-to-Voices 29.14%, V2SFlow-V 29.61%, AlignDiT 29.67% [[4]](#ref-4); text-conditioned systems reach 22.2% and 23.7%, another condition<!--calc-->.

This undoes the claim of leading intelligibility (Sec. 5.2): Faces-to-Voices scores 30.45%, 30.37% and 29.14% under three scorings [[2]](#ref-2), [[4]](#ref-4), a 1.31-point spread, larger than HiCoDiT's 0.96-point lead<!--calc-->. Verdict: standard; the protocol is typical but cannot carry a ranking below one point (Table 1).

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
| M12 Evaluation | Listener tests; WER recognizer size unstated | ASR WER plus listener test | [[4]](#ref-4) (2026): 29.14% WER, one recognizer | standard |
| M13 Device and cost | No runtime; 64 steps | Runtime or hardware | – | not reported |

## Where the claims outrun the evidence

- "HiCoDiT introduces the first discrete diffusion model for VTS trained from scratch" (Sec. 2): ImaginTalk was one, trained on its own corpora [[5]](#ref-5); the Sec. 1 claim, qualified by "to explicitly integrate speech hierarchy prior", rests on the level split alone.
- "Similar trends are observed on LRS2" (Sec. 5.2): there Faces-to-Voices leads on WER, UTMOS (3.88 against 3.68) and speaker similarity (0.5368 against 0.5222) (Table 2).
- "Nearly indistinguishable from real speech" (Sec. 5.2) rests on a 53.9% to 45.5% A/B split with no stated panel size (Table 4); ground truth itself gets naturalness 3.07 (Table 3).
- Efficiency (Sec. 1) is unmeasured; 64 Euler steps (Sec. 5.1) is over six times the 10 of Faces-to-Voices [[2]](#ref-2)<!--calc-->.
- The authors concede lower speaker similarity and expressiveness than Faces-to-Voices (Sec. 5.2).

## What the field needs next

- M06: all cues on all codec levels against the level split in one backbone, three seeds each, with ImaginTalk under the same protocol.
- M12: all baselines scored with one named recognizer on full LRS2 and LRS3 test sets, with confidence intervals.
- M11: a VoxCeleb2 speaker-overlap check against the test sets.
- M13: wall-clock latency at 64 steps against 10-step flow matching.

## Questions for the authors

- Which Whisper model and normalization score WER, on how many utterances?
- Do VoxCeleb2 training speakers appear in LRS2, LRS3 or CinePile?
- Why is ImaginTalk neither cited nor compared?
- What does ± in Table 3 denote, and how many listeners and pairs entered the A/B test?

## Appendix: literature search

- M06, video-to-speech-one-to-many-decoder (topic table). Inclusion rule: video-to-speech studies (speech synthesized from talking-face or lip video, audio muted at test), classified by how the decoder handles the one-to-many mapping; enhancement with noisy audio at test, talking-head generation and video-to-text-to-speech pipelines excluded; versions counted once. For this review, codec-token generation from silent video: a study is included when its generator outputs neural-codec tokens or latents from video alone; text-input dubbing and audio-visual enhancement excluded. Counts: 7,345 unique studies slot-filled for M06; 165 unique studies pattern match; usual design adversarial training 54 (pattern match). Codec screen: 8 keyword matches (main text, reference list removed), each labelled: prior codec generators from video 2 ([[6]](#ref-6) with an audio prompt from the target utterance, [[5]](#ref-5) from video alone); [concurrent] codec generator from video 1 (SLD-L2S); [concurrent] text-input systems 2 and enhancement 2, excluded; the target. No prior study assigns different visual cues to different codec levels (read: [[5]](#ref-5), [[6]](#ref-6)). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2). Known-item recall 1.0 (6 of 6 systems the target compares that are in the collection).
- M12, video-to-speech-output-evaluation (topic table). Inclusion rule: the same video-to-speech population, counting the evaluation protocols each study names. Counts: 6,960 unique studies slot-filled for M12; 165 unique studies pattern match; listener test 83, ASR WER on output 38 (pattern match). Recognizer per compared system: Whisper Medium [[2]](#ref-2), Auto-AVSR [[4]](#ref-4), unnamed size for the target. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [hierarchical-codec-diffusion-for-video-to-speech-generation.bib](hierarchical-codec-diffusion-for-video-to-speech-generation.bib).

1. <a id="ref-1"></a>Ye, J., Cong, G., Wang, C., Wen, X., Li, Z., Cao, B., et al. “Hierarchical Codec Diffusion for Video-to-Speech Generation.” *arXiv preprint*, 2026. arXiv:[2604.15923](https://arxiv.org/abs/2604.15923). Target. Read as arXiv v1. [wiki: arxiv-2604.15923](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.15923/article.md)
2. <a id="ref-2"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Prior; baseline of the target (FTV); state of the art for M06. [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md) [wiki: cvf-kim25-facesvoices](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim25-facesvoices/article.md)
3. <a id="ref-3"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *ICASSP 2025 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2025. arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Prior; not compared by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
4. <a id="ref-4"></a>Lee, G., Oh, Y., Han, Y. “Watch Your Speech: Text-aware Video-to-Speech Synthesis with Textual Conditioning.” *arXiv preprint*, 2026. arXiv:[2610.01012](https://arxiv.org/abs/2610.01012). Re-scores video-to-speech baselines on LRS2 and LRS3 with one recognizer; state of the art for M12. [concurrent] [wiki: arxiv-2610.01012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012/article.md) [wiki: arxiv-2610.01012-wys](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.01012-wys/article.md)
5. <a id="ref-5"></a>Ye, J., Shan, H. “Shushing! Let's Imagine an Authentic Speech from the Silent Video.” *arXiv preprint*, 2025. arXiv:[2503.14928](https://arxiv.org/abs/2503.14928). Prior; deciding prior for M06 (ImaginTalk, masked discrete diffusion over codec tokens); not cited by the target. [wiki: arxiv-2503.14928](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.14928/article.md)
6. <a id="ref-6"></a>Wang, Y., Zheng, J., Zhang, J., Zhang, X., Liao, H., Wu, Z. “Metis: A Foundation Speech Generation Model with Masked Generative Pre-training.” *arXiv preprint*, 2025. arXiv:[2502.03128](https://arxiv.org/abs/2502.03128). Prior; deciding prior for M06 (codec tokens for lip-to-speech); not cited by the target. [wiki: arxiv-2502.03128](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.03128/article.md)
7. <a id="ref-7"></a>Choi, J., Kim, J., Sung-Bin, K., Oh, T., Chung, J. S. “AlignDiT: Multimodal Aligned Diffusion Transformer for Synchronized Speech Generation.” *arXiv preprint*, 2025. arXiv:[2504.20629](https://arxiv.org/abs/2504.20629). Prior; baseline of the target.
