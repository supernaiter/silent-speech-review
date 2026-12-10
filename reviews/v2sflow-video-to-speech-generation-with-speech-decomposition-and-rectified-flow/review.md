# V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow

Choi, J., Kim, J.-H., Li, J., Chung, J. S., Liu, S. · ICASSP 2025 · 2025 · [doi:10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780) · [arXiv:2411.19486](https://arxiv.org/abs/2411.19486)

## Verdict

At release (November 2024) V2SFlow [[1]](#ref-1) gave the most natural speech yet measured on the shared LRS3 unseen-speaker split, UTMOS 3.780 against 2.989 for DiffV2S [[2]](#ref-2) (Table I), with WER level with Intelligible [[3]](#ref-3) (28.5% against 29.8%); today SLD-L2S scores UTMOS 4.2096 in a table that puts V2SFlow at 3.6939, where V2SFlow's 27.55% is still the lowest WER without use-time text (LipVoicer, with lip-reader text, 20.62%) [[4]](#ref-4). The decoder (M06) is ahead by result: with the same front end and training data as its baselines it reaches UTMOS 3.534 even without decomposition (Table III), and none of 37 earlier video-to-speech systems names flow matching (Appendix). The decomposition (M02) is standard after VCVTS [[5]](#ref-5) and Let There Be Sound by two of the authors [[6]](#ref-6), and its pitch stream changes nothing measurable (WER 28.5% with and without it, Table III). "Surpassing the naturalness of ground truth" is, on the authors' own reading, clean output scored against noisy recordings (§IV-A), and the 1.3-point WER lead over Intelligible shrinks to 0.18 under a later common recognizer (27.55% against 27.73%) [[4]](#ref-4)<!--calc-->.

## Against the field, component by component

### M06 Decoder: rectified-flow Transformer with guidance

**Usual approach:** Of 37 video-to-speech systems first public before May 2024, 22 name adversarial training, 5 a normalizing flow (a post-net in [[6]](#ref-6)), 3 diffusion ([[2]](#ref-2) among them) and 1 classifier-free guidance ([[7]](#ref-7)); none names flow matching (Appendix). V2SFlow replaces diffusion with rectified flow on a Transformer, sampled with classifier-free guidance.

**State of the art:** SLD-L2S (2026) [later]: LRS3 UTMOS 4.2096 at 10 steps with a reference speaker embedding, against 3.6939 for V2SFlow in the same table, at higher WER (30.22% against 27.55%) [[4]](#ref-4); Faces-to-Voices (2025) [concurrent] reaches 4.031 [[8]](#ref-8).

Intelligible, DiffV2S and V2SFlow share frozen AV-HuBERT Large features and LRS3 unseen-speaker training [[3]](#ref-3), [[2]](#ref-2), so Table I is matched up to the decoder. V2SFlow-V leads DiffV2S on LRS3 (3.780 against 2.989) and on unseen LRS2 (3.648 against 2.877), and listeners agree (naturalness 4.60±0.10 against 3.28±0.16, Table II). Without decomposition the decoder still scores 3.534 (Table III), so at least 0.545 of the 0.791 gap is the decoder's<!--calc-->. Guidance matters more than the flow: scale 1 gives 3.365 (Table V), and DDIM with the same Transformer gives 3.596 (Table IV), so rectified flow itself adds 0.184 UTMOS, one run each<!--calc-->. Verdict: ahead, by a matched result repeated on two test sets and by listeners.

### M02 Training targets: content, pitch and speaker

**Usual approach:** Of the 37 earlier systems, 27 name a mel-spectrogram target and 7 speech units (Appendix). Separate content, pitch and speaker streams predate V2SFlow: VCVTS predicted content units, a speaker representation and F0 [[5]](#ref-5), and Let There Be Sound pitch and energy [[6]](#ref-6). V2SFlow predicts HuBERT units, quantized pitch and a GE2E speaker embedding instead of a mel target.

**State of the art:** Without use-time text, the lowest LRS3 WER is still V2SFlow's, 27.55% against 27.73% for Intelligible under one recognizer (2026) [[4]](#ref-4).

Table III supports two streams of three: without content tokens WER reaches 106.4%; without the speaker embedding SECS falls from 0.664 to 0.587; without pitch tokens WER stays at 28.5% and normalized F0 error moves only from 0.251 to 0.255. The authors claim contributions from all three (§IV-B.1); for pitch the table shows none. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 recordings, overt speech | Recorded speech video | – | standard |
| M02 Training-only supervision | HuBERT units, pitch tokens, GE2E embedding | Mel-spectrogram target (27) | 27.55% LRS3 WER, no use-time text [[4]](#ref-4) | standard |
| M03 Training and adaptation | Encoders and decoder trained separately; no seeds | Supervised paired training | – | standard |
| M04 Use-time action | Silent face video; optional reference audio | Silent or muted face video | – | standard |
| M05 Sensors | Frozen AV-HuBERT Large, 25 fps | Camera video, lip crop | – | standard |
| M06 Processing and decoding | Rectified-flow Transformer with guidance | Adversarial training (22) | UTMOS 4.2096, LRS3 [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | Speaker embedding from video, or from reference audio | Speaker embedding from audio or video | – | standard |
| M08 Output | HiFi-GAN waveform | Neural vocoder | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 audio, transcripts | Corpus audio and transcripts | – | standard |
| M12 Evaluation | Listener test, UTMOS, WER, SECS | Listener test (30) | – | standard |
| M13 Device and cost | Offline research prototype | Offline prototype | – | not applicable |

## Where the claims outrun the evidence

- "Even surpassing the naturalness of ground truth" (Abstract): the authors attribute it to background noise in the recordings (§IV-A); V2SFlow-A is rated below ground truth (4.38 against 4.42) and the V2SFlow-V margin (4.60±0.10 against 4.42±0.12, Table II) has overlapping intervals<!--calc-->.
- "Significantly outperforms" (Abstract) has no significance test or repeated run; the naturalness lead holds, the 1.3-point WER lead over Intelligible (Table I) shrinks to 0.18 on re-scoring [[4]](#ref-4)<!--calc-->.
- ReVISE [[9]](#ref-9) and LipVoicer [[7]](#ref-7) are cited (§I) but absent from Table I; LipVoicer uses lip-reader text, but ReVISE was rated 4.13±0.02 against 4.38±0.02 for target audio on LRS3, so the naturalness lead is untested against the closest unit-resynthesis system.
- Guidance scale 2 is chosen on LRS3 test results (§IV-B.3) and reported in Table I; scale 1 already beats DiffV2S (3.365 against 2.989), so the ranking stands<!--calc-->.

## What the field needs next

- M06: rectified flow, DDIM and 10-step flow-matching decoders on one LRS3 split and recognizer, with repeated runs and guidance tuned on validation data.
- M02: a pitch ablation on expressive speech with F0 correlation, since LRS3 shows no effect.
- M12: naturalness scored against denoised references before any claim of exceeding ground truth.

## Questions for the authors

- Were the Table I baselines regenerated? Their WERs equal their own papers' (29.8% [[3]](#ref-3), 39.2% [[2]](#ref-2)).
- What do the ± values in Table II denote, and how were the 40 clips assigned to the 30 raters?
- How long is the V2SFlow-A reference audio, and is it disjoint from the target clip?
- Which LRS2 partition was used, and do its speakers appear in LRS3 training?

## Appendix: literature search

Target first public 2024-11 (arXiv v1, 29 November 2024; v1 and v2 give the same Table I-V values); prior means first public before 2024-05, [concurrent] 2024-05 to 2025-05, [later] after 2025-05; month from the arXiv id or earliest version; versions merged by real title. One population for all topics: 189 candidate entries of the video-to-speech topic tables (keyword matches 165 unique studies, slot-filled 7,345), each decided: 80 included and merged into 54 video-to-speech systems (37 prior, 2 with year 2024 and month unresolved, the target, 6 [concurrent], 8 [later]); 109 excluded (42 face or lip motion generation, 25 audio input at test, 17 other sensors, 12 other tasks, 6 recognition applications, 6 datasets, reviews or perception studies, 1 audio-visual coding). The target cites 16 video-to-speech systems: 14 are in the population (known-item recall 1.0 in every topic below); GlowLTS (He et al., AAAI 2022, normalizing flow, ref. 13) has no source text and counts as prior, unclassified; Uni-Dubbing (ACL 2024, ref. 8) has no source text and is [concurrent]. Priors sharing authors with the target: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6). All design counts are keyword matches in the main text, mentions included (upper bounds).

- M06, video-to-speech-flow-matching-decoder. Inclusion rule: the 54 systems classified by how the decoder models the one-to-many mapping (flow matching or rectified flow, normalizing flow, diffusion, adversarial discriminator, classifier-free guidance). Counts: slot-filled 7,345; keyword matches 165 unique studies, all years: adversarial 45, diffusion 36, normalizing flow 15, flow matching 13, classifier-free guidance 8. Prior (37): adversarial training 22, normalizing flow 5, diffusion 3, classifier-free guidance 1, flow matching 0; [concurrent] flow matching: [[8]](#ref-8). Known-item recall 1.0 (14 of 14). Read: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8).
- M02, video-to-speech-decomposed-speech-targets. Inclusion rule: the same 54 systems classified by training targets derived from the paired audio (mel-spectrogram, speech units, pitch or F0, speaker embedding). Counts: slot-filled 31; keyword matches 165 unique studies. Prior (37): mel-spectrogram 27, pitch or F0 named 19, speaker embedding named 19, speech units 7, units, pitch and speaker embedding together 5. Known-item recall 1.0. Read: [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4).
- M12, video-to-speech-output-evaluation (topic table). Inclusion rule: the 37 prior systems classified by evaluation of the synthesized speech. Counts: slot-filled 6,960; keyword matches 165 unique studies in the table (all years: listener test 83). Prior (37): listener test 30, unseen-speaker test 24, ASR WER 23, LRS3 results 11, reference-free quality predictor 1 ([[7]](#ref-7)), repeated runs or seeds 0. Known-item recall 1.0. Read: [[9]](#ref-9), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Target. arXiv v1 29 Nov 2024; v2 30 May 2025 has the same Table I-V values. [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
2. <a id="ref-2"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 6692-6701. doi:[10.1109/ICCV51070.2023.00618](https://doi.org/10.1109/ICCV51070.2023.00618). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). Same first author as the target. [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
3. <a id="ref-3"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Same first author as the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
4. <a id="ref-4"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint (AAAI 2026 copyright line)*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). Re-scores V2SFlow, Intelligible and LipVoicer with AUTO-AVSR (Table 1). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
5. <a id="ref-5"></a>Wang, D., Yang, S., Su, D., Liu, X., Yu, D., Meng, H. “VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 7252-7256. doi:[10.1109/ICASSP43922.2022.9747427](https://doi.org/10.1109/ICASSP43922.2022.9747427). arXiv:[2202.09081](https://arxiv.org/abs/2202.09081). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion) [wiki: arxiv-2202.09081-vcvts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.09081-vcvts/article.md)
6. <a id="ref-6"></a>Kim, J., Kim, J., Chung, J. S. “Let There Be Sound: Reconstructing High Quality Speech from Silent Videos.” *Proc. AAAI Conference on Artificial Intelligence*, 2024, 38(3), 2759-2767. doi:[10.1609/aaai.v38i3.28055](https://doi.org/10.1609/aaai.v38i3.28055). arXiv:[2308.15256](https://arxiv.org/abs/2308.15256). Two authors shared with the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos) [wiki: arxiv-2308.15256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.15256/article.md)
7. <a id="ref-7"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Lip-reader text guidance at inference. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
8. <a id="ref-8"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. doi:[10.1109/CVPR52734.2025.01480](https://doi.org/10.1109/CVPR52734.2025.01480). arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Same group as the target. [concurrent] [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md) [wiki: cvf-kim25-facesvoices](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim25-facesvoices/article.md)
9. <a id="ref-9"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18796-18806. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). Proceedings title ends in Speech Regeneration. [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
