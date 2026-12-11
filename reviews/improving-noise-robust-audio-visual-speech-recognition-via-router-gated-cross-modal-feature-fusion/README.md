# Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion

DongHoon Lim, YoungChae Kim, Dong-Hyun Kim, Da-Hee Yang, Joon-Hyuk Chang. IEEE ASRU, 2025. [doi:10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748) [arXiv:2508.18734](https://arxiv.org/abs/2508.18734)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 speech; VoxCeleb2 and LRS3 pre-training | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Sequence-to-sequence cross-entropy on transcripts | Transcript supervision |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Public AV-HuBERT Base; LRS3 433 h clean or with MUSAN at 0 dB; router pre-trained separately | Pre-trained encoder, noise-augmented fine-tuning |  | ● Standard (The router adds MARLIN, AudioMAE and LRS3 pre-training that the baseline lacks.) |
| M04 Use-time act | Voiced speech; clean, synchronized video assumed | Voiced speech |  | ● Standard (Audio-only corruption, as the authors state (Sec. III-D).) |
| M05 Sensing | Microphone and mouth crops | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Token-wise audio-reliability gate from a frozen cross-modal router on gated cross-attention in every decoder layer | Fusion without within-utterance weights | 177 of 177 | ● Standard (19 of 196 earlier AVSR decoders weight streams within the utterance, incl. per-token weights in UADF [@chen2024uadf] and MoHAVE's token-level router [@kim2025mohave]; on Whisper-Flamingo the router adds 0.64 points over the existing tanh gate.) |
| M07 Runtime aids | No language model mentioned | Varies |  | ● Standard (Unchanged.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS3 transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Clean and MUSAN babble, music, natural at 10, 5, 0 dB; own baselines; one value per cell | One WER per noise condition |  | ● Standard (The 433-hour baseline is worse at 0 dB babble than the paper's own 30-hour run (14.11% vs 13.48%); AV-HuBERT Base at 433 h averages 3.29% [@kim2025mohave].) |
| M13 Hardware & limits | Offline; router encoders run at test time | Offline benchmark |  | ✕ Not reported (Inference cost of the router is not reported.) |

</details>

## Verdict

At publication the router-gated model [[1]](#ref-1) was below the best on noisy LRS3: its best 0 dB MUSAN-babble WER, 12.30% (Whisper-Flamingo Small; 12.68% with AV-HuBERT Base), compares with 4.0% for CMA [[2]](#ref-2) and 5.0% for Whisper-Flamingo Large [[3]](#ref-3); with the same Base encoder at 433 hours, AV-HuBERT Base reached 6.1% there and 3.29% over the ten conditions, against 7.18% [[4]](#ref-4)<!--calc-->; the best value now is 1.70% [[5]](#ref-5) [later]. The one changed component, a token-wise audio-reliability gate on gated cross-attention in every decoder layer, is standard: 19 of 196 earlier AVSR decoders already weight the streams within the utterance, learned or reliability-driven, among them UADF's per-token weights and MoHAVE's token-level router (Appendix). New are the signal, agreement between a visual latent and its prediction from audio in a frozen router that reuses a deepfake-detection architecture, retrained on LRS3, and its use inside gated cross-attention. The claim of outperforming AV-HuBERT rests on a 433-hour baseline weaker than the paper's own 30-hour one. On AV-HuBERT no ablation keeps gated cross-attention with a constant local gate (Table III), and no test varies noise within an utterance.

## Against the field, component by component

### M06 Processing: reliability-gated cross-attention

**Usual approach:** 177 of 196 earlier AVSR decoders fuse without weights that vary within the utterance, with weights fixed per condition or utterance or none (keyword-bounded, Appendix). The 19 that do include 10 neural designs: per-time-step reliability scores in AV-RelScore [[6]](#ref-6), time-variant reliability measures in a decision fusion net [[7]](#ref-7), token-level uncertainty weights in UADF [[8]](#ref-8), which the paper calls frame- or clip-level (Sec. I), and MoHAVE's token-level router over audio and visual experts [[4]](#ref-4).

**State of the art:** On LRS3 at 0 dB MUSAN babble, 1.70% WER at 433 hours from Whisper Medium with LLaMA2-7B and visual-unit refinement, babble built as in Whisper-Flamingo (2026) [[5]](#ref-5) [later]; before the paper, 4.0% for CMA, a Large noise-pretrained model (2024) [[2]](#ref-2). The paper's best cell is about 3.1 times that value<!--calc-->. Model size does not explain it: AV-HuBERT Base at 433 hours, with noise-augmented pre-training, gives 6.1% at 0 dB babble against 12.68% (MoHAVE Table 5).

Against its own baselines the gain holds (LRS3 433 hours): 8.60% to 7.18% for AV-HuBERT Base and 4.49% to 3.85% for Whisper-Flamingo, whose baseline already has a scalar tanh gate, so there the router's local gate adds 0.64 points (Tables I-II)<!--calc-->. The router also adds MARLIN and AudioMAE pre-training (Sec. IV-A). UADF, the closest design, is cited but not compared. Verdict: standard.

### M12 Evaluation: a baseline weaker than its own subset run

**Usual approach:** one WER per noise type and SNR against an own or copied baseline [[9]](#ref-9) [[3]](#ref-3) [[8]](#ref-8) [[2]](#ref-2) [[4]](#ref-4); babble files and mixing differ between papers.

**State of the art:** AV-HuBERT Base at 433 hours (2025): 6.1% at 0 dB babble and 3.29% over the paper's ten conditions [[4]](#ref-4)<!--calc-->.

The paper's own 30-hour models beat its 433-hour ones at 0 dB babble: 13.48% and 11.40% (Table III) against 14.11% and 12.68% (Table I), with 14 times the labels<!--calc-->. Its noise-fine-tuned 433-hour baseline is also worse on clean speech, 5.47%, than the published 30-hour Base, 4.2% (Table 6) [[9]](#ref-9); the clean cell involves no noise files. This undoes "outperforming AV-HuBERT on LRS3" (Sec. V). Over ten conditions that 30-hour Base averages 6.57% and Large 2.59% with clean pre-training (2.32% noisy)<!--calc-->, though Shi mixes noise with probability 0.25. The 42.67% headline compares clean-fine-tuned models (Table I). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 speech; VoxCeleb2 and LRS3 pre-training | Voiced speech | – | standard |
| M02 Training-only supervision | Sequence-to-sequence cross-entropy on transcripts | Transcript supervision | – | standard |
| M03 Training and adaptation | Public AV-HuBERT Base; LRS3 433 h clean or with MUSAN at 0 dB; router pre-trained separately | Pre-trained encoder, noise-augmented fine-tuning | – | standard |
| M04 Use-time action | Voiced speech; clean, synchronized video assumed | Voiced speech | – | standard |
| M05 Sensors | Microphone and mouth crops | Camera plus microphone | – | standard |
| M06 Processing and decoding | Token-wise audio-reliability gate from a frozen cross-modal router on gated cross-attention in every decoder layer | Fusion without within-utterance weights (177) | [[5]](#ref-5) 1.70% WER at 0 dB MUSAN babble, LRS3 433 h, Whisper Medium with LLaMA2-7B (2026) | standard |
| M07 Lexicon and LM | No language model mentioned | Varies | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS3 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Clean and MUSAN babble, music, natural at 10, 5, 0 dB; own baselines; one value per cell | One WER per noise condition | – | standard |
| M13 Device and cost | Offline; router encoders run at test time | Offline benchmark | – | not reported |

## Where the claims outrun the evidence

- "Both the router and gating mechanism contribute" (Abstract): on AV-HuBERT the row fed the wrong modality's score reaches 7.17%, 0.50 points from the full model's 6.67%, on 30 hours with no repeated runs (Table III, p. 6)<!--calc-->.
- In Table III the clean gain (6.02% to 4.28%, 29%) exceeds the average gain (14%)<!--calc-->, but the clean column comes from clean-fine-tuned models (p. 6), so this only suggests added visual capacity rather than noise awareness.
- Token-level reliability: the router cuts 16 frames per 3.2 s clip into 2-frame tubelets (p. 4), one position per 0.4 s before interpolation<!--calc-->, and Fig. 3 averages scores per noise condition only.
- LRS2 generalisation (Sec. IV-B): with noise fine-tuning the average gain is 3.15%, and at 0 dB babble the router is worse, 25.00% against 24.09% (Table I, p. 5).
- The authors assume clean, synchronized video (p. 4); since the score also falls for audio-visual misalignment (p. 3), a delayed video would raise visual weight, an untested case.

## What the field needs next

- M06: the router gate against a constant local gate, UADF [[8]](#ref-8) and AV-RelScore [[6]](#ref-6) on one backbone, under noise that switches within an utterance.
- M12: published AV-HuBERT checkpoints [[9]](#ref-9) rerun on the paper's noise files; repeated runs for Table III.

## Questions for the authors

- How does the router score utterances longer than one 3.2 s clip?
- Which MUSAN files build the test noise, and are they disjoint from the fine-tuning noise?
- Is the Whisper-Flamingo baseline the released checkpoint or fine-tuned for 20K steps like the router variant?
- How were checkpoints selected, and how many runs underlie each cell?

## Appendix: literature search

- Dating and population: target first public 2025-08-26 (arXiv:2508.18734 v1); prior before 2025-02-26, [concurrent] 2025-02-26 to 2026-02-26, [later] after; dated by day from the arXiv v1 listing in boundary months (the reference list labels by month, so [[4]](#ref-4), v1 11 Feb 2025, carries [concurrent] there but counts as prior), else month from the arXiv id or venue, else year (2025 or 2026 without a month: date unresolved). One shared population for both topics: AVSR decoders named in the title or study summary, with surveys, datasets without decoders, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed, versions merged (five pairs), target excluded: 269 unique studies (196 prior, 29 [concurrent], 38 [later], 6 date unresolved). Same-group work: none among the prior AVSR decoders.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: decoders of the shared population classified by whether the fusion weights vary within the utterance (per frame, time step or decoded token), learned or driven by a reliability signal; per-condition, per-utterance, per-speaker and fixed weights, related-work mentions and reference entries excluded; gated cross-attention counted separately. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies with keyword matches. Main-text keyword matches before classification and merging: reliability or stream-weight wording 83 prior and 11 [concurrent]; reliability-driven weighting wording 64 and 7; within-utterance weighting wording 24 and 1; gated cross-attention 2 and 4; all classified. Uses: 19 of 196 prior, 9 statistical (HMM-era) and 10 neural ([[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4) among them); 0 of 29 [concurrent]; gated cross-attention 2 prior (among them [[3]](#ref-3), scalar gate) and 2 [concurrent], none with a reliability signal. Usual design: fusion without within-utterance weights, 177 of 196; studies without a keyword match count as lacking the design. Read in full: [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[9]](#ref-9), [[2]](#ref-2) (Table 1), [[4]](#ref-4) (Tables 2 and 5) (prior); [[5]](#ref-5) ([later], state of the art). Known-item recall 0.85: 11 of 13 AVSR decoders cited by the target; Glotin et al. 2001 and Tao and Busso 2018 have no entry.
- M12, avsr-noise-and-run-variability-protocol (topic table, appended). Inclusion rule: decoders of the shared population tested with MUSAN noise added to the audio at stated SNRs; every main-text MUSAN keyword match classified (23 prior). Counts: 6,960 unique studies slot-filled for M12; topic table 349 unique AVSR studies with keyword matches. MUSAN noise on LRS3 or its English MuAViC portion: 18 of the 23 prior matches, plus UADF, which cites the MUSAN corpus for its babble. Read with this protocol: [[9]](#ref-9), [[3]](#ref-3), [[8]](#ref-8), [[2]](#ref-2), [[4]](#ref-4), each with one value per cell. Known-item recall 1.0 (3 of 3 cited studies with this protocol).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-7. doi:[10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Target; values from arXiv:2508.18734 v1 (26 Aug 2025); published at IEEE ASRU 2025. [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
2. <a id="ref-2"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *2024 IEEE Spoken Language Technology Workshop (SLT)*, 2024, 447-454. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; best earlier 0 dB MUSAN-babble value on LRS3 433 h, 4.0% (Large, noise-augmented pre-training; Table 1). [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
3. <a id="ref-3"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024, 2420-2424. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; gated cross-attention backbone of the target's second system; MUSAN noise values from Table A2 (Large; 5.0% at 0 dB babble with beam 15). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
4. <a id="ref-4"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior (arXiv v1 11 Feb 2025); token-level inter-modal router over audio and visual expert groups, noisy LRS3; AV-HuBERT-BASE at 433 h in Tables 2 and 5. [concurrent] [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
5. <a id="ref-5"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026, 7506-7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). Later; best value read at 0 dB MUSAN babble on LRS3 433 h (Table 3); Whisper Medium with LLaMA2-7B, babble as in Whisper-Flamingo. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md) [wiki: isca-su26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su26_interspeech/article.md)
6. <a id="ref-6"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; per-time-step reliability scores per stream (AV-RelScore); cited by the target as [4]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Fusing Information Streams in End-to-End Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 3430-3434. doi:[10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553). arXiv:[2104.09482](https://arxiv.org/abs/2104.09482). Prior; time-variant reliability measures in an end-to-end decision fusion net. [wiki: arxiv-2104.09482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.09482/article.md)
8. <a id="ref-8"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; deciding prior for M06 (token-level uncertainty fusion weights per decoding step; LRS3 AVSR with MUSAN babble, Table 6); cited by the target as [5]. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
9. <a id="ref-9"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; AV-HuBERT Base and Large under MUSAN babble, music and natural noise by SNR (Tables 5-6). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)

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
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
