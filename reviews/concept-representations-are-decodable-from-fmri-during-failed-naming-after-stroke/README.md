# Concept representations are decodable from fMRI during failed naming after stroke

Nicholas Riccardi, Chris Rorden, Julius Fridriksson, Leonardo Bonilha · Research Square · 2026 · [DOI](https://doi.org/10.21203/rs.3.rs-11776817/v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Earlier naming sessions | – |  | ● Standard (Training sessions define the calibration condition.) |
| M02 Teacher signal | Picture names mapped to word vectors | – |  | ● Standard (The picture supplies a known label.) |
| M03 Train / calibrate | Participant fit with supplementary data | – |  | ● Standard (Training excludes both test concepts.) |
| M04 Use-time act | Attempted naming aloud | Story listening |  | ● Standard (Overt behavior permits independent scoring.) |
| M05 Sensing | Sparse fMRI | fMRI in both comparators |  | ● Standard (One delayed sample limits timing claims.) |
| M06 Decoding | Ridge prediction of meaning vectors | Stimulus-based semantic decoding |  | ● Standard (The change is in how the readout is tested.) |
| M07 Runtime aids | Two reference meanings per test | – |  | ● Standard (The alternatives constrain interpretation.) |
| M08 Output | Pairwise match score | Decoded text for stories |  | ● Standard (A correct pair does not recover a word.) |
| M09 Confirmation | Offline test | – |  | – Not applicable (No user-facing confirmation stage.) |
| M10 Correction | Offline test | – |  | – Not applicable (No interactive correction stage.) |
| M11 Eval reference | Examiner scores and picture labels | Cue content in the story task |  | ● Standard (Outcome and stimulus have separate labels.) |
| M12 Evaluation | Within-picture failure contrast | Story content in Tang et al. | 1 of 1 | ▲ Ahead (Ahead of Tang on linking a score to an observed naming error. The accuracy scales differ.) |
| M13 Hardware & limits | Repeated scanner visits | – |  | ● Standard (The recordings support an offline comparison.) |

</details>

## Verdict

At publication and today, neither comparison study supplies a matched benchmark for the whole-brain pairwise score of 0.598 against 0.50 chance on individual naming errors [[1]](#ref-1). Tang et al. had already decoded the content of new stories from single-trial fMRI after stroke [[2]](#ref-2). Riccardi and colleagues took the evaluation a step further. When someone named a picture on one visit and failed on another, could a decoder still distinguish its meaning? The evidence supports discrimination of pictured concepts during failure. Whether the decoder can recover a word the speaker independently intended remains open.

## Against the field, component by component

### M12 Observed naming failure and the unit of evaluation

**Usual approach:** Both comparison studies scored a match to known content. In the earlier one, Tang et al. compared decoded text with a story heard by three participants with post-stroke aphasia [[2]](#ref-2). Riccardi et al. add a behavioral reference for each trial. Trained examiners scored the spoken responses and counted self-corrections as successes [[1]](#ref-1).

**State of the art:** In July 2026, Swiderski et al. [concurrent] tested whether two neural patterns averaged across runs could be assigned to two pictured meanings more accurately than the reverse assignment [[3]](#ref-3). Riccardi et al. score a single pattern from an unsuccessful attempt against a target and a distractor [[3]](#ref-3), [[1]](#ref-1).

Swiderski’s 71.03% mean across six participants with aphasia measures joint assignments of pairs drawn from 57 nouns [[3]](#ref-3). A strong match for one noun can carry a weak match for the other in that joint score [[3]](#ref-3). Riccardi and colleagues refit the decoder for each of 38 comparisons per target [[1]](#ref-1). Each fit excludes the target and its current distractor from all training sources [[1]](#ref-1). The scores use different decision rules. Both leave open how often a listener would recover the intended word [[3]](#ref-3), [[1]](#ref-1).

The strongest evidence comes from the 15–31 pictures per person that elicited both outcomes (Fig. 3d) [[1]](#ref-1). Holding picture and session effects constant, language-network semantic accuracy rose by 0.063 on failures relative to successes (group p = 0.046, individually significant in 2/5) [[1]](#ref-1). The contrast exceeded that in visual cortex by 0.075 (p = 0.009) [[1]](#ref-1). The measured difference between regions gives a stronger localization argument than a significant effect in one region alone [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Earlier naming sessions | – | – | standard |
| M02 Training-only supervision | Picture names mapped to word vectors | – | – | standard |
| M03 Training and adaptation | Participant fit with supplementary data | – | – | standard |
| M04 Use-time action | Attempted naming aloud | Story listening | – | standard |
| M05 Sensors | Sparse fMRI | fMRI in both comparators | – | standard |
| M06 Processing and decoding | Ridge prediction of meaning vectors | Stimulus-based semantic decoding | – | standard |
| M07 Lexicon and LM | Two reference meanings per test | – | – | standard |
| M08 Output | Pairwise match score | Decoded text for stories | – | standard |
| M09 Confirmation | Offline test | – | – | not applicable |
| M10 Correction | Offline test | – | – | not applicable |
| M11 Reference construction | Examiner scores and picture labels | Cue content in the story task | Image similarity control in feature generation | standard |
| M12 Evaluation | Within-picture failure contrast | Story content in Tang et al. (1) | Joint assignment in Swiderski et al. | ahead |
| M13 Device and cost | Repeated scanner visits | – | – | standard |

## Where the claims outrun the evidence

The authors identify a timing problem that survives the same-picture comparison. A longer retrieval attempt could keep activity detectable when the scanner samples it. With a single delayed volume and no response latencies, the study cannot distinguish prolonged search from a richer representation [[1]](#ref-1).

The language-network contrast for the visual feature model was +0.005 (p = 0.431) [[1]](#ref-1). Establishing semantic specificity requires a direct test of the difference between the two models’ outcome effects [[1]](#ref-1).

The clearest test of a spoken-word explanation comes from omissions, when no overt response was recorded. In this subset, single-volume whole-brain accuracy also averaged 0.598 and exceeded chance individually in 3 of the 4 participants with at least five omissions [[1]](#ref-1). The picture still supplied the answer key even when the participant said nothing [[1]](#ref-1).

## What the field needs next

1. **M11** Let participants choose between two meanings for the same image and record their choice independently before scoring. Test whether predictions follow that choice on silent failures with new exemplars. Report accuracy per person.
2. **M12** Record response timing and sample activity repeatedly. Match search duration across outcomes, then test the outcome-by-model interaction within pictures. A persistent semantic advantage would weaken the duration account.

## Questions for the authors

- How large is the paired difference between semantic and visual outcome effects in each participant?
- Does the within-picture advantage survive when self-corrections are separated from immediately correct responses?

## Appendix: literature search

The topic was `clinical-fmri-semantics-during-naming-failure`.

**Inclusion rule**

Include human fMRI studies decoding concept identity or content in post-stroke aphasia during comprehension, imagination, feature generation or naming. Count duplicate versions once. Exclude diagnosis, severity prediction, generic language maps, acoustic speech recognition, reviews and healthy-only studies.

**Selection**

The search covered 8,995 folders (7,388 unique studies), including 8,381 slot-filled folders (6,960 unique studies) and 5 pattern matches (5 unique studies). One indexed study met the inclusion rule. One additional concurrent study came from the reference list.

**Confirmed comparisons**

Scoring against stimulus content or prompted imagery occurred in 1/1 eligible indexed comparator. The estimate describes that comparator alone.

**Full texts and posting dates**

Riccardi et al. (22 December 2026) [[1]](#ref-1), Tang et al. (8 April 2026, prior) [[2]](#ref-2) and Swiderski et al. (25 July 2026) [concurrent] [[3]](#ref-3).

Known-item recall was 1/1 (1.00).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Riccardi, N., Rorden, C., Fridriksson, J., Bonilha, L. “Concept representations are decodable from fMRI during failed naming after stroke.” *Research Square*, 2026. doi:[10.21203/rs.3.rs-11776817/v1](https://doi.org/10.21203/rs.3.rs-11776817/v1).
2. <a id="ref-2"></a>Tang, J., Millanski, C., Chen, A., Wauters, L. D., Anders, J., Shamapant, S., et al. “Decoding concept representations in aphasia after stroke.” *bioRxiv*, 2026. doi:[10.64898/2026.04.07.717076](https://doi.org/10.64898/2026.04.07.717076).
3. <a id="ref-3"></a>Swiderski, A. M., Bohland, J. W., Johnson, J. P., Dickey, M. W., Wilson, S. M., Hula, W. D. “Concept-Level Semantic Representations Remain Decodable in Chronic Post-Stroke Aphasia.” *bioRxiv*, 2026. doi:[10.64898/2026.07.24.740313](https://doi.org/10.64898/2026.07.24.740313). [concurrent]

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
- [`components/M12/clinical-fmri-semantics-during-naming-failure.csv`](../../components/M12/clinical-fmri-semantics-during-naming-failure.csv): M12 topic "clinical-fmri-semantics-during-naming-failure", every candidate paper with its decision (6960 slot-filled, 5 pattern match, usual design in 1, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [Adapting Pretrained ASR Models for Brain-to-Text Decoding](../adapting-pretrained-asr-models-for-brain-to-text-decoding/) (2026). Reusing the neural signal to rank sentences reduces word error even with an ensemble. A shuffled-trial control would show how much of that gain requires the correct recording.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
