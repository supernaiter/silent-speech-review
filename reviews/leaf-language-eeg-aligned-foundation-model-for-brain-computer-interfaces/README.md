# LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces

Jiang M, Zhang S, Yang Z, Wu M, Jiang W, Guo Z, Zhang W, Liu R, Zhang S, Li Y, Ding Y, Guan C. arXiv, 2025. [arXiv:2509.24302](https://arxiv.org/abs/2509.24302)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Benchmarks; pretraining incl. three speech-EEG sets | Recorded protocol |  | ● Standard (From the benchmarks.) |
| M02 Teacher signal | Class-name text embeddings | Task labels |  | ● Standard (Labels only.) |
| M03 Train / calibrate | Speech-rich pretraining, 16-dataset instruction tuning | Single-dataset fine-tuning | 3 of 3 | ● Standard (NeuroLM tuned across datasets first.) |
| M04 Use-time act | Offline covert-speech trials | Overt or silent production |  | ● Standard (From the benchmark.) |
| M05 Sensing | Scalp EEG, 65-channel template | Scalp EEG |  | ● Standard (Interpolated montage.) |
| M06 Decoding | Instruction-conditioned Q-Former, class-name prototypes | Per-task head | 3 of 3 | ● Standard (CLIP-style prototypes; no gain on speech.) |
| M07 Runtime aids | Frozen sentence encoder on class names | None |  | ● Standard (No lexicon or LM.) |
| M08 Output | Class labels | Class labels |  | ● Standard (Closed set.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus labels and splits | Corpus labels |  | ● Standard (From the benchmark.) |
| M12 Evaluation | Own split, test trials 301–350, reruns | Per-participant held-out trials | 5 of 10 | ▼ Behind (Reruns below their sources.) |
| M13 Hardware & limits | 26.42 M parameters | Not reported |  | ● Standard (No inference cost.) |

</details>

## Verdict

On five-class covert speech (BCIC-Speech, 15 participants pooled), LEAF [[1]](#ref-1) reported 0.5453 balanced accuracy in 2025-09, level with the best prior pooled result, CBraMod's 0.5373 ± 0.0108 [[2]](#ref-2), which however is scored on the competition's test trials while LEAF tests trials 301–350 of its own split; on the competition protocol the [concurrent] CSBrain now reaches 0.6004 [[3]](#ref-3). The decoder (M06), an instruction-conditioned Q-Former scored against class-name embeddings, is standard: it joins CLIP-style class-name prototypes [[4]](#ref-4) with an instruction-aware Q-Former [[5]](#ref-5), and adds nothing on covert speech: v3 takes the headline from an MLP head (v3 Sec. 2.4), the language path reaches 0.5338 (v3 Table 7), and direct inference is 0.20 under every instruction setting (Fig. 3), chance for five classes<!--calc-->. Training (M03) is standard, since NeuroLM already instruction-tuned one model across EEG datasets [[6]](#ref-6). Evaluation (M12) is behind: the covert-speech "state-of-the-art" claim rests on reruns far below their sources, CBraMod at 0.4280 against its own 0.5373, while 3 of 10 earlier Track 3 studies score the released test trials (Appendix).

## Against the field, component by component

### M06 Processing and decoding: instruction-conditioned Q-Former with class-name prototypes

**Usual approach:** All 3 earlier speech decoders built on a pretrained neural checkpoint (Appendix) [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2) put a per-task head on it; NeuroLM [[6]](#ref-6) feeds EEG tokens to a language model that generates the answer. LEAF scores classes by cosine similarity to their name embeddings after an instruction-conditioned Q-Former (Sec. III-B).

**State of the art:** On BCIC-Speech this path reaches 0.5338 balanced accuracy (v3 Table 7, 2026), level with the TSception rerun (0.5314) within its ±0.0078 spread; the 0.5453 headline comes from the MLP path [[1]](#ref-1).

Verdict: standard. The combination is new among EEG decoders (0 of 3, Appendix), but both parts have precedents elsewhere and it brings no gain on speech. v2 says fine-tuning "does not introduce any additional classification head" (Sec. III-C), v3 that "the IQF and textual class prototypes are excluded" from that path (v3 Sec. 2.4). The classes are words (Table I), where name semantics should help most, yet all three instruction settings give 0.20 (Fig. 3); the mean gain, 0.4738 to 0.5004 (Fig. 6D), comes from other datasets.

### M03 Training: speech-rich pretraining and multi-dataset instruction tuning

**Usual approach:** All 3 earlier checkpoint-based speech decoders (Appendix) fine-tune on one target dataset [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2). LEAF pretrains on about 1153 hours including three imagined-, silent- or inner-speech EEG corpora, then instruction-tunes one model on all 16 downstream training splits before fine-tuning (Sec. IV-A, IV-C).

**State of the art:** NeuroLM introduced multi-task EEG instruction tuning in 2024 [[6]](#ref-6); on the pooled competition protocol single-dataset fine-tuning leads, CSBrain at 0.6004 (2025) [[3]](#ref-3).

No ablation drops the speech corpora (Table IV), so their effect on covert speech is untested. Verdict: standard.

### M12 Evaluation: own split, weakened baselines

**Usual approach:** 5 of the 10 earlier Track 3 studies (Appendix) train per participant and score held-out trials, such as the validation release (59.47%) [[9]](#ref-9); 3 score the competition's test release, including the one pooled study, CBraMod (0.5373) [[2]](#ref-2). LEAF pools participants and tests trials 301–350 (Table I; v1 Table 11).

**State of the art:** On the pooled test-release protocol, CSBrain's 0.6004 (2025) [[3]](#ref-3); per participant, the competition's best entry, 82.6% accuracy (2022) [[10]](#ref-10).

This undoes the v1 claim of "state-of-the-art performance (54.53%) on this covert speech dataset" (v1 Sec. 3.3). The claim rests on the authors' reruns (Appendix E), and their CBraMod rerun scores 0.4280, 10.93 points below the 0.5373 CBraMod reports for pooled participants; LaBraM's rerun, 0.4819, is below the 0.5060 that CBraMod's paper reports for it<!--calc-->. Test trials differ, but LEAF's 0.80-point lead over CBraMod's own number is inside its ±0.0108 spread<!--calc-->. v1 drew validation from its first 300 trials and v2 fixes it to 251–300; every rerun moved (TSception 0.5360 to 0.5314, CBraMod 0.4288 to 0.4280) while LEAF's 0.5453 and 0.4317 stayed identical (v1 Table 1; Table III(d)). Verdict: behind the best comparable work, CBraMod's protocol.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Benchmarks; pretraining incl. three speech-EEG sets | Recorded protocol | – | standard |
| M02 Training-only supervision | Class-name text embeddings | Task labels | – | standard |
| M03 Training and adaptation | Speech-rich pretraining, 16-dataset instruction tuning | Single-dataset fine-tuning (3) | [[3]](#ref-3) (2025): 0.6004 BAcc, pooled, test trials | standard |
| M04 Use-time action | Offline covert-speech trials | Overt or silent production | – | standard |
| M05 Sensors | Scalp EEG, 65-channel template | Scalp EEG | – | standard |
| M06 Processing and decoding | Instruction-conditioned Q-Former, class-name prototypes | Per-task head (3) | – | standard |
| M07 Lexicon and LM | Frozen sentence encoder on class names | None | – | standard |
| M08 Output | Class labels | Class labels | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Corpus labels and splits | Corpus labels | – | standard |
| M12 Evaluation | Own split, test trials 301–350, reruns | Per-participant held-out trials (5) | [[3]](#ref-3) (2025): 0.6004 BAcc, pooled, test trials | behind |
| M13 Device and cost | 26.42 M parameters | Not reported | – | standard |

## Where the claims outrun the evidence

- The abstract's claim that instructions "serve as semantic priors" does not extend to covert speech: the three instruction settings give the same chance-level accuracy (Fig. 3), and v1 Table 2 omits BCIC-Speech.
- v1 credits text embeddings with fine-tuned gains (v1 Table 3: OpenBMI-MI 0.8144, SEED 0.7011); v3 gives the MLP head the same SEED 0.7011 and BCIC-Speech 0.5453 (v3 Table 7), and the authors concede that fine-tuning "uses a learned classification head with a fixed output label set" (v3 Appendix E.1).

## What the field needs next

- M06: covert speech through the language path, against the 0.20 chance level.
- M03: pretraining with and without the speech EEG corpora.
- M12: scoring on the competition's released test trials, beside CBraMod's 0.5373 and CSBrain's 0.6004 [[3]](#ref-3).

## Questions for the authors

- Are trials 301–350 the competition's validation release?
- Why are the CBraMod and LaBraM reruns below their published values, and why did LEAF's numbers not change when every rerun did?
- Which classification path produced the fine-tuned tables of v1 and v2?

## Appendix: literature search

- M06, language-conditioned-neural-foundation-decoder (topic table, appended). Inclusion rule: as in the topic table (speech or language decoders from EEG, MEG or intracranial recordings that start from a checkpoint pretrained on large neural corpora, classified by how the output is produced); prior means first public before 2025-03, 2025-03 to 2026-03 is concurrent. Counts: 7,345 unique studies slot-filled for M06; 62 unique studies keyword matches. Prior unique decoders with a design label: 3, all per-task head [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2) (CBraMod added from the target's reference list); instruction-conditioned query transformer with class-name prototypes 0 of 3. Labelled outside the population (other tasks or signals): NeuroLM [[6]](#ref-6), language-model token generation; CLIP [[4]](#ref-4), class-name prototypes; InstructBLIP [[5]](#ref-5), instruction-aware Q-Former. Read in full: [[6]](#ref-6), [[2]](#ref-2), and the target in versions 1 to 3. Known-item recall 0.67 in this review's run (missed: CBraMod); earlier table value 1.0.
- M03, neural-foundation-model-speech-transfer (topic table, appended). Inclusion rule: as in the topic table (speech or language decoders from EEG, MEG or intracranial recordings that fine-tune a neural foundation model), same chronology window. Counts: 1,526 unique studies slot-filled for M03; 40 unique studies keyword matches; the table's usual design, a general neural checkpoint fine-tuned for the speech task, 28. Prior unique decoders labelled for this review: 3, single-dataset fine-tuning 3. Read in full: [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 0.67 in this review's run (missed: CBraMod); earlier table value 1.0.
- M12, bci2020-imagined-speech-benchmark (topic table, appended). Inclusion rule: as in the topic table (classification results on the 2020 International BCI Competition Track 3 imagined-speech data, classified by the test data scored and the subject scope of training), with the names BCIC-Speech and BCIC2020-3 added; prior means first public before 2025-03. Counts: 6,960 unique studies slot-filled for M12; 16 unique studies keyword matches. Prior unique studies labelled: 10 (CBraMod added from the target's reference list); per-participant training on held-out trials 5, participants pooled 1, cross-validation with subject scope not stated 1, protocol not stated 3; scored on the competition's released test trials 3. Read in full: [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 0.6 in this review's run (missed: Lee et al. 2021, CBraMod); earlier table value 0.33.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jiang, M., Zhang, S., Yang, Z., Wu, M., Jiang, W., Guo, Z., et al. “LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.24302](https://doi.org/10.48550/arXiv.2509.24302). arXiv:[2509.24302](https://arxiv.org/abs/2509.24302). Target. v1 (2025-09-29, titled ELASTIQ), v2 (2026-03-23) and v3 (2026-10-31) compared. [wiki: arxiv-2509.24302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.24302/article.md)
2. <a id="ref-2"></a>Wang, J., Zhao, S., Luo, Z., Zhou, Y., Jiang, H., Li, S., et al. “CBraMod: A Criss-Cross Brain Foundation Model for EEG Decoding.” *International Conference on Learning Representations (ICLR)*, 2025. doi:[10.48550/arXiv.2412.07236](https://doi.org/10.48550/arXiv.2412.07236). arXiv:[2412.07236](https://arxiv.org/abs/2412.07236). Cited and rerun by the target; pooled BCIC2020-3 result on the competition test trials, 0.5373 balanced accuracy (M03, M06, M12).
3. <a id="ref-3"></a>Zhou, Y., Wu, J., Ren, Z., Yao, Z., Lu, W., Peng, K., et al. “CSBrain: A Cross-scale Spatiotemporal Brain Foundation Model for EEG Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2506.23075](https://doi.org/10.48550/arXiv.2506.23075). arXiv:[2506.23075](https://arxiv.org/abs/2506.23075). Pooled BCIC2020-3 result on the competition test trials, 0.6004 balanced accuracy (M03, M12). [concurrent]
4. <a id="ref-4"></a>Radford, A., Kim, J. W., Hallacy, C., Ramesh, A., Goh, G., Agarwal, S., et al. “Learning Transferable Visual Models From Natural Language Supervision.” *International Conference on Machine Learning (ICML)*, 2021, 8748-8763. doi:[10.48550/arXiv.2103.00020](https://doi.org/10.48550/arXiv.2103.00020). arXiv:[2103.00020](https://arxiv.org/abs/2103.00020). Cited by the target; zero-shot classification against text embeddings of class names (M06).
5. <a id="ref-5"></a>Dai, W., Li, J., Li, D., Tiong, A. M. H., Zhao, J., Wang, W., et al. “InstructBLIP: Towards General-purpose Vision-Language Models with Instruction Tuning.” *Advances in Neural Information Processing Systems*, 2023. doi:[10.48550/arXiv.2305.06500](https://doi.org/10.48550/arXiv.2305.06500). arXiv:[2305.06500](https://arxiv.org/abs/2305.06500). Instruction-aware Q-Former (M06).
6. <a id="ref-6"></a>Jiang, W., Wang, Y., Lu, B., Li, D. “NeuroLM: A Universal Multi-task Foundation Model for Bridging the Gap between Language and EEG Signals.” *International Conference on Learning Representations (ICLR)*, 2025. doi:[10.48550/arXiv.2409.00101](https://doi.org/10.48550/arXiv.2409.00101). arXiv:[2409.00101](https://arxiv.org/abs/2409.00101). Cited by the target; EEG tokens in a language model's vocabulary, multi-task instruction tuning; no speech task (M03, M06).
7. <a id="ref-7"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Per-task head on a pretrained neural checkpoint (M03, M06). [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
8. <a id="ref-8"></a>Lamprou, Z., Moshfeghi, Y. “On Creating A Brain-To-Text Decoder.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.06326](https://doi.org/10.48550/arXiv.2501.06326). arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). Per-task head on a pretrained neural checkpoint (M03, M06). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
9. <a id="ref-9"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2012.03632](https://doi.org/10.48550/arXiv.2012.03632). arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Per-participant five-class Track 3 result on the released validation trials (M12). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
10. <a id="ref-10"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Track 3 protocol (350 released trials per participant) and best entry, 82.6% on the released test trials (M12). [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
11. <a id="ref-11"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life (Basel)*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). Subject-dependent Track 3 result (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach) [wiki: pmc-11595501-hybriddl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybriddl/article.md) [wiki: pmc-11595501-eegdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-eegdl/article.md) [wiki: doi-10.3390-life14111501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-life14111501/article.md) [wiki: pmc-11595501-hybdl-imgspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybdl-imgspeech/article.md)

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
- [`components/M03/neural-foundation-model-speech-transfer.csv`](../../components/M03/neural-foundation-model-speech-transfer.csv): M03 topic "neural-foundation-model-speech-transfer", every candidate paper with its decision (1526 slot-filled, 40 pattern match, usual design in 28, 2 read in full)
- [`components/M06/language-conditioned-neural-foundation-decoder.csv`](../../components/M06/language-conditioned-neural-foundation-decoder.csv): M06 topic "language-conditioned-neural-foundation-decoder", every candidate paper with its decision (7345 slot-filled, 62 pattern match, usual design in 7, 3 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
