# Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study

Park, Kwon, Lee, Meng, Chung. eNeuro 13(4):ENEURO.0254-25.2026, 2026. [doi:10.1523/ENEURO.0254-25.2026](https://doi.org/10.1523/ENEURO.0254-25.2026)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of 34 words, once each | Cued words, repeated |  | ● Standard (34 trials per subject (authors, Discussion).) |
| M02 Teacher signal | None | None |  | – Not applicable (No training-only signal.) |
| M03 Train / calibrate | Channels pooled across the 10 left or 9 right subjects per area | Per participant, held-out trials or words | 5 of 5 | ▼ Behind (Folds mix channel-trials of the same word.) |
| M04 Use-time act | Overt reading; 0-500 ms, word on screen | Cue on screen during decoding |  | ● Standard (Cue-evoked window [@rybar2024cue].) |
| M05 Sensing | Clinical subdural grids and strips | Clinical ECoG or sEEG |  | ● Standard (EBA overlap conceded.) |
| M06 Decoding | High-gamma windows; linear SVM; cross-temporal regression | Linear classifiers on high-gamma |  | ● Standard (Regression pairing unclear.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed two-class output.) |
| M08 Output | Body-part vs non-body-part | Semantic category while cue present | 4 of 5 | ● Standard (Animacy decoded before naming earlier [@rogers2021animacy].) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | Labels from the word list | Labels from the stimulus list |  | ● Standard (Concreteness differs (d 1.32).) |
| M12 Evaluation | Fivefold CV; permutation with FDR as stated | Cross-validation with a chance test |  | ● Standard (Released code differs from the stated test.) |
| M13 Hardware & limits | Offline, clinical recordings | Offline analysis |  | – Not applicable (No device claim.) |

</details>

## Verdict

There is no matched benchmark: the headline peak accuracy of 0.682 for body-part versus non-body-part words (left dorsolateral prefrontal cortex, 50 ms) [[1]](#ref-1) lies in the range of the nearest earlier short-window intracranial binary result, about 0.7 for animate versus inanimate items at 200 ms in per-patient ECoG decoding [[2]](#ref-2), and no later study reports a matched number (Appendix). The output (M08) is standard: 4 of 5 earlier intracranial semantic decoders also decode while the item is in view, and animacy was already traced over time in ECoG before naming [[3]](#ref-3). The training unit (M03) is behind: all 5 classified earlier decoders hold out trials or words within each participant; this paper pools channels across the 10 left- or 9 right-hemisphere subjects<!--calc-->. The strongest overreach is "intention-level" representations before articulation (Discussion): the window is the first 500 ms of a word shown for 3 s, cue-evoked reading, which inflates semantic decoding [[4]](#ref-4); the left-hemisphere prediction claim (peak R2 0.39) rests on code that pairs regression samples by list position.

## Against the field, component by component

### M08 Output: semantic category in the prespeech window

**Usual approach:** decoding while the cue is present: 4 of 5 classified earlier intracranial semantic decoders work during picture naming [[3]](#ref-3) [[5]](#ref-5) [[2]](#ref-2) or silent judgment of a displayed word [[6]](#ref-6); one decodes before self-initiated words in conversation [[7]](#ref-7) (Appendix). The paper's window lies inside the 3 s the word is on screen.

**State of the art:** no matched result. The nearest short-window figure is about 0.7 at 200 ms for animacy in per-patient ECoG with stimuli held out (first public 2025) [[2]](#ref-2); 73.1% (2022) for abstract versus concrete words uses a 0-1500 ms window and a silent judgment [[6]](#ref-6). The paper's 0.682 is a peak over 10 windows and many areas<!--calc-->, in the same range.

The paper compares itself with no intracranial semantic decoder. Yet animacy was decoded in 50-ms ECoG windows from about 200 ms after picture onset, well before naming [[3]](#ref-3), and scalp EEG had used stimulus-locked 100-500 ms epochs before overt naming to classify response categories [[8]](#ref-8). The addition is coverage (686 left, 630 right electrodes) and a map of decoding peaks, not a better decoder. The authors set 68% against 50-60% in scalp EEG and MEG studies (Discussion), but scalp EEG under the same cue-present condition reaches up to 71.3% [[4]](#ref-4). Verdict: standard.

### M03 Training: pooling channels across participants

**Usual approach:** all 5 classified earlier intracranial semantic decoders hold out trials or words within each participant [[6]](#ref-6) [[3]](#ref-3) [[5]](#ref-5) [[2]](#ref-2) [[7]](#ref-7) (Appendix); the paper aggregates channels per Brodmann area across subjects (Methods).

**State of the art:** no earlier semantic decoder pools across subjects (Appendix), so there is no matched number; per-participant decoders reach about 0.7 in short windows (2025) [[2]](#ref-2).

The text says channels were "concatenated" (Fig. 4); the script the paper names for decoding (Extended Data 1) stacks every held-out trial of every selected channel as a separate sample and draws folds over these channel-trials (lines 171-189). A word read by one subject is seen through neighbouring channels in training and test folds, so folds are not independent; with 30% of 34 trials per channel, about 10<!--calc-->, sample size comes from channels, not words. Channels are keyed by area and channel number without the subject (lines 98, 119), so same-numbered channels of different subjects merge. Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of 34 words, once each | Cued words, repeated | – | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | Channels pooled across the 10 left or 9 right subjects per area | Per participant, held-out trials or words (5) | – | behind |
| M04 Use-time action | Overt reading; 0-500 ms, word on screen | Cue on screen during decoding | – | standard |
| M05 Sensors | Clinical subdural grids and strips | Clinical ECoG or sEEG | – | standard |
| M06 Processing and decoding | High-gamma windows; linear SVM; cross-temporal regression | Linear classifiers on high-gamma | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Body-part vs non-body-part | Semantic category while cue present (4) | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Labels from the word list | Labels from the stimulus list | – | standard |
| M12 Evaluation | Fivefold CV; permutation with FDR as stated | Cross-validation with a chance test | – | standard |
| M13 Device and cost | Offline, clinical recordings | Offline analysis | – | not applicable |

## Where the claims outrun the evidence

- **Intention versus reading.** The window is the first 500 ms of a word displayed for 3 s; mean speech onset is 881 ms (Results). Semantic categories were decodable during cue presentation (up to 71.3%) but not during the mental task [[4]](#ref-4)
- **Category versus concreteness.** The authors concede that body-part words were more concrete (Cohen's d 1.32, Extended Data Fig. 2-3) and that some electrodes overlap the extrastriate body area (Discussion).
- **Interregional prediction (Fig. 7, Fig. 8).** In the released left-hemisphere script, R2 is in-sample, the null fits and scores on different label shuffles, and source and target samples are paired by list position after pooling each area's channel-trials (lines 410, 576-581), so a pair shares neither subject nor trial. This undoes the claim that left dlPFC predicts supramarginal responses (peak R2 0.39). No right-hemisphere script is released; if it follows the left one, the temporal pole to angular gyrus link (0.71) falls with it.
- **Significance of the peaks (Fig. 4).** The text states 2,000 label-shuffle permutations with FDR across windows within each area; the released script draws the peak p value from simulated normal values around the peak accuracy and corrects across areas on peaks only (lines 368-372).

## What the field needs next

- **M04:** decode after the word is removed, or before self-initiated words [[7]](#ref-7).
- **M03:** per-participant decoding with words held out, before any pooling.
- **M11:** categories matched for concreteness and visual body content.

## Questions for the authors

- Does accuracy survive folds that hold out whole words rather than channel-trials?
- How are regression trials paired across subjects, and how does position pairing yield R2 up to 0.71?
- What is each subject's accuracy in left dorsolateral prefrontal cortex at 50 ms?

## Appendix: literature search

**M08 intracranial-semantic-category-decoding.** Inclusion rule: decoders that output the semantic category, class or feature vector of single words or objects from human intracranial recordings (ECoG, sEEG, depth or microelectrode arrays), any task; encoding models, activation contrasts without a decoder, phonetic or word-identity classifiers, non-human recordings, reviews and datasets excluded; versions merged by title; first-public dates from the earliest version, preprints included. Counts: slot-filled 3,268 unique studies (output slot, all topics); pattern match 17 unique studies on the structured records plus 543 further records on main-text keyword matches; 564 candidate records screened, each with an include or exclude decision, plus 3 known earlier studies without source text in the collection (Chan et al. 2011, doi:10.1523/JNEUROSCI.3122-11.2011; Wang et al. 2011, doi:10.1109/IEMBS.2011.6091553; Rupp et al. 2017, doi:10.1016/j.neuroimage.2016.12.074). Prior population (before 2025-10): 8 unique studies, 5 classified [[3]](#ref-3) [[6]](#ref-6) [[5]](#ref-5) [[2]](#ref-2) [[7]](#ref-7) (three of them analyse one picture-naming dataset) and 3 unclassified (no source text); [concurrent] 2 (an sEEG/EEG semantic-unit decoder, 2026-01, and a cross-subject ECoG semantic decoder with held-out subjects, 2026-07); [later] 0. Design labels (confirmed, 5 classified, 3 unclassified): cue present 4, no cue 1. State of the art: no matched result; nearest short-window figure about 0.7 [[2]](#ref-2). Known-item recall 1.0 (5 of 5). Read at the deciding passage: [[3]](#ref-3) [[6]](#ref-6) [[5]](#ref-5) [[2]](#ref-2) [[7]](#ref-7); scalp EEG, outside this population: [[8]](#ref-8) [[4]](#ref-4).

**M03 intracranial-semantic-decoder-training-unit.** Inclusion rule: same population, counts and include or exclude decisions as the M08 topic above; design compared is whether the decoder is trained and tested within each participant with held-out trials or words, or pools samples across participants. Counts: slot-filled 3,268 and pattern match 17 unique studies, as above. Design labels (confirmed, 5 classified, 3 unclassified): within each participant 5, pooled across participants 0. Behind rule: 4 earlier works read that hold out trials or words within one participant [[6]](#ref-6) [[3]](#ref-3) [[2]](#ref-2) [[7]](#ref-7); best comparable about 0.7 [[2]](#ref-2). Recall sample: 30 random main-text keyword matches, none an intracranial semantic decoder. Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Park, Y. J., Kwon, J., Lee, G., Meng, K., Chung, C. K. “Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study.” *eNeuro*, 2026, 13(4), ENEURO.0254-25.2026. doi:[10.1523/ENEURO.0254-25.2026](https://doi.org/10.1523/ENEURO.0254-25.2026). Target. Prepublished 9 April 2026; received 1 July 2025, revised 18 March 2026. [wiki: doi-10.1523-eneuro.0254-25.2026](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1523-eneuro.0254-25.2026/article.md) [wiki: pmc-13116012-presem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13116012-presem/article.md) [wiki: pmc-13116012-semcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13116012-semcat/article.md)
2. <a id="ref-2"></a>Frisby, S. L., Halai, A. D., Cox, C. R., Clarke, A., Shimotake, A., Kikuchi, T., et al. “All spectral frequencies of neural activity reveal semantic representation in the human anterior ventral temporal cortex.” *Imaging Neuroscience*, 2026, 4, IMAG.a.1201. doi:[10.1162/IMAG.a.1201](https://doi.org/10.1162/IMAG.a.1201). Prior; first public as bioRxiv preprint doi:10.1101/2025.04.17.649404, posted 21 April 2025; journal version 17 April 2026. [wiki: doi-10.1162-imag.a.1201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1162-imag.a.1201/article.md) [wiki: pmc-13094022-animacyatl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13094022-animacyatl/article.md)
3. <a id="ref-3"></a>Rogers, T. T., Cox, C. R., Lu, Q., Shimotake, A., Kikuchi, T., Kunieda, T., et al. “Evidence for a deep, distributed and dynamic code for animacy in human ventral anterior temporal cortex.” *eLife*, 2021, 10, e66276. doi:[10.7554/eLife.66276](https://doi.org/10.7554/eLife.66276). Prior. [wiki: pmc-8550752-animacycode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8550752-animacycode/article.md)
4. <a id="ref-4"></a>Rybář, M., Poli, R., Daly, I. “Using data from cue presentations results in grossly overestimating semantic BCI performance.” *Scientific Reports*, 2024, 14, 28003. doi:[10.1038/s41598-024-79309-y](https://doi.org/10.1038/s41598-024-79309-y). Prior. [wiki: doi-10.1038-s41598-024-79309-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-79309-y/article.md) [wiki: pmc-11564751-cue-inflation](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-cue-inflation/article.md) [wiki: pmc-11564751-semover](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-semover/article.md)
5. <a id="ref-5"></a>Cox, C. R., Rogers, T. T., Shimotake, A., Kikuchi, T., Kunieda, T., Miyamoto, S., et al. “Representational similarity learning reveals a graded multidimensional semantic space in the human anterior temporal cortex.” *Imaging Neuroscience*, 2024, 2, imag-2-00093. doi:[10.1162/imag_a_00093](https://doi.org/10.1162/imag_a_00093). Prior. [wiki: pmc-12224414-semspace](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12224414-semspace/article.md)
6. <a id="ref-6"></a>Nagata, K., Kunii, N., Shimada, S., Fujitani, S., Takasago, M., Saito, N. “Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics.” *Cerebral Cortex*, 2022, 32(24), 5544-5554. doi:[10.1093/cercor/bhac034](https://doi.org/10.1093/cercor/bhac034). Prior; published online 15 February 2022. [wiki: doi-10.1093-cercor-bhac034](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-cercor-bhac034/article.md) [wiki: pmc-9753048-abstract](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-abstract/article.md) [wiki: pmc-9753048-intracranial-semantic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-intracranial-semantic/article.md) [wiki: pmc-9753048-semantics](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-semantics/article.md)
7. <a id="ref-7"></a>Pescatore, C. R. C., Zhang, H., Hadjinicolaou, A. E., Paulk, A. C., Rolston, J. D., Richardson, R. M., et al. “Decoding semantics from natural speech using human intracranial EEG.” *bioRxiv*, 2025. doi:[10.1101/2025.02.10.637051](https://doi.org/10.1101/2025.02.10.637051). Prior; bioRxiv preprint posted 11 February 2025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-semantics-from-natural-speech-using-human-intracranial-eeg) [wiki: pmc-11844374-semieeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11844374-semieeg/article.md)
8. <a id="ref-8"></a>Wilmskoetter, J., Roth, R., McDowell, K., Munsell, B., Fontenot, S., Andrews, K., et al. “Semantic Categorization of Naming Responses Based on Prearticulatory Electrical Brain Activity.” *Journal of Clinical Neurophysiology*, 2023, 40(7), 608-615. doi:[10.1097/WNP.0000000000000933](https://doi.org/10.1097/WNP.0000000000000933). Prior; published online 2 March 2022. [wiki: pmc-10628367-semcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10628367-semcat/article.md)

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
- [`components/M03/intracranial-semantic-decoder-training-unit.csv`](../../components/M03/intracranial-semantic-decoder-training-unit.csv): M03 topic "intracranial-semantic-decoder-training-unit", every candidate paper with its decision (3268 slot-filled, 17 pattern match, usual design in 4, 4 read in full)
- [`components/M08/intracranial-semantic-category-decoding.csv`](../../components/M08/intracranial-semantic-category-decoding.csv): M08 topic "intracranial-semantic-category-decoding", every candidate paper with its decision (3268 slot-filled, 17 pattern match, usual design in 3, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
