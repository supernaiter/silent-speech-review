# Decoding of the speech envelope from EEG using the VLAAI deep neural network

Accou B, Vanthornhout J, Van hamme H, Francart T. Scientific Reports, 2023 (bioRxiv preprint 2022). [doi:10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2) · [bioRxiv:10.1101/2022.09.28.509945](https://doi.org/10.1101/2022.09.28.509945)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to stories | Listening |  | ● Standard (Task design.) |
| M02 Teacher signal | Gammatone envelope | Speech envelope |  | ● Standard (Same-group lineage.) |
| M03 Train / calibrate | Pooled, then fine-tuned | Per subject (of 33) | 28 of 33 | ● Standard (Fine-tuning curve.) |
| M04 Use-time act | Listening only | Listening |  | ● Standard (Perception.) |
| M05 Sensing | BioSemi scalp EEG | Scalp EEG |  | ● Standard (Broadband input.) |
| M06 Decoding | Deep CNN, output context | Linear decoder (of 33) | 27 of 33 | ● Standard (Depth-span confound.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon.) |
| M08 Output | Envelope | Envelope |  | ● Standard (Continuous output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Stimulus envelope | Stimulus envelope |  | ● Standard (Same as prior work.) |
| M12 Evaluation | Unseen subjects, DTU | Same subjects (of 33) | 29 of 33 | ● Standard (Unpaired test.) |
| M13 Hardware & limits | Laboratory, offline | Laboratory |  | – Not applicable (Offline.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06, a deep convolutional network with an output-context layer) and the training regime (M03, one decoder pooled over 80 subjects, then fine-tuned per subject); against 33 earlier EEG envelope decoders both are standard, as is its evaluation on unseen subjects and DTU (M12; Appendix). Nonlinearity helps by itself: the linear-to-small-CNN step gains 14% at about the same EEG span (§Ablation). The 52% headline is against a subject-independent 500 ms linear decoder; against subject-specific linear decoders the unfine-tuned network scores 0.18 vs 0.16 (Fig. 7). A [later] third-party retraining ranked VLAAI below the CNN baseline [[2]](#ref-2). The useful result is the fine-tuning curve from 5 minutes of a new listener's data, new among envelope decoders but established elsewhere in EEG [[3]](#ref-3).

## Against the field, component by component

### M06 Decoding: deep network with output context

**Usual approach:** The 33 earlier decoders use scalp or ear EEG during listening; attention decoders count via envelope reconstruction or networks on EEG and speech; MEG and intracranial work excluded (Appendix). Of the 33, 27 are linear backward decoders or CCA, the same group's in 0.5 until 4 Hz, a band chosen for monotonicity with SNR [[4]](#ref-4); 3 reconstruct the envelope with neural networks [[5]](#ref-5), [[6]](#ref-6); 3 are networks on EEG and speech, one from the same group [[7]](#ref-7). The target cites three further same-group pooled deep models on this corpus (Appendix).

**State of the art:** A [later] 2024 transformer reaches mean r = 0.167 on DTU trials unseen in training, not significantly above the CNN's 0.151; the retrained VLAAI reaches 0.107 [[2]](#ref-2). The paper's DTU median of 0.17 (Fig. 4) is not comparable.

The authors credit de Taillez et al. with showing the benefit of previous predictions (Discussion) and state that "Contrary to most studies, the linear decoder here is trained subject-independently with negative Pearson r as a loss function, to have a fair comparison with the other proposed subject-independent models." The small CNN (2 layers, kernel 20) spans about 0.59 s (inference), close to the linear 500 ms, so its 14% gain is a nonlinear gain. From one to four blocks the gain is 10%, while each block adds 0.55 s (inference) of future EEG (§VLAAI); that step mixes depth with span. Verdict: standard.

### M03 Training: pooled model, per-subject fine-tuning

**Usual approach:** Of the 33, 28 train one decoder per subject, as the same group did on a 15-min story [[4]](#ref-4); 5 pool subjects, among them the same group's LSTM [[7]](#ref-7); none fine-tunes a pooled envelope decoder (pattern match, Appendix). The step is judged across EEG tasks: fine-tuning a network pre-trained on other subjects with a new subject's data was reviewed for motor imagery in 2020 [[3]](#ref-3) and for imagined speech in 2021 [[8]](#ref-8).

**State of the art:** A [later] same-group model raises median r from 0.1992 to 0.2270 by fine-tuning on held-out stories of seen subjects, without a data-amount sweep [[9]](#ref-9).

The sweep from 5 to 120 minutes per subject (0.19 to 0.25, Fig. 7) on 26 unseen subjects is what clinical use needs. It stays standard because the step predates it in EEG decoding [[3]](#ref-3) and is shown on one corpus with no spread across training runs reported.

### M12 Evaluation: unseen subjects and a second corpus

**Usual approach:** Of the 33, 29 score held-out data of the training subjects; 4 test unseen subjects [[7]](#ref-7), [[6]](#ref-6); 1 applies decoders to a second dataset with other participants without refitting [[10]](#ref-10).

**State of the art:** The same group's [later] 2025 model loses accuracy from seen to unseen subjects of a challenge dataset [[9]](#ref-9); test sets, windows and aggregation differ, so only the direction carries over.

Testing 26 held-out subjects and 18 DTU listeners without retraining has a prior [[10]](#ref-10). The authors note that validation across populations, paradigms and more diverse stimuli is "still required to move towards a robust clinical application" (Discussion). Their "no significant decline in reconstruction scores was found for subjects unseen during training" (Discussion) compares different people (p = 0.23, §Generalization). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to stories | Listening | – | standard |
| M02 Training-only supervision | Gammatone envelope | Speech envelope | – | standard |
| M03 Training and adaptation | Pooled, then fine-tuned | Per subject (of 33) (pattern match 28) | 0.227 r, 2025 [[9]](#ref-9) | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | BioSemi scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | Deep CNN, output context | Linear decoder (of 33) (pattern match 27) | 0.167 r DTU mean, 2024 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Envelope | Envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope | Stimulus envelope | – | standard |
| M12 Evaluation | Unseen subjects, DTU | Same subjects (of 33) (pattern match 29) | – | standard |
| M13 Device and cost | Laboratory, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "New state-of-the-art" (Conclusion) holds on two corpora, but no spread across training runs is reported, DTU is one external corpus of single-speaker trials, and a [later] third-party retraining ranked VLAAI below the CNN on SparrKULee (0.130 vs 0.147) and DTU (0.107 vs 0.151, means) [[2]](#ref-2).
- The subject-specific linear decoders use 250 ms with no band limit beyond the 0.5 Hz high-pass (inference from §Preprocessing); the 55% fine-tuned gain (§Finetuning) is measured against them.
- The unfine-tuned score is 0.18 in one Fig. 7 sentence and 0.19 in the next and in the Discussion; the fine-tuned gain is 55% (§Finetuning) and 54% (Conclusion); the DTU gain is 61% (Results) and 62% (Fig. 5 legend).
- The 3200-subject extrapolation to r = 0.30 (Fig. 6) is a fitted curve the authors call "merely indicative".

## What the field needs next

- M06: linear and CNN decoders with VLAAI's span and band, to separate depth from context.
- M12: the same listeners held out versus trained, with seeds and a shuffled-envelope null.
- M03: the fine-tuning sweep on a second corpus and on hearing-impaired listeners.
- M06: look-ahead as a constraint: 2.19 s of future EEG against 0.5 s for the linear decoder (§VLAAI, §Linear decoder).

## Questions for the authors

- How many runs and seeds lie behind each model, and what is the spread of the median r?
- Which validation quantity drove early stopping?
- How do the linear decoders score in the delta band with a window as long as the network's span?
- Which subjects formed each subset of the subject-count experiment?

## Appendix: literature search

- M06 eeg-speech-envelope-decoder-architecture. Inclusion rule: decoders that reconstruct the speech envelope (or relate continuous speech features to EEG) from scalp or ear EEG during listening, linear or nonlinear, and networks taking EEG and speech (match/mismatch or attention); attention decoding counts through envelope reconstruction; EEG-only attention classifiers, forward-only neurophysiology, phase analyses, reviews, MEG, intracranial recordings and production tasks excluded; versions merged. Prior = before 2022-03; [concurrent] 2022-03 to 2023-03; [later] after (target first public 2022-09). Pattern match 165 unique studies (ledger) plus a full-text pattern (backward model, envelope reconstruction, attention decoding) over EEG folders. Folder decisions: include 37, exclude 55, merged 14, target 2, later 165; 33 prior and 5 [concurrent] studies; 2023 items dated by earliest public version. Designs among the 33: linear or CCA 27, network reconstruction 3, network on EEG and speech 3. Cited by the target and described through its citation: de Taillez et al. 2017, Accou et al. 2020, Accou et al. 2021, Monesi et al. 2020 (prior; the last three same group), Thornton et al. 2022 ([concurrent]). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[2]](#ref-2). Known-item recall 1.0 (6 of 6).
- M03 eeg-speech-envelope-decoder-subject-training. Inclusion rule: the M06 population. Per subject 28, pooled 5, pooled then fine-tuned 0 (full-text pattern). Full-text mention scan (fine-tuning, transfer learning, pre-training with subjects) over EEG folders up to 2022: 32 unique studies, none an envelope decoder besides the target. Read in full: [[3]](#ref-3), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9). Known-item recall 1.0.
- M12 eeg-speech-envelope-decoder-evaluation. Inclusion rule: the M06 population. Held-out data of training subjects 29, unseen subjects 4, second dataset 1. Known-item recall 1.0. Read in full: [[10]](#ref-10), [[7]](#ref-7), [[5]](#ref-5), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Target. First public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30); journal version 2023-01-16. [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
2. <a id="ref-2"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28, 23312165241282872. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Later; retrains VLAAI and the baselines on SparrKULee and evaluates on DTU. [later] [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)
3. <a id="ref-3"></a>Zhang, K., Xu, G., Zheng, X., Li, H., Zhang, S., Yu, Y., et al. “Application of Transfer Learning in EEG Decoding Based on Brain-Computer Interfaces: A Review.” *Sensors*, 2020, 20(21), 6321. doi:[10.3390/s20216321](https://doi.org/10.3390/s20216321). Prior review; describes fine-tuning a network pre-trained on source subjects with new-subject data (motor imagery); not cited by the target. [wiki: pmc-7664219-tfeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7664219-tfeeg/article.md)
4. <a id="ref-4"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Same-group prior; cited by the target. [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
5. <a id="ref-5"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O’Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9(1), 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
6. <a id="ref-6"></a>Zhang, Z., Zhang, G., Dang, J., Wu, S., Zhou, D., Wang, L. “EEG-Based Short-Time Auditory Attention Detection Using Multi-Task Deep Learning.” *Interspeech 2020*, 2020, 2517-2521. doi:[10.21437/Interspeech.2020-2013](https://doi.org/10.21437/Interspeech.2020-2013). Prior; not cited by the target. [wiki: isca-zhang20t_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang20t_interspeech/article.md)
7. <a id="ref-7"></a>Monesi, M. J., Accou, B., Francart, T., Van hamme, H. “Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model.” *Interspeech 2021*, 2021, 526-530. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). Same-group prior; cited by the target. [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md) [wiki: isca-monesi21-eeglstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21-eeglstm/article.md)
8. <a id="ref-8"></a>Panachakel, J. T., Ramakrishnan, A. G. “Decoding Covert Speech From EEG-A Comprehensive Review.” *Frontiers in Neuroscience*, 2021, 15, 642251. doi:[10.3389/fnins.2021.642251](https://doi.org/10.3389/fnins.2021.642251). Prior review; describes inter-subject fine-tuning of an EEG CNN for imagined speech (Cooney et al.). [wiki: pmc-8116487-coverteeg-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-coverteeg-review/article.md) [wiki: pmc-8116487-covertrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-covertrev/article.md)
9. <a id="ref-9"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Later; same group; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10). [later] [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md)
10. <a id="ref-10"></a>Ahmed, F., Nidiffer, A. R., O'Sullivan, A. E., Zuk, N. J., Lalor, E. C. “The integration of continuous audio and visual speech in a cocktail-party environment depends on attention.” *NeuroImage*, 2023, 274, 120143. doi:[10.1016/j.neuroimage.2023.120143](https://doi.org/10.1016/j.neuroimage.2023.120143). Prior; first public as bioRxiv preprint 10.1101/2021.02.10.430634 (2021-02-10); not cited by the target. [wiki: pmc-12956257-avcocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12956257-avcocktail/article.md) [wiki: pmc-12956257-av-cocktailparty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12956257-av-cocktailparty/article.md) [wiki: doi-10.1016-j.neuroimage.2023.120143](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuroimage.2023.120143/article.md)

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
- [`components/M03/eeg-speech-envelope-decoder-subject-training.csv`](../../components/M03/eeg-speech-envelope-decoder-subject-training.csv): M03 topic "eeg-speech-envelope-decoder-subject-training", every candidate paper with its decision (1526 slot-filled, 165 pattern match, usual design in 28, 8 read in full)
- [`components/M06/eeg-speech-envelope-decoder-architecture.csv`](../../components/M06/eeg-speech-envelope-decoder-architecture.csv): M06 topic "eeg-speech-envelope-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)
- [`components/M12/eeg-speech-envelope-decoder-evaluation.csv`](../../components/M12/eeg-speech-envelope-decoder-evaluation.csv): M12 topic "eeg-speech-envelope-decoder-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 29, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). Large-vocabulary attempted-speech decoding in one participant holds; sensor, decoder and LM were already in the field, and the resolution attribution and cross-study ratios outrun the evidence.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams (M06) are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation (M12) is behind: no decoder-level null.
- [Decoding speech perception from non-invasive brain recordings](../decoding-speech-perception-from-non-invasive-brain-recordings/) (2023). Contrastive M/EEG decoding (M06) and subject-layer pooling (M03) were ahead in 2022 and are now standard; tests reuse training participants, and EEG headline and EEG zero-shot claims outrun the data.
- [Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG](../diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg/) (2023). No prior EEG study used diffusion, but M06 is standard: one split, one seed, script selects test epochs. Reconstruction loss (M02) standard. Evaluation (M12) behind cross-validated priors.
- [Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models](../direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning/) (2023). Per-subject pipeline/architecture search (M06) is standard: prior in video-to-speech, gain only vs a random draw. M12 nulls are standard; released code scores 92-100% word ID on target spectrograms.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
