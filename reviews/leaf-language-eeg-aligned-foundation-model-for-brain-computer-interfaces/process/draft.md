# LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces

Jiang M, Zhang S, Yang Z, Wu M, Jiang W, Guo Z, Zhang W, Liu R, Zhang S, Li Y, Ding Y, Guan C. arXiv, 2025. [arXiv:2509.24302](https://arxiv.org/abs/2509.24302)

## Verdict

On five-class covert speech (BCIC-Speech, 15 participants pooled, test trials after 300), LEAF [[1]](#ref-1) reported 0.5453 balanced accuracy in 2025-09, 0.93 points above the authors' TSception rerun (0.5360) on a split no earlier study used; it still leads that split, ahead of the [later] EEG-PRIME (0.4769) [[2]](#ref-2), but earlier per-participant results on the same recordings reach 59.47% [[3]](#ref-3) and 82.6% [[4]](#ref-4)<!--calc-->. The decoder (M06), an instruction-conditioned Q-Former scored against class-name embeddings, is ahead by design: neither earlier checkpoint-based speech decoder (Appendix) nor NeuroLM [[5]](#ref-5) has it. It does not produce the headline: v3 takes it from a new MLP head (v3 Sec. 2.4), the language path reaches 0.5338 (v3 Table 7), and direct inference on covert speech is 0.20 under every instruction setting (Fig. 3), chance for five classes<!--calc-->. Training (M03) is standard, since NeuroLM already instruction-tuned one model across EEG datasets [[5]](#ref-5). Evaluation (M12) is behind: the split matches none of the 9 earlier Track 3 protocols (Appendix), so the covert-speech "state-of-the-art" claim rests on reruns.

## Against the field, component by component

### M06 Processing and decoding: instruction-conditioned Q-Former with class-name prototypes

**Usual approach:** Both earlier speech or language decoders built on a pretrained neural checkpoint (Appendix) [[6]](#ref-6), [[7]](#ref-7) put a per-task head on it; NeuroLM [[5]](#ref-5), the cited precedent outside speech, feeds EEG tokens to a language model that generates the answer. LEAF modulates EEG tokens with an instruction embedding, pools them through learnable queries and scores classes by cosine similarity to their name embeddings (Sec. III-B).

**State of the art:** On BCIC-Speech this path reaches 0.5338 balanced accuracy (v3 Table 7, 2026), level with TSception (0.5314) within its ±0.0078 spread; the 0.5453 headline comes from the MLP path [[1]](#ref-1).

Neither earlier decoder in the Appendix population conditions on instruction text or scores classes against name embeddings, and NeuroLM, read in full, generates tokens: ahead by design. For speech it has not earned its place. v2 says fine-tuning "does not introduce any additional classification head" (Sec. III-C), v3 that "the IQF and textual class prototypes are excluded" from that path (v3 Sec. 2.4); 0.5453 is the same in all three versions. The classes are words (Table I), where name semantics should help most, yet all three instruction settings give 0.20 (Fig. 3); the mean gain, 0.4738 to 0.5004 (Fig. 6D), comes from other datasets.

### M03 Training: speech-rich pretraining and multi-dataset instruction tuning

**Usual approach:** Both earlier checkpoint-based speech decoders (Appendix) fine-tune on one target dataset [[6]](#ref-6), [[7]](#ref-7). LEAF pretrains on about 1153 hours including three imagined-, silent- or inner-speech EEG corpora, then instruction-tunes one model on all 16 downstream training splits before fine-tuning (Sec. IV-A, IV-C).

**State of the art:** NeuroLM introduced multi-task EEG instruction tuning in 2024 [[5]](#ref-5); on the BCIC-Speech split LEAF's 0.5453 (2025) is best, the [later] EEG-PRIME 0.4769 [[2]](#ref-2).

No ablation drops the speech corpora (Table IV covers OpenBMI-MI and SEED), so their effect on covert speech is untested. Verdict: standard.

### M12 Evaluation: a private split for a public benchmark

**Usual approach:** 5 of the 9 earlier Track 3 studies (Appendix) train per participant and score held-out trials, such as the released validation trials (59.47%) [[3]](#ref-3) or a subject-dependent split (77.8%) [[8]](#ref-8); none pools participants on a cross-trial split, as LEAF does (Table I; v1 Table 11).

**State of the art:** The competition's best entry, 82.6% on the released test trials (2022) [[4]](#ref-4); the [concurrent] NeuroTTT reports 0.5898 balanced accuracy on per-participant splits [[9]](#ref-9).

This undoes the v1 claim of "state-of-the-art performance (54.53%) on this covert speech dataset" (v1 Sec. 3.3), which rests on the authors' reruns (Appendix E). If trials follow the competition's release of 60 training and 10 validation trials per class [[4]](#ref-4), trials 301–350 are the validation release, where a per-participant model scored 4.94 points higher in 2020<!--calc-->. Between v1 (training on trials 1–300) and v2 (1–250) the TSception rerun moved from 0.5360 to 0.5314 while LEAF's 0.5453 and 0.4317 stayed identical (v1 Table 1; Table III(d)). Verdict: behind the best comparable work, the competition protocol.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Benchmarks; pretraining incl. three speech-EEG sets | Recorded protocol | – | standard |
| M02 Training-only supervision | Class-name text embeddings | Task labels | – | standard |
| M03 Training and adaptation | Speech-rich pretraining, 16-dataset instruction tuning | Single-dataset fine-tuning (2) | [[1]](#ref-1) (2025): 0.5453 BAcc | standard |
| M04 Use-time action | Offline covert-speech trials | Overt or silent production | – | standard |
| M05 Sensors | Scalp EEG, 65-channel template | Scalp EEG | – | standard |
| M06 Processing and decoding | Instruction-conditioned Q-Former, class-name prototypes | Per-task head (2) | – | ahead |
| M07 Lexicon and LM | Frozen sentence encoder on class names | None | – | standard |
| M08 Output | Class labels | Class labels | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Corpus labels and splits | Corpus labels | – | standard |
| M12 Evaluation | Pooled cross-trial split, 3 seeds | Per-participant held-out trials (5) | [[4]](#ref-4) (2022): 82.6% acc., test trials | behind |
| M13 Device and cost | 26.42 M parameters | Not reported | – | standard |

## Where the claims outrun the evidence

- The abstract's claim that instructions "serve as semantic priors" does not extend to covert speech: the three instruction settings give the same chance-level accuracy (Fig. 3), and v1 Table 2 omits BCIC-Speech.
- v1 credits text embeddings with fine-tuned gains (v1 Sec. 3.6); v3 assigns the same fine-tuned numbers to an MLP head, and the authors concede that fine-tuning "uses a learned classification head with a fixed output label set" (v3 Appendix E.1).

## What the field needs next

- M06: covert speech through the language path per participant, against the 0.20 chance level.
- M03: pretraining with and without the speech EEG corpora.
- M12: per-participant scoring on the competition's released test trials, beside the 82.6% entry [[4]](#ref-4).

## Questions for the authors

- Are trials 301–350 the competition's validation release?
- How did LEAF's BCIC-Speech mean and kappa stay identical when the training trials changed from 1–300 to 1–250?
- Which classification path produced the fine-tuned tables of v1 and v2, and what are the per-participant BCIC-Speech results?

## Appendix: literature search

- M06, language-conditioned-neural-foundation-decoder (topic table, appended). Inclusion rule: as in the topic table (speech or language decoders from EEG, MEG or intracranial recordings that start from a checkpoint pretrained on large neural corpora, classified by how the output is produced); prior means first public before 2025-03, 2025-03 to 2026-03 is concurrent. Counts: 7,345 unique studies slot-filled for M06; 62 unique studies keyword matches. Prior unique decoders with a design label: 2, both per-task head [[6]](#ref-6), [[7]](#ref-7); instruction-conditioned query transformer with class-name prototypes 0 of 2. NeuroLM [[5]](#ref-5) (prior, cited by the target, no speech task) is labelled outside the population: language-model token generation. Read in full: [[5]](#ref-5), and the target in versions 1 to 3. Known-item recall 1.0.
- M03, neural-foundation-model-speech-transfer (topic table, appended). Inclusion rule: as in the topic table (speech or language decoders from EEG, MEG or intracranial recordings that fine-tune a neural foundation model), same chronology window. Counts: 1,526 unique studies slot-filled for M03; 40 unique studies keyword matches; the table's usual design, a general neural checkpoint fine-tuned for the speech task, 28. Prior unique decoders labelled for this review: 2, single-dataset fine-tuning 2. Read in full: [[5]](#ref-5). Known-item recall 1.0.
- M12, bci2020-imagined-speech-benchmark (topic table, appended). Inclusion rule: as in the topic table (classification results on the 2020 International BCI Competition Track 3 imagined-speech data, classified by the test data scored and the subject scope of training), with the names BCIC-Speech and BCIC2020-3 added; prior means first public before 2025-03. Counts: 6,960 unique studies slot-filled for M12; 16 unique studies keyword matches. Prior unique studies labelled: 9; per-participant training on held-out trials 5, cross-validation with subject scope not stated 1, protocol not stated 3, pooled cross-trial split 0. Read in full: [[4]](#ref-4), [[3]](#ref-3), [[8]](#ref-8). Known-item recall 0.75 in this review's run (missed: Lee et al. 2021); earlier table value 0.33.

## References

Numbered by first citation. BibTeX in the same order and keys: [leaf-language-eeg-aligned-foundation-model-for-brain-computer-interfaces.bib](leaf-language-eeg-aligned-foundation-model-for-brain-computer-interfaces.bib).

1. <a id="ref-1"></a>Jiang, M., Zhang, S., Yang, Z., Wu, M., Jiang, W., Guo, Z., et al. “LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.24302](https://doi.org/10.48550/arXiv.2509.24302). arXiv:[2509.24302](https://arxiv.org/abs/2509.24302). Target. v1 (2025-09-29, titled ELASTIQ), v2 (2026-03-23) and v3 (2026-10-31) compared. [wiki: arxiv-2509.24302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.24302/article.md)
2. <a id="ref-2"></a>Zhang, S., Jiang, M., Zhang, W., Chen, J., Guo, Z., Li, Y., et al. “EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.13072](https://doi.org/10.48550/arXiv.2608.13072). arXiv:[2608.13072](https://arxiv.org/abs/2608.13072). Same group; 0.4769 balanced accuracy on the same BCIC-Speech test trials. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-prime-prototype-aligned-representation-learning-with-multi-level-conditioning-for-eeg-decoding) [wiki: arxiv-2608.13072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.13072/article.md)
3. <a id="ref-3"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2012.03632](https://doi.org/10.48550/arXiv.2012.03632). arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Per-participant five-class Track 3 result on the released validation trials (M12). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
4. <a id="ref-4"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Track 3 protocol (350 released trials per participant) and best entry, 82.6% on the released test trials (M12). [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
5. <a id="ref-5"></a>Jiang, W., Wang, Y., Lu, B., Li, D. “NeuroLM: A Universal Multi-task Foundation Model for Bridging the Gap between Language and EEG Signals.” *International Conference on Learning Representations (ICLR)*, 2025. doi:[10.48550/arXiv.2409.00101](https://doi.org/10.48550/arXiv.2409.00101). arXiv:[2409.00101](https://arxiv.org/abs/2409.00101). Cited by the target; EEG tokens in a language model's vocabulary, multi-task instruction tuning; no speech task (M03, M06).
6. <a id="ref-6"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Per-task head on a pretrained neural checkpoint (M03, M06). [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
7. <a id="ref-7"></a>Lamprou, Z., Moshfeghi, Y. “On Creating A Brain-To-Text Decoder.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.06326](https://doi.org/10.48550/arXiv.2501.06326). arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). Per-task head on a pretrained neural checkpoint (M03, M06). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
8. <a id="ref-8"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life (Basel)*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). Subject-dependent Track 3 result (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach) [wiki: pmc-11595501-hybriddl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybriddl/article.md) [wiki: pmc-11595501-eegdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-eegdl/article.md) [wiki: doi-10.3390-life14111501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-life14111501/article.md) [wiki: pmc-11595501-hybdl-imgspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybdl-imgspeech/article.md)
9. <a id="ref-9"></a>Wang, S., Deng, Y., Bao, Z., Zhan, X., Duan, Y. “NeuroTTT: Bridging Pretraining-Downstream Task Misalignment in EEG Foundation Models via Test-Time Training.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.26301](https://doi.org/10.48550/arXiv.2509.26301). arXiv:[2509.26301](https://arxiv.org/abs/2509.26301). Per-task head on an EEG foundation model; 0.5898 balanced accuracy with per-participant competition splits (M12). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim) [wiki: arxiv-2509-26301-neurottt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-26301-neurottt/article.md) [wiki: arxiv-2509.26301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26301/article.md)
