# CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization

Detao Bai, Xihan Wei, Liefeng Bo, Zhiheng Ma. arXiv preprint (tech report), 2025. arXiv: [2505.03186](https://arxiv.org/abs/2505.03186)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2 overt speech video, MUSAN noise | Overt audio-visual corpora |  | ● Standard (Two-speaker mixtures simulated for separation.) |
| M02 Teacher signal | Transcripts plus frame-level sync loss | Transcripts only |  | ● Standard (Gain 22.5% to 20.4% lip-reading WER, one run each.) |
| M03 Train / calibrate | AV-HuBERT init; trained through frozen Whisper | Self-supervised pre-training, fine-tuning |  | ● Standard (Encoder trained end to end; 223 labelled hours.) |
| M04 Use-time act | Overt, offline | Overt, offline |  | ● Standard (–) |
| M05 Sensing | Mouth crops 25 fps; log-Mel 16 kHz | Mouth crops, log-Mel |  | ● Standard (Whisper audio preprocessing.) |
| M06 Decoding | Frozen Whisper behind a trained adapter | Decoder trained with the recognizer | 429 of 441 | ● Standard (Design extends Whisperer; noisy comparison unmatched.) |
| M07 Runtime aids | No external LM; beam 3 | No external LM |  | ● Standard (Whisper's decoder carries the language prior.) |
| M08 Output | Text; separated speech; speaker scores | Text |  | ● Standard (–) |
| M09 Confirmation | None | – |  | – Not applicable (Offline study.) |
| M10 Correction | None | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2 transcripts; simulated noise | Corpus transcripts |  | ● Standard (Test babble source not named.) |
| M12 Evaluation | WER, SDRi, PESQ, mAP; one run each; numbers changed v1 to v2 | WER on LRS2/LRS3 |  | ● Standard (Clean lead 0.13 points over Whisper-Flamingo.) |
| M13 Hardware & limits | 120M/360M trainable; two A100 | Parameter counts |  | ● Standard (–) |

</details>

## Verdict

At its first release in 2025 the clean LRS2 audio-visual word error rate (WER) of 1.27% [[1]](#ref-1) was level with the best earlier result, Whisper-Flamingo's 1.4%, whose audio-only fine-tuned Whisper scored 1.3% [[2]](#ref-2), and none of 9 later LRS2 studies reports a lower value (Appendix); its lip-reading WER, 22.0% in the first version and 20.5% in the revision nine days later, trailed RAVEn with self-training, 19.3% without a language model on the same 223 labelled hours [[3]](#ref-3). The noisy result, 4.4% WER with babble at 0 dB in the first version and 2.6% in the revision, is never compared with earlier audio-visual systems; the nearest earlier LRS2 figure, 5.0% [[4]](#ref-4), [[5]](#ref-5), uses other noise. Both changed components are standard: the frozen-Whisper decoder extends Whisperer [[6]](#ref-6), and the synchronization loss's 0.26-point noisy gain is not clearly above run noise<!--calc-->. The "state of the art" and "data-efficient" wording overreaches (Table 1, Tables 4-5).

## Against the field, component by component

### M06 Decoding: a frozen Whisper fed by a trained audio-visual encoder

**Usual approach:** 429 of 441 earlier lip-reading and audio-visual recognizers train their text decoder with the recognizer (Appendix), as VATLM does [[7]](#ref-7); 12 decode with a pretrained audio recognizer, among them Whisperer, which keeps "the Whisper model weights frozen" [[6]](#ref-6), and Whisper-Flamingo, which feeds frozen AV-HuBERT features into a fine-tuned Whisper [[2]](#ref-2). For noisy input CoGenAV freezes the original Whisper and trains the AV-HuBERT-initialised encoder end to end (Sec. 3.3); the clean 1.27% instead freezes the encoder and uses a Whisper fine-tuned on LRS2 audio with a 10M-parameter adapter (Sec. 4.2.2).

**State of the art:** CoGenAV itself (2025) on clean LRS2, 1.27%; Whisper-Flamingo (2024) reached 1.4% [[2]](#ref-2) and [later] USR 2.0 (2026) 1.3% [[8]](#ref-8).

The noise condition is not matched. The paper does not name its test babble (Table 2), and only its fine-tuned Whisper figure (20.6%) coincides with Whisper-Flamingo's; its zero-shot Whisper scores 34.2% at 0 dB and 6.4% clean (Tables 2-3), against 42.3% and 5.2% at beam 1 for Whisper-Flamingo. Whisper-Flamingo ranges from 11.9% to 16.4% at 0 dB across three babble sources, and the Audio-Visual Efficient Conformer, trained with "babble noise from the NoiseX corpus" [[4]](#ref-4), is tabulated at 5.0% [[5]](#ref-5). The first version's 4.4% is under a point from that figure<!--calc-->. Verdict standard: Whisperer trained lip features into a frozen Whisper and fine-tuned the AV-HuBERT encoder before this paper [[6]](#ref-6).

### M02 Training-only supervision: frame-level synchronization loss

**Usual approach:** LRS2 lip readers train on transcripts. CoGenAV scores pooled frame-wise cosine similarity with binary cross-entropy (Sec. 2.1-2.2.1, after SyncNet). Frame-level audio-visual training signals for LRS2 lip reading predate it: Ma et al. "contrast visual features at each time step to the corresponding audio features" [[9]](#ref-9), and SyncVSR's encoder "learns to generate discrete audio tokens from a video sequence" [[10]](#ref-10).

**State of the art:** at 223 labelled LRS2 hours without a language model, [concurrent] USR (2024) reaches 16.0% with "greedy pseudo-labelling" [[11]](#ref-11), 4.5 points below the revised 20.5% and 6.0 below the first version's 22.0%<!--calc-->; with 656 labelled hours, [later] USR 2.0 reaches 12.6% [[8]](#ref-8).

With modality dropping fixed, the loss moves lip-reading WER from 22.5% to 20.4% and noisy audio-visual WER from 3.26% to 3.0% (Table 7), one run each. SyncVSR reports a standard deviation below 0.5 points on this benchmark [[10]](#ref-10), so the first gain likely exceeds run noise and the second may not<!--calc-->. The authors note alignment is good "even when only using" the generative loss (Sec. 5.1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 overt speech video, MUSAN noise | Overt audio-visual corpora | – | standard |
| M02 Training-only supervision | Transcripts plus frame-level sync loss | Transcripts only | – | standard |
| M03 Training and adaptation | AV-HuBERT init; trained through frozen Whisper | Self-supervised pre-training, fine-tuning | USR 16.0% lip reading, 223 labelled h, no LM [[11]](#ref-11) | standard |
| M04 Use-time action | Overt, offline | Overt, offline | – | standard |
| M05 Sensors | Mouth crops 25 fps; log-Mel 16 kHz | Mouth crops, log-Mel | – | standard |
| M06 Processing and decoding | Frozen Whisper behind a trained adapter | Decoder trained with the recognizer (429) | 1.27% clean (this paper); Whisper-Flamingo 1.4% [[2]](#ref-2) | standard |
| M07 Lexicon and LM | No external LM; beam 3 | No external LM | – | standard |
| M08 Output | Text; separated speech; speaker scores | Text | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | LRS2 transcripts; simulated noise | Corpus transcripts | – | standard |
| M12 Evaluation | WER, SDRi, PESQ, mAP; one run each; numbers changed v1 to v2 | WER on LRS2/LRS3 | – | standard |
| M13 Device and cost | 120M/360M trainable; two A100 | Parameter counts | – | standard |

## Where the claims outrun the evidence

- Headline numbers changed between versions without explanation: lip reading 22.0% to 20.5%, noisy 4.4% to 2.6%, zero-shot noisy Whisper 38.17% to 34.2% (Table 1, Table 2 in each version). The first version claimed a clean state of the art without listing Whisper-Flamingo's 1.4%.
- Table 1 lists systems "trained exclusively on the LRS2 dataset" but omits RAVEn with self-training (19.3% without, 17.9% with a language model) [[3]](#ref-3) and VATLM Large (24.3%) [[7]](#ref-7); the paper cites USR elsewhere (Table 3) yet leaves out its 16.0% [[11]](#ref-11).
- "223 hours" and "15× less training data" (Sec. 4.2.2) count labelled LRS2 hours only; the encoder starts from AV-HuBERT, pre-trained on 1759 unlabelled hours, and the decoder is Whisper, trained on 680k hours [[6]](#ref-6).
- The clean lead over Whisper-Flamingo is 0.13 points<!--calc-->, with beam 3 (Sec. 3.3) against beam 1 and no repeated runs.
- CoGenAV features replace AV-SepFormer's "default 512D visual encoder" (Sec. 2.3.2), so the 1.6 dB gains "over Av-HuBERT" (Sec. 4.3, 4.4) are gains over that encoder (16.0 against 14.4 dB, 9.0 against 7.4 dB SDRi). Against AvSepChain, which uses AV-HuBERT, the margin is 0.3 dB SDRi<!--calc-->, and AvSepChain keeps the higher PESQ (3.26 against 3.23; Table 4).

## What the field needs next

- M06: noisy LRS2 test mixtures released and earlier systems run on them.
- M12: LRS2 comparisons with self-trained and pseudo-labelled systems at matched labelled and unlabelled hours, with repeated runs.

## Questions for the authors

- Which babble noise and clips were used at test in Table 2, and do they overlap with the MUSAN babble used in training?
- What changed between the first and revised versions that lowered lip-reading WER from 22.0% to 20.5%?

## Appendix: literature search

Target first public 2025-05 (arXiv v1, 6 May 2025; v2 15 May 2025). Prior: before 2024-11; [concurrent]: 2024-11 to 2025-11; [later]: after.

- M06, topic pretrained-speech-recognizer-decoding-visual-features. Inclusion rule: visual and audio-visual speech recognizers with text output, versions merged by record, target excluded, classified by whether the weights of a pretrained audio speech recognizer, frozen or fine-tuned, decode video-derived features or features fused into it; a recognizer used only as teacher, pseudo-labeller, scorer or separate audio branch is excluded; known prior designs outside the population are added (u-HuBERT, AVFormer). Counts: slot-filled 7,345 unique studies; keyword matches 740 unique studies (prior 438, [concurrent] 59, [later] 95, date unresolved 79, undated 68); Whisperer, undated in its record, is dated by its Interspeech 2024 proceedings and counted as prior. Prior population 439, plus 2 known designs: 441. Pretrained recognizer as decoder: 12 of 441 (8 video-only, 4 audio-visual), keyword matches decided per study and studies without a match counted under the usual design (pattern match tier); usual design 429 of 441. Read: [[6]](#ref-6), [[2]](#ref-2), [[12]](#ref-12), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), [[7]](#ref-7), [[11]](#ref-11), [[8]](#ref-8). Later LRS2 studies examined at their result tables: 9; lowest later values 12.6% visual-only and 1.3% audio-visual (USR 2.0). Earlier LRS2 audio-visual results at 0 dB with other noise: 5.0% (AVEC), 6.2% (AV-RelScore, as tabulated by AD-AVSR), 9.50% (P&U net, external language model) [[12]](#ref-12). Known-item recall 1.0 (2 of 2 cited decoders that reuse a pretrained recognizer).
- M02, frame-level synchronization loss: no topic table and no count; deciding priors read: [[9]](#ref-9), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bai, D., Wei, X., Bo, L., Ma, Z. “CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization.” *arXiv preprint (tech report)*, 2025. arXiv:[2505.03186](https://arxiv.org/abs/2505.03186). Target. [wiki: arxiv-2505.03186](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.03186/article.md)
2. <a id="ref-2"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Proc. Interspeech*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; best earlier clean LRS2 audio-visual WER and LRS2 babble results with Whisper-Medium. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
3. <a id="ref-3"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; best earlier LRS2 lip-reading WER at 223 labelled hours. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
4. <a id="ref-4"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; LRS2 audio-visual recognition trained with NoiseX babble. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
5. <a id="ref-5"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st International Workshop & Challenge on Subtle Visual Computing*, 2025, 3-11. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Concurrent; tabulates earlier LRS2 results under noise. [concurrent] [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)
6. <a id="ref-6"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Proc. Interspeech*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). Prior; frozen Whisper decodes lip features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-models-are-strong-lip-readers) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md) [wiki: isca-prajwal24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24_interspeech/article.md)
7. <a id="ref-7"></a>Zhu, Q., Zhou, L., Zhang, Z., Liu, S., Jiao, B., Zhang, J., et al. “VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning.” *IEEE Transactions on Multimedia*, 2024, 26, 1055-1064. doi:[10.1109/TMM.2023.3275873](https://doi.org/10.1109/TMM.2023.3275873). arXiv:[2211.11275](https://arxiv.org/abs/2211.11275). Prior; LRS2 lip reading with 223 labelled hours. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni) [wiki: arxiv-2211.11275](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2211.11275/article.md)
8. <a id="ref-8"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; lowest LRS2 lip-reading WER with 656 labelled hours. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
9. <a id="ref-9"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior; frame-level audio-visual contrast, evaluated on LRS2 lip reading. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
10. <a id="ref-10"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; frame-level audio-token targets for lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Concurrent; lowest LRS2 lip-reading WER at 223 labelled hours. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
12. <a id="ref-12"></a>Wang, J., Qian, X., Li, H. “Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception.” *IEEE Transactions on Audio, Speech and Language Processing*, 2025, 11-22. doi:[10.1109/TASLP.2024.3507575](https://doi.org/10.1109/TASLP.2024.3507575). arXiv:[2209.01768](https://arxiv.org/abs/2209.01768). Prior; LRS2 audio-visual WER with 0 dB babble. [wiki: arxiv-2209.01768](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01768/article.md)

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
- [`components/M06/pretrained-speech-recognizer-decoding-visual-features.csv`](../../components/M06/pretrained-speech-recognizer-decoding-visual-features.csv): M06 topic "pretrained-speech-recognizer-decoding-visual-features", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 429, 6 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
