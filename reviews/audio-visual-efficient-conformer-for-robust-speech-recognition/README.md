# Audio-Visual Efficient Conformer for Robust Speech Recognition

Maxime Burchi, Radu Timofte. IEEE/CVF WACV, 2023. [DOI:10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229) · [arXiv:2301.01456](https://arxiv.org/abs/2301.01456)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2, LRS3; LRW pretraining | LRS2/LRS3 lineage |  | ● Standard (Taken from the LRS2/LRS3 lineage.) |
| M02 Teacher signal | CTC every 3 blocks | Final-output loss only, prior n=137 | 137 of 137 | ● Standard (No prior intermediate-layer CTC in lip reading (Appendix); gain shown once, loss and feedback path not separated.) |
| M03 Train / calibrate | LRW init, SWA; no seeds | As in Ma et al. (2021) |  | ● Standard (A lone run per row; no held-out LRS2 validation split in the released configs.) |
| M04 Use-time act | Overt speech; A, V or AV; added noise | Overt speech, offline |  | ● Standard (Taken from the LRS2/LRS3 lineage.) |
| M05 Sensing | Mouth crop, 16 kHz audio | LRS2/LRS3 lineage |  | ● Standard (Audio feature normalisation off in the released code.) |
| M06 Decoding | Efficient Conformer, patch attention | Recurrent or Transformer named, prior n=47 |  | ● Standard (Conformer lineage of Ma et al. (2021); downsampling stages and patch attention new to lip reading (Appendix), each shown once.) |
| M07 Runtime aids | 6-gram, GPT rescoring | As in Ma et al. (2021) |  | ● Standard (LM pretrained on the LibriSpeech LM corpus.) |
| M08 Output | 256 BPE tokens | Text output |  | ● Standard (Taken from the LRS2/LRS3 lineage.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2/LRS3 test transcripts | Corpus references |  | ● Standard (Speaker overlap not stated.) |
| M12 Evaluation | No spread; 8 noises, 6 SNRs | One WER, no repeats, prior n=47 | 44 of 47 | ● Standard (Typical of the field; omits stronger prior LRS3 rows.) |
| M13 Hardware & limits | FLOPs, CPU inverse RTF | Not compared |  | ● Standard (FLOPs named in 2 of 47 prior LRS2/LRS3 decoders (Appendix).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the supervision (M02: CTC every three encoder blocks, predictions fed forward) and the encoder (M06: Efficient Conformer back-ends, patch attention). Both are standard: no prior lip-reading or AVSR decoder trains with intermediate-layer CTC (0 of 137, Appendix), but the visual-only gains of 3.57 and 4.33 points (9.5% and 9.6% relative, inference; Table 7) come from a lone run each, loss and feedback path added together. The LRS3 state-of-the-art claim (1.8%) fails on public data: self-supervised AV-HuBERT had 1.4% [[2]](#ref-2), below the target's 1.9% without a language model too; on LRS2 the target's 2.5% without one beats 2.6% without one [[3]](#ref-3). The four-times-fewer-steps claim rests (inference) on 50- against 200-epoch ablations in which the audio-visual model without Inter CTC trails audio-only (2.87% / 2.54% against 2.83% / 2.13%, Table 7).

## Against the field, component by component

### M02 Training-only supervision: intermediate CTC losses

**Usual approach:** a loss on the final output only (CTC, attention, hybrid or transducer) in 137 of 137 prior sentence-level lip-reading and AVSR decoders (pattern match, 1 hit read: CTC alignment paths; Appendix); the one prior with intermediate-layer losses regresses pretrained ASR and VSR features [[4]](#ref-4). The paper adds CTC every three blocks, the audio-ASR designs of [[5]](#ref-5) and [[6]](#ref-6) (§2.3).

**State of the art:** [later] USR 2.0 (2026): 17.6% LRS3 visual-only WER, best with public data and no external language model, 656 labelled and 2,649 unlabelled hours [[7]](#ref-7); the [concurrent] LP Conformer has 12.8% on 100k non-public hours [[8]](#ref-8). At the target's date AV-HuBERT had 26.9% with 433 labelled and 1,759 unlabelled hours [[9]](#ref-9), against the target's 37.5% (Table 5), which omits it.

The authors' "first work" claim (§1) holds for visual speech recognition: 0 of 137 prior and 0 of 44 [concurrent] decoders (Appendix). Visual-only WER falls from 37.39% to 33.82% (LRS2) and from 44.96% to 40.63% (LRS3); audio-visual from 2.87% to 2.58% and 2.54% to 1.99%; audio-only not at all (2.83% to 2.84%, Table 7). Five of 217 [later] decoders adopted the loss (Appendix). Verdict: standard.

### M06 Processing: Efficient Conformer back-ends and patch attention

**Usual approach:** of 47 prior LRS2/LRS3 decoders, 44 name a recurrent encoder, 36 a Transformer and 11 a Conformer (mention counts); 4 use a Conformer encoder on reading, among them [[10]](#ref-10) (Appendix); [concurrent] studies, 19 of 34. Progressive downsampling, grouped and patch attention appear in 0 of 137 prior and 0 of 44 [concurrent] decoders (Appendix); the design is the first author's audio-only Efficient Conformer [[11]](#ref-11), patch attention MViT pooling attention (§2.2).

**State of the art:** [later] AVWhisper-LoRA (2025): 0.56% LRS3 audio-visual WER, Whisper Large-V2 adapted on 433 labelled hours, its audio-only 0.54% [[12]](#ref-12). At the target's date: 1.4% with 433 labelled and 1,326 unlabelled hours [[2]](#ref-2).

The Efficient Conformer visual back-end lowers WER from 39.53% to 37.39% (LRS2) and from 47.14% to 44.96% (LRS3) against a Conformer (Table 6), a lone run at 50 epochs. Patch attention matches grouped attention (2.83% / 2.13% against 2.82% / 2.13%) at 7.54 instead of 8.06 billion FLOPs (Table 9), tested only in the first audio stage. The [concurrent] Auto-AVSR, a plain Conformer, reaches 0.9% LRS3 audio-visual WER on 3,448 hours [[13]](#ref-13). Verdict: standard.

### M12 Evaluation: noise protocol and comparison rows (incidental)

**Usual approach:** one WER per system, no repeated runs, in 44 of 47 prior LRS2/LRS3 decoders (3 repeat training, among them [[4]](#ref-4)); 21 name an SNR test and 4 three or more noise types (pattern match; Appendix). The paper tests eight noise types at six SNRs on LRS3 (Table 10), no spread.

**State of the art:** under NoiseX babble at 0 dB on LRS3, the [concurrent] Conformer of Chang et al. (2022) reaches 1.9% ± 0.36 with 100k YouTube hours [[14]](#ref-14); the prior best was 2.9% with 90k hours [[15]](#ref-15). The target reaches 4.9% when trained with babble, 14.8% without (Table 10).

On LRS2 babble at -5 dB it reaches 9.7% against 16.3% for Ma et al., both trained with babble (§3.5), but 25% untrained (Table 11). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3; LRW pretraining | LRS2/LRS3 lineage | – | standard |
| M02 Training-only supervision | CTC every 3 blocks | Final-output loss only, prior n=137 (pattern match 137) | [[7]](#ref-7) (2026): LRS3 VSR 17.6%, public data, no LM | standard |
| M03 Training and adaptation | LRW init, SWA; no seeds | As in Ma et al. (2021) | – | standard |
| M04 Use-time action | Overt speech; A, V or AV; added noise | Overt speech, offline | – | standard |
| M05 Sensors | Mouth crop, 16 kHz audio | LRS2/LRS3 lineage | – | standard |
| M06 Processing and decoding | Efficient Conformer, patch attention | Recurrent or Transformer named, prior n=47 | [[12]](#ref-12) (2025): LRS3 AV 0.56%, Whisper-based | standard |
| M07 Lexicon and LM | 6-gram, GPT rescoring | As in Ma et al. (2021) | – | standard |
| M08 Output | 256 BPE tokens | Text output | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS2/LRS3 test transcripts | Corpus references | – | standard |
| M12 Evaluation | No spread; 8 noises, 6 SNRs | One WER, no repeats, prior n=47 (pattern match 44) | [[14]](#ref-14) (2022): 1.9% NoiseX babble 0 dB | standard |
| M13 Device and cost | FLOPs, CPU inverse RTF | Not compared | – | standard |

## Where the claims outrun the evidence

- "state-of-the-art performance of 2.3% and 1.8% on the LRS2 and LRS3 test sets" (§4) holds on LRS3 only among supervised public-data rows: Table 5 omits AV-HuBERT's 1.4% [[2]](#ref-2); on 90k non-public hours Serdyuk et al.'s 2022 follow-up reached 1.6%, its audio-only also 1.6% [[15]](#ref-15). The 1.8% uses a language model pretrained on the LibriSpeech LM corpus (§3.2).
- Four times fewer steps (§1, §3.3) matches the ablation schedules (§3.4, inference); the final models train 70 and 200 epochs (§3.2), 2.9 times (inference).
- The authors concede they "still lack behind Ma et al." visual-only (§3.3); Table 5 sets their lone runs against Ma et al.'s best of ten (34.7% on LRS3), whose mean is 34.9% ± 0.2 [[4]](#ref-4).

## What the field needs next

- M02: intermediate CTC with and without feedback, against intermediate feature regression [[4]](#ref-4) at equal hours, three or more seeds.
- M06: patch attention in the visual and fused stages.

## Questions for the authors

- Which split tuned the hyperparameters? The released configs train on LRS2 pretrain, train and val, leaving no LRS2 validation split, and log both test sets during training (configs/LRS23/AV/EffConfInterCTC.py); checkpoints are fixed weight-averaging ranges (eval_models.sh).
- How many runs and seeds stand behind each row?
- How were noise clips mixed?

## Appendix: literature search

- Shared population for all topics: the 900 candidate folders of the published table sentence-lipreading-sequence-objective (lip reading, VSR, AVSR or LRS2/LRS3 with sentence-level recognition), versions merged by title, target excluded, non-decoders excluded by title or on reading (surveys, datasets, challenges, perception, neuroscience, synthesis, enhancement without recognition), every base group with a decision; dated by first public month against 2023-01: prior before 2022-07, [concurrent] 2022-07 to 2023-07, [later] after 2023-07 (Crossref months for journal papers). 404 unique studies: prior 137, [concurrent] 44, [later] 217, date unresolved 6 (none with an intermediate-CTC or Efficient Conformer hit). LRS2/LRS3 subset (full text names LRS2 or LRS3): prior 47, [concurrent] 34. Counts are full-text pattern matches (mention counts, upper bounds) unless marked on reading; audio-only ASR work named by citation (references 27, 33 and 7 of the paper: [[5]](#ref-5), [[6]](#ref-6), [[11]](#ref-11)) is counted as precedent through the paper's citations. Usual-approach counts use the LRS2/LRS3 subset; novelty checks use the whole population because the "first work" claim covers visual speech recognition in general; the boundary is lip reading and AVSR because that claim names the visual setting, and the audio-ASR origins are named.
- M02, intermediate-ctc-supervision-avsr. Inclusion rule: the shared population classified by CTC losses at intermediate encoder layers and by any other loss on intermediate layers; final-output losses (CTC, attention, hybrid or transducer), auxiliary CTC decoders on the final output and CTC alignment paths excluded. Ledger: 31 unique studies slot-filled for M02; 404 pattern match (unique studies). Prior of 137: intermediate CTC 1 hit, 0 on reading, 0 unclassified; other intermediate-layer loss 1 ([[4]](#ref-4)). [Concurrent] of 44: 0. [Later] of 217: 7 hits, 5 adopt it on reading. Read in full: [[4]](#ref-4), [[9]](#ref-9) (prior); [[8]](#ref-8), [[7]](#ref-7) (state of the art).
- M06, sentence-lipreading-encoder-architecture (published table, reused). Inclusion rule: the LRS2/LRS3 subset classified by the temporal encoder named (recurrent, Transformer, temporal convolution, Conformer), Conformer prior hits read; the whole population by Efficient Conformer, progressive downsampling, grouped or patch attention. Ledger: 7,345 slot-filled; 633 pattern match in the published table (unique studies). Prior of 47: recurrent 44, Transformer 36, temporal convolution 23, Conformer 11 (used 4, mention 7, unclassified 0), FLOPs 2; recurrent, Transformer and temporal convolution not classified on reading (mention counts); [concurrent] of 34: Conformer 19. Efficient Conformer, grouped or patch attention: prior 0 of 137, [concurrent] 0 of 44. Read in full: [[10]](#ref-10), [[4]](#ref-4), [[2]](#ref-2), [[15]](#ref-15), [[3]](#ref-3) (prior); [[13]](#ref-13), [[16]](#ref-16), [[12]](#ref-12), [[7]](#ref-7) (state of the art). Known-item recall 0.83 (published).
- M12, avsr-noise-and-run-variability-protocol (published table, reused). Inclusion rule: the LRS2/LRS3 subset classified by SNR tests, babble noise, three or more noise types and repeated runs; run-variability hits read. Ledger: 6,960 slot-filled; 349 pattern match in the published table (unique studies). Prior of 47: repeated runs 3 on reading (6 hits: 1 bootstrap test-set deviation, 2 feature normalisation, 0 unclassified), SNR 21, babble 9, three or more noise types 4; [concurrent] of 34: SNR 15, three or more noise types 9. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[15]](#ref-15) (prior); [[14]](#ref-14), [later] [[16]](#ref-16) (state of the art). Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Target. Read as arXiv:2301.01456v1 (4 Jan 2023); code at github.com/burchim/AVEC. [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; AV-HuBERT, 1.4% LRS3 audio-visual WER; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)
3. <a id="ref-3"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior; 2.6% LRS2 audio-visual WER without an external LM; not cited by the target. [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md)
4. <a id="ref-4"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; auxiliary losses on an intermediate layer, ten-run means; reference 30 of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
5. <a id="ref-5"></a>Lee, J., Watanabe, S. “Intermediate Loss Regularization for CTC-Based Speech Recognition.” *ICASSP 2021 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2021, 6224-6228. doi:[10.1109/ICASSP39728.2021.9414594](https://doi.org/10.1109/ICASSP39728.2021.9414594). Prior, audio-only ASR; intermediate CTC; reference 27 of the target.
6. <a id="ref-6"></a>Nozaki, J., Komatsu, T. “Relaxing the Conditional Independence Assumption of CTC-Based ASR by Conditioning on Intermediate Predictions.” *Interspeech 2021*, 2021, 3735-3739. doi:[10.21437/Interspeech.2021-911](https://doi.org/10.21437/Interspeech.2021-911). arXiv:[2104.02724](https://arxiv.org/abs/2104.02724). Prior, audio-only ASR; intermediate CTC predictions fed forward; reference 33 of the target.
7. <a id="ref-7"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later]; LRS2/LRS3 VSR, ASR and AVSR with one model, no external language model. [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
8. <a id="ref-8"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *ICASSP 2024 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). [concurrent]; LP Conformer, 12.8% LRS3 visual-only WER on 100k non-public hours. [concurrent] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
9. <a id="ref-9"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; AV-HuBERT, 26.9% LRS3 visual-only WER with self-training; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
10. <a id="ref-10"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; ResNet-18 + Conformer lineage; reference 29 of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
11. <a id="ref-11"></a>Burchi, M., Vielzeuf, V. “Efficient Conformer: Progressive Downsampling and Grouped Attention for Automatic Speech Recognition.” *2021 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2021, 8-15. doi:[10.1109/ASRU51503.2021.9687874](https://doi.org/10.1109/ASRU51503.2021.9687874). Prior, audio-only ASR by the target's first author; reference 7 of the target.
12. <a id="ref-12"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech 2025*, 2025, 4938-4942. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). [later]; AVWhisper-LoRA, 0.56% clean LRS3 audio-visual WER. [later] [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md) [wiki: isca-yang25e-visadaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e-visadaptive/article.md)
13. <a id="ref-13"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [concurrent]; Conformer with hybrid CTC/attention at 3,448 h. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
14. <a id="ref-14"></a>Chang, O., Braga, O., Liao, H., Serdyuk, D., Siohan, O. “On Robustness to Missing Video for Audiovisual Speech Recognition.” *Transactions on Machine Learning Research*, 2022. arXiv:[2312.10088](https://arxiv.org/abs/2312.10088). [concurrent]; TMLR 08/2022, arXiv posting 2023-12; LRS3 NoiseX babble 0 dB result in Appendix F. [concurrent] [wiki: arxiv-2312.10088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10088/article.md)
15. <a id="ref-15"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Prior; conformer encoder, 1.6% clean and 2.9% NoiseX babble 0 dB on LRS3, 90k h; the target cites the earlier ASRU 2021 paper. [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
16. <a id="ref-16"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). [later]; Whisper-initialised, 0.76% LRS3 audio-visual WER; tabulates NoiseX babble results (Table 3). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M02/intermediate-ctc-supervision-avsr.csv`](../../components/M02/intermediate-ctc-supervision-avsr.csv): M02 topic "intermediate-ctc-supervision-avsr", every candidate paper with its decision (31 slot-filled, 404 pattern match, usual design in 137, 5 read in full)
- [`components/M06/sentence-lipreading-encoder-architecture.csv`](../../components/M06/sentence-lipreading-encoder-architecture.csv): M06 topic "sentence-lipreading-encoder-architecture", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 233, 6 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech (M06) and modality dropout (M03) are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels (M02) are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder (M03): standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck (M06) and AV contrastive alignment (M02) are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.
- [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/) (2023). Joint normal-silent training does most of the gap closing; the viseme KL terms add 0.93 WER points with no run count reported, so the metric-learning gain is not established.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
