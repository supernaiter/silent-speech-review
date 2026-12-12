# Decoding EEG Brain Activity for Multi-Modal Natural Language Processing

Nora Hollenstein, Cedric Renggli, Benjamin Glaus, Maria Barrett, Marius Troendle, Nicolas Langer, Ce Zhang. Frontiers in Human Neuroscience 15:659410, 2021 (preprint February 2021). [doi:10.3389/fnhum.2021.659410](https://doi.org/10.3389/fnhum.2021.659410) · [arXiv:2102.08655](https://arxiv.org/abs/2102.08655)

## Verdict

On ternary ZuCo sentiment with text plus reader-averaged EEG, the paper's best model reached 0.723 macro F1 (BERT with the convolutional EEG network, arXiv v1 Table 8) [[1]](#ref-1) against 60.3% for the group's 2019 text-plus-EEG system [[2]](#ref-2), but folds and text encoders differ and its own BERT text-only baseline scores 0.710 (Table 8), so there is no shared measure; today Han et al. report 0.816 [[3]](#ref-3) [later]. The one changed component, an EEG network fused with the text network at a hidden layer, is standard: the two earlier EEG-reading NLP classifiers (Appendix) concatenate EEG with word embeddings [[2]](#ref-2) or use it to supervise attention [[4]](#ref-4), and the paper does not test its fusion point against input concatenation (Sec. 2.3.3). The claim to study EEG augmentation of NLP "for the first time" (Sec. 1.2) is contradicted by the 2019 paper on the same tasks. The largest gain, up to +7% F1 for relation detection with BERT (Sec. 4.3), rests on a text-only baseline of 0.623 that was 0.731 in arXiv v1, above every EEG model. EEG is tested against text alone, not against the noise input that matches it for binary sentiment with BERT (0.913 vs 0.915, Table 4).

## Against the field, component by component

### M06 Decoder: joining reading EEG to the text model

**Usual approach:** Of two earlier EEG-reading NLP classifiers (Appendix), Hollenstein et al. (2019) append reader-averaged EEG to the word embeddings (Sec. 4.2) [[2]](#ref-2) and Muttenthaler et al. (2020) use EEG to regularise attention [[4]](#ref-4); the paper fuses a separate EEG network with the text network at a hidden layer (Sec. 2.3.3).

**State of the art:** On ternary ZuCo sentiment, Han et al. (2023) reach 0.816 macro F1 with word-level EEG and BERT text and list the paper's model at 0.723 [[3]](#ref-3) [later], 9.3 points higher<!--calc-->. Their EEG-only model (0.784) beats their text-only one (0.748) under class oversampling (App. C), so that lead needs its own controls.

Neither earlier system fuses EEG at a hidden layer (0 of 2, Appendix), but the paper adopts late fusion from other modality pairs (Sec. 2.3) without running the 2019 input concatenation (Sec. 2.3.3), while the text encoders also changed, so no result isolates the fusion point. The paper's GloVe ternary baseline, 0.496 (Table 5), sits 7.6 points below the 2019 text-only 57.2% with 300-dimensional pretrained vectors and 10-fold cross-validation<!--calc-->, so EEG gains are measured above a weaker text model, and the [concurrent] CogAlign reaches 62.81 with EEG and GloVe [[5]](#ref-5) against the paper's best GloVe 0.520 (Table 8). Verdict: standard.

### M12 Evaluation: the controls behind the EEG gains

**Usual approach:** The 2019 system was tested against its text-only model with Bonferroni correction (Table 1) [[2]](#ref-2). The paper adds noise and eye-tracking inputs in the same architecture (Sec. 2.3.2), beyond that practice.

**State of the art:** Han et al. (2023) add EEG-only and text-only models but no noise-input or shuffled-EEG row (Table 1; App. C) [[3]](#ref-3) [later].

The noise row stays outside the significance test, which compares each EEG model with text alone (Sec. 3). The authors note that noise beats text alone for binary sentiment with BERT (Sec. 4.2); there the best EEG band (0.915) is level with noise (0.913, Table 4), which undoes the claim that BERT models improve with EEG "across all settings" (Sec. 4.3). Each cell also picks the best of six EEG feature sets against one noise row. Verdict: standard; the noise row exceeds earlier practice.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | ZuCo self-paced reading of single sentences | Natural reading of sentences | – | standard |
| M02 Training-only supervision | Corpus sentence labels | Corpus labels | – | standard |
| M03 Training and adaptation | Supervised per task; BERT fine-tuned, GloVe frozen | Supervised training per task | – | standard |
| M04 Use-time action | Silent reading; EEG recorded for every test sentence | Classification of sentences that were read | – | standard |
| M05 Sensors | 105 of 128 channels, fixation-locked, averaged over 12 or 18 readers | Reader-averaged word-level EEG | – | standard |
| M06 Processing and decoding | Separate recurrent or convolutional EEG network fused with the text network at a hidden layer | EEG appended to word embeddings at the input (1) | Ternary ZuCo sentiment, text + EEG: 0.816 F1 [[3]](#ref-3) [later] | standard |
| M07 Lexicon and LM | Sentence text with random, GloVe or BERT embeddings at use time | Text plus EEG at use time | – | standard |
| M08 Output | Binary or ternary sentiment; set of 11 relation types | Sentence label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus annotations | Corpus annotations | – | standard |
| M12 Evaluation | Five seeds, five folds; tested against text only | Test against the text-only model | – | standard |
| M13 Device and cost | Offline; lab EEG and eye tracker | Offline lab recording | – | not applicable |

## Where the claims outrun the evidence

- Priority. The target cites its 2019 predecessor for reader averaging (Sec. 2.1.3.2), yet that paper reported text-plus-EEG results on the same ZuCo tasks, with frequency bands and reader averaging, and called itself "the first application leveraging EEG data to improve NLP tasks" (Sec. 1) [[2]](#ref-2).
- Relation detection. The text-only BERT baseline changed from 0.731 (arXiv v1) to 0.623 (journal Tables 6 and 9) while the noise (0.625) and eye-tracking (0.644) rows stayed the same; the best journal EEG model, 0.707 (Table 9), is below the v1 baseline, and v1 concluded "it was not possible to achieve any improvements" [[1]](#ref-1). The +7% (Sec. 4.3) rests on this unexplained revision.
- Eye tracking. The claim that EEG at least equals eye tracking (Sec. 4.2) fails in Table 5: 0.388 for eye tracking against 0.368 for the best EEG with random embeddings, 0.513 against 0.509 with GloVe.
- Test-time EEG. Every test sentence carries EEG from the training readers (Sec. 2.1.3.2); the 2019 paper had tested lexicons needing no test-time recording and found the effect "mixed" (Sec. 5.1) [[2]](#ref-2).

## What the field needs next

- M06: input concatenation against hidden-layer fusion on the same folds and text encoder.
- M12: significance against the noise input and against EEG from other sentences, with the choice among six feature sets inside the correction.
- M04: evaluation without EEG for test sentences and on held-out readers.

## Questions for the authors

- Which relation-detection BERT baseline is correct, 0.731 or 0.623, and why did it change while the noise and eye-tracking rows did not?
- Table 3 lists seeds among the searched hyper-parameters: were seeds selected?
- Why does binary sentiment use 263 sentences when ZuCo has 137 negative and 140 positive ones?

## Appendix: literature search

**M06 reading-eeg-text-fusion-sentence-classification.** Inclusion rule: systems that predict a sentence-level semantic label (sentiment, relation or another NLP label) using EEG recorded while people read the sentence, with or without the text as a second input, first public before 2020-08 (target first public 2021-02 as arXiv:2102.08655v1; [concurrent] 2020-08 to 2021-08). Design compared: how EEG joins the text model (concatenation with word embeddings at the input, training-time attention supervision, separate networks fused at a hidden layer, or EEG alone). Word-level category or sentiment decoding, eye-tracking-only systems, encoding studies, reviews and EEG-to-text generation excluded; versions once; papers of one group counted separately.

Counts: slot-filled 7,345 unique studies; topic keyword matches 28 unique studies, plus 17 entries found by the main-text keyword search for EEG near sentiment or relation classification. Every candidate decided: the two in-collection candidates before 2020-08 are out of scope (tone recognition; brain dynamics of reading aloud), all others are [later] or the target. Every decoder the target cites was decided (Secs. 1.1, 2.3): Pfeiffer et al. 2020 (word-level sentiment), Murphy and Poesio 2010, Affolter et al. 2020, Sun et al. 2020, Sassenhagen and Fiebach 2020, CogniVal 2019, and the eye-tracking systems of Mishra et al. and Barrett et al. are excluded. Target-time population: 2 prior unique studies, both outside the collection and both cited by the target: Hollenstein et al. 2019 [[2]](#ref-2) and Muttenthaler et al. 2020 [[4]](#ref-4). Usual design: input concatenation 1 of 2; training-time attention supervision 1 of 2; hidden-layer fusion 0 of 2 (tier: pattern match). [concurrent]: CogAlign [[5]](#ref-5). [later] read: Han et al. [[3]](#ref-3), state of the art. Papers read in full: [[2]](#ref-2), [[4]](#ref-4) (priors); [[3]](#ref-3) (state of the art); [[5]](#ref-5) ([concurrent], matched-protocol comparison); the target in both versions. Known-item recall: 1 of 1 seed.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-eeg-brain-activity-for-multi-modal-natural-language-processing.bib](decoding-eeg-brain-activity-for-multi-modal-natural-language-processing.bib).

1. <a id="ref-1"></a>Hollenstein, N., Renggli, C., Glaus, B., Barrett, M., Troendle, M., Langer, N., et al. “Decoding EEG Brain Activity for Multi-Modal Natural Language Processing.” *Frontiers in Human Neuroscience*, 2021, 15, 659410. doi:[10.3389/fnhum.2021.659410](https://doi.org/10.3389/fnhum.2021.659410). arXiv:[2102.08655](https://arxiv.org/abs/2102.08655). Target; arXiv:2102.08655v1 2021-02-17, journal version 2021-07-13. [wiki: pmc8314009_eegnlp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc8314009_eegnlp/article.md)
2. <a id="ref-2"></a>Hollenstein, N., Barrett, M., Troendle, M., Bigiolli, F., Langer, N., Zhang, C. “Advancing NLP with Cognitive Language Processing Signals.” *arXiv preprint*, 2019. arXiv:[1904.02682](https://arxiv.org/abs/1904.02682). Prior; same group, ZuCo text plus EEG for sentiment and relation classification.
3. <a id="ref-3"></a>Han, W., Qiu, J., Zhu, J., Xu, M., Weber, D., Li, B., et al. “Can Brain Signals Reveal Inner Alignment with Human Languages?.” *Findings of the Association for Computational Linguistics: EMNLP 2023*, 2023. doi:[10.18653/v1/2023.findings-emnlp.120](https://doi.org/10.18653/v1/2023.findings-emnlp.120). arXiv:[2208.06348](https://arxiv.org/abs/2208.06348). Later; arXiv v1 2022-08-10 titled An Empirical Exploration of Cross-domain Alignment between Language and Electroencephalogram; numbers from the final version. [later]
4. <a id="ref-4"></a>Muttenthaler, L., Hollenstein, N., Barrett, M. “Human brain activity for machine attention.” *arXiv preprint*, 2020. arXiv:[2006.05113](https://arxiv.org/abs/2006.05113). Prior; EEG supervises attention for relation classification.
5. <a id="ref-5"></a>Ren, Y., Xiong, D. “CogAlign: Learning to Align Textual Neural Representations to Cognitive Language Processing Signals.” *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers)*, 2021. doi:[10.18653/v1/2021.acl-long.291](https://doi.org/10.18653/v1/2021.acl-long.291). arXiv:[2106.05544](https://arxiv.org/abs/2106.05544). Concurrent; ZuCo text plus EEG with text-aware attention. [concurrent]
