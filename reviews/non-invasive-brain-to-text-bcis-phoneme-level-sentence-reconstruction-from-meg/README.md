# Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG

Vélez A, Ru L, Ahmadi B, Príncipe JC, Babajani-Feremi A. Research Square preprint, 2026. [DOI: 10.21203/rs.3.rs-9916752/v1](https://doi.org/10.21203/rs.3.rs-9916752/v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to audiobooks | Listening |  | ● Standard (–) |
| M02 Teacher signal | Forced-aligned phoneme labels | None |  | ● Standard (–) |
| M03 Train / calibrate | Within-participant GRU, two listeners | Within-participant |  | ● Standard (–) |
| M04 Use-time act | Passive listening | Passive listening |  | ● Standard (–) |
| M05 Sensing | Whole-head MEG, 269 sensors, band power | MEG or scalp EEG |  | ● Standard (–) |
| M06 Decoding | Bidirectional GRU, phoneme CTC, lexicon | Framewise CTC of 12 earlier, tied with speech-model decoders and generators | 3 of 12 | ● Standard (Phonemes through a lexicon: 0 of 12) |
| M07 Runtime aids | 5-gram WFST, GPT-2 rescoring | No external model of 12 earlier, tied with pretrained generators | 4 of 12 | ● Standard (2.4-4.2 WER points from rescoring) |
| M08 Output | Phonemes, then sentence text | Text |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (–) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (–) |
| M11 Eval reference | Forced-aligned transcripts | Transcripts |  | ● Standard (–) |
| M12 Evaluation | One 80/20 split, random-phoneme null only | No brain-free control (of 12 earlier) | 8 of 12 | ▼ Behind (4 of 12 report noise-input or LM-only controls) |
| M13 Hardware & limits | Offline laboratory MEG | Laboratory |  | – Not applicable (–) |

</details>

## Verdict

No earlier or later result shares this task: on unseen Armeni audiobook MEG sentences the paper reports 62.2% PER, 65.8% CER and 77.1% WER (better participant, short sentences; 67.4% PER and 81.3% WER on all) [[1]](#ref-1), while the nearest earlier listened-speech figures, 73.7% to 77.2% WER on nine EEG sentences repeated across training and test [[2]](#ref-2) and 0.69 CER on Sherlock Holmes MEG with word onsets given [[3]](#ref-3), use other data and protocols. The decoder (M06) is standard: it carries the intracortical phoneme pipeline [[4]](#ref-4) to MEG, and 3 of 12 earlier listened-speech EEG or MEG text decoders already decode framewise with CTC (Appendix). The 5-gram plus GPT-2 stage (M07) is standard and buys 2.4 to 4.2 WER points<!--calc-->. Evaluation (M12) is behind: 4 of 12 earlier decoders ran brain-free controls (Appendix), while the paper tests "well above chance" only against a random-phoneme null near 98% PER (Fig. 3), and noise inputs alone took an earlier MEG decoder from 0.87 to 0.75 CER [[3]](#ref-3).

## Against the field, component by component

### M06 Decoding: framewise phoneme CTC through a pronunciation lexicon

**Usual approach:** Of 12 earlier decoders producing language from listening EEG or MEG, 3 use framewise CTC over characters or tokens [[5]](#ref-5) [[2]](#ref-2) [[6]](#ref-6), 3 a speech model's decoder, 3 a sequence-to-sequence or language-model generator, 2 language-model scoring of word evidence, and 1 predicts phonemes from reference prefixes [[7]](#ref-7); none routes phonemes through a lexicon (Appendix).

**State of the art:** None on this dataset and split (Appendix). The closest listened-MEG result (2025), 0.69 CER on Sherlock Holmes MEG, needs word onsets and a 250-word set [[3]](#ref-3); the paper's 65.8% CER needs only sentence boundaries.

On EEG, listening CTC reached 66% CER on nine sentences repeated across training and test [[5]](#ref-5), and CTC on audiobook sentences ended at 93.23% validation WER [[6]](#ref-6). The paper adds scale (about 10 hours and 6412 sentences per participant, 3045 short), unseen test sentences and phoneme units. Verdict: standard: it moves to MEG the route of intracortical attempted-speech decoding [[4]](#ref-4) and of ECoG phoneme decoding of heard sentences with an n-gram model [[8]](#ref-8); absent from listened EEG or MEG work (0 of 12, Appendix), but a change of signal does not make it new, and phonemes are never compared with characters or words on the same data (Secs. 2-3).

### M07 Language model: 5-gram WFST search, then GPT-2 rescoring

**Usual approach:** Of the same 12, 4 use no external language model, 4 a pretrained decoder that generates text, 2 an n-gram or external model in the beam [[2]](#ref-2), and 2 a language model that proposes or rescores word candidates [[3]](#ref-3); none rescores an n-best list after n-gram search (Appendix).

**State of the art:** [concurrent] In 2026, with word positions given, a rescored decoder reaches 65.6% WER on clinical sentences from 92 words, against 73.8% for the language model alone [[9]](#ref-9).

Rescoring lowers WER from 80.4 to 77.1 and 85.3 to 81.1 on short sentences, 84.6 to 81.3 and 90.1 to 87.7 on all (Table 2): 2.7% to 4.9% relative<!--calc-->. BERTScore rises 7.9 to 9.7 points, so rescoring mostly adds fluency<!--calc-->. The authors concede this limit (Sec. 4), yet no run of the language stage without brain input sizes its share. Verdict: standard.

### M12 Evaluation: no brain-free control

**Usual approach:** 8 of the 12 earlier decoders report no brain-free control; 4 feed noise through the trained system or decode with the language model alone, among them [[10]](#ref-10) and [[3]](#ref-3) (Appendix).

**State of the art:** On Sherlock Holmes MEG (2025), noise inputs through the trained decoder reach 0.75 CER against 0.69 for real inputs and 0.87 for random word selection [[3]](#ref-3).

The paper's only reference is a null near 98% PER (Fig. 3) from "random phoneme decoding" (Sec. 2), whose generation is not described. That leaves open how much of "well above chance" (Sec. 3), and of the abstract's conclusion that "MEG signals contain recoverable phoneme-level information", survives without MEG. Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks | Listening | – | standard |
| M02 Training-only supervision | Forced-aligned phoneme labels | None | – | standard |
| M03 Training and adaptation | Within-participant GRU, two listeners | Within-participant | – | standard |
| M04 Use-time action | Passive listening | Passive listening | – | standard |
| M05 Sensors | Whole-head MEG, 269 sensors, band power | MEG or scalp EEG | – | standard |
| M06 Processing and decoding | Bidirectional GRU, phoneme CTC, lexicon | Framewise CTC of 12 earlier, tied with speech-model decoders and generators (3) | – | standard |
| M07 Lexicon and LM | 5-gram WFST, GPT-2 rescoring | No external model of 12 earlier, tied with pretrained generators (4) | – | standard |
| M08 Output | Phonemes, then sentence text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Forced-aligned transcripts | Transcripts | – | standard |
| M12 Evaluation | One 80/20 split, random-phoneme null only | No brain-free control (of 12 earlier) (8) | 0.75 vs 0.69 CER, noise vs real MEG input, 2025 [[3]](#ref-3) | behind |
| M13 Device and cost | Offline laboratory MEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- Sec. 1 says non-invasive work does "not produce continuous, verbatim sentence transcriptions", yet earlier listened-MEG decoders produce sentence text [[10]](#ref-10) [[3]](#ref-3); none of them, nor the three EEG CTC priors, is in the reference list (References; Appendix).
- Low beta "may carry information relevant to phonological processing" (Sec. 4) on leads of 0.6 to 3.3 PER points over alpha across the four participant-by-subset cells (Table 1)<!--calc-->, from one test split with no repeated runs.
- Tolerance to sensor delays of up to 1200 ms (Sec. 4) was shown only on noise-free simulations (Sec. 2).
- The abstract's VAE augmentation is not described or ablated in the main text; a prior listening-EEG CTC study found it gave "negligible gains" [[6]](#ref-6).

## What the field needs next

- M12: time-shuffled MEG, a frequency-matched phoneme null, and the language stage without brain input.
- M06: characters, words and phonemes from one encoder on one split.
- M07: a language stage trained without the Sherlock Holmes stories.
- M03: repeated runs per band, with bands chosen on validation folds.

## Questions for the authors

- What corpus trained the 5-gram model?
- How were the random phoneme sequences generated, and do they keep phoneme frequencies and sentence length?
- Fig. 4A labels 0.804 WER as all sentences, but Table 2 gives 84.6 and 81.3 for all sentences: which is the reference line?
- How many runs underlie each Table 1 cell?

## Appendix: literature search

**M06 listened-speech-noninvasive-text-decoding-route.** Inclusion rule: decoders of listened speech from scalp EEG or MEG whose output is generated language (word, character or phoneme sequence) or acoustic speech; closed-set identification, envelope-only reconstruction, attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets without a decoder, reviews and neurophysiology excluded; versions merged; works the target cites screened by the same rule. Design compared: the route by which text is produced. Window: prior before 2025-12, [concurrent] 2025-12 to 2026-12. Counts: 7,345 unique studies with this component recorded (slot filled); 95 unique studies matching the topic keywords in the main text (pattern match), plus 115 further records matching phoneme-CTC terms; 352 records screened, 311 excluded, 29 unique studies included (target, 18 prior, 9 [concurrent], 1 date unresolved). Of the 18 prior studies, 12 output language and 6 acoustic speech only. Main decoder design per study among the 12 (confirmed, screened per study; CTC also appears as a baseline elsewhere): framewise CTC over characters or tokens 3, speech-model decoder 3, sequence-to-sequence or language-model generator 3, language-model scoring of word evidence 2, phonemes from reference prefixes 1; phonemes through a pronunciation lexicon 0. No study reports on the target's dataset and split. Cross-signal design priors: intracortical [[4]](#ref-4), ECoG listening [[8]](#ref-8). Recall sample: 30 records matching phoneme-CTC terms outside the population, all excluded (lip reading, intracranial, EMG, production EEG)<!--calc-->. Read at the deciding passage: [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8). Known-item recall: 8 of 8 (1.0).

**M07 listened-speech-noninvasive-text-decoding-language-model.** Inclusion rule: the same population, boundary and window as the M06 topic. Design compared: the use-time language model. Among the 12 prior language-output studies (confirmed, screened per study): no external language model 4, pretrained decoder generating text 4, n-gram or external model in beam search 2, language model proposing or rescoring word candidates 2; n-gram search followed by neural rescoring 0. Also read: [[9]](#ref-9) [concurrent], [[10]](#ref-10). Known-item recall: 8 of 8 (1.0).

**M12 listened-speech-noninvasive-text-decoding-brain-free-control.** Inclusion rule: the same population, boundary and window as the M06 topic. Design compared: whether a brain-free control is reported for the language output. Among the 12 prior language-output studies (confirmed, screened per study): none reported 8; noise input or language-model-only null 4 (NeuSpeech 2024, MAD 2024, Wang 2023, Unlocking 2025). Best comparable work read at its control table: [[3]](#ref-3). Known-item recall: 8 of 8 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Vélez, A., Ru, L., Ahmadi, B., Príncipe, J. C., Babajani-Feremi, A. “Non-Invasive Brain-to-Text BCIs: Phoneme-Level Sentence Reconstruction from MEG.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9916752/v1](https://doi.org/10.21203/rs.3.rs-9916752/v1). Target; v1 posted 11 June 2026. [wiki: doi-10.21203-rs.3.rs-9916752.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9916752.v1/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). Prior; CTC recognition from listening EEG with an external language model. [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
3. <a id="ref-3"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; word-onset-aligned MEG decoding with LLM rescoring. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
4. <a id="ref-4"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior; intracortical phoneme CTC with a large-vocabulary language model; first public as a bioRxiv preprint, January 2023. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
5. <a id="ref-5"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; character CTC on listening EEG, nine repeated sentences. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
6. <a id="ref-6"></a>Chen, T. Y., Chen, Y., Soederhaell, P., Agrawal, S., Shapovalenko, K. “Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation.” *arXiv preprint*, 2025. arXiv:[2501.04359](https://arxiv.org/abs/2501.04359). Prior; CTC on listening EEG with VAE augmentation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-eeg-speech-perception-with-transformers-and-vae-based-data-augmentation) [wiki: arxiv-2501.04359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04359/article.md) [wiki: arxiv-2501-04359-augvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-04359-augvae/article.md)
7. <a id="ref-7"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). Prior; phoneme head scored with reference prefixes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
8. <a id="ref-8"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Prior; ECoG, listened speech, phoneme decoding with an n-gram phonemic model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md)
9. <a id="ref-9"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; timing-only and language-model-only controls. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/removing-timing-shortcuts-improves-non-invasive-brain-to-text) [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
10. <a id="ref-10"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; Gaussian-noise input control. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)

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
- [`components/M06/listened-speech-noninvasive-text-decoding-route.csv`](../../components/M06/listened-speech-noninvasive-text-decoding-route.csv): M06 topic "listened-speech-noninvasive-text-decoding-route", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M07/listened-speech-noninvasive-text-decoding-language-model.csv`](../../components/M07/listened-speech-noninvasive-text-decoding-language-model.csv): M07 topic "listened-speech-noninvasive-text-decoding-language-model", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/listened-speech-noninvasive-text-decoding-brain-free-control.csv`](../../components/M12/listened-speech-noninvasive-text-decoding-brain-free-control.csv): M12 topic "listened-speech-noninvasive-text-decoding-brain-free-control", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
