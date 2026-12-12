Evaluator: a language model separate from the writer

# Evaluation: Magnabosco & Hauk, eNeuro 2024 (pmc-10913025-eegsem)

Sources checked: the target text in the wiki (PMC10913025, with Tables 1-2, figure legends and the review synthesis); Keitel et al. 2020 (pmc-7470824-avmodal text, Methods, Table 1, Discussion); the authors' script `mysources_concabs_balanced_confusion-matrix_slurm.py` at commit 73c01be (one file fetched raw, no clone); Chan et al. 2011 (PMC3020243) and Sudre et al. 2012 (PMC4465409) publisher pages; Crossref for Ling 2019, Ebrahiminia 2022, the bioRxiv preprint and the Rahimi preprint; the M06 audit, add_audit.py, notes.json, slots.json, verdict.json.

Confirmed correct:
- Code finding is real and correctly located: lines 122-124 concatenate the averaged triples of the milk, fruit and odour blocks into one SD set; line 163 shuffles; lines 165-166 run `cross_val_multiscore(..., cv=5)`, a plain five-fold split with no grouping by word. The cross-task test (train SD, test LD) uses the same words by design (Results, cross-task paragraph).
- "below 0.55" is quoted correctly (Results, Combined-ROI patterns: "quite low (below 0.55)"), and applies to both individual and combined ROIs. As a headline for the title's claim (semantic decoding) it is right; task decoding is the stronger number and the review reports it under M06.
- Table 1 values are correct: abstract frequency 23.64 vs 19.67 / 11.03 / 13.32; neighbourhood 3.26 vs 5.44 / 5.28 / 4.50. The row is the subsampled abstract class (length 5.28). "well matched" is in the Discussion (PVA paragraph) and has no test attached.
- "for the first time" (Significance Statement), "drift-like", "visibility" (Discussion), "at least partially stable across tasks" quoted correctly; Table 2 per-block reading ("except the odour block") matches the authors' sentence.
- M06 `standard` holds: per-region source-space decoding has precedents, and the cross-region readout changes interpretation, not the decoder. Finding 1 strengthens rather than overturns it.
- Window (bioRxiv 2023-07-24 first public) and labels are right; DOIs checked resolve to the stated titles; no linkedin.txt exists in either work folder.

## Findings

1. **major** - Standing anchor and M06 population miss the two closest priors.
   Text: "the nearest earlier source-space result, word identity from beamformed MEG, sat about 10 points above a 25% chance level [2]" (Verdict; same in verdict.json `basis`) and "4 of the 5 classified earlier EEG or MEG classifiers ... the fifth classifies word identity from beamformed MEG" (M06).
   Evidence: Keitel 2020 decodes heard and lip-read words in sentences with a correlation (nearest-centroid) classifier on beamformer searchlights. It is not reading and not category decoding. Two priors are closer. (a) Sudre et al. 2012, NeuroImage 62:451-463, doi:10.1016/j.neuroimage.2012.04.048: minimum-norm estimates on each participant's cortex, decoding of semantic features of 60 concrete nouns (written noun under a line drawing) within each of 67 Desikan-Killiany regions in 50-ms windows, plus whole-cortex decoding; 9 participants. That is the same inverse method and per-region design as the target, on semantics. (b) Chan et al. 2011, NeuroImage 54:3028-3039, doi:10.1016/j.neuroimage.2010.10.073: written and spoken words, simultaneous MEG/EEG, sensor-space classifier, living vs non-living category at 76% (chance 50%), individual words at 83% (chance 20%, auditory; about 60% visual). Neither is in the collection, but both are standard references; the Sci Rep 2024 paper already in the population (pmc-11685728) cites Chan 2011.
   Fix: name Chan 2011 as the nearest earlier word-category result (binary, sensor space, accuracy) and Sudre 2012 as the per-region minimum-norm precedent for semantic decoding. Keep "no shared measure" (neither reports four-way one-vs-rest AUC), but word it as "no earlier result on this four-way AUC measure". Add Sudre to the M06 source-space/per-region count (for example 2 of 7 classified, with Chan as sensor space) and note that Sudre also ran a whole-cortex source classifier, so the unprecedented part is only the per-region back-projected readout.

2. **minor** - Absence claim stronger than the classified population.
   Text: "a task and metric no earlier or later word or concept classifier reports (Appendix)".
   Evidence: 7 of 12 prior and all 7 later inclusions are unclassified (add_audit.py), so the Appendix cannot support "no earlier or later".
   Fix: "no classified earlier classifier reports this task and metric (5 of 12 classified; Appendix)", or classify the unclassified ones from publisher abstracts.

