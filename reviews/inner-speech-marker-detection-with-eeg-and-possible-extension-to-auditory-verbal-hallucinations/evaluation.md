Evaluator: a language model separate from the writer

# Evaluation: Inner-speech marker detection with EEG (hal-5371232-ismeeg)

Sources checked: the poster PDF (wiki `papers/hal-5371232-ismeeg/source/paper.pdf`, page 2 rendered at 300 dpi; every panel inspected: Chisco accuracy-by-session, Chisco CSP topographies, pilot bar chart, covariance projection, UMAP insets), `text.txt`; Chisco (`doi-10.1038-s41597-024-04114-1`, Technical Validation and Table 2); Alsaleh 2019 Table 4.1 and Sec. 4.3.1; Rezazadeh Sereshkeh 2018 Ch. 3; Singh and Gumaste 2019 Table 2 and 2020 abstract; Ko et al. 2024 Sec. II; Ko et al. 2025 Table I and Sec. II; both audits; notes.json; slots, verdict and row JSON. Crossref/PubMed/arXiv API for every DOI and arXiv id and for the extra comparators below.

Confirmed correct: Chisco blink rates (9.09/6.55, 15.99/10.91, 10.24/7.52 per minute, Table 2); Chisco timing (read 0–5 s, recall 5–8.3 s, rest 8.3–10.1 s in the poster diagram; 1.8 s inter-trial interval in Chisco); Alsaleh SVM 62.06% at 1 s (relaxation table; RF 63.14% vs relaxation, 67.15% vs visual attention); Sereshkeh 75.7% ± 9.6, chance 57.8%, 20 runs of 10-fold CV, pseudorandom order, 75.9% online; Ko 2025 0.817 ± 0.057 subject-dependent, arXiv v1 11 Nov 2025 (one week before the HAL deposit, so [concurrent] is right); Ko 2024 first public 15 Dec 2024 (prior, 11 months before); pilot bars about 0.64 → 0.75 (inner speech vs relaxation); the 12-point gap and the ~0.58 binomial bound for 120 trials. All DOIs and arXiv ids match their titles, authors and years; the Alsaleh and Sereshkeh repository links resolve to the right theses. Body before the Appendix is 6,979 characters including the table (5,158 without), within limits; no banned or pipeline wording before the Appendix; `short` has no slot codes.

## Findings

**1. Major. Standing: stronger earlier speech-versus-rest figures are left out of the comparison.**
Text: "the closest earlier design ... reached 62.06% on other recordings [3], the best earlier per-participant figure on 10 s trials was 75.7% [4]" (Verdict; `standing.prior_best`); `short`: "beside earlier 62% and 75.7%".
Evidence: the review's own population holds higher prior figures on the same binary task (imagined speech vs rest, per participant, random folds): Singh and Gumaste 2019, Table 2, "Long words 0.858", vowels 0.8033, short words 0.794 (tangent-space covariance, rest = the 2 s at trial end); Singh and Gumaste 2020, "80% between rest and imagined state"; Ko et al. 2024, EEGNet 0.7080. Outside the population: DaSalla et al. 2009, Neural Networks 22:1334–1339, doi:10.1016/j.neunet.2009.05.008 (PubMed abstract): CSP with an SVM, imagined vowels /a/, /u/ against a "no action state as control", 3 participants, "Overall classification accuracies ranged from 68% to 78%". "No shared measure" is still the right label (no shared recordings or folds), but as written the reader is told 65% sits between the earlier figures when most earlier speech-vs-rest figures are higher.
Fix: in `standing.prior_best`, Verdict and `short`, give the range of earlier figures with conditions, e.g. "earlier per-participant speech-versus-rest figures range from 62.06% (filter-bank CSP, 1 s windows [3]) to 0.858 (covariance tangent space, 2 s rest at trial end [6]), with CSP-SVM at 68–78% on vowels versus no action in 2009 [DaSalla]"; `short`: "below most earlier figures (62–86%)". Add DaSalla 2009 to the M06/M12 population (it changes the counts; see 7).

