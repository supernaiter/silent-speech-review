# Diffusion Large Language Models for Visual Speech Recognition

Jeong Hun Yeo, Chae Won Kim, Hyeongseop Rha, Yong Man Ro. arXiv preprint, 2026. [arXiv:2605.28456](https://arxiv.org/abs/2605.28456) · DOI [10.48550/arXiv.2605.28456](https://doi.org/10.48550/arXiv.2605.28456)

## Verdict

When first posted, the headline 19.5% LRS3 visual-only WER [[1]](#ref-1) was level with the best earlier result at 433 labelled hours, BRAVEn's 20.1% [[2]](#ref-2), a 0.6-point lead about one five-seed standard deviation (0.56) [[3]](#ref-3)<!--calc-->; today it trails the 17.6% that USR 2.0 reports with the same encoder [[4]](#ref-4) [concurrent]. The decoder is ahead: on the AV-HuBERT encoder at 433 labelled hours it reaches 21.9% against 25.3% for the best earlier autoregressive LLM decoder [[5]](#ref-5), and none of 529 earlier lip-reading studies decodes text with a diffusion language model (Appendix). Length-guided candidate decoding is standard, following FastLR [[6]](#ref-6). The evaluation is behind: by its authors' account the frozen USR 2.0 Huge encoder was trained with LRS2 and LRS3 transcripts [[4]](#ref-4), so the "LRS3-only" state-of-the-art claim does not hold.

## Against the field, component by component

### M06 Decoding: masked-diffusion LLM text decoder

**Usual approach:** Lip readers decode left to right, with a CTC/attention decoder [[3]](#ref-3) or, since 2024, an autoregressive LLM fed projected visual features [[5]](#ref-5). DLLM-VSR uses Dream-7B, a masked-diffusion LLM committing its most confident positions first.

**State of the art:** On AV-HuBERT at 433 labelled hours, DLLM-VSR's 21.9% is the best reported, 3.0 points below the Qwen2.5-7B baseline [[7]](#ref-7) [concurrent]. On USR 2.0, the encoder's own system (2026) reports 17.6% [[4]](#ref-4) [concurrent], 1.9 points better<!--calc-->.

Against Llama-AVSR, same encoder family and 433 labelled hours (25.3%) [[5]](#ref-5), the gain is 3.4 points or 13% relative, about six five-seed standard deviations [[3]](#ref-3)<!--calc-->. In Table 2, left-to-right commitment gives 24.3% against 24.9% and confidence-ordered parallel decoding 23.1%; as Dream-7B is Qwen2.5-7B with further text training, only those last 1.2 points are free of a model change<!--calc-->. No earlier study, of 529 in lip reading or of any signal type, uses a diffusion-LLM text decoder (Appendix). Re-predicting low-confidence tokens from confident ones is older: an uncited Mask-CTC decoder did it for Spanish AVSR [[8]](#ref-8). Verdict: ahead, by matched result and as the first diffusion-LLM lip-reading decoder.

### M07 Use-time length hypotheses

**Usual approach:** FastLR, a non-autoregressive lip reader, decoded under several length offsets and kept the candidate a rescoring model preferred [[6]](#ref-6). DLLM-VSR decodes up to 11 length hypotheses and reranks by length plausibility and confidence.

**State of the art:** the paper's own oracle-length decoder (2026): 17.7% against 19.5% on LRS3 and 14.7% against 16.8% on LRS2, a gap the authors concede.

On LRS2 the full decoder gains 1.0 point over implicit length while the real-time factor rises from 0.14 to 1.53, slower than real time; the autoregressive Qwen2.5-7B decoder runs at 0.27 to 0.34 (Table 4). Verdict: standard; FastLR, which the paper does not cite, had the design.

### M12 Evaluation: what "LRS3-only" means

**Usual approach:** At the 433-hour LRS3 condition, BRAVEn [[2]](#ref-2), USR [[3]](#ref-3) and Llama-AVSR [[5]](#ref-5) count only LRS3 transcripts as labelled and encoder pre-training as unlabelled hours. DLLM-VSR lists its USR 2.0 system at 433 labelled and 3,305 encoder hours (Table 1).

**State of the art:** USR 2.0 Huge (2026), 17.6% with 656 labelled (LRS2 and LRS3) and 2,649 unlabelled hours [[4]](#ref-4) [concurrent]; the best earlier 433-hour result is BRAVEn's 20.1% (2024) [[2]](#ref-2).

USR 2.0 reports its Huge model only as trained on LRS2 and LRS3 labels [[4]](#ref-4), and 3,305 hours equal 656 labelled plus 2,649 unlabelled hours<!--calc-->; the paper says only "frozen USR 2.0 Huge" (Sec. 4.2). The 19.5% therefore belongs in the 656-hour row, where the same encoder reaches 17.6%<!--calc-->. This undoes "a new state of the art under the LRS3-only training setting" (Sec. 1) and the 6.3-point gain over a reproduced 25.8% baseline (Sec. 5.1), 8.2 points worse than the encoder's published system<!--calc-->. Table 1 also omits BRAVEn and USR (21.5%) [[3]](#ref-3), both better than the AV-HuBERT system. Verdict: behind; the three earlier systems above meet the labelled-hours condition, the best being BRAVEn.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TED and BBC video | Voiced speech | – | standard |
| M02 Training-only supervision | LRS3 transcripts; LRS2 transcripts for the LRS2 test | Sentence transcripts | – | standard |
| M03 Training and adaptation | Frozen encoder and LLM; projector and LoRA trained in two masked-denoising stages | Frozen encoder with LoRA-adapted LLM in the LLM line | – | standard |
| M04 Use-time action | Silent video of voiced speech at test | Voiced speech video | – | standard |
| M05 Sensors | Grayscale 88×88 mouth crops, 25 fps | Mouth-region video | – | standard |
| M06 Processing and decoding | Masked-diffusion LLM decoder (Dream-7B), confidence-ordered commitment | Autoregressive attention, CTC/attention or LLM decoder | [[4]](#ref-4) 17.6% LRS3, same encoder, own decoder, 656 labelled h [concurrent] | ahead |
| M07 Lexicon and LM | Up to 11 length hypotheses from a length predictor, reranked | Length offsets with rescoring in non-autoregressive lip reading | – | standard |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | 433 labelled h claimed; encoder saw 656; one run each | Labelled hours counted for every component | [[4]](#ref-4) 17.6% LRS3, 656 labelled h [concurrent] | behind |
| M13 Device and cost | 8 RTX 3090 for training; RTF on one GPU | Compute reported | – | standard |

## Where the claims outrun the evidence

- The LRS2 test is called generalization (Sec. 5.4), but the encoder was trained on LRS2 transcripts [[4]](#ref-4) and all Table 4 rows are reproductions. Published systems beat 16.8%: USR 16.0% without a language model from 223 labelled hours [[3]](#ref-3), USR 2.0 12.6% [[4]](#ref-4) [concurrent].
- Each configuration is trained once (Appendix A); the 0.6-point lead over BRAVEn is inside one five-seed standard deviation [[3]](#ref-3), so "state of the art" fails even before the encoder question.

## What the field needs next

- M06: diffusion against autoregressive LLM decoders on a fine-tuned USR 2.0 encoder, checked against 17.6%, with repeated runs.
- M12: labelled hours for every frozen component, and an LRS3-only encoder for LRS3-only claims.
- M07: duration-based length hypotheses against a CTC length estimate as in Mask-CTC [[8]](#ref-8), at equal decoding cost.

## Questions for the authors

- Which USR 2.0 Huge checkpoint was frozen, and did it see LRS2 transcripts?
- Why are BRAVEn (20.1%) and USR (21.5%) absent from Table 1?
- How was the 25.8% baseline trained (decoder, steps, beam, language model)?
- How much do the LRS3 results vary across seeds?

## Appendix: literature search

- M06, topic diffusion-llm-text-decoder-vsr. Inclusion rule: VSR or AVSR studies with a WER, CER or accuracy result, 739 unique studies after removing the three versions of the target; design compared is the text decoder; masked prediction used only for encoder pre-training, speech or video generation, and reference-list citations do not count. Counts: 7,345 slot-filled unique studies, 740 by pattern match; usual design hybrid CTC/attention, 132 of 740 (pattern match, upper bound). Dated against 2026-05: 529 prior, 57 [concurrent], 153 with year only. Diffusion-language-model terms: 0 prior, 0 [concurrent], 0 year-only. Mask-prediction or non-autoregressive terms: 37 prior, 9 [concurrent] and 5 year-only matches, each read at the matching passage; same design in 2 prior studies [[8]](#ref-8), [[6]](#ref-6) and 1 [concurrent] [[9]](#ref-9). Across all 7,387 unique studies (5,617 prior), no prior diffusion-language-model text decoder and 1 [concurrent] [[10]](#ref-10). Read in full: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[4]](#ref-4). Known-item recall: 1.0 (10 of 10).
- M12, topic lrs3-visual-only-wer. Inclusion rule: LRS3 visual-only WER from systems whose transcribed training data is the 433-hour LRS3 set, unlabelled data allowed, every frozen or trained component counted. Topic table: 6,960 slot-filled unique studies, 258 by pattern match. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4). Run spread: five seeds, 34.2 ± 0.56% WER [[3]](#ref-3). Known-item recall: 1.0 (8 of 8).

## References

Numbered by first citation. BibTeX in the same order and keys: [diffusion-large-language-models-for-visual-speech-recognition.bib](diffusion-large-language-models-for-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.28456](https://doi.org/10.48550/arXiv.2605.28456). arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). Target; numbers from v1. [wiki: arxiv-2605-28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-28456-dllmvsr/article.md) [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md) [wiki: arxiv-2605.28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456-dllmvsr/article.md)
2. <a id="ref-2"></a>Haliassos, A., Zinonos, A., Mira, R., Petridis, S., Pantic, M. “BRAVEn: Improving Self-Supervised Pre-training for Visual and Auditory Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10448473](https://doi.org/10.1109/ICASSP48485.2024.10448473). arXiv:[2404.02098](https://arxiv.org/abs/2404.02098). Prior; best earlier LRS3 visual-only result at 433 labelled hours.
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. doi:[10.48550/arXiv.2602.19316](https://doi.org/10.48550/arXiv.2602.19316). arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Concurrent; source of the frozen USR 2.0 Huge encoder. [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
6. <a id="ref-6"></a>Liu, J., Ren, Y., Zhao, Z., Zhang, C., Huai, B., Yuan, N. J. “FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire.” *Proceedings of the 28th ACM International Conference on Multimedia*, 2020. doi:[10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740). arXiv:[2008.02516](https://arxiv.org/abs/2008.02516). Prior; deciding prior for M07. [wiki: arxiv-2008.02516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.02516/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). Concurrent; the authors' direct autoregressive baseline. [concurrent] [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md) [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md)
8. <a id="ref-8"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition.” *IberSPEECH 2024*, 2024. doi:[10.21437/IberSPEECH.2024-34](https://doi.org/10.21437/IberSPEECH.2024-34). Prior; closest earlier confidence-ordered masked decoder. [wiki: iber24-simtavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iber24-simtavsr/article.md) [wiki: ib24-simt-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib24-simt-avsr/article.md)
9. <a id="ref-9"></a>Chen, L., Fang, J., Liu, H., Xu, C., Chen, J., Li, X., et al. “A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2606.31225](https://doi.org/10.48550/arXiv.2606.31225). arXiv:[2606.31225](https://arxiv.org/abs/2606.31225). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr) [wiki: arxiv-2606-31225-otcfm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-31225-otcfm/article.md)
10. <a id="ref-10"></a>Jeon, M., Kim, H. “DELTA: Language Diffusion-based EEG-to-Text Architecture.” *NeurIPS 2025 Workshop: Foundation Models for the Brain and Body*, 2025. arXiv:[2511.21746](https://arxiv.org/abs/2511.21746). Concurrent. [concurrent] [wiki: arxiv-2511.21746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21746/article.md)
