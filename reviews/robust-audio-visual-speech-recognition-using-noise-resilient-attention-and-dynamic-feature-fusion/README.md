# Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion

Po-Kai Chen, Cheng-Yang Chung, Chung-I Huang, Jia-Ching Wang, Hsin-Min Wang. Research Square preprint, 2026. [doi:10.21203/rs.3.rs-8670830/v1](https://doi.org/10.21203/rs.3.rs-8670830/v1)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 speech | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Sequence-to-sequence training on transcripts; per-stream CTC heads for confidence | Transcript supervision |  | ● Standard (CTC heads serve the confidence weights.) |
| M03 Train / calibrate | MIR-GAN configuration on LRS3 with MUSAN augmentation; pre-training unstated | Pre-trained audio-visual encoder, noise-augmented fine-tuning |  | ✕ Not reported (Whether the front-ends start from AV-HuBERT is not stated (Sec. 4.1), nor how the baselines were trained.) |
| M04 Use-time act | Voiced speech; noise added to the audio only | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and mouth crops | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Per-frame audio quality weights on cross-modal attention logits, entropy-based CTC confidence weights, 7-frame window | Fusion without within-utterance weights | 203 of 203 | ● Standard (20 of 223 earlier AVSR decoders weight streams within the utterance, 6 by posterior entropy [@potamianos2000stream] [@chen2024uadf]; per-time-step reliability in [@hong2023watch], token-wise gate in [@lim2025routergated]; window as in [@sterpu2020avtaris].) |
| M07 Runtime aids | No language model mentioned | Varies |  | ● Standard (Unchanged.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS3 transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Babble, music and speech noise at -10 to 10 dB plus three unseen noises; one WER per cell; no clean or natural-noise result | One WER per noise condition |  | ● Standard (AV-HuBERT rows copied from [@shi2022robust]; MIR-GAN rows re-run without a stated recipe; ablation settings undefined.) |
| M13 Hardware & limits | Offline; cost not reported | Offline benchmark |  | ✕ Not reported (The paper argues on overhead against expert and LLM methods but gives no parameter count or runtime; MoHAVE-Large has 1.0B parameters [@kim2025mohave].) |

</details>

## Verdict

On LRS3 with MUSAN babble, NRCD-AVSR [[1]](#ref-1) was below the best when it appeared and still is: 23.08% WER at -10 dB, 4.09% at 0 dB and an 8.25% average, against 21.0% for MoHAVE-Large [[2]](#ref-2), 4.0% for CMA [[3]](#ref-3) and 7.3% for CMA with MoHAVE, all prior<!--calc-->. Under music noise it is lower than MoHAVE-Large at every SNR (average 3.23% against 3.7%)<!--calc-->, but with one run per cell, separately drawn noise clips and unstated pre-training this is no matched win. Its one changed component, fusion, is standard: 20 of 223 earlier AVSR decoders already weight the streams by a reliability signal that varies within the utterance, 6 of them by posterior entropy, and AV Taris [[4]](#ref-4) windowed cross-modal attention (Appendix). The claim to outperform the state of the art rests on two baselines whose training is not stated, one identical, cell for cell, to published results [[5]](#ref-5).

## Against the field, component by component

### M06 Processing: reliability-weighted cross-modal attention and entropy-based fusion weights

**Usual approach:** 203 of 223 earlier AVSR decoders fuse without a within-utterance reliability signal (Appendix), among them the paper's base, MIR-GAN [[6]](#ref-6). NRCD-AVSR adds a per-frame audio quality weight on the attention logits (Eq. 1-3), stream weights from the entropy of per-stream CTC posteriors (Eq. 4-8) and a 7-frame attention window<!--calc-->.

**State of the art:** under MUSAN babble on LRS3 433 h without a language model, the best values remain prior: MoHAVE-Large (2025) 21.0% at -10 dB [[2]](#ref-2), CMA (2024) 4.0% at 0 dB [[3]](#ref-3), CMA with MoHAVE a 7.3% average. MoHAVE-Large has 1.0B parameters; NRCD-AVSR states none. The [concurrent] AVUR-LLM [[7]](#ref-7) reports 12.9% at -10 dB with LLaMA2-7B, but its AV-HuBERT row (34.9%) is the LRS3-mixed babble value [[5]](#ref-5), so its protocol differs.

Each part has an earlier design. AV-RelScore [[8]](#ref-8) scores each stream's reliability per time step; router-gated fusion [[9]](#ref-9), cited in Sec. 1 but not tested, gates cross-attention with token-wise audio reliability. Potamianos and Neti [[10]](#ref-10) used stream entropy for local weights, and UADF [[11]](#ref-11) sets per-step modality weights from posterior entropy; the paper credits an out-of-distribution classifier instead. AV Taris restricts cross-modal attention to 2B + 1 frames [[4]](#ref-4).

The placement differs: the weight scales the audio query's logits on audio keys and its complement the visual query's logits on visual keys. Within one softmax this shifts attention mass between the audio and video key blocks frame by frame, which is within-utterance stream weighting in another position, and no ablation tests it against weights on features (Table 2). Over the authors' MIR-GAN run the package gains 2.47 points at -10 dB babble (9.7% relative) and 0.21 at 10 dB; in the smaller ablation model confidence fusion is worth 1.19 and 0.11 points<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Sequence-to-sequence training on transcripts; per-stream CTC heads for confidence | Transcript supervision | – | standard |
| M03 Training and adaptation | MIR-GAN configuration on LRS3 with MUSAN augmentation; pre-training unstated | Pre-trained audio-visual encoder, noise-augmented fine-tuning | – | not reported |
| M04 Use-time action | Voiced speech; noise added to the audio only | Voiced speech | – | standard |
| M05 Sensors | Microphone and mouth crops | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-frame audio quality weights on cross-modal attention logits, entropy-based CTC confidence weights, 7-frame window | Fusion without within-utterance weights (203) | [[2]](#ref-2) 21.0% WER at -10 dB MUSAN babble (2025); [[3]](#ref-3) 4.0% at 0 dB (2024); LRS3 433 h, no language model | standard |
| M07 Lexicon and LM | No language model mentioned | Varies | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS3 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Babble, music and speech noise at -10 to 10 dB plus three unseen noises; one WER per cell; no clean or natural-noise result | One WER per noise condition | – | standard |
| M13 Device and cost | Offline; cost not reported | Offline benchmark | – | not reported |

## Where the claims outrun the evidence

- **Baselines.** Table 1's AV-HuBERT rows equal the noise-pretrained Large model of [[5]](#ref-5) (Table 5: 28.4, 13.4, 5.0, 2.6, 1.9 for babble), whose speech noise came from LRS3, not MUSAN as the caption says. MIR-GAN [[6]](#ref-6) reports only four-noise averages (App. A.4), so its per-cell rows are the authors' runs with no stated recipe; NRCD-AVSR's pre-training is unstated (Sec. 4.1). "Outperforms state-of-the-art models" (Abstract) holds only against these rows.
- **Ablation settings.** The authors call them audio-only and visual-only (Sec. 4.3), yet the "visual" WER falls from 53.74% to 3.89% as only audio SNR rises (MIR-GAN's visual-only result is 26.6% [[6]](#ref-6)), and the "audio" WER is 28.06% at -10 dB where audio-only AV-HuBERT Large reaches 97.5% [[5]](#ref-5) (Table 2). Both settings appear to receive both streams, plausibly as the two query branches of Eq. 2-3.
- **Quality control check.** The 0.712 weight-SNR correlation uses training samples only (Sec. 4.5).
- **"Consistently outperforms ... under all noisy conditions"** (Sec. 4.2). At 10 dB the margins over MIR-GAN are 0.21, 0.03 and 0.13 points, one run per cell (Tables 1-3)<!--calc-->.
- **Prior evaluation.** Sec. 4 says AV-HuBERT and MIR-GAN use fixed single-noise settings; both test four noise types at five SNRs [[5]](#ref-5), [[6]](#ref-6).
- **Cost.** The paper faults expert and LLM methods for overhead (Sec. 1) but reports no cost of its own and no code (Declarations).

## What the field needs next

- M06: test weights on logits against weights on features and against the router-gated [[9]](#ref-9) and AV-RelScore [[8]](#ref-8) weights on one backbone, and ablate every module with both streams.
- M12: report clean WER and the four-noise average used by MoHAVE and MIR-GAN, with repeated runs.
- M03: state the pre-training of NRCD-AVSR and both baselines.

## Questions for the authors

- Are the audio and visual front-ends initialised from AV-HuBERT, and on which unlabelled data?
- Were the AV-HuBERT rows copied from the published Large model, and how was MIR-GAN trained?
- What inputs do the "audio" and "visual" settings of Table 2 receive, and why does the "visual" WER depend on the audio SNR?
- What are the parameter count and decoding time?

## Appendix: literature search

- Dating and population: target first public 2026-04 (Research Square v1, posted 30 April 2026); prior before 2025-10, [concurrent] 2025-10 to 2026-10. One population: AVSR decoders named in the title or study summary, with surveys, datasets without decoders, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged by arXiv number and title, target excluded: 271 unique studies (223 prior, 43 [concurrent], 5 date unresolved).
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: decoders of the population classified by whether fusion weights follow a use-time reliability or confidence signal that varies within the utterance (frame, time step or token), and whether that signal is the entropy of the recogniser's posteriors; per-condition, per-utterance and fixed weights, related-work mentions and reference entries excluded; windowed cross-modal attention recorded separately. Earlier decisions in this topic table kept for the studies they cover; studies first public from 2025-02-26 to 2025-09 and studies outside that population classified at the matching passage. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies with keyword matches. Within-utterance reliability weighting: 20 of 223 prior (pattern match, all matches classified), among them [[10]](#ref-10), [[8]](#ref-8), [[11]](#ref-11), [[9]](#ref-9) and [[2]](#ref-2); the AD-AVSR confidence mask, which enhances audio features within the audio stream [[12]](#ref-12), is excluded; entropy of posteriors as the signal: 6 of 223 prior; windowed cross-modal attention: 1 of 223 prior [[4]](#ref-4); [concurrent] within-utterance designs: 4 of 43, [[7]](#ref-7) among them. Usual design: fusion without within-utterance weights, 203 of 223. Read in full: [[9]](#ref-9), [[12]](#ref-12) (Sec. 3), [[4]](#ref-4), [[10]](#ref-10), [[11]](#ref-11), [[8]](#ref-8), [[2]](#ref-2) (Tables 2, 3, 5; state of the art), [[3]](#ref-3) (Table 1), [[5]](#ref-5) (Tables 2, 5), [[6]](#ref-6) (prior); [[7]](#ref-7) ([concurrent], Table 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, P., Chung, C., Huang, C., Wang, J., Wang, H. “Robust Audio-Visual Speech Recognition Using Noise-Resilient Attention and Dynamic Feature Fusion.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-8670830/v1](https://doi.org/10.21203/rs.3.rs-8670830/v1). Target; Research Square v1, posted 30 April 2026. [wiki: doi-10.21203-rs.3.rs-8670830-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-8670830-v1/article.md) [wiki: rsquare-8670830-avsrnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rsquare-8670830-avsrnoise/article.md)
2. <a id="ref-2"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior; best prior at -10 dB MUSAN babble (Table 5) and with CMA the best babble average (Table 3); cited by the target as [15]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition) [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; 4.0% at 0 dB MUSAN babble (Table 1; Whisper-Flamingo Table A2). [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
4. <a id="ref-4"></a>Sterpu, G., Harte, N. “AV Taris: Online Audio-Visual Speech Recognition.” *arXiv preprint*, 2020. arXiv:[2012.07467](https://arxiv.org/abs/2012.07467). Prior; windowed cross-modal attention (2B + 1 frames). [wiki: arxiv-2012.07467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.07467/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; source of the target's AV-HuBERT rows (Table 5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)
6. <a id="ref-6"></a>Hu, Y., Chen, C., Li, R., Zou, H., Chng, E. S. “MIR-GAN: Refining Frame-Level Modality-Invariant Representations with Adversarial Network for Audio-Visual Speech Recognition.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (ACL)*, 2023, 11610-11625. doi:[10.18653/v1/2023.acl-long.649](https://doi.org/10.18653/v1/2023.acl-long.649). arXiv:[2306.10567](https://arxiv.org/abs/2306.10567). Prior; the target's backbone and baseline; cited as [13]. [wiki: arxiv-2306.10567](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10567/article.md)
7. <a id="ref-7"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026, 7506-7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). LRS3-mixed babble rows in its Table 2, LLM decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md) [wiki: isca-su26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su26_interspeech/article.md)
8. <a id="ref-8"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; per-time-step reliability scores (AV-RelScore). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
9. <a id="ref-9"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-7. doi:[10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; cited by the target as [16]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-noise-robust-audio-visual-speech-recognition-via-router-gated-cross-modal-feature-fusion) [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
10. <a id="ref-10"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; stream entropy as confidence for local weights. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
11. <a id="ref-11"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; entropy-based per-step modality weights. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
12. <a id="ref-12"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st Workshop & Challenge on Subtle Visual Computing (SVC '25), co-located with the 33rd ACM International Conference on Multimedia*, 2025. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Prior; confidence mask enhancing audio features; not cited by the target. [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
