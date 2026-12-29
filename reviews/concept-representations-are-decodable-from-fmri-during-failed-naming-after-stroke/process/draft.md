# Concept representations are decodable from fMRI during failed naming after stroke

Nicholas Riccardi, Chris Rorden, Julius Fridriksson, Leonardo Bonilha · Research Square · 2026 · [DOI](https://doi.org/10.21203/rs.3.rs-11776817/v1)

## Verdict

At publication and today, the advance over earlier work is a test of observed naming failure, with no matched benchmark for the whole-brain pairwise score of 0.598 against 0.50 chance on individual incorrect trials [[1]](#ref-1). Tang et al. had already decoded new stories from single-trial fMRI after stroke [[2]](#ref-2). Riccardi and colleagues could ask whether a picture that someone named on one visit still evoked a recognizable brain pattern on a visit when the name escaped them. The evidence supports discrimination of pictured concepts during failure. Whether the decoder can recover a word the speaker independently intended remains open.

## Against the field, component by component

### M12 Observed naming failure and the unit of evaluation

**Usual approach:** Of the two comparison studies, one scored decoded text against story content. Tang et al. tested three people after stroke [[2]](#ref-2). Riccardi et al. attach the score to an independently observed naming outcome [[2]](#ref-2), [[1]](#ref-1).

**State of the art:** In 2026, Swiderski et al. [concurrent] tested whether two neural patterns averaged across runs could be assigned to two pictured meanings more accurately than the reverse assignment. Riccardi et al. score a single pattern from an unsuccessful attempt against a target and a distractor [[3]](#ref-3), [[1]](#ref-1).

Swiderski’s 71.03% mean across six participants with aphasia measures joint assignments of pairs drawn from 57 nouns [[3]](#ref-3). A strong match for one noun can carry a weak match for the other in that joint score [[3]](#ref-3). Riccardi and colleagues refit the decoder for each of 38 comparisons per target. Each fit excludes the target and its current distractor from all training sources [[1]](#ref-1). The scores use different decision rules. Both leave open how often a listener would recover the intended word [[3]](#ref-3), [[1]](#ref-1).

The strongest evidence comes from the 15–31 pictures per person that elicited both outcomes (Fig. 3d) [[1]](#ref-1). Holding picture and session effects constant, language-network semantic accuracy rose by 0.063 on failures relative to successes (group p = 0.046, individually significant in 2/5) [[1]](#ref-1). The contrast exceeded that in visual cortex by 0.075 (p = 0.009) [[1]](#ref-1). The measured difference between regions gives a stronger localization argument than a significant effect in one region alone [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Earlier naming sessions | Participant data | – | standard |
| M02 Training-only supervision | Picture names mapped to word vectors | Stimulus labels | – | standard |
| M03 Training and adaptation | Participant fit with supplementary data | Cross-person transfer | – | standard |
| M04 Use-time action | Attempted naming aloud | Listening or imagery | – | standard |
| M05 Sensors | Sparse fMRI | Functional MRI | – | standard |
| M06 Processing and decoding | Ridge prediction of meaning vectors | Semantic readout | – | standard |
| M07 Lexicon and LM | Two reference meanings per test | Fixed alternatives | – | standard |
| M08 Output | Pairwise match score | Semantic similarity | Continuous text in the story task | standard |
| M09 Confirmation | Offline test | – | – | not applicable |
| M10 Correction | Offline test | – | – | not applicable |
| M11 Reference construction | Examiner scores and picture labels | Stimulus identity | Visual similarity control | standard |
| M12 Evaluation | Within-picture failure contrast | Content match (1) | Two-item assignment in covert feature generation | ahead |
| M13 Device and cost | Repeated scanner visits | Scanner acquisition | – | standard |

## Where the claims outrun the evidence

Longer retrieval attempts could keep picture-specific activity detectable when the scanner samples it. That explanation survives the same-picture comparison and the removal of a common error pattern. With one delayed volume per attempt and no response latencies, the experiment cannot distinguish prolonged search from a more informative semantic representation [[1]](#ref-1).

The language-network contrast for the visual feature model was +0.005 (p = 0.431) [[1]](#ref-1). Establishing semantic specificity requires a direct test of the difference between the two models’ outcome effects [[1]](#ref-1).

Omissions weaken the explanation that the decoder picked up a related word spoken aloud. Whole-brain accuracy reached 0.598, individually significant in 3/4 participants with at least five omissions [[1]](#ref-1). The picture still supplied the answer key even when the participant said nothing [[1]](#ref-1).

## What the field needs next

1. **M11** Let participants choose between two meanings for the same image and record their choice independently before scoring. Test whether predictions follow that choice on silent failures with new exemplars. Report accuracy per person.
2. **M12** Record response timing and sample activity repeatedly. Match search duration across outcomes, then test the outcome-by-model interaction within pictures. A persistent semantic advantage would weaken the duration account.

## Questions for the authors

- How large is the paired difference between semantic and visual outcome effects in each participant?
- Does the within-picture advantage survive when self-corrections are separated from immediately correct responses?

## Appendix: literature search

**Topic:** `clinical-fmri-semantics-during-naming-failure`

**Inclusion rule:** Human fMRI studies decoding concept identity or content in post-stroke aphasia during comprehension, imagination, feature generation or naming. Count duplicate versions once. Exclude diagnosis, severity prediction, generic language maps, acoustic speech recognition, reviews and healthy-only studies.

**Selection:** 8,995 folders scanned (7,388 unique studies), 8,381 slot-filled folders (6,960 unique studies), 5 pattern matches (5 unique studies), 0 full-text-only matches. One indexed study met the inclusion rule. One additional concurrent study came from the reference list.

**Evidence level:** Confirmed. Scoring against stimulus content or prompted imagery occurred in 1/1 eligible indexed comparator. The estimate describes that comparator alone.

**Full texts:** Riccardi et al. [[1]](#ref-1), Tang et al. (prior) [[2]](#ref-2) and Swiderski et al. [concurrent] [[3]](#ref-3).

**Known-item recall:** 1/1 indexed known item recovered (1.00).

## References

Numbered by first citation. BibTeX in the same order and keys: [concept-representations-are-decodable-from-fmri-during-failed-naming-after-stroke.bib](concept-representations-are-decodable-from-fmri-during-failed-naming-after-stroke.bib).

1. <a id="ref-1"></a>Riccardi, N., Rorden, C., Fridriksson, J., Bonilha, L. “Concept representations are decodable from fMRI during failed naming after stroke.” *Research Square*, 2026. doi:[10.21203/rs.3.rs-11776817/v1](https://doi.org/10.21203/rs.3.rs-11776817/v1).
2. <a id="ref-2"></a>Tang, J., Millanski, C., Chen, A., Wauters, L. D., Anders, J., Shamapant, S., et al. “Decoding concept representations in aphasia after stroke.” *bioRxiv*, 2026. doi:[10.64898/2026.04.07.717076](https://doi.org/10.64898/2026.04.07.717076).
3. <a id="ref-3"></a>Swiderski, A. M., Bohland, J. W., Johnson, J. P., Dickey, M. W., Wilson, S. M., Hula, W. D. “Concept-Level Semantic Representations Remain Decodable in Chronic Post-Stroke Aphasia.” *bioRxiv*, 2026. doi:[10.64898/2026.07.24.740313](https://doi.org/10.64898/2026.07.24.740313). [concurrent]