**2. Major. M06: the stated reason for `standard` is contradicted by the poster, and the verdict rule is not worked through.**
Text: "No ablation isolates recentering. Verdict: standard."
Evidence: the pilot bar chart is exactly that ablation: "Raw" versus "Recentered" for all three contrasts and all 7 participants (inner speech vs relaxation ≈0.64 → 0.75, inner speech vs motor imagery ≈0.70 → 0.78, motor imagery vs relaxation ≈0.64 → 0.70), with the covariance projection before and after. The review's own Appendix says covariance recentering is in 0 of 6 priors, which is rule (a) for `ahead` by design; SKILL.md says `ahead` is not withheld for a missing ablation. The defensible route to `standard` is a wider boundary: Riemannian recentering of covariance matrices is established in EEG BCI (Zanini et al. 2018, IEEE TBME, doi:10.1109/TBME.2017.2742541; the target's own FBCSP lineage).
Fix: delete "No ablation isolates recentering." Either (a) give `ahead` by design (0 of 6, deciding priors read) and keep the fold/recentering-set concern as the separate M12 finding, or (b) keep `standard` and say why: "Covariance recentering is established in EEG BCI [Zanini 2018]; here it lifts every contrast in the poster's raw-versus-recentered panels, but with recentering sets unstated the gain cannot be credited to the decoder (M12)." Make the slots note match.

**3. Major. M12: "block design, class and time confounded" is not supported by the poster's own covariance projection.**
Text: "In a block design class and time are confounded, so shuffled folds reward drift, and recentering over 'consecutive sets of epochs' either removes class information (sets inside a block) or uses test epochs (sets across the split)." Also Verdict: "a block design does not separate task from time."
Evidence: in the projection panel ("Raw", coloured by task), inner speech, motor imagery and relaxation epochs are spread along the whole drift trajectory (about 500–3,000 s), with only short same-class runs; each pilot trial is cue (0–3 s), task (3–13 s), rest (13–16 s). So class is not aligned with the slow drift; the realistic risks are short-range adjacency of same-class epochs within short blocks under shuffled folds, and transductive recentering. Recentering on unlabeled test epochs is unsupervised adaptation, not label leakage by itself; it inflates scores only if the sets also carry class structure.
Fix: "The poster's projection shows the three tasks interleaved along the drift, so slow drift alone does not separate the classes; but same-class epochs come in short blocks, folds are not stated, and recentering sets of 'consecutive epochs' may follow block boundaries, which would let block identity leak into the features. The reproduction claim therefore rests on choices the poster omits." Change the Verdict sentence likewise and word it as an inference.

**4. Major. Wrong pilot minimum.**
Text: "the lowest raw pilot value, about 0.52, falls below it<!--calc-->".
Evidence: pilot bar chart, Raw: subject 05 is about 0.43 for motor imagery vs relaxation and about 0.49 for inner speech vs motor imagery, both below 0.5 itself; 0.52 is the lowest raw value only within inner speech vs relaxation (subject 06). After recentering, subject 03 (motor imagery vs relaxation, about 0.56) and subject 05 (inner speech vs motor imagery, about 0.585) are still at or below the ~0.58 bound; subject 03 drops with recentering (about 0.64 → 0.56).
Fix: "the lowest raw pilot values, about 0.43 and 0.49, are below 0.5, and after recentering two participant-contrast pairs (about 0.56 and 0.58) remain at or under the bound". Keep the 0.52 only if the sentence is restricted to inner speech vs relaxation.

**5. Major. State-of-the-art table cells are not on the same task and condition.**
Text: M06 cell "0.817 accuracy, imagined speech vs idle, per participant [5] [concurrent]"; M12 cell "Pseudorandom 10 s speech and rest trials, 20 runs of 10-fold CV, 75.7% [4]".
Evidence: the review says itself that no recordings or folds are shared ("this places the result without ranking it"). Ko 2025 uses its group's dataset with 500 ms windows shifted by 50 ms (Sec. II), and the predecessor Ko 2024 splits overlapping windows 80/20 at random with unequal classes (Table I: 53,293 speech vs 25,580 idle training windows); accuracy there is neither balanced nor free of window overlap across the split. The M12 cell describes a design, not a result on the target's condition. Rule 4: "state-of-the-art cells only for the same task and condition, else '–'".
Fix: set both cells to "–" and keep the comparisons in the prose, adding for Ko: "500 ms overlapping windows, unequal classes, a different dataset".

