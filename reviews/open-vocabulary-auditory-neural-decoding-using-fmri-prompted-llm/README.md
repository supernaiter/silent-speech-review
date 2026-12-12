# Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM

Xiaoyu Chen, Changde Du, Liu Che, Yizhe Wang, Huiguang He. arXiv preprint, 2024. [arXiv 2405.07840](https://arxiv.org/abs/2405.07840) · later version: ICASSP 2025, [DOI 10.1109/ICASSP49660.2025.10890142](https://doi.org/10.1109/ICASSP49660.2025.10890142)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive story listening | Perceived speech |  | ● Standard (Public LeBel et al. recordings.) |
| M02 Teacher signal | Contrastive pull to text-to-text prompt | No brain-text contrastive term (fMRI) | 9 of 9 | ● Standard (EEG precedents (DeWave, BELT); gain at most 0.0139 METEOR.) |
| M03 Train / calibrate | Per subject, 3 subjects, two stages | Per-subject training |  | ● Standard (No validation set or selection rule stated.) |
| M04 Use-time act | Passive listening | Perceived speech |  | ● Standard (Same task as the comparator.) |
| M05 Sensing | 3T fMRI, auditory-cortex voxels | fMRI, multiple regions |  | ● Standard (Tang et al. use multiple cortical regions.) |
| M06 Decoding | fMRI prefix into fine-tuned GPT-2 | No brain-conditioned generator | 4 of 6 | ● Standard (BART variant existed; level with concurrent BrainLLM at equal size.) |
| M07 Runtime aids | GPT-2, size not stated | Pretrained language model |  | ● Standard (Decoding search not stated.) |
| M08 Output | Text per 20 s window, TR stop tokens | Word sequence per window |  | ● Standard (Output lengths not reported.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Forced-aligned transcripts, no punctuation | Stimulus transcript |  | ● Standard (Same references as the comparator.) |
| M12 Evaluation | BLEU-1, METEOR, BERTScore; one test story | Language similarity with a brain-free floor |  | ✕ Not reported (No floor, no repeated runs; comparator values copied.) |
| M13 Hardware & limits | One A100 GPU, 30-token prompt | Offline GPU training |  | ● Standard (Prompt length capped by GPU memory.) |

</details>

## Verdict

When it appeared (arXiv, 2024-05), BP-GPT [[1]](#ref-1) was level with the one prior decoder of the same listening data and test story: METEOR 0.2082, 0.1976 and 0.2034 for subjects UTS01 to UTS03 against 0.1621, 0.1677 and 0.1703 for Tang et al., but BLEU-1 0.2159, 0.2111 and 0.2113 against 0.2331, 0.2426 and 0.2470 (Table 2) [[2]](#ref-2); today the [concurrent] BrainLLM with GPT-2-xl reports METEOR up to 0.2180 and BLEU-1 of 0.2497 to 0.2539 on the same story and subjects [[3]](#ref-3), ahead of BP-GPT in 5 of 6 subject-metric pairs<!--calc-->; the [concurrent] PredFT reports higher BLEU-1 on these subjects (32.46 to 34.95 in percent) under its own re-scored protocol, without METEOR [[4]](#ref-4). Both changed components are standard: 2 of 6 earlier fMRI language decoders conditioned a pretrained language model on brain features (Appendix), and EEG decoders already used contrastive brain-to-language alignment [[5]](#ref-5), [[6]](#ref-6). Within the paper the METEOR lead depends on the stop rule: with the word-rate model that Tang et al. use, BP-GPT is below them on METEOR and BLEU-1 in all three subjects (Tables 2, 3), though that comparison still differs in voxels and scoring windows. The paper has no brain-free reference of its own.

## Against the field, component by component

### M06 Processing: fMRI prefix prompt into a fine-tuned GPT-2

**Usual approach:** 4 of the 6 earlier fMRI decoders of language stimuli with multi-word output use no generator conditioned on brain features: three retrieve fixed passages or sentences [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9) and Tang et al. score language-model candidates with an encoding model [[2]](#ref-2) (Appendix). Brain2Word steers GPT-2 with decoded words [[10]](#ref-10) and UniCoRN feeds an fMRI encoder into BART [[11]](#ref-11); BP-GPT's learned 30-token prefix for GPT-2 (Secs. 3.2.1, 4.2) is the ClipCap design [[12]](#ref-12) moved from image features to fMRI (Sec. 3.1).

**State of the art:** the [concurrent] BrainLLM, with a closely related design (brain embeddings through an adapter into the model input, and Tang et al.'s word-rate rule), reports METEOR 0.2078, 0.2031 and 0.2180 with GPT-2-xl on the same story and subjects in its later version; with GPT-2 small it is within 0.0041 METEOR of BP-GPT in each subject<!--calc-->, and its authors call the two "more similar" at equal size [[3]](#ref-3).

Against Tang et al., BP-GPT changes the decoder, the voxels (auditory cortex only, Sec. 4.2; Tang et al. use multiple cortical regions [[2]](#ref-2)) and the stop rule (TR-boundary `$` tokens, Sec. 3.4). Within the paper the stop rule moves the result most: the tokens raise METEOR from 0.1451 to 0.2082 for UTS01 (Table 3, Table 4). BrainLLM with GPT-2 small beats Tang et al.'s METEOR in every subject under the word-rate rule [[3]](#ref-3), so the shortfall is specific to BP-GPT's word-rate setting, not to brain prompting. Standard: a known design that does not beat the prior system under the comparator's rule here.

### M02 Training-only supervision: contrastive pull towards a text-to-text prompt

**Usual approach:** none of the 9 earlier fMRI language decoders trains with a contrastive brain-to-text term (Appendix). BP-GPT pulls the fMRI prompt towards the prompt of a BERT-to-GPT-2 text reconstructor, which it treats as "the optimal prompt" (Secs. 1, 3.2.2).

**State of the art:** the design predates the paper in EEG: DeWave [[5]](#ref-5) and BELT [[6]](#ref-6) used contrastive EEG-text alignment in 2023-09. No later decoder of this story ablates such a term; the paper's own gain is at most 0.0139 METEOR (UTS01, Table 3)<!--calc-->.

The term raises all 18 cells of Table 3<!--calc-->, but with special tokens it adds only 0.0018 to 0.0139 METEOR while the text-to-text teacher reaches 0.2549 to 0.2627 (Table 1)<!--calc-->; the authors themselves report "a big gap" (Sec. 4.6.1). Using the teacher's prompt as the target is a variant of an existing design: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive story listening | Perceived speech | – | standard |
| M02 Training-only supervision | Contrastive pull to text-to-text prompt | No brain-text contrastive term (fMRI) (9) | – | standard |
| M03 Training and adaptation | Per subject, 3 subjects, two stages | Per-subject training | – | standard |
| M04 Use-time action | Passive listening | Perceived speech | – | standard |
| M05 Sensors | 3T fMRI, auditory-cortex voxels | fMRI, multiple regions | – | standard |
| M06 Processing and decoding | fMRI prefix into fine-tuned GPT-2 | No brain-conditioned generator (4) | METEOR 0.2078-0.2180, same story, GPT-2-xl [[3]](#ref-3) | standard |
| M07 Lexicon and LM | GPT-2, size not stated | Pretrained language model | – | standard |
| M08 Output | Text per 20 s window, TR stop tokens | Word sequence per window | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Forced-aligned transcripts, no punctuation | Stimulus transcript | – | standard |
| M12 Evaluation | BLEU-1, METEOR, BERTScore; one test story | Language similarity with a brain-free floor | – | not reported |
| M13 Device and cost | One A100 GPU, 30-token prompt | Offline GPU training | – | standard |

## Where the claims outrun the evidence

- The headline "improvement up to 4.61% on METEOR" (Abstract) depends on the stop rule: with the word-rate model, BP-GPT is below Tang et al. by 0.017 to 0.021 METEOR and 0.028 to 0.048 BLEU-1 in every subject (Table 2, Table 3)<!--calc-->. With the tokens METEOR rises while BLEU-1 stays below, which our inference ties to longer outputs (more recall, less precision); output lengths are not reported (Sec. 4.5, Sec. 4.6)<!--calc-->.
- The Tang et al. row of Table 2 equals their own Table 1, scored on 20 s windows around every second [[2]](#ref-2); BP-GPT scores non-overlapping 20 s windows (Sec. 4.2), so the comparator was not re-scored.
- No brain-free floor: Tang et al. report BLEU-1 0.1908 and METEOR 0.1323 for language-model sequences generated without brain data [[2]](#ref-2). BP-GPT's BLEU-1 is 0.020 to 0.025 above that floor, Tang et al.'s 0.042 to 0.056<!--calc-->; a brain-free GPT-2-xl in BrainLLM reaches 0.1417 BLEU-1 and 0.1181 METEOR [[3]](#ref-3). Neither floor uses a GPT-2 fine-tuned on these transcripts, which "feasible and effective" (Abstract) needs.
- Sec. 4.5 states BERTScore gains of 1.87% to 2.43%; Table 2 gives 0.0216 to 0.0243<!--calc-->.

## What the field needs next

- M12: score decoders of this story under both stop rules, with output lengths and a shuffled-fMRI floor from the same model.
- M06: compare an fMRI prefix with BrainLLM's input embedding at equal GPT-2 size, voxels and windows, with repeated runs.

## Questions for the authors

- Were Tang et al.'s values re-scored on your windows or copied from their Table 1?
- Which GPT-2 size and decoding search were used?
- Which data selected the hyperparameters, and what is the spread over repeated runs?

## Appendix: literature search

**M06 fmri-language-decoder-with-pretrained-language-model.** Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined) with multi-word output (generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences or passages); image- and video-evoked captioning, EEG, MEG and intracranial decoders, encoding-only studies, reviews and datasets excluded; versions merged; works the target cites screened by the same rule. Window: prior before 2023-11-13, [concurrent] 2023-11-13 to 2024-11-13, [later] after. Counts: 7,345 unique studies slot-filled for M06; 47 unique studies by keyword matches in the topic table, 14 included there; three decoders the target cites are outside the collection and added (Pereira et al. [[8]](#ref-8), Sun et al. [[9]](#ref-9), UniCoRN [[11]](#ref-11)). Prior population 6 (confirmed, unique studies): retrieval of fixed sentences or passages 3 [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), encoding-model scoring of language-model candidates 1 [[2]](#ref-2), pretrained language model conditioned on brain features 2 [[10]](#ref-10), [[11]](#ref-11). [Concurrent] 6, among them BrainLLM [[3]](#ref-3); [later] 4. Read at the matching passage: Tang et al. (Table 1, Methods), Brain2Word (Introduction), UniCoRN (Abstract), BrainLLM (Suppl. Table 15, Suppl. B.7.1). Known-item recall 1.0 (2 of 2 cited fMRI decoders in the collection found).

**M02 (topic table filed under M06) fmri-language-decoder-training-objective.** Inclusion rule: decoders of speech or language content from fMRI, alone or with EEG; visual-stimulus decoders, vocal-tract MRI, neuroscience analyses without a content decoder, reviews and commentaries excluded; versions merged; works the target cites added. Design compared: a training-only contrastive term pulling the brain representation towards a text or language-model representation, versus none. Counts: 95 unique studies by keyword matches in the topic table; 13 included there, 5 of them classification into fixed classes. Prior population at the target's date 9 (confirmed, unique studies; 8 dated, 1 with unresolved month): contrastive brain-to-text term 0 of 9. Cross-signal priors read at the matching passage: DeWave [[5]](#ref-5) and BELT [[6]](#ref-6) (Abstracts, EEG, 2023-09). Same-group earlier work: BraVL [[13]](#ref-13) aligns fMRI with linguistic features by mutual-information terms for visual stimuli (Abstract, 2022-10), excluded by the stimulus rule.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, X., Du, C., Liu, C., Wang, Y., He, H. “Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM.” *arXiv preprint*, 2024. arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). arXiv v1 2024-05-13 (author printed as Liu Che); a later version, BP-GPT: Auditory Neural Decoding Using fMRI-prompted LLM, appeared as arXiv 2502.15172 and at ICASSP 2025 (doi:10.1109/ICASSP49660.2025.10890142) [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
3. <a id="ref-3"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8, 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). BrainLLM; arXiv v1 2023-11-16; full-story values and the comparison with BP-GPT first in later versions [concurrent] [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
4. <a id="ref-4"></a>Yin, C., Ye, Z., Li, P. “Language Reconstruction with Brain Predictive Coding from fMRI Data.” *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2026, 20720–20743. doi:[10.18653/v1/2026.acl-long.949](https://doi.org/10.18653/v1/2026.acl-long.949). arXiv:[2405.11597](https://arxiv.org/abs/2405.11597). arXiv v1 2024-05-19; LeBel results in the 2026 version [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/language-reconstruction-with-brain-predictive-coding-from-fmri-data) [wiki: acl2026-pred-fmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl2026-pred-fmri/article.md)
5. <a id="ref-5"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030).
6. <a id="ref-6"></a>Zhou, J., Duan, Y., Chang, Y., Wang, Y., Lin, C. “BELT: Bootstrapping Electroencephalography-to-Language Decoding and Zero-Shot Sentiment Classification by Natural Language Supervision.” *arXiv preprint*, 2023. arXiv:[2309.12056](https://arxiv.org/abs/2309.12056).
7. <a id="ref-7"></a>Wehbe, L., Murphy, B., Talukdar, P., Fyshe, A., Ramdas, A., Mitchell, T. “Simultaneously Uncovering the Patterns of Brain Regions Involved in Different Story Reading Subprocesses.” *PLoS ONE*, 2014, 9(11), e112575. doi:[10.1371/journal.pone.0112575](https://doi.org/10.1371/journal.pone.0112575). [wiki: pmc-4245107-storyfmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4245107-storyfmri/article.md)
8. <a id="ref-8"></a>Pereira, F., Lou, B., Pritchett, B., Ritter, S., Gershman, S. J., Kanwisher, N., et al. “Toward a universal decoder of linguistic meaning from brain activation.” *Nature Communications*, 2018, 9, 963. doi:[10.1038/s41467-018-03068-4](https://doi.org/10.1038/s41467-018-03068-4).
9. <a id="ref-9"></a>Sun, J., Wang, S., Zhang, J., Zong, C. “Towards Sentence-Level Brain Decoding with Distributed Representations.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33, 7047–7054. doi:[10.1609/aaai.v33i01.33017047](https://doi.org/10.1609/aaai.v33i01.33017047).
10. <a id="ref-10"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
11. <a id="ref-11"></a>Xi, N., Zhao, S., Wang, H., Liu, C., Qin, B., Liu, T. “UniCoRN: Unified Cognitive Signal ReconstructioN bridging cognitive signals and human language.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 13277–13291. doi:[10.18653/v1/2023.acl-long.741](https://doi.org/10.18653/v1/2023.acl-long.741). arXiv:[2307.05355](https://arxiv.org/abs/2307.05355).
12. <a id="ref-12"></a>Mokady, R., Hertz, A., Bermano, A. H. “ClipCap: CLIP Prefix for Image Captioning.” *arXiv preprint*, 2021. arXiv:[2111.09734](https://arxiv.org/abs/2111.09734).
13. <a id="ref-13"></a>Du, C., Fu, K., Li, J., He, H. “Decoding Visual Neural Representations by Multimodal Learning of Brain-Visual-Linguistic Features.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2023, 45(9), 10760–10777. doi:[10.1109/TPAMI.2023.3263181](https://doi.org/10.1109/TPAMI.2023.3263181). arXiv:[2210.06756](https://arxiv.org/abs/2210.06756).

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
- [`components/M06/fmri-language-decoder-training-objective.csv`](../../components/M06/fmri-language-decoder-training-objective.csv): M06 topic "fmri-language-decoder-training-objective", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/fmri-language-decoder-with-pretrained-language-model.csv`](../../components/M06/fmri-language-decoder-with-pretrained-language-model.csv): M06 topic "fmri-language-decoder-with-pretrained-language-model", every candidate paper with its decision (7345 slot-filled, 47 pattern match, usual design in 11, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
