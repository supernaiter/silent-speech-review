# VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition

Piyush Arora, Navlika Singh, Umberto Cappellazzo, Stavros Petridis, Maja Pantic. Interspeech 2026. [doi:10.21437/Interspeech.2026-1903](https://doi.org/10.21437/Interspeech.2026-1903) · [arXiv:2606.29632](https://arxiv.org/abs/2606.29632)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS2 speech | Voiced speech |  | ● Standard (Llama-AVSR data lineage.) |
| M02 Teacher signal | Transcripts | Text labels |  | ● Standard (No pseudo-labels or extra corpora.) |
| M03 Train / calibrate | LoRA, frozen Whisper; KL term; clean or noisy training | Fine-tuned encoders or adapters on noisy-augmented data |  | ● Standard (Llama-AVSR recipe plus the bottleneck loss.) |
| M04 Use-time act | Voiced speech; MUSAN babble or speech added | Voiced speech with added noise |  | ● Standard (Test noise drawn from the same corpus family as training noise.) |
| M05 Sensing | Mouth video plus audio; Whisper-medium and AV-HuBERT encoders | Camera plus microphone |  | ● Standard (Noise mixing and preprocessing not described.) |
| M06 Decoding | Variational bottleneck on audio tokens after LLM layers 4 and 8 | No variational or information-bottleneck regulariser on stream representations | 227 of 227 | ● Standard (Earlier bottlenecks in lip reading [@sheng2023iblip; @li2025mviblip]; encoder-output variant (other β, no interpolation) within 0.17 points (Table 2).) |
| M07 Runtime aids | No external LM; Llama-3.2-1B decoder | No external LM |  | ● Standard (Decoding settings not stated.) |
| M08 Output | Text | Text |  | ● Standard (WER normalisation not stated.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M11 Eval reference | LRS2 transcripts; test partition not named | LRS2 test set |  | ✕ Not reported (Partition, clip count and speaker overlap not stated.) |
| M12 Evaluation | One WER per noise cell; selection on reported conditions | One WER per noise cell, no run spread | 10 of 10 | ● Standard (Tables 1 and 2 differ by up to 1.02 points for one configuration.) |
| M13 Hardware & limits | Overhead claimed negligible, not measured | Often not reported |  | ✕ Not reported (No parameter count, training time or latency.) |

</details>

## Verdict

On clean LRS2 with LRS2-only training, VIB-AVSR [[1]](#ref-1) reaches 2.38% WER, level with the best earlier result on the same 1B LLM and encoders (2.4% [[2]](#ref-2)) and above the best with an 8B LLM (1.8%, MoME, 2025 [[3]](#ref-3)), which remains the reference; its noisy results (17.39% averaged over MUSAN babble from −10 to 5 dB) have no earlier LLM-based counterpart and are measured only against the authors' re-trained Llama-AVSR at 18.85%. The changed component, a variational bottleneck on audio tokens inside the LLM (M06), is standard: bottlenecks regularised lip-reading representations before [[4]](#ref-4), [[5]](#ref-5), the in-LLM design follows a cited vision-language method [[6]](#ref-6), and in Table 2 a bottleneck at the audio-encoder output, as in [[7]](#ref-7), reaches 15.03% against 14.86% for the chosen layers, though with another β and no interpolation. Evaluation (M12) is weakest: the configuration was chosen on the babble conditions it is reported on, and Tables 1 and 2 give its per-SNR values differing by 0.40 to 1.02 points at four of five SNRs<!--calc-->. A babble disagreement of that size exceeds the 0.13 to 0.24-point speech-noise gains at three of the four SNRs behind lower WER "across all SNR conditions except 5 dB" (Sec. 4.2), so that claim is supported only at −5 dB<!--calc-->. The babble averages, 1.46 points lower with noisy training and 1.98 with clean training, exceed it and stand as a lead with no spread reported<!--calc-->.

## Against the field, component by component

### M06 Processing: variational bottleneck on audio tokens inside the LLM

**Usual approach:** None of the 227 earlier audio-visual recognition systems places a variational or information-bottleneck regulariser on audio or fused representations (Appendix). Of the 10 with an LLM decoder, 7 test under added noise [[8]](#ref-8), [[9]](#ref-9) and none regularises LLM hidden states against noise; the one loss on those states targets attention sinks under token compression [[10]](#ref-10) (Appendix).

**State of the art:** For LRS2 under babble, MoME (2025) reports 9.6% at 0 dB and 32.6% at −5 dB against 11.8% and 41.8% for Llama-AVSR, with NOISEX noise added at inference [[3]](#ref-3); noise source, LLM and token rates differ from VIB-AVSR's 7.82% and 25.63%, and none of the 10 earlier LLM-decoder systems reports LRS2 under MUSAN noise (Appendix).

In audio-visual recognition the closest earlier variational element is a posterior over gating weights, not representations [[11]](#ref-11); the [concurrent] UBG-Net puts a KL term on audio and video embeddings [[12]](#ref-12). What is new is the depth inside an LLM decoder, and the ablation does not show that depth matters: the 11 placements in Table 2 span 14.86% to 15.77%, the authors find "no placement offering a consistent advantage" among single layers (Sec. 4.3), and the encoder-output variant reaches 15.03% with β = 10^−7 and no interpolation (Sec. 4.3). Against Llama-AVSR's 16.16% over the same six babble columns of Table 1, that variant already yields 1.13 of the 1.30 points<!--calc-->. Verdict: standard.

### M12 Evaluation: configuration chosen on the reported conditions

**Usual approach:** The 10 earlier LLM-decoder systems give one WER per noise cell, none reports seeds or intervals, and one names a validation set [[9]](#ref-9) (Appendix); VIB-AVSR names none.

**State of the art:** None of the 10 earlier LLM-decoder systems, up to MoME (2025) [[3]](#ref-3), reports run spread (Appendix).

Layers, β and α were chosen from ablations (Sec. 4.1) reporting babble WER at the Table 1 SNRs (Tables 2-4). The selected configuration then appears twice: 32.52% against 33.14% at −10 dB, 25.63% against 24.61% at −5 dB, 15.63% against 16.24% at −2 dB and 7.82% against 7.42% at 0 dB; only the noise-free 2.38% agrees (Tables 1 and 2), which suggests one model scored on different noise mixtures<!--calc-->. This babble gap exceeds the speech-noise gains of 0.14, 0.24 and 0.13 points at −10, −2 and 0 dB and moves the largest babble gain from −2 dB to −5 dB, while the five-SNR means agree (17.36% against 17.39%)<!--calc-->. This undoes the claim that under speech noise VIB-AVSR "reduces WER across all SNR conditions except 5 dB" (Sec. 4.2), which survives only at −5 dB, and the per-SNR "consistent WER reductions" of Sec. 5. Verdict: standard as practice.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts | Text labels | – | standard |
| M03 Training and adaptation | LoRA, frozen Whisper; KL term; clean or noisy training | Fine-tuned encoders or adapters on noisy-augmented data | – | standard |
| M04 Use-time action | Voiced speech; MUSAN babble or speech added | Voiced speech with added noise | – | standard |
| M05 Sensors | Mouth video plus audio; Whisper-medium and AV-HuBERT encoders | Camera plus microphone | – | standard |
| M06 Processing and decoding | Variational bottleneck on audio tokens after LLM layers 4 and 8 | No variational or information-bottleneck regulariser on stream representations (227) | [[3]](#ref-3) 9.6% and 32.6% at 0 and −5 dB, LRS2, NOISEX babble (noise corpus, LLM and rates differ) | standard |
| M07 Lexicon and LM | No external LM; Llama-3.2-1B decoder | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2 transcripts; test partition not named | LRS2 test set | – | not reported |
| M12 Evaluation | One WER per noise cell; selection on reported conditions | One WER per noise cell, no run spread (10) | – | standard |
| M13 Device and cost | Overhead claimed negligible, not measured | Often not reported | – | not reported |

## Where the claims outrun the evidence

- Clean speech is said to be preserved (Sec. 1); the authors themselves report clean-trained noise-free WER rising from 2.34% to 2.42% and call it "comparable" (Sec. 4.2), while noisy training lowers it from 2.72% to 2.38% (Table 1).
- The clean-training gain (21.09% against 23.07% babble average) is credited to "a mechanism distinct from data augmentation" (Sec. 4.2) without a comparison to dropout or noise on the same tokens.

## What the field needs next

- M06: in-LLM against encoder-output bottleneck and against dropout on audio tokens, matched parameters, three or more seeds, LRS2 and LRS3.
- M12: select on a held-out split, report the chosen configuration once with run spread, and release the MUSAN mixing recipe.

## Questions for the authors

- Why do Table 1 and Tables 2-4 differ for one configuration, and were Llama-AVSR and VIB-AVSR scored on the same mixed test files?
- Which split selected layers, β and α, and is it disjoint from the LRS2 test set?
- How many seeds stand behind each value?
- Which SNR range was sampled in noisy training, and were MUSAN test files held out?

## Appendix: literature search

- Population, shared by both topics: audio-visual speech recognition systems (the 349-study population of the earlier AVSR topic tables, versions merged by title and arXiv id; datasets, corpora, challenge overviews, reviews, lip-to-speech and human or clinical perception studies excluded; Auto-AVSR and the Audio-Visual Efficient Conformer, cited by the target and not reached by the population terms, added). Dated by first public month against 2026-06 (arXiv:2606.29632): prior before 2025-12, [concurrent] 2025-12 to 2026-12. 345 unique studies: prior 227 included and 28 excluded, [concurrent] 40 and 9, date unresolved 37 and 3, target 1. Known-item recall 0.89 (16 of 18 AVSR systems cited by the target; both misses added).
- M06, avsr-information-bottleneck-regularisation. Inclusion rule: the population above, each study labelled for a variational or information-bottleneck regulariser on a stream representation (stochastic latent with a KL term to a prior, or an information-bottleneck objective) at every main-text keyword match of information-bottleneck, variational, KL or reparameterisation wording; Bayesian weights and KL distillation or consistency losses do not count. Counts: 7,345 unique studies slot-filled for M06; 349 unique studies pattern match. Prior (227): 13 with such wording, all read at the matching passage, 0 designs (KL distillation 2, KL stream weighting or reliability 2, mutual-information estimate 1, KL trust region 1, analysis measure 1, Bayesian gating weights 1 [[11]](#ref-11), mentions 5); 214 without such wording. LLM-decoder subset, labelled at the matching passages: 10 prior systems, 7 with noise tests at stated SNRs (MUSAN 2, neither on LRS2), 0 with a noise regulariser on LLM hidden states, 1 with a decorrelation loss on them [[10]](#ref-10). [Concurrent] (40): 1 design [[12]](#ref-12). Date unresolved (37): 0. Any signal, same wording over all main texts (32 further studies): one earlier design in a speech recogniser [[5]](#ref-5); [[4]](#ref-4) reached through the reference lists of later lip-reading studies; the rest are mentions, a vector-quantised bottleneck in video-to-speech synthesis, a bottleneck in speech-to-electroglottograph conversion and [concurrent] EEG decoders. Read: [[3]](#ref-3) (state of the art, Tables 2 and 6), [[13]](#ref-13), [[2]](#ref-2) (Table I), [[10]](#ref-10), [[5]](#ref-5), [[11]](#ref-11), [[9]](#ref-9), [[8]](#ref-8) (prior). Known-item recall 0.89.
- M12, avsr-noise-and-run-variability-protocol (topic table, appended). Inclusion rule: the earlier rule (AVSR studies classified by noise and run-variability protocol), dated against 2026-06, with the 10 prior LLM-decoder systems labelled at their noise-protocol and variability passages. Counts: 6,960 unique studies slot-filled for M12; 349 unique studies pattern match. LLM-decoder subset: 10 prior, noise test at stated SNRs 7 (MUSAN 2), run spread 0, validation split for selection named 1, unclassified 0. Read: [[3]](#ref-3), [[9]](#ref-9). Known-item recall 0.89 for this review's seeds (1.0 for the topic table's earlier seed set).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Arora, P., Singh, N., Cappellazzo, U., Petridis, S., Pantic, M. “VIB-AVSR: Variational Information Bottleneck for Noise-Robust LLM-Based Audio-Visual Speech Recognition.” *Interspeech*, 2026. doi:[10.21437/Interspeech.2026-1903](https://doi.org/10.21437/Interspeech.2026-1903). arXiv:[2606.29632](https://arxiv.org/abs/2606.29632). Target. First public as arXiv:2606.29632 v1 (28 Jun 2026); the Interspeech 2026 version carries the same Tables 1-4. [wiki: arxiv-2606-29632-vibavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-29632-vibavsr/article.md) [wiki: arxiv-2606.29632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.29632/article.md) [wiki: arxiv-2606.29632-vibavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.29632-vibavsr/article.md) [wiki: isca-arora26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-arora26b_interspeech/article.md)
2. <a id="ref-2"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. doi:[10.1109/ICASSP55912.2026.11461431](https://doi.org/10.1109/ICASSP55912.2026.11461431). arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). Prior; LRS2 results with the target's 1B backbone. [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md) [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md)
3. <a id="ref-3"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). Prior; best earlier LRS2 result with LRS2-only training (8B LLM) and LRS2 babble-noise results. [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)
4. <a id="ref-4"></a>Sheng, C., Liu, L., Deng, W., Bai, L., Liu, Z., Lao, S., et al. “Importance-Aware Information Bottleneck Learning Paradigm for Lip Reading.” *IEEE Transactions on Multimedia*, 2023, 25, 6563–6574. doi:[10.1109/TMM.2022.3210761](https://doi.org/10.1109/TMM.2022.3210761). Prior; information bottleneck in lip reading, reached through the citations of later lip-reading studies.
5. <a id="ref-5"></a>Li, Y., Sun, H., Cai, J., Wu, J. “MVIB-Lip: Multi-View Information Bottleneck for Visual Speech Recognition via Time Series Modeling.” *Entropy*, 2025, 27, 1121. doi:[10.3390/e27111121](https://doi.org/10.3390/e27111121). Prior; deciding prior for M06 (information bottleneck in a speech recogniser). [wiki: doi-10.3390-e27111121](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-e27111121/article.md) [wiki: entropy-27-01121-mviblip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/entropy-27-01121-mviblip/article.md) [wiki: entropy-27-1121-mvib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/entropy-27-1121-mvib/article.md) [wiki: pmc-12651204-mviblip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12651204-mviblip/article.md)
6. <a id="ref-6"></a>Oh, C., Li, J., Im, S., Li, S. “Visual Instruction Bottleneck Tuning.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. arXiv:[2505.13946](https://arxiv.org/abs/2505.13946). Prior; vision-language; cited by the target as the source of the in-LLM bottleneck, interpolation and multi-layer insertion.
7. <a id="ref-7"></a>Bai, J., Guo, H., Peng, Z., Yang, J., Li, Z., Li, M., et al. “Mitigating Hallucinations in Large Vision-Language Models by Adaptively Constraining Information Flow.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2025, 39(22), 23442–23450. doi:[10.1609/aaai.v39i22.34512](https://doi.org/10.1609/aaai.v39i22.34512). Prior; vision-language; cited by the target for the projector-level bottleneck.
8. <a id="ref-8"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; baseline lineage of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
9. <a id="ref-9"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). Prior; LLM-decoder AVSR tested with MUSAN speech and babble noise from -10 dB. [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md)
10. <a id="ref-10"></a>Anand, Cappellazzo, U., Petridis, S., Pantic, M. “Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. arXiv:[2510.22603](https://arxiv.org/abs/2510.22603). Prior; deciding prior for M06 (loss on LLM hidden states). [wiki: arxiv-2510.22603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22603/article.md) [wiki: arxiv-2510-22603-atsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-atsink/article.md) [wiki: arxiv-2510-22603-attsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-attsink/article.md)
11. <a id="ref-11"></a>Liu, S., Hu, S., Wang, Y., Yu, J., Su, R., Liu, X., et al. “Exploiting Visual Features using Bayesian Gated Neural Networks for Disordered Speech Recognition.” *Interspeech*, 2019. doi:[10.21437/Interspeech.2019-1536](https://doi.org/10.21437/Interspeech.2019-1536). Prior; deciding prior for M06 (variational posterior in an AVSR system). [wiki: isca-liu19j-bayesianav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j-bayesianav/article.md) [wiki: isca-liu19j_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j_interspeech/article.md)
12. <a id="ref-12"></a>Fu, J., Chen, H., Guo, W., Zhang, Z., Li, K., Gao, P. “UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2607.06892](https://arxiv.org/abs/2607.06892). Concurrent; KL-regularised stochastic audio and video embeddings. [concurrent] [wiki: arxiv-2607.06892](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892/article.md) [wiki: arxiv-2607-06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-06892-ubgnet/article.md) [wiki: arxiv-2607.06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892-ubgnet/article.md)
13. <a id="ref-13"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). Prior; LRS2 result with LRS2-only training and an 8B LLM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms) [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)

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
- [`components/M06/avsr-information-bottleneck-regularisation.csv`](../../components/M06/avsr-information-bottleneck-regularisation.csv): M06 topic "avsr-information-bottleneck-regularisation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
