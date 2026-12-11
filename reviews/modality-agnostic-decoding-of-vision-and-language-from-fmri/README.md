# Modality-agnostic decoding of vision and language from fMRI

Mitja Nikolaus, Milad Mozafari, Isabelle Berry, Nicholas Asher, Leila Reddy, Rufin VanRullen. eLife, 2026 (first public as arXiv preprint, 2024). [doi:10.7554/eLife.107933](https://doi.org/10.7554/eLife.107933) · [arXiv:2403.11771](https://arxiv.org/abs/2403.11771)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Viewing images and reading captions in alternation, cross-modal one-back task | Viewing or reading with a matching or one-back task |  | ● Standard (Cross-modal one-back may spread information across modalities (authors, Limitations).) |
| M02 Teacher signal | Pretrained vision, language or vision-language features as regression targets | Pretrained model features as decoding targets |  | ● Standard (Language-only features match multimodal ones.) |
| M03 Train / calibrate | One ridge decoder trained jointly on image trials and caption trials | Cross-modal classification of a few categories or objects | 6 of 9 | ▲ Ahead (First decoder trained on a word-free modality and text, scored per item; written-word formats were pooled before (2022).) |
| M04 Use-time act | Perception of images and captions; three imagined scenes per subject | Perception-trained decoder applied to imagery |  | ● Standard (Transfer to imagery shown before, as the authors note.) |
| M05 Sensing | 3T fMRI, whole-brain beta values, six subjects | Whole-brain or regional fMRI patterns |  | ● Standard (3T, lower signal than 7T sets (authors).) |
| M06 Decoding | Linear ridge regression to features, cosine retrieval | Linear regression to model features |  | ● Standard (Unchanged from earlier feature-regression decoders.) |
| M07 Runtime aids | None | None |  | – Not applicable (No use-time lexicon.) |
| M08 Output | Identity of the stimulus among candidates | Retrieval or identification |  | ● Standard (Pairwise retrieval, no generated text.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | COCO image-caption pairs define the match | Stimulus labels |  | ● Standard (Ground truth from COCO pairs.) |
| M12 Evaluation | Pairwise accuracy on 140 test stimuli; feature variant chosen by best score | Held-out test set with selection on training data |  | ● Standard (Held-out test set; selection data for extraction variants unstated, a reporting gap that does not overturn the main comparison.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (Offline study.) |

</details>

## Verdict

At first public (March 2024) the paper [[1]](#ref-1) was the first decoder trained on both a word-free modality and text to identify single items in each (Appendix), so no earlier result shares its task: one ridge decoder trained on fMRI responses to COCO images and to their captions identified held-out stimuli of either modality at a pairwise accuracy of 0.88 (ViLT features, 140 test stimuli, chance 0.5), and no later study reports a result on its data (Appendix), so the same holds today. The training component (M03) is ahead as a first demonstration in that narrow form: the closest prior, a universal decoder over three formats that all show the written word [[2]](#ref-2), already trained one decoder across presentation formats, and the other earlier designs classify a few categories (Appendix). Its gain over a caption-only decoder on captions is not evidence for modality-invariant decoding: the joint decoder also gets the image trials, no run equalises training data, and the authors themselves credit the larger training set. The imagery result rests on three imagined scenes per subject and a 2.45-point margin<!--calc-->, too thin to show that joint training suits imagery. Perception-to-imagery transfer itself (M04) is standard.

## Against the field, component by component

### M03 Training: one decoder on two stimulus modalities

**Usual approach:** 6 of 9 earlier decoders evaluated across stimulus modalities classify a few categories or objects, such as words against pictures [[3]](#ref-3), [[4]](#ref-4) or spoken against written words [[5]](#ref-5); a story decoder is applied to silent films [[6]](#ref-6); 2 of 9 pool or average formats that all show the written word [[7]](#ref-7), [[2]](#ref-2). The paper pools separate image trials and caption trials into one regression (Methods).

**State of the art:** No later decoder reports a result on SemReps-8K. The nearest later design (2025) transfers semantic decoders across stimulus modalities by functional alignment, not joint training [[8]](#ref-8); a 2025 brain-to-text router uses three fMRI datasets with one stimulus modality each [[9]](#ref-9).

Ahead under the first-demonstration rule, for one capability: none of the 9 earlier studies trains one decoder on separate trials of a word-free modality and of text and scores single items in each (Appendix). The authors' broader statement that no brain decoder had been trained jointly on several stimulus modalities (author response to Reviewer 1) is contradicted by a universal decoder trained across sentence, word-cloud and word-with-picture formats and scored per concept [[2]](#ref-2). Pereira et al. averaged formats for their experiment 2 and 3 decoders [[7]](#ref-7); Simanova et al. trained and tested across four modalities on two categories [[10]](#ref-10).

The first public version claims parity, "and sometimes even better" (Abstract), without testing the difference; the version of record adds a significant caption gain and explains it in its Introduction: the joint decoder "can leverage the additional training data from the other image modality". Until a joint decoder is trained on as many trials as the caption-only one, the gain belongs to more trials, not invariant features. Image decoding shows no significant gain (Fig. 5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing images and reading captions in alternation, cross-modal one-back task | Viewing or reading with a matching or one-back task | – | standard |
| M02 Training-only supervision | Pretrained vision, language or vision-language features as regression targets | Pretrained model features as decoding targets | – | standard |
| M03 Training and adaptation | One ridge decoder trained jointly on image trials and caption trials | Cross-modal classification of a few categories or objects (6) | No result on the same data or task | ahead |
| M04 Use-time action | Perception of images and captions; three imagined scenes per subject | Perception-trained decoder applied to imagery | – | standard |
| M05 Sensors | 3T fMRI, whole-brain beta values, six subjects | Whole-brain or regional fMRI patterns | – | standard |
| M06 Processing and decoding | Linear ridge regression to features, cosine retrieval | Linear regression to model features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Identity of the stimulus among candidates | Retrieval or identification | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | COCO image-caption pairs define the match | Stimulus labels | – | standard |
| M12 Evaluation | Pairwise accuracy on 140 test stimuli; feature variant chosen by best score | Held-out test set with selection on training data | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- The average advantage, 81.86% for joint against 78.15% and 72.52% for single-modality training (Fig. 4), compares unequal training sets; the authors say it "can be attributed to the large training dataset", yet the Discussion presents it as evidence of modality-invariant decoding.
- Extraction variants were chosen "leading to best performance" from tables of joint-decoder pairwise accuracy (Appendix 2) with no validation split named, so the choice probably used the test stimuli and favours the joint decoder.
- Imagery uses three scenes per subject, chosen by the subjects (Fig. 1C), with predictions standardised over three items; the joint decoder's 72.47% against 70.02% is tested with repeated-measures ANOVAs over all feature models and subjects (Results, Imagery decoding), whose treatment of feature models is not stated.
- ViLT reaches 0.88 ± 0.03 in the first public version (Sec. 3.1) but at best 0.839 in the version of record (Appendix 2), a drop of 0.041 beyond the earlier interval<!--calc-->, after a change of GLM and surface projection; the paper does not reconcile the two.
- The cross-modal one-back task (Fig. 1A) may itself spread information across modalities, as the authors concede (Limitations).

## What the field needs next

- M03: train the single-modality decoders on as many trials as the joint decoder (or subsample the joint set) and report the caption difference with its spread across subjects.
- M04: test imagery on tens of scenes not chosen by the subjects.
- M12: select feature-extraction variants and searchlight size on a validation split of the training stimuli.

## Questions for the authors

- How many training trials does each decoder see per subject, and what is the caption-decoding result when the joint decoder is trained on the caption-only decoder's trial count?
- On which stimuli were the extraction variants (Appendix 2) and the 750-vertex searchlight (Appendix 5) chosen?
- Are feature models treated as independent observations in the ANOVAs?
- Why does ViLT fall from 0.88 to 0.839 between versions?

## Appendix: literature search

**M03 / semantic-decoder-training-across-stimulus-modalities.** Inclusion rule: decoders of semantic content from neural recordings whose training or test data include responses to the same content in two or more stimulus modalities (images, text, speech, silent video); encoding-only models, decoders whose brain data come from one stimulus modality (even with cross-modal target features), perception-to-imagery tests within one perceptual modality, recording-signal fusion, similarity-only analyses, surveys and non-decoding studies excluded; versions count once; decoders the target cites outside the collection added, as are earlier decoders found through citations. Index search over 7,388 unique studies: 57 unique studies by pattern match on the index text (slot-filled 1,526 unique studies); a whole-collection sentence pattern for joint training on two stimulus modalities matches 1 study, the target. After include/exclude decisions on all candidates: 9 prior studies (1 in the collection, Tang et al.; 8 outside it: Shinkareva et al., Akama et al., Man et al., Fairhall and Caramazza, Simanova et al., Pereira et al., Jung et al., Oota et al.), 1 [concurrent] (Dirani and Pylkkänen [[11]](#ref-11)), 2 [later] (Tang and Huth; an occipito-temporal speech cross-decoding study); Liuzzi et al. and Handjaras et al., cited by the target, excluded as similarity analyses. Design labels per study (confirmed, unique studies): cross-modal classification of a few categories or objects 6 of 9; training on one modality stated, testing on another 3 of 9; training scheme (one modality or several pooled) unclassified 4 of 9 (Man, Fairhall, Simanova, Jung); formats that all show the written word pooled or averaged, scored per concept 2 of 9; one decoder trained on separate trials of a word-free modality and text, scored per item 0 of 9. Read in full: [[7]](#ref-7). Read at the deciding passage: [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8) (later design reference). Whole-collection keyword matches for the dataset name SemReps-8K: 1 study, the target. Known-item recall 0.75 (3 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nikolaus, M., Mozafari, M., Berry, I., Asher, N., Reddy, L., VanRullen, R. “Modality-agnostic decoding of vision and language from fMRI.” *eLife*, 2026, 14, RP107933. doi:[10.7554/eLife.107933](https://doi.org/10.7554/eLife.107933). arXiv:[2403.11771](https://arxiv.org/abs/2403.11771). Target. First public as arXiv 2403.11771v1 (ICLR 2024 Re-Align workshop, 2024-03-18, five authors); bioRxiv 10.1101/2025.06.08.658221 (2025-06-08); eLife reviewed preprints 2025-09-03 and 2025-12-03; version of record 2026-04-17. [wiki: pmc-13090028-semreps](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13090028-semreps/article.md) [wiki: arxiv-2403.11771](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.11771/article.md)
2. <a id="ref-2"></a>Oota, S. R., Arora, J., Gupta, M., Bapi, R. S. “Cross-view Brain Decoding.” *arXiv preprint*, 2022. arXiv:[2204.09564](https://arxiv.org/abs/2204.09564). Prior; not cited by the target.
3. <a id="ref-3"></a>Shinkareva, S. V., Malave, V. L., Mason, R. A., Mitchell, T. M., Just, M. A. “Commonality of neural representations of words and pictures.” *NeuroImage*, 2011, 54(3), 2418-2425. doi:[10.1016/j.neuroimage.2010.10.042](https://doi.org/10.1016/j.neuroimage.2010.10.042). Prior; cited by the target.
4. <a id="ref-4"></a>Fairhall, S. L., Caramazza, A. “Brain regions that represent amodal conceptual knowledge.” *Journal of Neuroscience*, 2013, 33(25), 10552-10558. doi:[10.1523/JNEUROSCI.0051-13.2013](https://doi.org/10.1523/JNEUROSCI.0051-13.2013). Prior; cited by the target.
5. <a id="ref-5"></a>Akama, H., Murphy, B., Na, L., Shimizu, Y., Poesio, M. “Decoding semantics across fMRI sessions with different stimulus modalities: a practical MVPA study.” *Frontiers in Neuroinformatics*, 2012, 6, 24. doi:[10.3389/fninf.2012.00024](https://doi.org/10.3389/fninf.2012.00024). Prior; not cited by the target.
6. <a id="ref-6"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior (bioRxiv 2022-09); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
7. <a id="ref-7"></a>Pereira, F., Lou, B., Pritchett, B., Ritter, S., Gershman, S. J., Kanwisher, N., et al. “Toward a universal decoder of linguistic meaning from brain activation.” *Nature Communications*, 2018, 9(1), 963. doi:[10.1038/s41467-018-03068-4](https://doi.org/10.1038/s41467-018-03068-4). Prior; cited by the target.
8. <a id="ref-8"></a>Tang, J., Huth, A. G. “Semantic language decoding across participants and stimulus modalities.” *Current Biology*, 2025, 35(5), 1023-1032.e6. doi:[10.1016/j.cub.2025.01.024](https://doi.org/10.1016/j.cub.2025.01.024). Later. [later] [wiki: pmc-11903136-cub](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-cub/article.md) [wiki: pmc-11903136-crosssemdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-crosssemdec/article.md) [wiki: pmc-pmc11903136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11903136/article.md)
9. <a id="ref-9"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *arXiv preprint*, 2025. arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-the-multimodal-mind-generalizable-brain-to-text-translation-via-multimodal-alignment-and-adaptive-routing) [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
10. <a id="ref-10"></a>Simanova, I., Hagoort, P., Oostenveld, R., van Gerven, M. A. J. “Modality-independent decoding of semantic information from the human brain.” *Cerebral Cortex*, 2014, 24(2), 426-434. doi:[10.1093/cercor/bhs324](https://doi.org/10.1093/cercor/bhs324). Prior (online 2012-10-12); cited by the target.
11. <a id="ref-11"></a>Dirani, J., Pylkkänen, L. “MEG evidence that modality-independent conceptual representations contain semantic and visual features.” *Journal of Neuroscience*, 2024, 44(27), e0326242024. doi:[10.1523/JNEUROSCI.0326-24.2024](https://doi.org/10.1523/JNEUROSCI.0326-24.2024). Concurrent; cited by the target. [concurrent]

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
- [`components/M03/semantic-decoder-training-across-stimulus-modalities.csv`](../../components/M03/semantic-decoder-training-across-stimulus-modalities.csv): M03 topic "semantic-decoder-training-across-stimulus-modalities", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
