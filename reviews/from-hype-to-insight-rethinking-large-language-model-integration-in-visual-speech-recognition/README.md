# From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition

Rishabh Jain, Naomi Harte. ICASSP 2026, pp. 18717-18721 (arXiv preprint, September 2025). DOI: [10.1109/ICASSP55912.2026.11464703](https://doi.org/10.1109/ICASSP55912.2026.11464703); arXiv: [2509.14880](https://arxiv.org/abs/2509.14880).


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2, LRS3, WildVSR | Benchmark speech video |  | ● Standard (Public benchmarks.) |
| M02 Teacher signal | LRS2 and LRS3 transcripts combined (657 h) | Transcribed benchmark video |  | ● Standard (Adding LRS2 gives the headline gain (Table 2).) |
| M03 Train / calibrate | QLoRA; encoder unfrozen after 22K updates | LoRA or QLoRA on the LLM decoder | 3 of 3 | ● Standard (Full-training arm not converged (Sec. 4.2).) |
| M04 Use-time act | Pre-cut clips, offline | Pre-cut clips, offline |  | ● Standard (Benchmark segmentation.) |
| M05 Sensing | 96x96 grayscale mouth crops, 16 fps | Grayscale mouth crops |  | ● Standard (AV-HuBERT preprocessing.) |
| M06 Decoding | VSP-LLM decoder, 1B-14B LLMs | Trained CTC, attention or hybrid decoder |  | ● Standard (25.7% at 433 h, level with prior LLM decoders.) |
| M07 Runtime aids | Decoding and LM settings not reported | No external language model |  | ✕ Not reported (Decoding and prompt settings not given.) |
| M08 Output | Transcript; WER, CER and semantic metrics | Transcript scored by WER |  | ● Standard (Semantic metrics added in Table 5.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline benchmark study.) |
| M10 Correction | None | None |  | – Not applicable (Offline benchmark study.) |
| M11 Eval reference | Benchmark transcripts | Benchmark transcripts |  | ● Standard (Test sizes and speaker overlap unstated (Sec. 3.1).) |
| M12 Evaluation | One WER per cell; no seeds or spread | One WER per system |  | ● Standard (Gaps of 0.2-1.5 points without run spread.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No latency or memory figures.) |

</details>

## Verdict

At first release (September 2025) the headline 24.7% LRS3 WER [[1]](#ref-1), from 657 labelled and 1,759 unlabelled hours, was not the best under the paper's own rule: its Table 1 lists 24.3% with 433 labelled hours and a frozen Whisper decoder [[2]](#ref-2) and 23.6% for BRAVEn; under the same rule the [later] DLLM-VSR now reaches 21.9% at 1,759 and 433 hours [[3]](#ref-3), and USR 2.0 17.6% with pseudo-labels [[4]](#ref-4). The 47.0% on WildVSR beats every WildVSR row of Table 1 except Auto-AVSR's 38.6% with automatic labels. The decoder (M06) and adaptation (M03) are VSP-LLM's design [[5]](#ref-5) with other LLMs, and at 433 labelled hours the 13B model's 25.7% is level with Llama-AVSR's 25.3% [[6]](#ref-6): standard. Llama-AVSR had varied LLM size, LoRA placement, labelled hours and encoder a year earlier [[6]](#ref-6); the analysis replicates it. The conclusion that LLMs refine language rather than visual features is not tested: the encoder is updated in the Table 2 and Table 4 runs and never swapped or probed, the one frozen-encoder comparison (Table 5) yields a 0.2-point gap, and the matched rows at 657 hours (28.3% against 24.7%, Table 2) show a larger decoder gain than the abstract and Sec. 5 convey.

## Against the field, component by component

### M06 Decoder: LLM size and family

**Usual approach:** before March 2025, sentence-level lip readers trained a CTC, attention or hybrid CTC/attention decoder (Appendix); 3 of 514 decoded visual features with a pretrained LLM, all through a projection with LoRA or QLoRA [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6). The paper swaps the LLM in VSP-LLM.

**State of the art:** with the same AV-HuBERT encoder and 1,759 and 433 hours, a diffusion LLM decoder reaches 21.9% on LRS3 (DLLM-VSR, 2026 [[3]](#ref-3) [later]), 3.8 points below the paper's 25.7%<!--calc-->, and 19.4% over a USR 2.0 encoder pretrained on 3,305 hours; the [concurrent] VALLR reports 18.7% at 30 labelled hours, though its Table 2 caption gives 22.1% [[8]](#ref-8). Overall: 12.8% with 100,000 labelled hours (2024) [[9]](#ref-9).

At matched data the 13B decoder's 25.7% (Table 2) does not beat VSP-LLM(FT) at 25.4% [[5]](#ref-5) or Llama-AVSR; its lead comes from adding 224 LRS2 hours (24.7%, Table 2). Llama-AVSR's Table II had answered the size question: 28.3% for TinyLlama against 25.3% for Llama3.1-8B, and 32.4% when RAVEn replaces AV-HuBERT, an encoder effect of 7.1 points against a size effect of 3.0<!--calc-->. That is the encoder-bottleneck finding of Sec. 4.5, measured earlier. Its size series mixes generations (Llama-3.2-1B, Llama3.1-8B, Llama-2-13B; Table 2 footnote). Within one family, [concurrent] Liu et al. cut Mandarin CER from 45.20% (Qwen2.5-7B) to 42.50% (32B) [[10]](#ref-10). Verdict: standard.

### M03 Training: encoder updates and low-bit adaptation

**Usual approach:** the 3 earlier LLM-decoder designs adapt the LLM with LoRA or QLoRA, and 1, Llama-AVSR, compares placements under fixed settings (Appendix). The paper adds full training on a 1B LLM (Table 3).

**State of the art:** with pseudo-labels at the paper's 1,759 pretraining and 433 labelled hours, USR reached 22.3% (2024) [[11]](#ref-11), 3.4 points below the paper's 25.7%<!--calc-->, and USR 2.0 [concurrent] 21.5% [[4]](#ref-4).

Table 3 gives 28.19% for QLoRA, 28.59% for LoRA and 37.31% for full training, but the authors note the full-training loss was still falling at 30K updates (Sec. 4.2), so it ranks training lengths, not regimes. Llama-AVSR moved WER by 3.1 points through LoRA placement (28.4% to 25.3%, Table II)<!--calc-->, against "secondary influence" (Sec. 4.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3, WildVSR | Benchmark speech video | – | standard |
| M02 Training-only supervision | LRS2 and LRS3 transcripts combined (657 h) | Transcribed benchmark video | – | standard |
| M03 Training and adaptation | QLoRA; encoder unfrozen after 22K updates | LoRA or QLoRA on the LLM decoder (3) | 22.3% at 433 labelled h, with pseudo-labels [[11]](#ref-11) | standard |
| M04 Use-time action | Pre-cut clips, offline | Pre-cut clips, offline | – | standard |
| M05 Sensors | 96x96 grayscale mouth crops, 16 fps | Grayscale mouth crops | – | standard |
| M06 Processing and decoding | VSP-LLM decoder, 1B-14B LLMs | Trained CTC, attention or hybrid decoder | 21.9% LRS3, AV-HuBERT, 1,759/433 h [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Decoding and LM settings not reported | No external language model | – | not reported |
| M08 Output | Transcript; WER, CER and semantic metrics | Transcript scored by WER | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark transcripts | Benchmark transcripts | – | standard |
| M12 Evaluation | One WER per cell; no seeds or spread | One WER per system | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **State of the art.** Sec. 4.1 claims "the lowest WERs reported to date among models using comparable labeled resources", excluding self-training, pseudo-labelling and rescoring (Sec. 2). Two Table 1 rows meet that rule with fewer labelled hours and lower WER: 24.3% [[2]](#ref-2) and BRAVEn's 23.6%. The paper does not say why Whisper's 680k weakly labelled hours or BRAVEn's larger unlabelled pool would not count.
- **Visual versus linguistic gains.** Sec. 1 promises a fixed encoder, but the Table 2 and Table 4 footnotes update it from 22K to 45K or 50K updates.
- **Lexical versus semantic.** Table 5 gives 28.5% (VSP-LLM) against 28.7% (AV-HuBERT) on LRS3, too small to decompose. The AV-HuBERT rows (38.0%, 28.7%) equal the released AV-HuBERT* checkpoint of Table 2, though Sec. 4.4 says both models were fine-tuned for 30K updates.
- **Decoder-only gains elsewhere.** With the AV-HuBERT encoder and hours fixed, DLLM-VSR [later] lowers WER from 24.9% for an autoregressive Qwen2.5-7B decoder (Cappellazzo et al. 2026, [concurrent], as listed there) to 21.9% [[3]](#ref-3), a 3.0-point decoder change against "decoder-focused strategies alone offer limited potential" (Sec. 5)<!--calc-->.
- **"Limited improvements."** At 657 hours with one encoder schedule the 13B decoder beats the retrained AV-HuBERT by 3.6 points, 12.7% relative<!--calc-->; at 433 hours the LLM rows face the released checkpoint, not a rerun, so that comparison is unmatched (Table 2).

## What the field needs next

- M06 and M05: swap the visual encoder (AV-HuBERT, BRAVEn, a USR-type encoder) under one frozen LLM and one data set.
- M06: scale the LLM within one family at 30, 433 and 657 hours.
- M03: train full fine-tuning to convergence before ranking it against LoRA.

## Questions for the authors

- Is the Table 5 AV-HuBERT row retrained, or the released checkpoint whose values it repeats?
- Under the Sec. 2 rule, why do the 24.3% and 23.6% rows of Table 1 not count against the state-of-the-art claim?
- Which decoding settings and checkpoint rule produced Tables 2-5, and how many runs per cell?

## Appendix: literature search

Population: sentence-level lip-reading, VSR and AVSR studies (lip reading, VSR or AVSR with WER, CER or accuracy, and LRS2, LRS3, sentence-level, continuous or open-vocabulary recognition named in the main text), 767 unique studies without the target, versions merged by study key. Dated against the first public version (arXiv v1, 2025-09): prior before 2025-03: 514; [concurrent] 2025-03 to 2026-03: 65; [later]: 31; date unresolved: 84 (2025 or 2026 without a month); no year: 73. Counts are pattern match over the main text, reference list removed, related-work mentions included (upper bounds). Of the 32 works the target cites, 12 decoders are in the population (10 prior, 2 [concurrent]: MMS-LLaMA and VALLR); BRAVEn (target reference 5) values are those listed in the target's Table 1; the rest are datasets, benchmarks, LLM and adaptation methods, metrics, a face detector and vision transformers, excluded.

- M06 generative-text-decoder-vsr (topic table, appended). Inclusion rule: the population above, classified by text decoder (trained CTC, attention or hybrid decoder; pretrained LLM decoder fed visual features) and, among LLM-decoder designs, by which factor is varied under fixed other settings; LLM error correction of audio hypotheses, EMG systems, perception studies and Llama mentions without an LLM decoder excluded. Slot-filled 7,345; pattern match 740 unique studies for the table. Prior mention counts (overlapping): attention encoder-decoder 198, CTC 193, hybrid CTC/attention 91, LLM keyword matches 13, of which 3 LLM decoders on lip video ([[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7)); LLM size varied in 1 ([[6]](#ref-6)). [concurrent]: LLM keyword matches 25, size keyword matches 16; size scaling read: [[10]](#ref-10). Read: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[10]](#ref-10), [[4]](#ref-4), [[3]](#ref-3), [[9]](#ref-9). Known-item recall 1.0 (6 of 6 lip-video decoders with an LLM or speech-model decoder that the target cites).
- M03 frozen-encoder-parameter-efficient-training-vsr (topic table, appended). Inclusion rule: the same population, classified by the training regime named (LoRA or QLoRA, frozen pretrained encoder, full fine-tuning) and, among LLM-decoder designs, by whether regimes are compared under fixed other settings. Slot-filled 1,526; pattern match 740 unique studies for the table. Prior counts: LoRA 9, frozen-encoder wording 36, full fine-tuning 6; LoRA or QLoRA on lip-video LLM decoders 3 ([[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7)); regime comparison under fixed settings 1 ([[6]](#ref-6)). Read: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[11]](#ref-11). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jain, R., Harte, N. “From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 18717-18721. doi:[10.1109/ICASSP55912.2026.11464703](https://doi.org/10.1109/ICASSP55912.2026.11464703). arXiv:[2509.14880](https://arxiv.org/abs/2509.14880). Target. First public as arXiv:2509.14880v1 (18 Sep 2025); v3 (18 Jan 2026) has the same numbers. [wiki: arxiv-2509.14880](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.14880/article.md)
2. <a id="ref-2"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Proc. Interspeech 2024*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). Prior; 24.3% LRS3 WER at 433 labelled hours, no external language model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-models-are-strong-lip-readers) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md) [wiki: isca-prajwal24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24_interspeech/article.md)
3. <a id="ref-3"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *Proc. EMNLP 2026 (accepted)*, 2026. arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). 21.9% LRS3 visual-only WER with AV-HuBERT at 1,759 / 433 hours; 19.4% with a USR 2.0 encoder. [later] [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). USR 2.0; 17.6% LRS3 and 38.5% WildVSR visual-only WER with 656 labelled and 2,649 unlabelled hours. [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; the decoder design the target scales. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
6. <a id="ref-6"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; LLM size, LoRA placement, encoder and labelled-hour ablations on VSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W., et al. “Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language.” *arXiv preprint*, 2024. arXiv:[2409.00986](https://arxiv.org/abs/2409.00986). Prior LLM-decoder lip reader. [wiki: arxiv-2409.00986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00986/article.md)
8. <a id="ref-8"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 2846-2856. doi:[10.1109/ICCV51701.2025.00273](https://doi.org/10.1109/ICCV51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). 18.7% LRS3 WER at 30 labelled hours in text and table; 22.1% in the Table 2 caption. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
9. <a id="ref-9"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). 12.8% LRS3 visual-only WER with about 100,000 labelled hours. [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
10. <a id="ref-10"></a>Liu, Z., Li, X., Guo, L., Li, L., Wang, D. “Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing.” *Asia Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2025, 1904-1909. doi:[10.1109/APSIPAASC65261.2025.11249408](https://doi.org/10.1109/APSIPAASC65261.2025.11249408). arXiv:[2506.02012](https://arxiv.org/abs/2506.02012). LLM size scaled within the Qwen2.5 family on Mandarin CNVSRC.Single. [concurrent] [wiki: arxiv-2506.02012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02012/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). 22.3% LRS3 visual-only WER at 1,759 unlabelled and 433 labelled hours with pseudo-labels. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)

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
- [`components/M03/frozen-encoder-parameter-efficient-training-vsr.csv`](../../components/M03/frozen-encoder-parameter-efficient-training-vsr.csv): M03 topic "frozen-encoder-parameter-efficient-training-vsr", every candidate paper with its decision (1526 slot-filled, 740 pattern match, usual design in 193, 3 read in full)
- [`components/M06/generative-text-decoder-vsr.csv`](../../components/M06/generative-text-decoder-vsr.csv): M06 topic "generative-text-decoder-vsr", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 131, 2 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
