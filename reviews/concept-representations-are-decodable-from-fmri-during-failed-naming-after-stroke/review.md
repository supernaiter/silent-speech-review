# Concept representations are decodable from fMRI during failed naming after stroke

Nicholas Riccardi, Chris Rorden, Julius Fridriksson, Leonardo Bonilha · Research Square · 2026 · [DOI](https://doi.org/10.21203/rs.3.rs-11776817/v1)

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
