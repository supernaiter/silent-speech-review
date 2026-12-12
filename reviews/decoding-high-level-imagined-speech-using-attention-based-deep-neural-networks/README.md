# Decoding High-level Imagined Speech using Attention-based Deep Neural Networks

Dae-Hyeok Lee, Sung-Jin Kim, Keon-Woo Lee. arXiv preprint, 2021; 10th International Winter Conference on Brain-Computer Interface, 2022. [doi:10.1109/BCI53720.2022.9734310](https://doi.org/10.1109/BCI53720.2022.9734310) · [arXiv:2112.06922](https://arxiv.org/abs/2112.06922)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined syllables, ten healthy subjects | Cued imagined speech |  | ● Standard (Laboratory's own paradigm (Sec. II.A, II.C).) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Captioned subject-independent; training and test procedure not described | Per-subject training |  | ✕ Not reported (Both table captions say subject-independent; the procedure is not described (Secs. II-III).) |
| M04 Use-time act | Imagined syllable, four classes, offline | Imagined speech |  | ● Standard (/Ba/, /Ku/, /He/, /Li/, 50 trials each (Sec. II.C).) |
| M05 Sensing | 58-channel scalp EEG | Full scalp montage |  | ● Standard (58 channels, 10/20 placement (Sec. II.B).) |
| M06 Decoding | EEGNet plus multi-head attention block | Shallow classifier | 22 of 33 | ▲ Ahead (Attention in 0 of 33 prior decoders examined (Appendix); ablation 0.5106 to 0.5648, every subject higher; no capacity-matched control.) |
| M07 Runtime aids | None, closed set | No language model |  | ● Standard (Closed-set classification.) |
| M08 Output | One of four classes | Class label |  | ● Standard (Closed set.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels | Cue-defined classes |  | ● Standard (Classes from the visual cue.) |
| M12 Evaluation | No split, folds, chance level or selection data stated | Stated split and chance level |  | ✕ Not reported (Per-subject rows under a subject-independent caption; no split, folds or chance level (Secs. II-III).) |
| M13 Hardware & limits | Offline analysis | Offline analysis |  | ● Standard (No device or latency.) |

</details>

## Verdict

ADNN's [[1]](#ref-1) mean accuracy of 0.5648 on four imagined syllables (ten subjects) has no shared measure: no earlier result exists on this laboratory's word set, the only other report on it is the [concurrent] same-laboratory DAL at 48.41% with eight subjects and overt-speech EEG added in training [[2]](#ref-2), and no later work reports on it. The changed component, a multi-head attention block appended to EEGNet (M06), is ahead by design: none of the 33 prior imagined-speech EEG decoders examined had an attention or transformer layer (Appendix), and the paper measures the block in an ablation on the same ten subjects, 0.5106 for EEGNet against 0.5648 with the block, higher in every subject<!--calc-->. The other components follow the laboratory's own protocol and the practice of the time. The strongest confound is the unstated evaluation: tables captioned for subject-independent visual-imagery classification list per-subject accuracies with no split, folds or chance level, while the same laboratory reports EEGNet at 34.13% on the same four syllables [[2]](#ref-2), so the absolute level of 0.5648 cannot be placed. The ablation also adds parameters to a network chosen for having few (§II.D) without a capacity-matched control, and the claims of strength in learning local features and of stability across subjects rest on no analysis.

## Against the field, component by component

### M06 Decoding: multi-head attention after EEGNet

**Usual approach:** Of the 33 prior imagined-speech EEG decoders examined (before mid-2021), 22 used hand-crafted features with a shallow classifier and 13 a convolutional or recurrent network; none had an attention or transformer layer (Appendix). The first author's earlier imagined-speech decoder was CSP with LDA, 41.9% on four commands [[3]](#ref-3). ADNN appends a pre-normalized multi-head attention block to the end of EEGNet (Fig. 2, §II.D).

**State of the art:** No later work reports on this four-syllable set, so the gap today has no measure. The nearest later result from the same group is Diff-E (2023), 60.63% against 32.78% for EEGNet on 13 classes with 22 participants and one 80/20 split [[4]](#ref-4), a different task.

The authors' claim that this is the first use of an attention module for imagined-speech EEG (§I) holds against prior work (Appendix) but not within its own month: earlier attention and transformer models on speech EEG decoded EEG recorded during spoken sentences [[5]](#ref-5), [[6]](#ref-6), and the imagined-speech decoders the paper cites use shallow classifiers. Two [concurrent] decoders add attention: a convolutional attention network for silently spoken words [[7]](#ref-7), and EEG-Transformer, which has no attention-free baseline [[8]](#ref-8). The gain is 5.42 points over EEGNet, 10.6% relative<!--calc-->, and 4.76 points over the authors' subepoch-wise encoder [[9]](#ref-9)<!--calc-->, which still beats ADNN for subject S3, 0.5536 against 0.5497 (Table II). Table II reports the three networks on the same ten subjects, implying but not stating shared folds, and the paired t-test gives p < 0.01 (§III.B). The ablation does not separate attention from added capacity: EEGNet is used for its small number of parameters (§II.D), and no parameter count or capacity-matched EEGNet is reported. Verdict: ahead, by design, with a gain repeated in every subject; capacity is a separate open point.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined syllables, ten healthy subjects | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Captioned subject-independent; training and test procedure not described | Per-subject training | – | not reported |
| M04 Use-time action | Imagined syllable, four classes, offline | Imagined speech | – | standard |
| M05 Sensors | 58-channel scalp EEG | Full scalp montage | – | standard |
| M06 Processing and decoding | EEGNet plus multi-head attention block | Shallow classifier (22) | – | ahead |
| M07 Lexicon and LM | None, closed set | No language model | – | standard |
| M08 Output | One of four classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels | Cue-defined classes | – | standard |
| M12 Evaluation | No split, folds, chance level or selection data stated | Stated split and chance level | – | not reported |
| M13 Device and cost | Offline analysis | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Tables I and II are captioned "VI classification in the subject-independent task", the setting of the visual-imagery predecessor, which evaluated leave-one-subject-out [[9]](#ref-9). ADNN states no split, folds, held-out unit, time window or selection data (§II-III).
- The same network gives different levels across the laboratory's reports on the same four syllables: EEGNet 34.13% and CSP with LDA 32.59% per subject in DAL (eight subjects, five-fold cross-validation repeated four times) [[2]](#ref-2), against 0.5106 and 0.4202 here (Tables I-II). A 16.93-point gap for EEGNet<!--calc--> makes the absolute accuracy uninterpretable without the protocol.
- No chance level is given; four balanced classes give 25%<!--calc-->, which the first author's earlier paper states [[3]](#ref-3).
- "stable across all subjects" (§III.A) rests on a standard deviation of 0.0197 against 0.0201 for the encoder baseline over ten subjects (Table II).
- "significant strength in learning local features" (Abstract, §III.B, §IV) has no analysis behind it: §III reports no test of local features.
- The "four words" are the syllables /Ba/, /Ku/, /He/ and /Li/ (§II.C), and "high-level" is not defined. The authors themselves name the lack of data as the limit and plan augmentation (§IV).

## What the field needs next

- M06: EEGNet widened to ADNN's parameter count, trained on the same folds, with parameter counts for all three networks.
- M12: the split stated, a chance bound for four classes, and the comparison repeated on a public imagined-speech word set.
- M04 and M12: ADNN, DAL and EEGNet run on one protocol for the four-syllable recordings, released with the split.

## Questions for the authors

- Are the per-subject rows of Tables I-II leave-one-subject-out test accuracies, and how were epochs and hyperparameters chosen?
- What are the parameter counts of EEGNet, EEGNet with the encoder, and ADNN?
- Fig. 1 shows 1.5 s of imagery and §II.C a 2 s blank; which window was decoded, and does each of the four imagination periods per cue form one trial?

## Appendix: literature search

Setting: scalp-EEG decoders of imagined, covert or inner speech into a closed set of words, syllables or commands. Target first public 2021-12 (arXiv v1, 13 Dec 2021); prior before 2021-06-13, [concurrent] 2021-06-13 to 2022-06-13, [later] after. Population: 33 prior decoders, the same target-time list as the concurrent EEG-Transformer entry of this topic table; every one of the 295 keyword matches has an include or exclude decision (16 of the 33 among them; the others excluded as [concurrent], [later], reviews, datasets, intracranial, synthetic or non-decoding studies); 0 unclassified. The imagined-speech decoders cited by the target (its refs. 14-17) use no attention layer.

**M06 imagined-speech-eeg-self-attention-decoder** (topic table, appended). Inclusion rule: the population above; the design compared is the decoder family (shallow classifier, convolutional or recurrent network, attention or transformer layer); attention terms in related work or reference lists do not count; spoken- or heard-speech EEG, MEG and intracranial decoders are searched separately as counterexamples. Counts: slot-filled 7,345 unique studies; keyword matches 167 unique studies. Designs at target time (keyword matches, main text): shallow classifier 22, convolutional or recurrent network 13, attention or transformer 0 of 33. Counterexamples outside the population, overt-speech EEG: [[5]](#ref-5) (read), [[6]](#ref-6) (abstract). [Concurrent] attention decoder outside the keyword matches: [[7]](#ref-7) (title and venue). Read: [[3]](#ref-3) (Secs. II-III), [[2]](#ref-2) (Abstract, Secs. 2.3 and 3), [[8]](#ref-8) (Sec. IV), [[4]](#ref-4) (Sec. 4.1, Table 1); [[9]](#ref-9) at its abstract. Known-item recall of the topic table 1.0 (2 of 2); this review's seeds 0.75 (3 of 4), the missed study [[3]](#ref-3) being among the 33 through the target-time list.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, D., Kim, S., Lee, K. “Decoding High-level Imagined Speech using Attention-based Deep Neural Networks.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9734310](https://doi.org/10.1109/BCI53720.2022.9734310). arXiv:[2112.06922](https://arxiv.org/abs/2112.06922). Target. arXiv v1 (13 Dec 2021); conference version February 2022. [wiki: arxiv-2112.06922](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.06922/article.md) [wiki: arxiv-2112-06922-adnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112-06922-adnn/article.md)
2. <a id="ref-2"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv preprint*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Same laboratory; the same four syllables with eight subjects; CSP-LDA, EEGNet and DAL accuracies. [concurrent] [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
3. <a id="ref-3"></a>Lee, D., Jeong, J., Ahn, H., Lee, S. “Design of an EEG-based Drone Swarm Control System using Endogenous BCI Paradigms.” *2021 9th International Winter Conference on Brain-Computer Interface (BCI)*, 2021, 1–5. doi:[10.1109/BCI51272.2021.9385356](https://doi.org/10.1109/BCI51272.2021.9385356). arXiv:[2012.03507](https://arxiv.org/abs/2012.03507). Prior (same first author); CSP-LDA on four imagined commands with a stated 25% chance level; reference 11 of the target. [wiki: arxiv-2012.03507](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03507/article.md)
4. <a id="ref-4"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Same group; 13-class word set, 22 participants; nearest later result. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
5. <a id="ref-5"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; transformer on EEG recorded during spoken sentences, arXiv v1 31 Dec 2019; counterexample outside the population. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. “Advancing Speech Synthesis using EEG.” *arXiv preprint*, 2020. arXiv:[2004.04731](https://arxiv.org/abs/2004.04731). Prior; attention-regression model on EEG recorded with spoken sentences; outside the imagined-speech population.
7. <a id="ref-7"></a>Datta, S., Holmberg, J. J., Antonova, E. “Electrode Selection and Convolutional Attention Network for Recognition of Silently Spoken Words from EEG Signals.” *2021 IEEE Symposium Series on Computational Intelligence (SSCI)*, 2021, 1–8. doi:[10.1109/SSCI50451.2021.9659960](https://doi.org/10.1109/SSCI50451.2021.9659960). Convolutional attention network on EEG of silently spoken words, published eight days before the target. [concurrent]
8. <a id="ref-8"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9735124](https://doi.org/10.1109/BCI53720.2022.9735124). arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Same group; self-attention after an EEGNet-style network on 13 classes, no attention-free baseline. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
9. <a id="ref-9"></a>Lee, D., Han, D., Kim, S., Jeong, J., Lee, S. “Subject-Independent Brain-Computer Interface for Decoding High-Level Visual Imagery Tasks.” *2021 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2021, 3396–3401. doi:[10.1109/SMC52423.2021.9659151](https://doi.org/10.1109/SMC52423.2021.9659151). arXiv:[2106.04026](https://arxiv.org/abs/2106.04026). Prior (same first author); visual imagery, leave-one-subject-out; the encoder the target extends; reference 18 of the target.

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
- [`components/M06/imagined-speech-eeg-self-attention-decoder.csv`](../../components/M06/imagined-speech-eeg-self-attention-decoder.csv): M06 topic "imagined-speech-eeg-self-attention-decoder", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 22, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Analysis of EEG frequency bands for Envisioned Speech Recognition](../analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition/) (2022). Level with the best earlier per-window accuracy on the Kumar EEG recordings (87.3/85.9/87.5%), but its band and lobe rankings come from a random split of windows that shares recordings.
- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Based Multiword Imagined Speech Classification for Persian Words](../eeg-based-multiword-imagined-speech-classification-for-persian-words/) (2022). No shared measure: 32% for six Persian words plus rest on private EEG, up to 88% when each class comes from a different recording, a recording-time confound the paper's own results reveal.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
