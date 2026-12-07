# Evaluator: a language model separate from the writer

Review: neural-speech-decoding-for-amyotrophic-lateral-sclerosis (Dash et al., Interspeech 2020, doi:10.21437/Interspeech.2020-3071, first public 2020-10-25).
Version check: wiki `isca-dash20_interspeech/source/text.txt` is the proceedings version itself (pp. 2782-2786, ISCA copyright line, DOI on p. 2782). Passed.
Gate rerun (check_review.py, read-only): 0 FAIL, 1 WARN (read budget, reused tables), body 6,992 characters.

Counts: 1 high, 4 medium, 7 low (12 findings).

## Checked and correct (no action)

- Target quotes are exact: "first demonstration of neural speech decoding for a speech disordered population" (Abstract), "are limited to typical speakers with no communication disorders" (Sec. 1), "as low as chance level (20%)" (Sec. 4), "imagined and prepared to speak" (Sec. 2), "significantly higher than chance level" (Abstract). Target numbers 90%, 132 vs 200 wpm, 41 ± 14 / 52 ± 12, 196 gradiometers, 25% rejection, 60 trials/phrase, 5-fold and 48/12 split, 90.10%, 74.57%, 87.78% all match.
- Scope of the claim: the target's claim covers any modality, not only MEG. Sec. 1 says the efficacy "has been shown previously for invasive and non-invasive recordings using ECoG, MEG, and EEG" [5-17] and then that "these studies are limited to typical speakers". The review is right to test it against implanted work.
- Guenther 2009: 26-year-old man with locked-in syndrome after a brainstem stroke, implanted Neurotrophic Electrode, hit rate "from 45% to 70%". Brumberg 2011: same participant, "averaged between 16 and 21% overall accuracy (chance-level is 1/38 or 2.6%)"; overall SVM accuracy 21.0% "statistically greater-than the theoretical chance-level performance (binomial test, p < 0.05)". Pei 2011: parameterized randomization test with 10,000 random-label subsets. Martin 2014: randomization test (p < 10^-5) on identification rank. All prior.
- Binomial arithmetic: with n = 300 and p = 0.2, the smallest k with P(X ≥ k) ≤ 0.05 is 73, i.e. 24.3%. "About 24%" is correct, and both the bound and the 300 trials are labelled "(inference)". 300 = 60 trials × 5 phrases, and each trial is tested once under 5-fold CV. That is correct.
- IEEE Access 2020 (doi:10.1109/ACCESS.2020.3028831, published 2020-10-06, so [concurrent] is correct): "45.46% ± 20.04%" for imagination (SVM, all 196 sensors). The cohort is seven healthy subjects, 41 ± 14 years, 3 females, with the same two TRIUX sites, the same five-phrase paradigm, the first 60 trials per phrase and 5-fold CV. The same-cohort inference is well supported. Task, classes and chance (imagination, 5 classes, 20%) are like for like. 90.10 − 45.46 = 44.64 and 90.10 − 74.57 = 15.53 are correct.
- Card 2024: four microelectrode arrays, ALS with severe dysarthria, "following 30 minutes of attempted speech training data ... 99.6% accuracy with a 50-word vocabulary" on day 1. Zhang 2026: 27.26% ± 6.97% across 57 participants, 64-channel EEG, leave-one-block-out CV. Its chance is 20.01% from 1,000 permutations "within block". Both are correct.
- Frontiers 2020 (Dash, Ferrari, Wang): Crossref and PMC give 2020-04-07, 18 days before the 2020-04-25 cut-off. Labelling it prior is correct under the ±6-month rule, though only just.
- DOIs (Crossref or doi.org): all 11 resolve to the stated works with matching volume and pages (Interspeech DOI resolves to isca-archive dash20_interspeech).
- No Japanese, no tool or model names and no process narration in the review body. "pipeline" appears only in its methodological sense.

## Findings

### 1. High: Sarmah & Kennedy 2013 is counted as a speech-impaired decoder and cited for numbers it does not report
- Location: Verdict ("the other 3 decoded attempted speech ... [4], [5], [6]"); M13 section ("his attempted phonemes were classified at 16 to 21% for 38 classes against 2.6% chance [5], [6]"); Appendix M13 ("speech-impaired 3 of 33"); slots M13 (30 of 33); ref 6 note; verdict.json/row `expert_take_long` ([@sarmah2013silent] among those who "decoded"); extra.json `speech_impaired`.
- Evidence: Sarmah & Kennedy (pmc-4437274-silentvoc) detect "lower beta band peaks" around assumed speech onset. Peaks were picked by "visual examination" of PSD with an empirically chosen 0.2% threshold, over 7-8 trials per phoneme for IY, AA, OO and silence. The paper has no classifier, no 38-class result and no accuracy against chance. The 16-21% / 2.6% figures are Brumberg 2011's alone. The audit records the paper as read only at "Title", and the same audit lists it under `no_design_term`. The population rule excludes non-decoders, and 30 "analyses without a speech-imagery decoder" were excluded on that basis. Including this one is inconsistent.
- Fix: Exclude it from the population as a non-decoder. The counts become 32 prior studies: intact speech 30 of 32; speech-impaired 2 of 32, the same participant; implanted 7; non-invasive 25 of 32, 0 speech-impaired. Remove [6] from the classification sentence and the Verdict ("the other 2 decoded ..."). If it is kept as "same participant" context, cite it only for that, and only after reading it beyond the title. Dropping [6] shortens the body and frees characters for the fixes below. Update slots M13 (`n` 32), the Appendix, extra.json, verdict.json and the row.

