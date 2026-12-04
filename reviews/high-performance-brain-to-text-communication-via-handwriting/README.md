# High-performance brain-to-text communication via handwriting

Francis R. Willett, Donald T. Avansino, Leigh R. Hochberg, Jaimie M. Henderson, Krishna V. Shenoy. Nature, 2021. DOI: [10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | T5 prompted sentences | Prompted sentences | 3,882 of 8,995 | ● Standard (Inherited (BrainGate data collection).) |
| M02 Teacher signal | HMM labels from neural data | Alignment-free CTC | 64 of 8,995 | ● Standard (HMM labels from neural data alone; not compared with CTC.) |
| M03 Train / calibrate | Daily recalibration, 50 sentences | Daily supervised recalibration | 1,526 of 8,995 | ● Standard (Reduced and unsupervised calibration offline only.) |
| M04 Use-time act | Attempted handwriting, 31 characters | Imagined or inner speech | 68 of 8,995 | ● Standard (New design, one participant; no wiki study to 2020 decodes handwriting.) |
| M05 Sensing | Two microelectrode arrays, hand knob | Implanted arrays | 7,329 of 8,995 | ● Standard (Inherited (BrainGate).) |
| M06 Decoding | Causal character RNN | RNN or CTC decoder + LM | 61 of 8,995 | ● Standard (No online LM; raw WER 25.1%; not compared with other decoders.) |
| M07 Runtime aids | Offline 50,000-word bigram only | n-gram LM in the loop | 134 of 8,995 | ● Standard (LM never in the real-time loop.) |
| M08 Output | Characters, 31-symbol set | Phonemes | 63 of 8,995 | ● Standard (Characters suit handwriting; published table neural-text-output-unit.) |
| M09 Confirmation | Characters shown as detected | No confirmation step | 82 of 8,995 | ● Standard (Inherited.) |
| M10 Correction | No backspace | No correction step | 82 of 8,995 | ● Standard (Prior keyboard had backspace [@pandarinath2017communication].) |
| M11 Eval reference | Prompted text; free typing unstated | Prompted text | 234 of 8,995 | ● Standard (Free-typing reference not described.) |
| M12 Evaluation | Held-out sentences, one participant | Sentence-disjoint test | 21 of 8,995 | ● Standard (Split sound; one participant.) |
| M13 Hardware & limits | One participant, percutaneous implant | Single-participant implant | 6,075 of 8,995 | ● Standard (Authors call it a proof of concept.) |

</details>

## Verdict

The paper changes the use-time action (M04, attempted handwriting), training label timing (M02, HMM labels from neural data) and the decoder (M06, a causal character RNN) [[1]](#ref-1). The action is the contribution that matters: no wiki study dated 2020 or earlier decodes handwriting (Appendix), and the authors show letters are more separable than straight lines (72% larger nearest-neighbour distances, Fig. 4). Its 90 characters per minute, at 5.4% error and without editing, about 85 correct (inference), more than double the 39.2 correct characters per minute the same participant reached by point-and-click, but that system also differed in decoder (Kalman filter) [[2]](#ref-2). All three components are standard under the verdict rules: the evidence is one participant, as the authors state, and neither the HMM labelling nor the RNN is compared with an alternative [[3]](#ref-3), [[4]](#ref-4). The Abstract labels its ">99%" figure offline; the open problems are its unstated corpus and out-of-vocabulary substitutions, while online word error rate was 25.1% (Table 1). Attempted speech at 62 words per minute [[5]](#ref-5) and a 110 characters per minute peak in one finger-typing participant [[6]](#ref-6) have since gone further [later].

## Against the field, component by component

### M04 Use-time action: attempted handwriting

**Usual approach:** Among 154 neural text-entry studies the most often named action is imagined or inner speech (68), then attempted speech (56), with cursor or keyboard selection in 37 (pattern match, upper bounds). The paper replaces its lineage's point-and-click keyboard with handwriting.

**State of the art:** In 2017 T5 typed 39.2 correct characters per minute by point-and-click [[2]](#ref-2). In 2026 finger typing peaked at 110 characters per minute (1.6% word error rate, 5-gram model) in one of two participants [[6]](#ref-6) [later].

The design is new (Appendix), but tested in one participant (§ Discussion); an offline [later] analysis gave T18 a 2% character error rate [[7]](#ref-7). Verdict: standard (no repetition across participants).

### M02 Training-only supervision: label timing without observable output

**Usual approach:** Alignment-free CTC is the most named timing design (64 of 154, against 40 naming an HMM or forced alignment; pattern match). Earlier forced alignment took labels from audio and imposed them on ECoG [[8]](#ref-8); Brain2Char used CTC with synchronous speech [[3]](#ref-3). The target fits HMM templates to neural data alone.

**State of the art:** [[4]](#ref-4) (2024) [later], 2.5% online word error rate at 125,000 words; its text does not name the loss, while [[5]](#ref-5) [later] states CTC.

Fitting labels without audio is a real step, but the paper does not compare it with CTC. Verdict: standard (difference not tested).

### M06 Decoder: streaming character RNN

**Usual approach:** A recurrent or CTC decoder plus a language model (decode step in 61 of 96 studies of the published decoder table, slot-filled). The target emits character and new-character probabilities with a one-second delay (Fig. 2), no language model online.

**State of the art:** [[4]](#ref-4) (2024) [later], 2.5% online word error rate, against the target's raw 25.1% (Table 1): words after real-time language models against raw characters. Verdict: standard.

### M07 Use-time lexicon: language model only after the fact

**Usual approach:** An n-gram model is named in 134 of 1,162 studies (pattern match, online or offline not separated). The [concurrent] small-vocabulary study [[9]](#ref-9) ran its model in real time (median word error rate 60.5% to 25.6%, 50 words).

**State of the art:** [[4]](#ref-4) (2024) [later]. The target's 50,000-word bigram corrects stored outputs only (Table 1). Verdict: standard.

### M12 Evaluation: held-out copy-typing sentences

**Usual approach:** A sentence-disjoint test (21 against 10 on repeated training sentences, pattern match); the target follows it.

**State of the art:** [[5]](#ref-5) (2023) [later], 23.8% on sentences never duplicated in training; [[4]](#ref-4) does not state its split. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | T5 prompted sentences | Prompted sentences (slot-filled 3,882) | – | standard |
| M02 Training-only supervision | HMM labels from neural data | Alignment-free CTC (pattern match 64) | [[4]](#ref-4) (2024): online WER 2.5% | standard |
| M03 Training and adaptation | Daily recalibration, 50 sentences | Daily supervised recalibration (slot-filled 1,526) | – | standard |
| M04 Use-time action | Attempted handwriting, 31 characters | Imagined or inner speech (pattern match 68) | [[6]](#ref-6) (2026): peak 110 characters per minute, one participant | standard |
| M05 Sensors | Two microelectrode arrays, hand knob | Implanted arrays (slot-filled 7,329) | – | standard |
| M06 Processing and decoding | Causal character RNN | RNN or CTC decoder + LM (slot-filled 61) | [[4]](#ref-4) (2024): online WER 2.5% | standard |
| M07 Lexicon and LM | Offline 50,000-word bigram only | n-gram LM in the loop (pattern match 134) | [[4]](#ref-4) (2024): online WER 2.5% | standard |
| M08 Output | Characters, 31-symbol set | Phonemes (pattern match 63) | – | standard |
| M09 Confirmation | Characters shown as detected | No confirmation step (slot-filled 82) | – | standard |
| M10 Correction | No backspace | No correction step (slot-filled 82) | – | standard |
| M11 Reference construction | Prompted text; free typing unstated | Prompted text (slot-filled 234) | – | standard |
| M12 Evaluation | Held-out sentences, one participant | Sentence-disjoint test (pattern match 21) | [[5]](#ref-5) (2023): WER 23.8%, sentence-disjoint | standard |
| M13 Device and cost | One participant, percutaneous implant | Single-participant implant (slot-filled 6,075) | – | standard |

## Where the claims outrun the evidence

- The ">99%" figure (Abstract) uses a bigram model with an unstated corpus that swaps out-of-vocabulary words (Extended Data Table 1).
- The free-typing benchmark of 24.4 correct characters per minute (§ Decoding handwritten sentences) is T6's rate [[2]](#ref-2); T5 was the best of three (§ Discussion), so the comparison confounds participant with interface.
- The Abstract pairs the 90 characters per minute plateau (5.4% error, Fig. 2c) with 94.1% accuracy, the complement of the five-day 5.9% error (Table 1) (inference).
- No backspace was implemented (§ Decoding handwritten sentences), whereas the compared keyboard had one [[2]](#ref-2).
- Reduced calibration is an offline simulation, as the authors say (§ Daily decoder retraining); an online test came [later] in T5, 6.35% character error rate over 403 days [[10]](#ref-10).

## What the field needs next

- M04: handwriting, speech and typing compared within participants.
- M07 and M10: language model and delete command in the real-time loop.
- M03: online unsupervised recalibration in several participants.

## Questions for the authors

- How was the intended text established for free-typing answers?
- Which corpus trained the 50,000-word bigram model?

## Appendix: literature search

- M04, neural-text-entry-action (new). Inclusion rule: neural BCI studies (intracortical, ECoG, sEEG, EEG, MEG) whose ledger names the recording modality with a text output, text error rate or text-entry rate; the design compared is the use-time action that drives text; a study counts under every action its full text names (upper bound); versions once. Ledger: 5,595 unique studies slot-filled for M04; 154 unique studies pattern match. Usual design (pattern match): imagined or inner speech 68, attempted speech 56, overt speech 46, speech perception 39, cursor or keyboard 37, evoked-potential speller 29, attempted handwriting 28; among the 36 studies dated 2020 or earlier, attempted handwriting 0. Wiki-wide check of 3,363 folders dated 2020 or earlier with full text (attempted or imagined handwriting, letter writing, character trajectories): 2 matches, both reference-list mentions. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7). Known-item recall 1.0.
- M02, unaligned-neural-sentence-label-timing (new). Inclusion rule: the same 154 studies, classified by how per-time-step targets are obtained for sentences with no observable timing (CTC, HMM or forced alignment, audio- or onset-aligned labels, time warping, synthetic augmentation); every named design counts (upper bound). Ledger: 31 unique studies slot-filled for M02; 154 unique studies pattern match. CTC 64, HMM or forced alignment 40, time warping 29, synthetic augmentation 29, audio- or onset-aligned 25; dated 2020 or earlier: CTC 4, HMM 9 of 36 (pattern match). Read in full: [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0.
- M06, phoneme-rnn-ctc-lm-decoding (published table, reused). Inclusion rule: recurrent or CTC-trained decoders emitting phoneme or character probabilities turned into words with a language model. Ledger: 7,345 unique studies slot-filled for M06 (whole wiki); 97 unique studies pattern match (the table); decode step 61 of the 96 table studies with a slot-filled step. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 0.5.
- M07, large-vocabulary-lm-for-neural-speech (published table, reused). Inclusion rule: neural decoders constraining output with a vocabulary of at least 1,000 words via an n-gram or neural language model. Ledger: 119 unique studies slot-filled for M07; 1,162 unique studies pattern match; n-gram model 134, neural rescoring 14 (pattern match). Read in full: [[4]](#ref-4), [[9]](#ref-9). Known-item recall 1.0.
- M12, neural-text-unseen-sentence-test (published table, reused). Inclusion rule: whether reported error rates are measured on sentences absent from training or on repeats. Ledger: 6,960 unique studies slot-filled for M12; 145 unique studies pattern match; sentence-disjoint 21, repeated training sentences 10. Read in full: [[5]](#ref-5), [[10]](#ref-10). Known-item recall 0.8.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Target. Read as the PMC author manuscript (NIHMS1693320). [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
2. <a id="ref-2"></a>Pandarinath, C., Nuyujukian, P., Blabe, C. H., Sorice, B. L., Saab, J., Willett, F. R., et al. “High performance communication by people with paralysis using an intracortical brain-computer interface.” *eLife*, 2017, e18554. doi:[10.7554/eLife.18554](https://doi.org/10.7554/eLife.18554). Prior; deciding prior for M04 (point-and-click typing, same participant T5). [wiki: pmc-5319839-ibcityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5319839-ibcityping/article.md) [wiki: pmc-5319839-hiprofiBCI](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5319839-hiprofiBCI/article.md)
3. <a id="ref-3"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). Prior (arXiv 1909.01401, 2019); deciding prior for M02 and M06 (CTC character decoding from ECoG with synchronous speech). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md)
4. <a id="ref-4"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Later; state of the art for M06 and M07. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Later; state of the art for M02 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
6. <a id="ref-6"></a>Jude, J. J., Levi-Aharoni, H., Acosta, A. J., Allcroft, S. B., Nicolas, C., Lacayo, B. E., et al. “Restoring rapid natural bimanual typing with a neuroprosthesis after paralysis.” *Nature Neuroscience*, 2026. doi:[10.1038/s41593-026-02218-y](https://doi.org/10.1038/s41593-026-02218-y). Later; state of the art for M04 (character rate). [later] [wiki: pmc-13633126-bitype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bitype/article.md) [wiki: doi-10.1038-s41593-026-02218-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02218-y/article.md) [wiki: pmc-13633126-bityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bityping/article.md) [wiki: pmc-13633126-bimanualtype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bimanualtype/article.md) [wiki: pmc-13633126-bimantype](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-bimantype/article.md) [wiki: pmc-13633126-ibcityping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633126-ibcityping/article.md)
7. <a id="ref-7"></a>Levin, A. D., Avansino, D. T., Kamdar, F. B., Card, N. S., Wairagkar, M., Jacques, B. G., et al. “Cross-brain transfer of high-performance intracortical speech and handwriting BCIs.” *bioRxiv preprint*, 2026. doi:[10.64898/2026.01.12.699110](https://doi.org/10.64898/2026.01.12.699110). Later; handwriting BCI in further participants (M04, M12). [later] [wiki: pmc-12871243-xbrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12871243-xbrain/article.md)
8. <a id="ref-8"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). Prior; deciding prior for M02 (forced alignment from audio imposed on ECoG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: pmc-4464168-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text/article.md)
9. <a id="ref-9"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for decoding speech in a paralyzed person with anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Concurrent; online language model in a speech neuroprosthesis (M07). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
10. <a id="ref-10"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). Later; online test of unsupervised recalibration of the handwriting decoder (M03). [later] [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md) [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md)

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
- [`components/M02/unaligned-neural-sentence-label-timing.csv`](../../components/M02/unaligned-neural-sentence-label-timing.csv): M02 topic "unaligned-neural-sentence-label-timing", every candidate paper with its decision (31 slot-filled, 154 pattern match, usual design in 64, 4 read in full)
- [`components/M04/neural-text-entry-action.csv`](../../components/M04/neural-text-entry-action.csv): M04 topic "neural-text-entry-action", every candidate paper with its decision (5595 slot-filled, 154 pattern match, usual design in 68, 4 read in full)
- [`components/M06/phoneme-rnn-ctc-lm-decoding.csv`](../../components/M06/phoneme-rnn-ctc-lm-decoding.csv): M06 topic "phoneme-rnn-ctc-lm-decoding", every candidate paper with its decision (7345 slot-filled, 97 pattern match, usual design in 61, 5 read in full)
- [`components/M07/large-vocabulary-lm-for-neural-speech.csv`](../../components/M07/large-vocabulary-lm-for-neural-speech.csv): M07 topic "large-vocabulary-lm-for-neural-speech", every candidate paper with its decision (119 slot-filled, 1162 pattern match, usual design in 152, 4 read in full)
- [`components/M12/neural-text-unseen-sentence-test.csv`](../../components/M12/neural-text-unseen-sentence-test.csv): M12 topic "neural-text-unseen-sentence-test", every candidate paper with its decision (6960 slot-filled, 145 pattern match, usual design in 21, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes (M05) and 10-h wear tests (M13) are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (M12, behind); all-weather rests on 4-8 word subsets.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder (M06) and word addition (M03) are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.
- [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/) (2021). Speech-latent target (M02) has a 2017 precedent and small, mixed gains with no spread reported; spectrogram-loss-only end-to-end loses to WORLD (M06); a preference test replaces listener transcription (M12).
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).
- [Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification](../silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network/) (2021). Standard CNN+GRU and a per-person-vs-pooled sweep; the 85% is one unnamed person's test with no spread reported, and out-of-sample transfer is not shown to exceed chance.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