**6. Minor. Ocular argument: supported for Chisco, overstated in scope, and missing the display difference.**
Text: "the top-weighted patterns are frontopolar" (Verdict, unqualified); "Ocular activity explains the Chisco result as well as inner speech".
Evidence: the poster's Chisco "Relax vs Imagine" topographies do support it: both top-weighted patterns are focal at frontopolar sites, one with a left lateral-frontal lobe, an eye-movement-like layout; "Imagine vs Read" patterns are occipital. The pilot patterns (UMAP insets, 8–12 Hz and 4–8 Hz) are central, parietal or lateral, not frontopolar, so the Verdict sentence must be restricted to Chisco. Chisco's authors themselves tie the lower blink rate to the display: "lower blink rate during the reading phase and the resting interval, where a fixation cross was displayed on the screen, compared to the imagined speech recall phase"; the poster's trial diagram shows a blank screen for Recall and "+" for Rest. So the contrast also differs in what is on screen. Read vs Rest reaches about 0.9 although their blink rates are almost equal (6.90 vs 6.55 etc.), which shows that display content alone is highly separable on these recordings. The band of the frontopolar patterns is not labelled, and the lowest filter band starts at 4 Hz, which weakens but does not remove blink power.
Fix: Verdict: "and on Chisco the top-weighted patterns are frontopolar". Body: "Ocular activity and screen content are not excluded as the source of the Chisco result: ... (Table 2); Chisco's authors link the lower rest blink rate to the fixation cross shown in rest but not in recall [2]." Add a question: which band the frontopolar patterns come from.

**7. Minor. M06 design count.**
Text: "4 of 6 earlier EEG studies ... use spatial-covariance features with a shallow classifier or small network".
Evidence: Ko 2024's decoder is EEGNet (best, 0.7080); CSP-SVM (0.5890) is a baseline. Counted by main decoder, covariance features are 3 of 6 (Alsaleh, Singh 2019, Singh 2020). DaSalla 2009 (finding 1) is a missed prior with CSP plus SVM against a no-action control; adding it gives 4 of 7 by main decoder (5 of 7 counting baselines). A Crossref title search also finds Wang et al. 2013, "Analysis and classification of speech imagery EEG for BCI", Biomed. Signal Process. Control, doi:10.1016/j.bspc.2013.07.011, which should be checked for a speech-vs-rest CSP contrast.
Fix: state the counting rule ("main decoder" or "including baselines"), add DaSalla 2009 (and Wang 2013 if it qualifies), and update the Verdict, M06 section, slots `n`/`matched` and Appendix consistently.

**8. Minor. Internal inconsistency on the pilot window.**
Text: "The pilot's 10 s window matches it" (M12) vs table "fold structure, window length and recentering sets not stated".
Evidence: the poster gives a 10 s task interval (3–13 s), not the classification window.
Fix: "The pilot's 10 s task interval matches it (the window used is not stated)".

**9. Minor. Inference stated as fact.**
Text: "with occipital top patterns, so the reading screen, not speech, separates those classes."
Fix: "..., which points to the reading screen rather than speech as what separates those classes."

**10. Minor. Concurrent work from the same lineage not named.**
Evidence: Ko, Lee and Lee, "Imagined Speech Detection Using Multi-Receptive CNN for Asynchronous BCI Communication and Neurorehabilitation", IEEE TNSRE 2025, doi:10.1109/TNSRE.2025.3592312 (Crossref record created 24 July 2025, inside the ±6-month window) is the source of Ko 2025's dataset and decoder (Ko 2025, ref. [18]).
Fix: optional one-clause mention as [concurrent] beside [5]; not a missed citation.

**11. Minor. Ambiguous "same group" line.**
Text (Appendix): "Same group: [6] and [7]." `<slug>.json` has `same_group_priors: 0`.
Evidence: [6] and [7] are one group (Singh and Gumaste), not the target's group; a reader can take it as the authors' own priors.
Fix: "Singh and Gumaste 2019 and 2020 are two designs from one group; no earlier decoder from the target's group."

**12. Minor. Unsupported or process wording in JSON.**
Text: `en.session` "pilot one session"; `verification_status.open_items` "Pilot accuracies are read from the poster bar chart (approximate)."
Evidence: the poster gives "~60 minutes per subject" but no session count. The open_items line describes the review's process.
Fix: "pilot session count not stated"; move the approximation note into the claim wording ("about") and drop the process sentence.

Count: 12 findings (5 major, 7 minor).
