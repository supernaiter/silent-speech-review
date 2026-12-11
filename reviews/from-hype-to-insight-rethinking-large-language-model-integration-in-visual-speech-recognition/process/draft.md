# From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition

Rishabh Jain, Naomi Harte. ICASSP 2026, pp. 18717-18721 (arXiv preprint, September 2025). DOI: [10.1109/ICASSP55912.2026.11464703](https://doi.org/10.1109/ICASSP55912.2026.11464703); arXiv: [2509.14880](https://arxiv.org/abs/2509.14880).

## Verdict

At first release (September 2025) the headline 24.7% LRS3 WER [[1]](#ref-1), from 657 labelled and 1,759 unlabelled hours, was not the best under the paper's own rule: its Table 1 lists 24.3% with 433 labelled hours and a frozen Whisper decoder [[2]](#ref-2) and 23.6% for BRAVEn, and the [concurrent] USR 2.0 now reaches 17.6% with in-training pseudo-labels [[3]](#ref-3). The 47.0% on WildVSR beats every WildVSR row of Table 1 except Auto-AVSR's 38.6% with automatic labels. The decoder (M06) and adaptation (M03) are VSP-LLM's design [[4]](#ref-4) with other LLMs, and at 433 labelled hours the 13B model's 25.7% is level with Llama-AVSR's 25.3% [[5]](#ref-5): standard. Llama-AVSR had varied LLM size, LoRA placement, labelled hours and visual encoder on this benchmark a year earlier [[5]](#ref-5), so the analysis replicates it, with size confounded by LLM generation. The conclusion that LLMs refine language rather than visual features is not tested: the encoder is updated in the Table 2 and Table 4 runs and never swapped or probed, and the paper's own matched rows at 657 hours (28.3% against 24.7%) show a larger decoder gain than it admits.

## Against the field, component by component

### M06 Decoder: LLM size and family

**Usual approach:** before March 2025, 198 of 514 sentence-level lip-reading studies name an attention decoder and 193 a CTC decoder (Appendix); 3 decode visual features with a pretrained LLM [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5). The paper keeps VSP-LLM's decoder and swaps the LLM.

**State of the art:** an LLM decoder now reaches 19.4% on LRS3 (DLLM-VSR, 2026 [[7]](#ref-7) [later]), 5.3 points below the paper<!--calc-->; the best figure without an external language model is 17.6% with a hybrid CTC/attention decoder (2026) [[3]](#ref-3).

At matched data (AV-HuBERT on 1,759 hours, 433 labelled LRS3 hours) the 13B decoder's 25.7% (Table 2) does not beat VSP-LLM(FT) at 25.4% [[4]](#ref-4) or Llama-AVSR; its lead comes from adding 224 LRS2 hours (25.7% to 24.7%, Table 2), a data change. Llama-AVSR's Table II had answered the size question: 28.3% for TinyLlama against 25.3% for Llama3.1-8B, and 32.4% when RAVEn replaces AV-HuBERT, an encoder effect of 7.1 points against a size effect of 3.0<!--calc-->. That is the encoder-bottleneck finding of Sec. 4.5, measured earlier; the paper cites Llama-AVSR only for its headline rows (Table 1, Sec. 4.2). Its own size series mixes generations (Llama-3.2-1B, Llama3.1-8B, Llama-2-13B; Table 2 footnote), and Llama-AVSR found Llama3.1-8B ahead of Llama2-13B on ASR. Within one family, the [concurrent] Liu et al. cut Mandarin CER from 45.20% (Qwen2.5-7B) to 42.50% (32B) [[8]](#ref-8). Verdict: standard.

### M03 Training: encoder updates and low-bit adaptation

**Usual approach:** the 3 earlier LLM-decoder designs adapt the LLM with LoRA or QLoRA, and 1, Llama-AVSR, compares placements under fixed settings (Appendix). The paper adds a full-training arm on a 1B LLM (Table 3).

**State of the art:** USR 2.0 (2026) [[3]](#ref-3) reaches 21.5% at the paper's 1,759 pretraining and 433 labelled hours with in-training pseudo-labels, 4.2 points below its 25.7%<!--calc-->.

Table 3 gives 28.19% for QLoRA, 28.59% for LoRA and 37.31% for full training, but the authors note the full-training loss was still falling at 30K updates (Sec. 4.2), so the table ranks training lengths, not regimes. Llama-AVSR had moved VSR WER by 3.1 points through adaptation placement (28.4% without LoRA, 25.3% with it, Table II)<!--calc-->, against "secondary influence" (Sec. 4.2) as a general claim. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3, WildVSR | Benchmark speech video | – | standard |
| M02 Training-only supervision | LRS2 and LRS3 transcripts combined (657 h) | Transcribed benchmark video | 17.6% at 656 labelled h [[3]](#ref-3) | standard |
| M03 Training and adaptation | QLoRA; encoder unfrozen after 22K updates | LoRA or QLoRA on the LLM decoder (3) | 21.5% at 433 labelled h [[3]](#ref-3) | standard |
| M04 Use-time action | Pre-cut clips, offline | Pre-cut clips, offline | – | standard |
| M05 Sensors | 96x96 grayscale mouth crops, 16 fps | Grayscale mouth crops | – | standard |
| M06 Processing and decoding | VSP-LLM decoder, 1B-14B LLMs | Attention encoder-decoder (198) | 19.4% LRS3 with an LLM decoder [[7]](#ref-7) | standard |
| M07 Lexicon and LM | No external language model stated | No external language model | – | not reported |
| M08 Output | Transcript; WER, CER and semantic metrics | Transcript scored by WER | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark transcripts | Benchmark transcripts | – | standard |
| M12 Evaluation | One WER per cell; no seeds or spread | One WER per system | 17.6% LRS3 [[3]](#ref-3) | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **State of the art.** Sec. 4.1 claims "the lowest WERs reported to date among models using comparable labeled resources", excluding self-training, pseudo-labelling and rescoring (Sec. 2). Two Table 1 rows meet that rule with fewer labelled hours and lower WER: 24.3% [[2]](#ref-2) and BRAVEn's 23.6%. The claim survives only if Whisper's 680k weakly labelled hours or BRAVEn's larger unlabelled pool count as extra supervision, which the paper does not say.
- **Visual versus linguistic gains.** Sec. 1 promises a fixed encoder, but the Table 2 and Table 4 footnotes update it from 22K to 45K or 50K updates through the LLM loss; no representation is probed or swapped.
- **Lexical versus semantic.** In Table 5 VSP-LLM scores 28.5% and AV-HuBERT 28.7% on LRS3, a gap too small to decompose. The AV-HuBERT rows (38.0%, 28.7%) equal the released AV-HuBERT* checkpoint of Table 2, though Sec. 4.4 says both models were fine-tuned for 30K updates.
- **"Limited improvements."** At 657 hours with one encoder schedule the 13B decoder beats the retrained AV-HuBERT by 3.6 points, 12.7% relative<!--calc-->; at 433 hours the LLM rows face the released checkpoint, not a rerun, so that comparison is unmatched (Table 2).

## What the field needs next

- M06 and M05: swap the visual encoder (AV-HuBERT, BRAVEn, a USR-type encoder) under one frozen LLM and one data set.
- M06: scale the LLM within one family at 30, 433 and 657 labelled hours.
- M03: train full fine-tuning to convergence at matched compute before ranking it against LoRA.

## Questions for the authors

- Is the Table 5 AV-HuBERT row retrained, or the released checkpoint whose values it repeats?
- Under the Sec. 2 rule, why do the 24.3% and 23.6% rows of Table 1 not count against the state-of-the-art claim?
- What does AV-HuBERT give on LRS3 alone with the 22K-to-45K schedule?
- Which decoding settings and checkpoint rule produced Tables 2-5, and how many runs stand behind each cell?

## Appendix: literature search

Population: sentence-level lip-reading, VSR and AVSR studies (lip reading, VSR or AVSR with WER, CER or accuracy, and LRS2, LRS3, sentence-level, continuous or open-vocabulary recognition named in the main text), 767 unique studies without the target, versions merged by study key. Dated against the first public version (arXiv v1, 2025-09): prior before 2025-03: 514; [concurrent] 2025-03 to 2026-03: 65; [later]: 31; date unresolved: 84 (2025 or 2026 without a month); no year: 73. Counts are pattern match over the main text, reference list removed, related-work mentions included (upper bounds). Of the 32 works the target cites, 12 decoders are in the population (10 prior, 2 [concurrent]: MMS-LLaMA and VALLR); BRAVEn (target reference 5) is not in the collection and is described from the target's Table 1; the rest are datasets, benchmarks, LLM and adaptation methods, metrics, a face detector and vision transformers, excluded.

- M06 generative-text-decoder-vsr (topic table, appended). Inclusion rule: the population above, classified by text decoder (trained CTC, attention or hybrid decoder; pretrained LLM decoder fed visual features) and, among LLM-decoder designs, by which factor is varied under fixed other settings; LLM error correction of audio hypotheses, EMG systems, perception studies and Llama mentions without an LLM decoder excluded. Slot-filled 7,345; pattern match 740 unique studies for the table. Prior counts: attention encoder-decoder 198, CTC 193, hybrid CTC/attention 91, LLM keyword matches 13, of which 3 LLM decoders on lip video ([[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6)); LLM size varied in 1 ([[5]](#ref-5)). [concurrent]: LLM keyword matches 25, size keyword matches 16; size scaling read: [[8]](#ref-8). Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 1.0 (6 of 6 lip-video decoders with an LLM or speech-model decoder that the target cites).
- M03 frozen-encoder-parameter-efficient-training-vsr (topic table, appended). Inclusion rule: the same population, classified by the training regime named (LoRA or QLoRA, frozen pretrained encoder, full fine-tuning) and, among LLM-decoder designs, by whether regimes are compared under fixed other settings. Slot-filled 1,526; pattern match 740 unique studies for the table. Prior counts: LoRA 9, frozen-encoder wording 36, full fine-tuning 6; LoRA or QLoRA on lip-video LLM decoders 3 ([[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6)); regime comparison under fixed settings 1 ([[5]](#ref-5)). Read: [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [from-hype-to-insight-rethinking-large-language-model-integration-in-visual-speech-recognition.bib](from-hype-to-insight-rethinking-large-language-model-integration-in-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Jain, R., Harte, N. “From Hype to Insight: Rethinking Large Language Model Integration in Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 18717-18721. doi:[10.1109/ICASSP55912.2026.11464703](https://doi.org/10.1109/ICASSP55912.2026.11464703). arXiv:[2509.14880](https://arxiv.org/abs/2509.14880). Target. First public as arXiv:2509.14880v1 (18 Sep 2025); v3 (18 Jan 2026) has the same numbers. [wiki: arxiv-2509.14880](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.14880/article.md)
2. <a id="ref-2"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Proc. Interspeech 2024*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). Prior; 24.3% LRS3 WER at 433 labelled hours, no external language model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-models-are-strong-lip-readers) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md) [wiki: isca-prajwal24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24_interspeech/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). USR 2.0; 17.6% LRS3 and 38.5% WildVSR visual-only WER with 656 labelled and 2,649 unlabelled hours. [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; the decoder design the target scales. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
5. <a id="ref-5"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; LLM size, LoRA placement, encoder and labelled-hour ablations on VSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
6. <a id="ref-6"></a>Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W., et al. “Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language.” *arXiv preprint*, 2024. arXiv:[2409.00986](https://arxiv.org/abs/2409.00986). Prior LLM-decoder lip reader. [wiki: arxiv-2409.00986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00986/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). 19.4% LRS3 visual-only WER with a masked-diffusion LLM decoder. [later] [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md)
8. <a id="ref-8"></a>Liu, Z., Li, X., Guo, L., Li, L., Wang, D. “Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing.” *Asia Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2025, 1904-1909. doi:[10.1109/APSIPAASC65261.2025.11249408](https://doi.org/10.1109/APSIPAASC65261.2025.11249408). arXiv:[2506.02012](https://arxiv.org/abs/2506.02012). LLM size scaled within the Qwen2.5 family on Mandarin CNVSRC.Single. [concurrent] [wiki: arxiv-2506.02012](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02012/article.md)