### 2. Medium: impairment-term arithmetic in the Appendix does not match the audit
- Location: Appendix M13 "(impairment-term pattern hits 5, read: 3 confirmed, 2 related-work mentions)".
- Evidence: the audit's `impairment_term_pattern_hits` are wirelesssynth, doi-10.3389-fnins.2011.00065, oa-W3088488915, doi-10.31258-jamt.2.2.74-84 and pmc-7154084-megphrases. Sarmah is not among them. The five hits are therefore 2 confirmed and 3 related-work mentions.
- Fix: "impairment-term pattern hits 5, read: 2 confirmed, 3 related-work mentions" (consistent with finding 1).

### 3. Medium: the age confound is credited to the authors, and the site difference is asserted
- Location: Verdict "confounded by posture, age and fatigue, which the authors name themselves (Fig. 1; Sec. 4)"; verdict.json/row `expert_take_long` "... which the authors name"; row `en.limitations` "posture, age and site differ between groups".
- Evidence: The authors name fatigue in the Fig. 1 caption ("due to their potential fatigue") and in Sec. 4 ("possibly due to fatigue"). They name posture in Fig. 1 and Sec. 4 ("preferred to lay down ... while all healthy controls preferred to sit up"). Ages appear only in Sec. 2, and the authors never raise age as an explanation, so the age confound is the reviewer's inference. The paper never says which group was recorded at which site, and the review itself asks this under Questions. "Site differ[s]" is therefore unsupported.
- Fix: Verdict: "... confounded by posture and fatigue, which the authors raise (Fig. 1; Sec. 4), and by age (Sec. 2; inference)." Make the same change in verdict.json and the row. Row limitations: "posture and age differ between groups; site per group not reported".

### 4. Medium: the M12 "behind" rule is met only formally; the best prior is not named and the significance argument does not support the verdict
- Location: M12 paragraph "Three earlier decoders, all read, ..." and "It matters where ALS imagination was 'as low as chance level (20%)' before PCA ...".
- Evidence: Three read priors do test against a null, so the count requirement is met. But SKILL requires the best one to be named, and the text names none. All three are implanted (intracortical, ECoG, ECoG). None is non-invasive, so this needs one clause. Martin 2014 tests the identification rank of reconstructed spectrograms, not classification accuracy, so "test accuracy against a null" overstates it for [8].
- The reviewer's own bound (about 24% at n = 300) shows that the omitted test cannot threaten the headline claims (74.57% and 87.78% best). The near-chance pre-PCA results it is applied to are ones the authors themselves call chance (Sec. 4). The sentence therefore suggests a problem that its own arithmetic rules out. The real exposure is elsewhere. Results are averaged over 3 patients with no per-participant figures. The reported value is the best of 7 classifiers over several feature sets (7 bands, all bands, PCA). PCA and the Bayesian search may have run outside the folds.
- Fix (character-neutral): "Three earlier decoders, all read and all implanted, test against a null; the closest, Brumberg 2011 [5] (attempted speech, exact binomial on overall accuracy), is the yardstick, with randomization tests in [7], [8]." Replace "It matters where ..." with: "With 300 test trials per participant the 95% binomial bound is about 24% (inference), so the best accuracies would pass; untested are the per-participant ALS results and the selection of the best of seven classifiers over several feature sets (Sec. 3.2; Sec. 4)."

### 5. Medium: reference 2 carries the wrong date note
- Location: References item 2 (Dash et al. 2018, BI 2018, LNCS 11309): "Prior (published 2020-04-07, more than six months before the target)"; source `refs.json` note for `dash2018trials`.
- Evidence: Crossref dates the work 2018 (pp. 163-172), and the refs.json `first_public` is 2018-12. The note was copied from the Frontiers 2020 entry.
- Fix: refs.json note "Prior; same group and paradigm, healthy participants." Then rerun build_refs.py.

### 6. Low: the first-demonstration claim is not quoted in full
- Location: Verdict and "Where the claims outrun the evidence", item 1.
- Evidence: Abstract: "To our knowledge, this is the first demonstration of neural speech decoding for a speech disordered population." Sec. 5 words it differently: "from a population with neurological speech disorders". The rule asks for claims quoted in full. The authors' hedge is omitted, and the review cites Sec. 5 as if the wording were the same.
- Fix: Claims item: "'To our knowledge, this is the first demonstration of neural speech decoding for a speech disordered population' (Abstract; Sec. 5 similar)". This adds about 35 characters. Offset it with the cuts in findings 1 and 11.

