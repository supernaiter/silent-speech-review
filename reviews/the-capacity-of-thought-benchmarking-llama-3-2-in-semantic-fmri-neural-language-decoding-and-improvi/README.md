# The Capacity of Thought: Benchmarking Llama 3.2 in Semantic fMRI Neural Language Decoding and Improving the Huth Encoding-Model Baseline

Suvakovic M, Marhoefer D, Grant-Richards G, Pinero A. arXiv preprint, 2026. [arXiv:2607.12079](https://arxiv.org/abs/2607.12079)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive story listening | Passive story listening |  | ● Standard (Source dataset.) |
| M02 Teacher signal | Transcripts only | None |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-subject ridge; per-subject LLM adapters | Per-subject models |  | ● Standard (GPU ridge: speed only.) |
| M04 Use-time act | Perceived speech | Perceived speech |  | ● Standard (Unchanged.) |
| M05 Sensing | 3T BOLD; 15,000 voxels | 10,000 voxels [@tang2023semantic] |  | ● Standard (Small gain, one subject.) |
| M06 Decoding | Gated cross-attention into frozen Llama-3.2-1B | LM in the decoding loop, of 14 earlier fMRI language decoders | 11 of 14 | ▼ Behind (No gain over zero-fMRI control.) |
| M07 Runtime aids | GPT-2 medium proposals | Pretrained neural LM, of 14 earlier fMRI language decoders | 11 of 14 | ● Standard (Gain within story spread.) |
| M08 Output | Word sequence; one word per window | Word sequence |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Story transcripts | Story transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | One subject per pipeline; no ridge null | Brain-free, permuted, mismatched or chance reference, of 9 earlier decoders of this dataset | 8 of 9 | ▼ Behind (Undoes the 11% figure; baseline claim unsupported.) |
| M13 Hardware & limits | Laboratory fMRI; GPU training | Laboratory fMRI |  | ● Standard (Convenience only.) |

</details>

## Verdict

On subject UTS03 the improved ridge decoder [[1]](#ref-1) reaches METEOR 0.144 with one fixed configuration (0.149 with the configuration picked per test story) on three stories that no earlier decoder of these recordings reports, scored with an unstated window, so it has no shared measure at publication or today; on the dataset's standard test story the same subject was already at 0.1703 with the decoder it improves [[2]](#ref-2) and at 0.2180 with BrainLLM [[3]](#ref-3). The direct route (M06), gated cross-attention into a frozen Llama-3.2-1B, is behind: its output does not beat its own zero-fMRI control (§4.2), whereas earlier decoders of the same recordings, including two that also condition a language model on fMRI, beat a brain-free, permuted or mismatched reference [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2). The proposal-model swap (M07) is standard: 11 of 14 earlier fMRI language decoders already use a pretrained neural language model (Appendix). The direct route's zero-fMRI control is a useful warning, stated by the authors (§5), but permuted and noise inputs were in use before [[3]](#ref-3), [[5]](#ref-5). Evaluation (M12) is behind: one subject per pipeline, a headline chosen on the test stories and no null for the ridge outputs leave "a stronger linear decoding floor" (§6) unsupported.

## Against the field, component by component

### M06 Decoding: gated cross-attention into a frozen Llama

**Usual approach:** 11 of 14 earlier fMRI decoders of language stimuli put a pretrained language model in the decoding loop (Appendix): 5 score its candidates with a brain model [[2]](#ref-2), 6 condition it on brain features, as BrainLLM, which prompts a frozen language model with fMRI per 2-s frame of the same recordings [[3]](#ref-3), BP-GPT [[6]](#ref-6) and PredFT [[7]](#ref-7). None uses gated cross-attention (Appendix); that is the only departure, as the per-window framing is BrainLLM's.

**State of the art:** BrainLLM (Communications Biology 2025) [[3]](#ref-3), full-story METEOR 0.2180 for S3 on the standard test story with GPT-2-xl.

With fMRI zeroed, 1-in-100 ranking stays near 43% against 42.86%, and story-level scores do not move (§4.2), as the authors report (§5). The condition judged is an outcome: decoded output beats a brain-free reference on the same recordings. Among decoders that condition a language model on fMRI, BrainLLM beats its permuted-input control, BLEU-1 0.1899 against 0.1668 (FDR < 0.05) [[3]](#ref-3), and Ye et al. beat mismatched brain signals, 17.35 against 14.89 [[4]](#ref-4); candidate-scoring decoders beat a language-model null [[2]](#ref-2). Verdict: behind against the best comparable work, BrainLLM. Related work (§2) cites neither BrainLLM nor BP-GPT.

### M07 Lexicon and LM: GPT-2 medium proposals

**Usual approach:** 11 of 14 earlier fMRI language decoders decode with a pretrained neural language model (Appendix); BrainLLM already compared GPT-2 sizes, GPT-2-medium included [[3]](#ref-3).

**State of the art:** BrainLLM (Communications Biology 2025) with GPT-2-xl, METEOR 0.2180 for S3 on the standard test story [[3]](#ref-3).

On UTS03 the swap moves average METEOR from 0.140 to 0.144 (Table 1), a gain of 0.004<!--calc-->, while quietfire falls from 0.159 to 0.145, a loss of 0.014 on one story that exceeds the average gain<!--calc-->. Verdict: standard.

### M12 Evaluation: one subject per pipeline, no null for the ridge decoder

**Usual approach:** 8 of the 9 earlier decoders of these recordings report a brain-free, permuted, mismatched or chance-level reference (Appendix), among them the language-model null with permuted responses of Tang and Huth [[8]](#ref-8), which the target cites.

**State of the art:** Tang and Huth (Current Biology 2025) [[8]](#ref-8), per-participant scores against a language-model null, with a permuted-response control.

Ridge results come from UTS03 only and LLM results from UTS01 only (Tables 1-2), despite the claimed comparison on identical data splits (§1). The 11% gain (0.134 to 0.149, §6) uses the per-story-optimal mix, chosen on the test stories (Table 1 caption); with one configuration it is 0.134 to 0.144, about 7.5%<!--calc-->, with no null on these stories and no second subject. Verdict: behind against the best comparable work, Tang and Huth; the 11% figure falls, and "a stronger linear decoding floor" (§6) is unsupported rather than refuted.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive story listening | Passive story listening | – | standard |
| M02 Training-only supervision | Transcripts only | None | – | standard |
| M03 Training and adaptation | Per-subject ridge; per-subject LLM adapters | Per-subject models | – | standard |
| M04 Use-time action | Perceived speech | Perceived speech | – | standard |
| M05 Sensors | 3T BOLD; 15,000 voxels | 10,000 voxels [[2]](#ref-2) | – | standard |
| M06 Processing and decoding | Gated cross-attention into frozen Llama-3.2-1B | LM in the decoding loop, of 14 earlier fMRI language decoders (11) | METEOR 0.2180, S3, standard test story, GPT-2-xl [[3]](#ref-3) | behind |
| M07 Lexicon and LM | GPT-2 medium proposals | Pretrained neural LM, of 14 earlier fMRI language decoders (11) | METEOR 0.2180 with GPT-2-xl [[3]](#ref-3) | standard |
| M08 Output | Word sequence; one word per window | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Story transcripts | Story transcripts | – | standard |
| M12 Evaluation | One subject per pipeline; no ridge null | Brain-free, permuted, mismatched or chance reference, of 9 earlier decoders of this dataset (8) | Language-model null and permuted responses [[8]](#ref-8) | behind |
| M13 Device and cost | Laboratory fMRI; GPU training | Laboratory fMRI | – | standard |

## Where the claims outrun the evidence

- The quietfire peak of 0.159 is called competitive with the 0.16-0.17 reported on a different story (§6); the authors call it approximate (Table 1 caption).
- Table 1 gives the source decoder's WER as a score of about -0.92; Tang et al. report WER 0.9243 for this subject [[2]](#ref-2), about 0.08 under the paper's higher-is-better convention<!--calc-->. §4.2 states "WER = 0.960" where Table 2 lists 0.960 as a score.
- "The cross-modal pathway is functional" (§4.2) rests on an untested marginal drop.

## What the field needs next

- M12: both decoders on the same subjects, all of the dataset, on the standard and new test stories against a brain-free null, with repeated runs.
- M06: gated cross-attention against BrainLLM-style prompting on the same subjects, with permuted- and zero-input controls.

## Questions for the authors

- Which stories train and test each subject, and why ridge on UTS03 but the LLM route on UTS01?
- Was the 15,000-voxel selection fitted on training stories only?
- What does a brain-free null score on buck, quietfire and cautioneating, and is METEOR computed over 20-s windows as in Tang et al.?
- Is the WER column 1 minus WER?

## Appendix: literature search

M06, fmri language decoder with pretrained language model. Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined words, sentences or stories) whose output is multi-word language: generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences or captions; prior = first public before 2026-01, [concurrent] 2026-01 to 2027-01 (target first public 2026-07). Excluded: decoders of image- or video-evoked activity into captions; EEG, MEG and intracranial decoders; encoding-only and neuroscience studies, commentaries, reviews, theses and datasets; versions merged; works the target cites screened by the same rule (Tang and Huth 2025 is included [[8]](#ref-8); Sato and Kobayashi 2025, cited for predicting brain responses from Llama-3 and OPT states, is an encoding study and is excluded). Candidates: study records naming fMRI with language decoding, reconstruction or generation terms, 47 unique studies (slot-filled M06 records across the collection: 7,345 unique studies), plus 39 records from main-text keyword matches for fMRI near decoding or generation of text or language. Decisions: 14 included prior studies, 6 merged versions, 70 excluded, 3 [concurrent], 2 target records; PredFT is prior through its 2024-05 arXiv version. Designs among the 14 (slot-filled, unique studies, each classified by its recorded design): candidates scored by a brain model 5; language model conditioned on brain features 6 (prompt or prefix 3, encoder input 1, steering 1, side network 1); retrieval or identification of fixed sentences, passages or captions 3; gated cross-attention into a frozen language model 0. Read at the deciding passages: [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9), [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7). Known-item recall: 1.0 over four seed studies.

M07, fmri language decoder use time language model. Inclusion rule: the M06 population (14 prior studies; slot-filled M07 records across the collection: 119 unique studies). Pretrained neural language model at decoding time 11 of 14; none 3 of 14 (slot-filled, unique studies). Read: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6). Known-item recall: 1.0.

M12, fmri language decoder brain free control. Inclusion rule: the M06 population (slot-filled M12 records across the collection: 6,960 unique studies). The 9 prior decoders of the same LeBel et al. listening data, each read at the evaluation passage: 8 of 9 report a brain-free, permuted, mismatched or chance-level reference (confirmed, unique studies): language-model null [[2]](#ref-2), [[8]](#ref-8), [[10]](#ref-10); permuted input [[3]](#ref-3); random sequences [[9]](#ref-9); mismatched signals [[4]](#ref-4); chance-level model or retrieval chance [[7]](#ref-7), [[11]](#ref-11); none [[6]](#ref-6). The other 5 prior studies use other data and are not classified for this design. Also read: [[5]](#ref-5) (EEG, outside the population). Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Suvakovic, M., Marhoefer, D., Grant-Richards, G., Pinero, A. “The Capacity of Thought: Benchmarking Llama 3.2 in Semantic fMRI Neural Language Decoding and Improving the Huth Encoding-Model Baseline.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.12079](https://doi.org/10.48550/arXiv.2607.12079). arXiv:[2607.12079](https://arxiv.org/abs/2607.12079). Target, arXiv v1. [wiki: arxiv-2607.12079](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.12079/article.md) [wiki: arxiv-2607.12079-fmrifla](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.12079-fmrifla/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; source of the ridge pipeline and dataset; bioRxiv 10.1101/2022.09.29.509744. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
3. <a id="ref-3"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8, 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). Prior; arXiv 2311.09889, v1 2023-11 (as "Language Generation from Human Brain Activities"); full-story values first in later versions. [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
4. <a id="ref-4"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *arXiv preprint*, 2025. arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). Prior. [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
5. <a id="ref-5"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; first public as arXiv 2405.06459. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
6. <a id="ref-6"></a>Chen, X., Du, C., Liu, C., Wang, Y., He, H. “BP-GPT: Auditory Neural Decoding Using fMRI-prompted LLM.” *ICASSP 2025*, 2025. doi:[10.1109/ICASSP49660.2025.10890142](https://doi.org/10.1109/ICASSP49660.2025.10890142). arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). Prior; first public as arXiv 2405.07840 ("Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM"). [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
7. <a id="ref-7"></a>Yin, C., Ye, Z., Li, P. “Language Reconstruction with Brain Predictive Coding from fMRI Data.” *Proceedings of ACL 2026 (Volume 1: Long Papers)*, 2026, 20720-20743. doi:[10.18653/v1/2026.acl-long.949](https://doi.org/10.18653/v1/2026.acl-long.949). arXiv:[2405.11597](https://arxiv.org/abs/2405.11597). Prior; first public as arXiv 2405.11597. [wiki: acl2026-pred-fmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl2026-pred-fmri/article.md)
8. <a id="ref-8"></a>Tang, J., Huth, A. G. “Semantic language decoding across participants and stimulus modalities.” *Current Biology*, 2025, 35(5), 1023-1032.e6. doi:[10.1016/j.cub.2025.01.024](https://doi.org/10.1016/j.cub.2025.01.024). Prior; cited by the target as Tang et al. 2025. [wiki: pmc-11903136-crosssemdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-crosssemdec/article.md) [wiki: pmc-11903136-cub](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-cub/article.md) [wiki: pmc-pmc11903136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11903136/article.md)
9. <a id="ref-9"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *Proceedings of NAACL 2024 (Volume 1: Long Papers)*, 2024, 3822-3832. doi:[10.18653/v1/2024.naacl-long.211](https://doi.org/10.18653/v1/2024.naacl-long.211). arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). Prior. [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
10. <a id="ref-10"></a>Antonello, R. J., Sarma, N., Tang, J., Song, J., Huth, A. G. “How Many Bytes Can You Take Out Of Brain-To-Text Decoding?.” *arXiv preprint*, 2024. arXiv:[2405.14055](https://arxiv.org/abs/2405.14055). Prior. [wiki: arxiv-2405.14055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.14055/article.md)
11. <a id="ref-11"></a>Jalouzot, L., Thual, A., Lakretz, Y., Pallier, C., Thirion, B. “Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants.” *arXiv preprint*, 2025. arXiv:[2505.21304](https://arxiv.org/abs/2505.21304). Prior. [wiki: arxiv-2505.21304](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.21304/article.md)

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
- [`components/M06/fmri-language-decoder-with-pretrained-language-model.csv`](../../components/M06/fmri-language-decoder-with-pretrained-language-model.csv): M06 topic "fmri-language-decoder-with-pretrained-language-model", every candidate paper with its decision (7345 slot-filled, 47 pattern match, usual design in 11, 6 read in full)
- [`components/M07/fmri-language-decoder-use-time-language-model.csv`](../../components/M07/fmri-language-decoder-use-time-language-model.csv): M07 topic "fmri-language-decoder-use-time-language-model", every candidate paper with its decision (119 slot-filled, 47 pattern match, usual design in 11, 4 read in full)
- [`components/M12/fmri-language-decoder-brain-free-control.csv`](../../components/M12/fmri-language-decoder-brain-free-control.csv): M12 topic "fmri-language-decoder-brain-free-control", every candidate paper with its decision (6960 slot-filled, 47 pattern match, usual design in 8, 10 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
