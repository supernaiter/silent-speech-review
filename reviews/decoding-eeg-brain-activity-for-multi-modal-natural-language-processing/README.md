# Decoding EEG Brain Activity for Multi-Modal Natural Language Processing

Nora Hollenstein, Cedric Renggli, Benjamin Glaus, Maria Barrett, Marius Troendle, Nicolas Langer, Ce Zhang. Frontiers in Human Neuroscience 15:659410, 2021 (preprint February 2021). [doi:10.3389/fnhum.2021.659410](https://doi.org/10.3389/fnhum.2021.659410) · [arXiv:2102.08655](https://arxiv.org/abs/2102.08655)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | ZuCo self-paced reading of single sentences | Natural reading of sentences |  | ● Standard (Corpus protocol.) |
| M02 Teacher signal | Corpus sentence labels | Corpus labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Supervised per task; BERT fine-tuned, GloVe frozen | Supervised training per task |  | ● Standard (Seeds listed among tuned ranges (Table 3).) |
| M04 Use-time act | Silent reading; EEG for every test sentence | Classifying read sentences |  | ● Standard (No test without EEG for the sentence.) |
| M05 Sensing | 105 channels, fixation-locked, averaged over readers | Reader-averaged word-level EEG |  | ● Standard (Same averaging as the 2019 system.) |
| M06 Decoding | Separate recurrent or convolutional EEG network fused with the text network at a hidden layer | EEG appended to word embeddings at the input | 1 of 2 | ● Standard (No earlier EEG system fuses at a hidden layer; gaze precedent (Mishra 2017).) |
| M07 Runtime aids | Sentence text (random, GloVe or BERT embeddings) | Text plus EEG at use time |  | ● Standard (Same as the 2019 system.) |
| M08 Output | Sentiment (2 or 3 classes); 11 relation types | Sentence label |  | ● Standard (Corpus label sets.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus annotations | Corpus annotations |  | ● Standard (No re-annotation.) |
| M12 Evaluation | Five seeds, five folds; tested against text only | Test against the text-only model |  | ● Standard (Noise row outside the significance test.) |
| M13 Hardware & limits | Offline; lab EEG and eye tracker | Offline lab recording |  | – Not applicable (Offline study.) |

</details>

## Verdict

On ternary ZuCo sentiment with text plus reader-averaged EEG, the paper's best model reached 0.723 macro F1 (BERT with the convolutional EEG network, arXiv v1 Table 8) [[1]](#ref-1) against 60.3% for the group's 2019 text-plus-EEG system [[2]](#ref-2), but folds and text encoders differ and its own BERT text-only baseline scores 0.710 (Table 8), so there is no shared measure; Han et al. later report 0.816 under an unmatched split with oversampling [[3]](#ref-3) [later]. The one changed component, an EEG network fused with the text network at a hidden layer, is standard: no earlier EEG system fused this way (0 of 2, Appendix), but Mishra et al. had merged separate text and gaze networks before the classifier for sentence sentiment [[4]](#ref-4). The claim to study EEG augmentation of NLP "for the first time" (Sec. 1.2) is contradicted by the 2019 paper on the same tasks. The +7% relation gain with BERT (Sec. 4.3) comes from a re-run between versions: baseline down from 0.731 to 0.623, EEG up. The Sec. 4.3 claim of EEG gains with BERT "across all settings" fails in the paper's own Tables 5 and 9.

## Against the field, component by component

### M06 Decoder: joining reading EEG to the text model

**Usual approach:** Of two earlier EEG-reading NLP classifiers (Appendix), Hollenstein et al. (2019) concatenate reader-averaged EEG with the word embeddings (Sec. 4.2, among three methods) [[2]](#ref-2) and Muttenthaler et al. (2020) use EEG to regularise attention [[5]](#ref-5); the paper fuses a separate EEG network with the text network at a hidden layer (Sec. 2.3.3).

**State of the art:** On ternary ZuCo sentiment, Han et al. (2023) reach 0.816 macro F1 with word-level EEG, BERT features from the last four layers, an 80/10/10 split and oversampling (App. C), and claim 9.3% over the paper [[3]](#ref-3) [later]; the protocols do not match, and their table lists the paper's eye-tracking row (0.714, Table 5) as its recurrent EEG model.

The hidden-layer fusion is new for EEG (0 of 2, Appendix) but not across reading signals: Mishra et al. merge separate text and gaze CNNs before a fully connected layer for binary sentiment (Sec. 3) [[4]](#ref-4), uncited by the target (Sec. 2.3). Verdict: standard. Separately, no run compares the 2019 input concatenation (Sec. 2.3.3) and the text encoders changed too, so no result isolates the fusion point. Its GloVe ternary baseline (0.496, Table 5) sits 7.6 points below the 2019 text-only 57.2% under 10-fold cross-validation<!--calc-->, and the [concurrent] CogAlign, also 10-fold, reaches 62.81 with EEG and GloVe [[6]](#ref-6).

### M12 Evaluation: the controls behind the EEG gains

**Usual approach:** The 2019 system was tested against text alone with Bonferroni correction and already compared EEG with gaze (Table 1) [[2]](#ref-2). The paper adds a random-noise input in the same architecture (Sec. 2.3.2).

**State of the art:** Han et al. (2023) add EEG-only and text-only models but no noise-input or shuffled-EEG row (Table 1; App. C) [[3]](#ref-3) [later].

Sec. 4.3 states that with BERT "these embeddings achieve improvements across all settings, including ... all individual and combined frequency bands". The paper's tables contradict it: in Table 5 theta (0.704), alpha (0.707) and gamma (0.697) fall below the 0.710 text baseline, and in Table 9 the combined bands fall to 0.584 against 0.623. Noise is compared descriptively (Sec. 4.2) but left out of the significance test (Sec. 3). With BERT and the recurrent network, binary-sentiment EEG (0.915) is level with noise (0.913, Table 4); with the convolutional network EEG (0.926) clears noise (0.883, Table 7). Verdict: standard; the noise row is new against both EEG priors but, kept outside the test, decides no conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | ZuCo self-paced reading of single sentences | Natural reading of sentences | – | standard |
| M02 Training-only supervision | Corpus sentence labels | Corpus labels | – | standard |
| M03 Training and adaptation | Supervised per task; BERT fine-tuned, GloVe frozen | Supervised training per task | – | standard |
| M04 Use-time action | Silent reading; EEG for every test sentence | Classifying read sentences | – | standard |
| M05 Sensors | 105 channels, fixation-locked, averaged over readers | Reader-averaged word-level EEG | – | standard |
| M06 Processing and decoding | Separate recurrent or convolutional EEG network fused with the text network at a hidden layer | EEG appended to word embeddings at the input (1) | – | standard |
| M07 Lexicon and LM | Sentence text (random, GloVe or BERT embeddings) | Text plus EEG at use time | – | standard |
| M08 Output | Sentiment (2 or 3 classes); 11 relation types | Sentence label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus annotations | Corpus annotations | – | standard |
| M12 Evaluation | Five seeds, five folds; tested against text only | Test against the text-only model | – | standard |
| M13 Device and cost | Offline; lab EEG and eye tracker | Offline lab recording | – | not applicable |

## Where the claims outrun the evidence

- Priority. Sec. 1.1 says "EEG has not yet been leveraged for higher-level semantic tasks such as sentiment analysis or relation detection", yet cites Muttenthaler et al. nearby; the 2019 predecessor, cited for reader averaging (Sec. 2.1.3.2), reported text-plus-EEG results on the same ZuCo tasks and called itself "the first application leveraging EEG data to improve NLP tasks" (Sec. 1) [[2]](#ref-2).
- Relation detection. Between arXiv v1 and the journal the relation tables were re-run: the BERT text-only baseline fell from 0.731 to 0.623 while the best BERT EEG model rose from 0.677 to 0.696 (recurrent, Table 6) and from 0.588 to 0.707 (convolutional, Table 9). In v1 the authors concluded "it was not possible to achieve any improvements unless the task complexity is substantially reduced" [[1]](#ref-1).
- Eye tracking. The claim that EEG at least equals eye tracking (Sec. 4.2) fails in Table 5: 0.388 vs 0.368 (random), 0.513 vs 0.509 (GloVe).
- Test-time EEG. Every test sentence carries EEG from the training readers (Sec. 2.1.3.2); the 2019 paper's lexicons needing no test-time recording gave "mixed" results (Sec. 5.1) [[2]](#ref-2).

## What the field needs next

- M06: input concatenation against hidden-layer fusion on the same folds and text encoder.
- M12: significance against noise and against EEG from other sentences, correcting for the choice among six feature sets.
- M04: evaluation without EEG for test sentences and on held-out readers.

## Questions for the authors

- Which relation tables are correct, v1 or journal, and what changed?
- Table 3 lists seeds among the searched hyper-parameters: were seeds selected?
- Why does binary sentiment use 263 sentences when ZuCo has 137 negative and 140 positive ones?

## Appendix: literature search

**M06 reading-eeg-text-fusion-sentence-classification.** Inclusion rule: systems that predict a sentence-level semantic label (sentiment, relation or another NLP label) using EEG recorded while people read the sentence, with or without the text as a second input, first public before 2020-08 (target first public 2021-02 as arXiv:2102.08655v1; [concurrent] 2020-08 to 2021-08). Design compared: how EEG joins the text model (concatenation with word embeddings at the input, training-time attention supervision, separate networks fused at a hidden layer, or EEG alone). Word-level category or sentiment decoding, eye-tracking-only systems, encoding studies, reviews and EEG-to-text generation excluded; versions once; papers of one group counted separately. Novelty of the fusion design is judged across any signal recorded during reading, eye tracking included; eye-tracking systems enter as design precedents, not in the EEG count.

Counts: slot-filled 7,345 unique studies; topic keyword matches 28 unique studies, plus 17 entries found by the main-text keyword search for EEG near sentiment or relation classification. Every candidate decided: the two in-collection candidates before 2020-08 are out of scope (tone recognition; brain dynamics of reading aloud), all others are [later] or the target. Every decoder the target cites was decided (Secs. 1.1, 2.3): Pfeiffer et al. 2020 (word-level sentiment), Murphy and Poesio 2010, Affolter et al. 2020, Sun et al. 2020, Sassenhagen and Fiebach 2020, CogniVal 2019, and the eye-tracking systems of Mishra et al. and Barrett et al. are excluded. Target-time population: 2 prior unique studies, both outside the collection and both cited by the target: Hollenstein et al. 2019 [[2]](#ref-2) and Muttenthaler et al. 2020 [[5]](#ref-5). Usual design: input concatenation 1 of 2 (the 2019 paper also tests a type-level EEG lexicon and EEG as auxiliary multi-task targets); training-time attention supervision 1 of 2; hidden-layer fusion 0 of 2 (tier: pattern match). Cross-signal precedent for hidden-layer fusion: Mishra et al. 2017 (gaze, sentence sentiment) [[4]](#ref-4). [concurrent]: CogAlign [[6]](#ref-6). [later] read: Han et al. [[3]](#ref-3), state of the art. Papers read in full: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4) (priors); [[3]](#ref-3) (state of the art); [[6]](#ref-6) ([concurrent], same sentences and labels, 10-fold cross-validation); the target in both versions. Known-item recall: 1 of 1 seed.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hollenstein, N., Renggli, C., Glaus, B., Barrett, M., Troendle, M., Langer, N., et al. “Decoding EEG Brain Activity for Multi-Modal Natural Language Processing.” *Frontiers in Human Neuroscience*, 2021, 15, 659410. doi:[10.3389/fnhum.2021.659410](https://doi.org/10.3389/fnhum.2021.659410). arXiv:[2102.08655](https://arxiv.org/abs/2102.08655). Target; arXiv:2102.08655v1 2021-02-17, journal version 2021-07-13. [wiki: pmc8314009_eegnlp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc8314009_eegnlp/article.md)
2. <a id="ref-2"></a>Hollenstein, N., Barrett, M., Troendle, M., Bigiolli, F., Langer, N., Zhang, C. “Advancing NLP with Cognitive Language Processing Signals.” *arXiv preprint*, 2019. arXiv:[1904.02682](https://arxiv.org/abs/1904.02682). Prior; same group, ZuCo text plus EEG for sentiment and relation classification.
3. <a id="ref-3"></a>Han, W., Qiu, J., Zhu, J., Xu, M., Weber, D., Li, B., et al. “Can Brain Signals Reveal Inner Alignment with Human Languages?.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023. doi:[10.18653/v1/2023.findings-emnlp.120](https://doi.org/10.18653/v1/2023.findings-emnlp.120). arXiv:[2208.06348](https://arxiv.org/abs/2208.06348). Later; arXiv v1 2022-08-10 titled An Empirical Exploration of Cross-domain Alignment between Language and Electroencephalogram; numbers from the final version. [later]
4. <a id="ref-4"></a>Mishra, A., Dey, K., Bhattacharyya, P. “Learning Cognitive Features from Gaze Data for Sentiment and Sarcasm Classification using Convolutional Neural Network.” *Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2017. doi:[10.18653/v1/P17-1035](https://doi.org/10.18653/v1/P17-1035). Prior; eye tracking; separate text and gaze CNNs merged before a fully connected layer.
5. <a id="ref-5"></a>Muttenthaler, L., Hollenstein, N., Barrett, M. “Human brain activity for machine attention.” *arXiv preprint*, 2020. arXiv:[2006.05113](https://arxiv.org/abs/2006.05113). Prior; EEG supervises attention for relation classification.
6. <a id="ref-6"></a>Ren, Y., Xiong, D. “CogAlign: Learning to Align Textual Neural Representations to Cognitive Language Processing Signals.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers)*, 2021. doi:[10.18653/v1/2021.acl-long.291](https://doi.org/10.18653/v1/2021.acl-long.291). arXiv:[2106.05544](https://arxiv.org/abs/2106.05544). Concurrent; ZuCo text plus EEG with text-aware attention. [concurrent]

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
- [`components/M06/reading-eeg-text-fusion-sentence-classification.csv`](../../components/M06/reading-eeg-text-fusion-sentence-classification.csv): M06 topic "reading-eeg-text-fusion-sentence-classification", every candidate paper with its decision (7345 slot-filled, 28 pattern match, usual design in 1, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder and word addition are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
