# Few-Shot Cross-Subject Intracortical Speech Decoding Using the Shared Response Model
Ji-Hoon Heo, Jun-Young Kim, Seo-Hyun Lee, arXiv, 2026, https://arxiv.org/abs/2612.21595

## Verdict

At publication and today, the three comparisons in the Appendix use different measures or protocols, leaving no external rank for the reported 42.51% accuracy on seven words pooled across five speech modes [[1]](#ref-1). Training and adaptation are **standard** in the use of pooled data with labeled target adaptation. The strongest evidence for adding source trials to the classifier is a 1.46 percentage point mean gain over the calibration-only classifier using the same shared response model (SRM) projection<!--calc-->. The effect reverses for T17. The evidence establishes neither a saving in calibration trials nor a benefit specific to inner speech.

## Against the field, component by component

### M03 Training and adaptation

**Usual approach:** Participant-specific fitting is a common starting point, with 90 of 379 candidate studies mentioning a per-subject model. Heo et al. share a representation across participants while retaining a supervised projection for each new user.  
**State of the art:** By 2026, pooled intracortical speech decoding had been tested against training from scratch under several adaptation regimes. The closest comparison for the pooled task remains the calibration-only result of 41.05% (Table I) [[1]](#ref-1).

Kunz et al. [[2]](#ref-2) provide the closest prior comparison on the originating data. They optimized 500 ms windows separately by array and behavior under nested validation. Their behavior-specific accuracies do not establish how well participant-specific fitting would do on the pooled task with a fixed post-cue window.

Boccato et al. [[3]](#ref-3) compared input adaptation, fine-tuning and training from scratch on Kunz participants. That comparison addresses how much of a pooled decoder to retain for a new user, but phoneme error rates give no ranking on seven-way word accuracy. Heo et al. [concurrent] [[4]](#ref-4) tested SRM against PCA plus hyperalignment during podcast listening. Pairwise accuracy on listening ECoG answers a different question from word identification during speech production.

Table I supplies the decisive control. Holding the SRM projection and test trials fixed, adding source trials to classifier training raises accuracy from 41.05% to 42.51%, a gain of 1.46 points<!--calc-->. The 6.91-point gap between SRM and PCA plus hyperalignment at 35.60% compares two methods that both train the classifier on source and calibration trials<!--calc-->. It measures their relative performance under pooling.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted and inner speech | – | – | standard |
| M02 Training-only supervision | Word and mode labels | – | – | standard |
| M03 Training and adaptation | Condition means aligned across participants | Per-person model (90) | – | standard |
| M04 Use-time action | Cued word production or imagery | – | – | standard |
| M05 Sensors | Intracortical arrays | – | – | standard |
| M06 Processing and decoding | Trial mean, projection, Gaussian naive Bayes | Windowed neural features | – | standard |
| M07 Lexicon and LM | Seven fixed alternatives | – | – | standard |
| M08 Output | One word per trial | – | – | standard |
| M09 Confirmation | No confirmation task | – | – | not applicable |
| M10 Correction | No correction task | – | – | not applicable |
| M11 Reference construction | Prompted word | – | – | standard |
| M12 Evaluation | Target folds nested within held-out participants | Held-out trial evaluation | – | standard |
| M13 Device and cost | Offline analysis | – | – | not reported |

## Where the claims outrun the evidence

For T17, adding source trials lowers accuracy from 34.57% to 33.29% (Table I). The reported spread across folds of participant averages does not quantify how often a new user would lose accuracy. The authors rightly call the gain preliminary (Sec. 4B).

Even the calibration-only classifier uses a projection fitted with target labels against a source-defined representation (Sec. 2A). Both conditions require 140 labeled target trials. Neither establishes how many trials a user could forgo at a fixed accuracy. Pooling attempted vocalized, mimed and three inner modes also leaves the direction of the effect in each inner mode unresolved (Sec. 3A).

## What the field needs next

- **M03** — Vary labeled trials per word and mode, refit each projection at every budget, and compare pooled SRM with target-only training on identical test trials. Report trials needed to reach a common accuracy.
- **M03** — Repeat the paired classifier comparison separately for each speech mode and participant. Report how often the effect reverses across new users, with uncertainty estimated across participants.

## Questions for the authors

Was above-chance array eligibility (Sec. 3A) determined independently of every test fold? Which modes account for T17’s decline?

## Appendix: literature search

**Topic** — cross-subject-pooled-training

**Inclusion rule** — Neural and biosignal speech or language decoder studies identified by searches for pooling or transfer across participants. Study versions were deduplicated.

**Field tally** — 1,526 slot-filled unique studies, 370 pattern matches, 379 distinct candidates including full-text searches.

**Overlapping design markers** — Among 379 candidates, 90 mentioned a per-subject model, 75 leave-one-subject-out evaluation and 34 a subject-specific layer. These counts describe the broad search population. They do not estimate the prevalence of designs in matched implant experiments.

**Papers compared**

- Target — Heo, Kim and Lee, *Few-Shot Cross-Subject Intracortical Speech Decoding Using the Shared Response Model* [[1]](#ref-1).
- Prior — Kunz et al., intracortical inner speech and behavior-specific word decoding [[2]](#ref-2).
- Prior — Boccato et al., pooled speech decoding and adaptation to Kunz participants [[3]](#ref-3).
- [concurrent] — Heo et al., cross-subject SRM decoding during podcast listening [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [few-shot-cross-subject-intracortical-speech-decoding-using-the-shared-response-model.bib](few-shot-cross-subject-intracortical-speech-decoding-using-the-shared-response-model.bib).

1. <a id="ref-1"></a>Heo, J., Kim, J., Lee, S. “Few-Shot Cross-Subject Intracortical Speech Decoding Using the Shared Response Model.” *arXiv*, 2026. arXiv:[2612.21595](https://arxiv.org/abs/2612.21595).
2. <a id="ref-2"></a>Kunz, E. M., Krasa, B. A., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658–4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses)
3. <a id="ref-3"></a>Boccato, T., Olak, M., Ferrante, M. “Cross-subject decoding of human neural data for speech Brain Computer Interfaces.” *bioRxiv, version 1*, 2026. doi:[10.64898/2026.02.27.708564](https://doi.org/10.64898/2026.02.27.708564).
4. <a id="ref-4"></a>Heo, J., Wisniewska, A., Lee, S., Lee, S. “Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning.” *arXiv*, 2026. arXiv:[2607.19394](https://arxiv.org/abs/2607.19394). [concurrent]
