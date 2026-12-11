# Diffusion Large Language Models for Visual Speech Recognition

Jeong Hun Yeo, Chae Won Kim, Hyeongseop Rha, Yong Man Ro. arXiv preprint, 2026. [arXiv:2605.28456](https://arxiv.org/abs/2605.28456) · DOI [10.48550/arXiv.2605.28456](https://doi.org/10.48550/arXiv.2605.28456)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in TED and BBC video | Voiced speech |  | ● Standard (As in earlier LRS3 work.) |
| M02 Teacher signal | LRS3 transcripts (decoder); encoder checkpoint's labels not stated | Sentence transcripts |  | ● Standard (Checkpoint not named (Sec. 4.2).) |
| M03 Train / calibrate | Frozen encoder and LLM; projector and LoRA, two stages | Frozen encoder with LoRA-adapted LLM in the LLM line |  | ● Standard (As in [@cappellazzo2025llamaavsr]; stage 2 adds length.) |
| M04 Use-time act | Silent video of voiced speech at test | Voiced speech video |  | ● Standard (No change.) |
| M05 Sensing | Grayscale 88×88 mouth crops, 25 fps | Mouth-region video |  | ● Standard (No change.) |
| M06 Decoding | Masked-diffusion LLM (Dream-7B), confidence-ordered | Autoregressive attention, CTC/attention or LLM decoder |  | ▲ Ahead (First in lip reading (Appendix); order effect 1.2 points.) |
| M07 Runtime aids | Up to 11 length hypotheses, reranked | Closest prior: length offsets with rescoring |  | ● Standard (As in [@liu2020fastlr].) |
| M08 Output | English text | Text |  | ● Standard (No change.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS3 and LRS2 test transcripts | Corpus transcripts |  | ● Standard (WER normalization not stated.) |
| M12 Evaluation | 433 labelled h stated; frozen checkpoint not named; one run each | Labelled hours counted for every component |  | ✕ Not reported (Checkpoint (self-supervised or fine-tuned) not stated.) |
| M13 Hardware & limits | 8 RTX 3090 for training; RTF on one GPU | Compute reported |  | ● Standard (Full decoding RTF 1.53.) |

</details>

## Verdict

When first posted, the headline 19.5% LRS3 visual-only WER [[1]](#ref-1) was level with the best earlier result at 433 LRS3-only labelled hours, BRAVEn's 20.1% [[2]](#ref-2), a 0.6-point lead about one five-seed standard deviation of USR Base (0.56) [[3]](#ref-3)<!--calc-->; no later result at that condition has passed it, but the paper never says whether its frozen USR 2.0 Huge checkpoint is the self-supervised encoder or the model fine-tuned with LRS2 and LRS3 labels (17.6% on its own) [[4]](#ref-4). The decoder is ahead as the first diffusion-LLM text decoder in lip reading, absent from 529 earlier studies (Appendix), but its order effect at matched model and data is 1.2 points (24.3% to 23.1%, Table 2), not the 3.4-point full-system gap to Llama-AVSR [[5]](#ref-5), of which another 1.2 points come from length reranking. Length-guided candidate decoding is standard, with FastLR the closest prior design [[6]](#ref-6). Until that checkpoint is named, the "LRS3-only" state-of-the-art claim is unsupported.

## Against the field, component by component

### M06 Decoding: masked-diffusion LLM text decoder

**Usual approach:** Lip readers decode left to right, with a CTC/attention decoder [[3]](#ref-3) or, since 2024, an autoregressive LLM fed projected visual features [[5]](#ref-5). DLLM-VSR uses Dream-7B, a masked-diffusion LLM committing confident positions first.

**State of the art:** On AV-HuBERT at 433 labelled hours, DLLM-VSR's 21.9% (2026) is the best reported, 3.0 points below the authors' Qwen2.5-7B baseline [[7]](#ref-7) [concurrent] and 0.1 points ahead of a system given video titles and speaker names (22.0%, Table 1)<!--calc-->.

Against Llama-AVSR (25.3%), the best earlier autoregressive LLM decoder without such side information at the same 433 hours [[5]](#ref-5), the full system gains 3.4 points<!--calc-->, but that also swaps Llama for Dream-7B (Qwen2.5-7B with further text training) and adds length reranking (23.1% to 21.9%, Table 3). The clean test of generation order is Table 2: the same Dream-7B gives 24.3% with left-to-right commitment and 23.1% with confidence-ordered parallel decoding, 1.2 points from one run each<!--calc-->. None of 529 earlier lip-reading studies, nor of 5,617 earlier silent-speech and neural-decoding studies, uses a diffusion-LLM text decoder (Appendix). An uncited Mask-CTC decoder already re-predicted low-confidence tokens for Spanish AVSR [[8]](#ref-8). Verdict: ahead, as the first diffusion-LLM decoder for lip reading (Appendix); the order effect itself is modest.

### M07 Use-time length hypotheses

**Usual approach:** The closest prior design is FastLR, a non-autoregressive lip reader that decoded under several length offsets and kept the candidate a rescoring model preferred [[6]](#ref-6). DLLM-VSR decodes up to 11 length hypotheses and reranks by length plausibility and confidence.

**State of the art:** – as of 2026; the oracle-length bound (Table 3) is not a task result.

Oracle length stays ahead (17.7% against 19.5% on LRS3; 14.7% against 16.8% on LRS2), as the authors concede. On LRS2 the full decoder gains 1.0 point over implicit length while the real-time factor rises from 0.14 to 1.53, against 0.27 to 0.34 for the autoregressive Qwen2.5-7B decoder (Table 4). Verdict: standard; FastLR, uncited, had the design.

### M12 Evaluation: which labels the frozen encoder saw

**Usual approach:** At 433 LRS3 hours, BRAVEn [[2]](#ref-2), USR [[3]](#ref-3) and Llama-AVSR [[5]](#ref-5) count only LRS3 transcripts as labelled. DLLM-VSR lists its USR 2.0 system at 433 labelled and 3,305 encoder hours (Table 1).

**State of the art:** at 433 LRS3-only hours, BRAVEn's 20.1% (2024) [[2]](#ref-2), or this paper's 19.5% if the self-supervised checkpoint was used.

USR 2.0 Huge is self-supervised pre-trained, then fine-tuned with LRS2 and LRS3 labels [[4]](#ref-4); both stages use the same 3,305 hours of video<!--calc-->, and Sec. 4.2 says only "frozen USR 2.0 Huge". If the fine-tuned model was used, the 19.5% sits below that model's own 17.6% [[4]](#ref-4) and VALLR's 18.7%, whose front end was also trained on LRS2 and LRS3 [[9]](#ref-9), and the 6.3-point gain over the reproduced 25.8% baseline (Sec. 5.1) is against a decoder 8.2 points worse than the published system<!--calc-->. If the self-supervised encoder was used, the 25.8% baseline is plausible and the LRS3-only label stands. Table 1 omits BRAVEn and USR (21.5%) [[3]](#ref-3), both better than the AV-HuBERT system; Teng et al. (17.3%) start from Auto-AVSR weights and fall outside the condition [[10]](#ref-10). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TED and BBC video | Voiced speech | – | standard |
| M02 Training-only supervision | LRS3 transcripts (decoder); encoder checkpoint's labels not stated | Sentence transcripts | – | standard |
| M03 Training and adaptation | Frozen encoder and LLM; projector and LoRA, two stages | Frozen encoder with LoRA-adapted LLM in the LLM line | – | standard |
| M04 Use-time action | Silent video of voiced speech at test | Voiced speech video | – | standard |
| M05 Sensors | Grayscale 88×88 mouth crops, 25 fps | Mouth-region video | – | standard |
| M06 Processing and decoding | Masked-diffusion LLM (Dream-7B), confidence-ordered | Autoregressive attention, CTC/attention or LLM decoder | – | ahead |
| M07 Lexicon and LM | Up to 11 length hypotheses, reranked | Closest prior: length offsets with rescoring | – | standard |
| M08 Output | English text | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS3 and LRS2 test transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | 433 labelled h stated; frozen checkpoint not named; one run each | Labelled hours counted for every component | – | not reported |
| M13 Device and cost | 8 RTX 3090 for training; RTF on one GPU | Compute reported | – | standard |

## Where the claims outrun the evidence

- The LRS2 test is called generalization (Sec. 5.4), but all Table 4 rows are reproductions, and the encoder may have seen LRS2 labels. Published systems beat 16.8%: USR 16.0% without a language model from 223 labelled hours [[3]](#ref-3), USR 2.0 12.6% [[4]](#ref-4).
- Each configuration is trained once (Appendix A); the 0.6-point lead over BRAVEn is inside one five-seed standard deviation of USR Base [[3]](#ref-3), so "state of the art" is not established even on the favourable reading.

## What the field needs next

- M06: diffusion against autoregressive decoding of one LLM on one fixed encoder, with repeated runs.
- M12: state each frozen checkpoint's labelled hours.
- M07: duration-based length hypotheses against a CTC length estimate as in Mask-CTC [[8]](#ref-8), at equal cost.

## Questions for the authors

- Which USR 2.0 Huge checkpoint was frozen: the self-supervised encoder or the fine-tuned model trained with LRS2 and LRS3 labels?
- Why are BRAVEn (20.1%), USR (21.5%) and VALLR (18.7%) absent from Table 1?
- How was the 25.8% baseline trained (decoder, steps, beam, language model)?

## Appendix: literature search

- M06, topic diffusion-llm-text-decoder-vsr. Inclusion rule: VSR or AVSR studies with a WER, CER or accuracy result, 739 unique studies after removing the three versions of the target; design compared is the text decoder; masked prediction used only for encoder pre-training, speech or video generation, and reference-list citations do not count. Counts: 7,345 slot-filled unique studies, 740 by pattern match; usual design hybrid CTC/attention, 132 of 740 (pattern match, upper bound). Dated against 2026-05: 529 prior, 57 [concurrent], 153 with year only. Diffusion-language-model terms: 0 prior, 0 [concurrent], 0 year-only. Mask-prediction or non-autoregressive terms: 37 prior, 9 [concurrent] and 5 year-only matches, each read at the matching passage. Related designs: confidence-ordered masked re-prediction [[8]](#ref-8); length-candidate rescoring [[6]](#ref-6); iterative non-autoregressive flow-matching generation [[11]](#ref-11) [concurrent]. Across all 7,387 unique studies in the collection (5,617 prior), which does not cover audio-only speech recognition, no prior diffusion-language-model text decoder and 1 [concurrent] [[12]](#ref-12). Read in full: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[4]](#ref-4). Known-item recall: 1.0 (10 of 10).
- M12, topic lrs3-visual-only-wer. Inclusion rule: LRS3 visual-only WER from systems whose transcribed training data is the 433-hour LRS3 set, unlabelled data allowed, every frozen or trained component counted; systems with LRS2 labels or initialised from models trained on automatic transcriptions are excluded [[9]](#ref-9), [[10]](#ref-10). Topic table: 6,960 slot-filled unique studies, 258 by pattern match. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4); read at the deciding passage: [[9]](#ref-9), [[10]](#ref-10). Run spread: USR Base, five seeds, 34.2 ± 0.56% WER [[3]](#ref-3). Known-item recall: 1.0 (8 of 8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.28456](https://doi.org/10.48550/arXiv.2605.28456). arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). Target; numbers from v1. [wiki: arxiv-2605-28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-28456-dllmvsr/article.md) [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md) [wiki: arxiv-2605.28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456-dllmvsr/article.md)
2. <a id="ref-2"></a>Haliassos, A., Zinonos, A., Mira, R., Petridis, S., Pantic, M. “BRAVEn: Improving Self-Supervised Pre-training for Visual and Auditory Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10448473](https://doi.org/10.1109/ICASSP48485.2024.10448473). arXiv:[2404.02098](https://arxiv.org/abs/2404.02098). Prior; best earlier LRS3 visual-only result at 433 LRS3-only labelled hours.
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. doi:[10.48550/arXiv.2602.19316](https://doi.org/10.48550/arXiv.2602.19316). arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Prior: ICLR 2026 OpenReview submission public 2025-10; source of the USR 2.0 Huge checkpoints. [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
6. <a id="ref-6"></a>Liu, J., Ren, Y., Zhao, Z., Zhang, C., Huai, B., Yuan, N. J. “FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire.” *Proceedings of the 28th ACM International Conference on Multimedia*, 2020. doi:[10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740). arXiv:[2008.02516](https://arxiv.org/abs/2008.02516). Prior; deciding prior for M07. [wiki: arxiv-2008.02516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.02516/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). Concurrent; the authors' direct autoregressive baseline. [concurrent] [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md) [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md)
8. <a id="ref-8"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition.” *IberSPEECH 2024*, 2024. doi:[10.21437/IberSPEECH.2024-34](https://doi.org/10.21437/IberSPEECH.2024-34). Prior; closest earlier confidence-ordered masked decoder. [wiki: iber24-simtavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iber24-simtavsr/article.md) [wiki: ib24-simt-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib24-simt-avsr/article.md)
9. <a id="ref-9"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). Prior; front end trained on LRS2 and LRS3. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
10. <a id="ref-10"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction.” *arXiv preprint*, 2025. arXiv:[2507.18863](https://arxiv.org/abs/2507.18863). Prior; initialised from Auto-AVSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction) [wiki: arxiv-2507.18863](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.18863/article.md)
11. <a id="ref-11"></a>Chen, L., Fang, J., Liu, H., Xu, C., Chen, J., Li, X., et al. “A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR.” *Computer Vision – ECCV 2026, Lecture Notes in Computer Science*, 2026. doi:[10.48550/arXiv.2606.31225](https://doi.org/10.48550/arXiv.2606.31225). arXiv:[2606.31225](https://arxiv.org/abs/2606.31225). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr) [wiki: arxiv-2606-31225-otcfm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-31225-otcfm/article.md)
12. <a id="ref-12"></a>Jeon, M., Kim, H. “DELTA: Language Diffusion-based EEG-to-Text Architecture.” *NeurIPS 2025 Workshop: Foundation Models for the Brain and Body*, 2025. arXiv:[2511.21746](https://arxiv.org/abs/2511.21746). Concurrent. [concurrent] [wiki: arxiv-2511.21746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21746/article.md)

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
- [`components/M06/diffusion-llm-text-decoder-vsr.csv`](../../components/M06/diffusion-llm-text-decoder-vsr.csv): M06 topic "diffusion-llm-text-decoder-vsr", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [AVSRBench: A Multi-Condition AVSR Benchmark](../avsrbench-a-multi-condition-avsr-benchmark/) (2026). Zero-shot cross-corpus AVSR testing and a video-call test set are standard after WildVSR; each condition mixes several shifts, without repeated runs.
- [Beyond Intelligibility: Minute-Long Lip-to-Speech](../beyond-intelligibility-minute-long-lip-to-speech/) (2026). Passage-level LLM correction carries the gains; the cascade, one-minute test set and content measures are standard; headline ratios omit AlignDiT.
- [Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment](../cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment/) (2026). Mandarin lip reading at 20.38% CER on CMLR, level with SIFLip but double the 9.1% of a cited, omitted earlier model; the cascade-free design is not shown to beat cascades.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