3. **minor** - Wrong word count.
   Text: "put the same 250 words in training and test data" (Verdict, verdict.json `position`, `expert_take_long`).
   Evidence: category decoding uses the abstract subsample, four classes of 50 words, 200 words (Methods, Stimuli; the script loads `metadata_for_abstract.txt`). 250 is right only for presentation (M04 row).
   Fix: "the same 200 words".

4. **minor** - Keitel figure overstated and stripped of conditions.
   Text: "sat about 10 points above a 25% chance level".
   Evidence: Keitel Table 1 peaks are 28.89-29.04% (auditory) and 33.92% (visual), 4-9 points over 25%; "about 10% above the respective chance level" is the authors' rounded Discussion sentence.
   Fix: "peaked 4 to 9 points above a 25% chance level (Table 1) for heard and lip-read words", or quote the authors' "about 10%" as theirs. This becomes secondary if Finding 1 is applied.

5. **minor** - Authors' wording hardened.
   Text: "By the authors' own account that readout was uninformative for the semantic effect".
   Evidence: the authors write that the patterns "appeared to be less informative", and the combined-ROI model still produced significant SD clusters (328-412, 524-568 ms).
   Fix: "less informative (their words)"; keep the conclusion that the methodological claim rests mainly on task decoding.

6. **minor** - 0.7 claim generalised to all task decoding.
   Text: "task decoding exceeded 0.7 AUC by about 100 ms in every region (Fig. 3)" (M06) and "Task effects exceed 0.7 AUC (Fig. 3)" (claims section).
   Evidence: only LD-SD exceeds 0.7; SD-SD is "peaking below 0.7" (Results, Task classification).
   Fix: "LD-versus-SD decoding exceeded 0.7 AUC...; SD-versus-SD peaked below 0.7".

7. **minor** - "Identical" time courses.
   Text: "Identical early time courses in all six regions".
   Evidence: the authors say "very similar" / "a similar time course" (Results; Discussion).
   Fix: "Near-identical" or "similar".

8. **minor** - Misplaced calc marker.
   Text: "...is not separated from effect size<!--calc-->."
   Evidence: the sentence has no arithmetic of the review's own. The marker is for own calculations.
   Fix: remove the marker.

9. **minor** - Table 1 confound slightly broad.
   Text: "Table 1 gives the abstract class the highest frequency and the smallest neighbourhood".
   Evidence: the values are correct, but against action words the frequency gap is small (23.64 vs 19.67, SDs 23.76 / 30.86). Rough two-sample t with n=50 per class: about 3.0 vs auditory, about 2.5 vs visual, about 0.7 vs action; neighbourhood about 2.4 vs action, 2.2 vs auditory, 1.3 vs visual. The point stands, but "differ" is clearest against auditory and visual.
   Fix: add "mostly against auditory and visual words" and mark any own test with <!--calc-->.

10. **minor** - slots.json denominator missing.
    Text: M06 `"n": null, "matched": 4`.
    Evidence: published slots (for example acoustic-inspired-brain-to-sentence-decoder) carry n = denominator when matched is set. Here the denominator is 5.
    Fix: `"n": 5` (or the new value after Finding 1).

11. **minor** - Population bookkeeping errors.
    Text: Appendix "7 [later]"; add_audit.py lists pmc-11685728-eegsemantics as an included later study, "unclassified; no source text available".
    Evidence: that paper has source text in the collection (sc_text.txt). It reports source-level contrasts and connectivity for auditory words with no classifier, so it falls under the exclusion rule. Kietzmann et al. 2019 (cited by the target, left unclassified) analysed source-reconstructed MEG in ventral-stream regions and is worth classifying from its publisher page.
    Fix: exclude pmc-11685728 (later 6, excluded 9 plus the target). Classify Kietzmann 2019 if its region-wise source analysis uses a classifier.

12. **minor** - The cross-region novelty sentence needs a bound.
    Text: "The cross-region readout has no precedent among the 5 classified earlier classifiers".
    Evidence: Sudre 2012 already trained one classifier across the whole cortical source space. Only the back-projected per-region readout lacks a precedent.
    Fix: "one source-space classifier across regions read out per region through back-projected patterns has no precedent among the classified earlier classifiers; whole-cortex source decoding itself does (Sudre 2012)".

Count: 12 findings (1 major, 11 minor).
