# Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding

Yuchen Wang, Haonan Wang, Yu Guo, Honglong Yang, Xiaomeng Li. arXiv preprint, 2026 (first public February 2026). arXiv: [2603.03312](https://arxiv.org/abs/2603.03312)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading of ZuCo sentences | Reading or listening |  | ● Standard (Public ZuCo 1.0 and 2.0.) |
| M02 Teacher signal | Text, paraphrases, attribute labels | Stimulus text labels |  | ● Standard (Paraphrases from GLIM.) |
| M03 Train / calibrate | Two-stage: attribute heads, then frozen-LLM alignment | Supervised training on the task |  | ● Standard (Domain prompts as in GLIM.) |
| M04 Use-time act | Silent reading | Reading or listening |  | ● Standard (Same task at test.) |
| M05 Sensing | ZuCo EEG, 104 channels, padded to 10 s | Research EEG |  | ● Standard (GLIM preprocessing.) |
| M06 Decoding | EEG-decoded attributes as prompt | EEG representation into a pretrained LM | 11 of 18 | ▲ Ahead (Over GLIM, seven seeds.) |
| M07 Runtime aids | Frozen Flan-T5-Large | Pretrained LM, no external LM |  | ● Standard (GLIM lineage.) |
| M08 Output | Open-vocabulary sentence text | Open-vocabulary tokens |  | ● Standard (Proper nouns rare (authors).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Displayed sentences; paraphrased references for BLEU | Stimulus text |  | ● Standard (Subject overlap unstated.) |
| M12 Evaluation | Free-running; retrieval, recall, FD; noise; 7 seeds | BLEU or ROUGE headline | 13 of 18 | ● Standard (Random distractors.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (Below practical use (authors).) |

</details>

## Verdict

At first release (arXiv v1, February 2026) SemKey [[1]](#ref-1) led GLIM, the best earlier free-running ZuCo decoder [[2]](#ref-2), at 62.8% against 57.5% 4-way retrieval from the aligned EEG embedding (chance 25%, one trained model each, no spread); v3 retrieves from the generated sentence instead, where SemKey leads 50.4% against 42.4% over seven seeds, and no later study reports this protocol (Appendix). The lead comes from the processing change (M06), EEG-decoded attributes written into the prompt of a frozen language model: ahead on that matched result, although Thought2Text had already passed an EEG-decoded label to a language model as text [[3]](#ref-3). The evaluation (M12) is standard: free-running decoding, noise tests and diversity scores came earlier [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2). The strongest confound is that the attributes need not be semantic: the two topic classes are the two source corpora's names, assigned to each sentence by a text classifier, the zero-padded 10 s input exposes reading duration, and distractors are drawn at random rather than within corpus and task groups as in GLIM. Version 1 measured retrieval from the EEG embedding and version 3 from the generated sentence, so the two versions' numbers are not comparable.

## Against the field, component by component

### M06 Processing: EEG-decoded attributes as the language-model prompt

**Usual approach:** 11 of the 18 earlier scalp EEG or MEG open-vocabulary text decoders feed a continuous brain representation into a pretrained language model, as Wang and Ji did with BART [[6]](#ref-6) and GLIM with a frozen Flan-T5 [[2]](#ref-2) (Appendix). SemKey instead writes four decoded attributes (sentiment, topic, length, surprisal) into the prompt and passes EEG only as keys and values (Sec. 3.2). None of the 18 takes the prompt route (Appendix); outside them, Thought2Text (2024) classifies a viewed object from EEG and hands the label to the language model as text [[3]](#ref-3).

**State of the art:** SemKey (2026) itself: 50.4±0.27% 4-way against 42.4±0.54% for GLIM (2025), both rerun on one sentence-disjoint split over seven seeds (Appendix A, Table a).

The gain is about 15 times the larger run spread<!--calc-->. The prompt and the key-value route carry it together: without prompt guidance 4-way retrieval falls to 38.9%, without the key-value injection to 39.8% (Table 5), and with reversed labels to 35.33% (Table h), all below GLIM. Removing the topic attribute alone leaves 43.7% (Table 5), 1.3 points above GLIM<!--calc-->, so most of the lead rides on the label that tracks the source corpus. Ahead on the matched seven-seed result of v3, not by design.

### M12 Evaluation: retrieval, diversity and input controls

**Usual approach:** 13 of the 18 earlier decoders head with BLEU or ROUGE overlap and 3 add a noise-input control (Appendix): Jo et al. reran the Wang and Ji model free-running at 11.6% BLEU-1 and got 11.8% from a model trained and tested on random input [[4]](#ref-4); MAD added Gaussian input and Self-BLEU [[5]](#ref-5); GLIM ran the noise test in every run [[2]](#ref-2).

**State of the art:** SemKey (2026) reports the strongest ZuCo noise control, content recall 2.71% from EEG against 0.04% from noise, while GLIM keeps 0.56% of 1.24% (Table 3). GLIM (2025) has the stricter retrieval: groups of 24 sentences matched for task, subject, dataset and corpus [[2]](#ref-2), against N−1 random distractors here (Sec. 3.3).

The authors make the BLEU point fairly: a model emitting one sentence for every input gets the best plain BLEU-1, 11.90 against 8.98 for SemKey (Table 2). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of ZuCo sentences | Reading or listening | – | standard |
| M02 Training-only supervision | Text, paraphrases, attribute labels | Stimulus text labels | – | standard |
| M03 Training and adaptation | Two-stage: attribute heads, then frozen-LLM alignment | Supervised training on the task | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo EEG, 104 channels, padded to 10 s | Research EEG | – | standard |
| M06 Processing and decoding | EEG-decoded attributes as prompt | EEG representation into a pretrained LM (11) | This paper, 50.4% vs 42.4% 4-way | ahead |
| M07 Lexicon and LM | Frozen Flan-T5-Large | Pretrained LM, no external LM | – | standard |
| M08 Output | Open-vocabulary sentence text | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences; paraphrased references for BLEU | Stimulus text | – | standard |
| M12 Evaluation | Free-running; retrieval, recall, FD; noise; 7 seeds | BLEU or ROUGE headline (13) | – | standard |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- Topic tracks the corpus: labels follow the official ZuCo corpus categorization (Sec. 3.1). Movie reviews are one ZuCo 1.0 group, 400 of 1,846 group sentences [[2]](#ref-2); if the labels follow the corpora, answering "biography" throughout scores about 78% by sentence and about 82% by EEG-sentence pair (12 ZuCo 1.0 and 18 ZuCo 2.0 readers)<!--calc-->, against 83.51% reported with chance set at 50% (Table 4).
- Length is the padding. Inputs are zero-padded to 10 s (Appendix C.3), so unpadded length, which tracks reading time (group means 4.2 to 7.2 s [[2]](#ref-2)), is in the signal; the length error of 5.01 against 6.23 (Table 4) has no duration-only baseline. With random distractors (Sec. 3.3), corpus and length alone lift retrieval above chance.
- Versions: v1 Sec. 3.3 scores retrieval from the aligned EEG embedding, v3 Sec. 3.3 from the generated sentence; the change moves SemKey from 62.8% to 50.4% and the EEG-to-Text rerun from 43.6% to chance (25.00%). v1's GLIM row is the public checkpoint, trained on GLIM's own split (v1 Table 1 caption).
- The public evaluator runs 10,000 retrieval trials (1,000 in Sec. 3.3) and leaves Self-BLEU commented out.
- The authors concede that performance is below practical use (Appendix I).

## What the field needs next

- M12: retrieval with distractors from the same corpus, task, subject and length bin, with chance for each N.
- M06: attributes from input duration and domain prompts alone, fed to the same decoder.
- M11: a subject-disjoint test.

## Questions for the authors

- Are participants shared across training, validation and test, or only the sentences disjoint?
- How was the v1 retrieval score computed for EEG-to-Text, which has no aligned EEG embedding?
- What is topic accuracy against the majority class of the test split?

## Appendix: literature search

Window: prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08 (target first public 2026-02, arXiv v1); [later] after 2026-08. Both topics use one population: decoders of scalp EEG or MEG whose output is open-vocabulary multi-word text for sentences read, heard, typed or imagined; invasive, fMRI-only, isolated-unit, closed-set, retrieval-only and acoustic-output studies, datasets and reviews excluded; versions merged by title. Keyword match over the brain-signal language population: 863 records, 688 unique studies; every record decided (include 58 records, exclude 805: not scalp EEG or MEG 501, no open-vocabulary text generation 258, reviews 39, datasets 7); unclassified 0. Prior population: 18 unique studies, 15 with source text in the collection and 3 cited by the target without it (DeWave [[7]](#ref-7), GLIM [[2]](#ref-2), and SEE, design unlabelled); Thought2Text [[3]](#ref-3) (image-viewing EEG) is outside the population and named as the closest design; [concurrent] 15, [later] 3, date unresolved 2. Same-group priors: 0. Read in full besides the target: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5) at the passages that decide each design, and [[8]](#ref-8) for the state of the art. The standing at publication uses arXiv v1 (2026-02-09), whose N-way retrieval scores the aligned EEG embedding; generated-text retrieval and seven-seed results come from v3 (2026-05-29).

- M06, eeg-text-decoder-language-model-conditioning. Inclusion rule: the population above; design compared: how decoded brain information reaches the language model; a domain prompt naming task, dataset or subject is recording information, not a decoded label. Slot-filled: 7,345 unique studies. Prior designs (of 18, confirmed per study): continuous representation into a pretrained language model 11; decoded units then language-model search, rescoring or rewriting 4; decoded labels as a text prompt beside the embeddings 0 (outside the population: Thought2Text); decoder trained from scratch 2; unlabelled 1. Deciding priors: [[3]](#ref-3) (design), [[2]](#ref-2) (best matched result), [[4]](#ref-4) and [[6]](#ref-6) (earlier free-running ZuCo results). State of the art: none of the 19 [concurrent], [later] or undated studies with source text scores N-way retrieval of generated sentences on ZuCo (terms ZuCo and N-way searched in each; the two with N-way scores classify abstraction levels or retrieve Chinese sentences), and Brain-CLIPLM [[8]](#ref-8) ranks within task subsets. Known-item recall 1.0.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: headline text metric and input controls. Slot-filled: 6,960 unique studies. Prior (of 18, confirmed per study): BLEU or ROUGE among the headline metrics 13; noise-input or random-input control 3 ([[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2)); teacher-forced test output stated 3 ([[6]](#ref-6), [[7]](#ref-7), EEG2TEXT-CN). Usual design: BLEU or ROUGE overlap, 13 of 18. Known-item recall 1.0 for this population (five known studies, as for M06); the topic table's earlier seed set gives 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Target. arXiv v1 (2026-02-09) for the standing at publication; v3 (2026-05-29) for the seven-seed results. [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
2. <a id="ref-2"></a>Liu, X., Shen, D., Liu, X. “Learning Interpretable Representations Leads to Semantically Faithful EEG-to-Text Generation.” *arXiv preprint*, 2025. arXiv:[2505.17099](https://arxiv.org/abs/2505.17099). Prior; the target's main baseline (GLIM). Free-running generation, noise-input test every run, paraphrased references, retrieval within matched groups.
3. <a id="ref-3"></a>Mishra, A., Shukla, S., Torres, J., Gwizdka, J., Roychowdhury, S. “Thought2Text: Text Generation from EEG Signal using Large Language Models (LLMs).” *Findings of the Association for Computational Linguistics: NAACL 2025*, 2025, 3747-3759. doi:[10.18653/v1/2025.findings-naacl.207](https://doi.org/10.18653/v1/2025.findings-naacl.207). arXiv:[2410.07507](https://arxiv.org/abs/2410.07507). Prior; outside the population (image-viewing EEG); an EEG-decoded object label passed to the LLM as text beside the EEG embeddings.
4. <a id="ref-4"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior (preprint title: Are EEG-to-Text Models Working?); free-running and noise-input reruns of the Wang and Ji model. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
5. <a id="ref-5"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; MEG-to-text without teacher forcing, Gaussian-noise bound and Self-BLEU. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; the original ZuCo open-vocabulary decoder; arXiv v3 reports an evaluation-code bug. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; teacher-forced evaluation stated by its authors.
8. <a id="ref-8"></a>Yang, X., Tian, H., Li, Y., Zhang, J., Li, S., Pan, G. “Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding.” *Frontiers in Neuroscience*, 2026, 20. doi:[10.3389/fnins.2026.1899770](https://doi.org/10.3389/fnins.2026.1899770). arXiv:[2604.16370](https://arxiv.org/abs/2604.16370). ZuCo sentence retrieval within task pools. [concurrent] [wiki: arxiv-2604.16370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16370/article.md) [wiki: arxiv-2604.16370-bcliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16370-bcliplm/article.md) [wiki: doi-10.3389-fnins.2026.1899770](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2026.1899770/article.md) [wiki: pmc-13461706-braincliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13461706-braincliplm/article.md) [wiki: pmc-13461706-cliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13461706-cliplm/article.md)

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
- [`components/M06/eeg-text-decoder-language-model-conditioning.csv`](../../components/M06/eeg-text-decoder-language-model-conditioning.csv): M06 topic "eeg-text-decoder-language-model-conditioning", every candidate paper with its decision (7345 slot-filled, 688 pattern match, usual design in 11, 3 read in full)
- [`components/M12/brain-text-generation-test-controls.csv`](../../components/M12/brain-text-generation-test-controls.csv): M12 topic "brain-text-generation-test-controls", every candidate paper with its decision (6960 slot-filled, 688 pattern match, usual design in 23, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