### 7. Low: a banned term appears in verification_status
- Location: extra.json and the review JSON `verification_status.open_items`: "Design counts for M12 are full-text pattern matches ...".
- Evidence: the brief bans "full text" in JSON values. The row's `review_basis: "full_text"` is a schema enum and may stay.
- Fix: "Design counts for M12 are body-text pattern matches and include related-work mentions."

### 8. Low: same-group earlier designs are incomplete and one is unlocatable
- Location: Appendix "Same-group priors in the population: Dash et al. 2018, 2019 (Interspeech) and 2020 (Frontiers ...)".
- Evidence: Dash et al. 2019 Interspeech (isca-dash19_interspeech, "Towards a Speaker Independent Speech-BCI Using Speaker Adaptation") is named but has no reference or locator. The target's reference list contains further earlier same-group MEG designs that are not in the wiki: Wang et al. 2017 ICASSP [12], Dash et al. 2019 EMBC (CNN and transfer learning) [14], Dash et al. 2018 GlobalSIP [17] and Dash et al. 2019 Interspeech speaker identification [30]. The rule requires naming such priors (via the target's citation, labelled) and stating whether each falls in the population.
- Fix: one Appendix clause, for example "Same-group designs in the target's reference list not in the population search: [12], [14], [17], [30] of the target (healthy speakers; imagined or overt, by the target's citation)". Give the 2019 Interspeech paper its DOI (10.21437/Interspeech.2019-3109), or describe it through the target's ref [15]. The Appendix does not count toward the body limit.

### 9. Low: the "no design term" count differs from the audit
- Location: Appendix M12 "no design term 4".
- Evidence: the audit's `no_design_term` lists 5 studies, Sarmah among them.
- Fix: after finding 1, "no design term 4 (of 32)". Otherwise state 5. Restate every M12 pattern count over the corrected denominator, and check whether any hit came from Sarmah.

### 10. Low: the IEEE Access comparison omits the best-of-seven selection, and the audit role is mislabelled
- Location: M12 paragraph "Pipeline choice moves accuracy more than disease ...".
- Evidence: The 45.46% is one SVM's mean over 7 subjects (no PCA, RMS of 6 wavelet bands, 1,176 dimensions). The 90.10% is the best of seven classifiers after PCA (Sec. 4). The 44.64-point gap therefore mixes features, PCA, classifier and selection. The M12 audit `read_fulltext` labels pmc-7668411-megsel with role "sota", but the review uses it as a [concurrent] comparator. Separately, the same concurrent paper does test against 20% ("1-tail t-test, p < 0.05"), which shows the group used such a test elsewhere. This is optional context and adds no prior.
- Fix: "... here healthy imagination reaches 90.10% with the best of seven classifiers after PCA (Sec. 4) ..." (about 30 characters). In the audit, set the role to "concurrent" (or "comparator").

### 11. Low: the M13 state-of-the-art line lacks two deciding conditions
- Location: M13 **State of the art:** (Card et al. 2024).
- Evidence: The rule requires the conditions that decide the result. Card et al. decode online, phonemes to words "using a series of language models". Neither "online" nor "language model" is stated.
- Fix: "... 99.6% word accuracy online with a language model, 50-word vocabulary, day 1 ..." (about 30 characters). Offset it by deleting "Its protocol, not its number, is the yardstick." (46 characters) from M12, since the following paragraph already makes that point.

### 12. Low: reference 3 links a wiki entry registered under another article's DOI
- Location: References item 3, link "wiki: doi-10.3389-fnhum.2020.00290"; refs.json `dash2020frontiers.pid`.
- Evidence: Crossref resolves 10.3389/fnhum.2020.00290 to "Neural Correlates of Group Versus Individual Problem Solving Revealed by fMRI" (Front. Hum. Neurosci., 2020-08-28). The wiki entry is a mis-registered copy of the Frontiers in Neuroscience paper. Linking it as a version spreads the wrong DOI.
- Fix: drop `doi-10.3389-fnhum.2020.00290` from the pid list (keep pmc-7154084-megphrases and doi-10.3389-fnins.2020.00290), then rerun build_refs.py.

## Character budget

Body 6,992 of 7,000. Net effect of the proposed changes:
- Cuts: finding 1 removes ", [[6]](#ref-6)" twice, about 28 characters. Finding 11's deletion removes 46. Finding 4's rewrite is about neutral.
- Additions: finding 3 adds about 15, finding 6 about 35, finding 10 about 30 and finding 11 about 30.

The total is about +36. Cut further with "(pattern match, Appendix)" → "(pattern match)" in M12 Usual approach (−10), and by shortening "The authors bound it themselves:" to "The authors note" (−15). Also shorten "Pipeline choice moves accuracy more than disease." to "Pipeline moves accuracy more than disease." (−7). Rerun check_review.py to confirm ≤ 7,000.
