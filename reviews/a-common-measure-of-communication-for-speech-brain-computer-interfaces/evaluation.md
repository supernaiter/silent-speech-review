Evaluator: a language model separate from the writer

Target: Jayalath, Ballyk, Parker Jones, "A Common Measure of Communication for Speech Brain-Computer Interfaces", arXiv:2609.02887v1 (2 Sep 2026). The wiki source (papers/arxiv-2609-02887-commbci/source/text.txt, sha256 ed1560...0478, v1) is the target article itself, so the version check passes. Every number in the Verdict, both component sections and "Where the claims outrun the evidence" was checked against the target text (Sec. 3-6, Table 2, App. F, App. G, Fig. 4-6), and the comparator numbers against the wiki sources: Antonello 2024 13.9 bits per TR, Jayalath 2025 48%/68% coverage, Mugler 2014 3.0 bits/s, Zhang 2024 25.9%. They match except where noted below.

## Findings

1. **Major: a concurrent same-group result that undercuts the non-invasive decoder behind both changed components is missing.**
   - Text at fault: the M07 section ("so the gain belongs to selection ... Verdict: ahead, by design and by result, bounded to one participant"), the Verdict ("the vocabulary rule by design and result"), and the "today" standing ("unchanged today").
   - Evidence: Jayalath & Parker Jones, "Removing timing shortcuts improves non-invasive brain-to-text", arXiv:2609.40359v1, 30 Sep 2026 (wiki arxiv-2609.40359), is [concurrent] at 4 weeks after the target. It trains "the full decoder described by d'Ascoli et al. (2025)" on "subject 0 of LibriBrain100". The target uses the same decoder and the same subject for its Sec. 5.3 selection experiment (App. G), and the same decoder for the LibriBrain100 and Armeni rows of Table 2.
   - That paper reports: "jointly decoding words increases word accuracy from 9.5% to 22.3%. A synthetic signal with the same overlap structure reaches 22.0%, despite containing no brain activity." Most of the decoder's word accuracy therefore comes from word-duration timing, not from MEG.
   - Consequences: the LibriBrain100 OVMI of 2.43% (the figure the review uses for its Moses-vs-LibriBrain100 ranking argument) is inflated by a non-neural shortcut. Selecting words on validation decoding scores, which is what OVMI selection does, may favour words with distinctive durations. The 15.4/16.3/8.4% gains may then reflect decodability through timing rather than neural decodability.
   - The same paper reports OVMI for a shortcut-free decoder (SimpleB2T, Table 8): 1.23% under SUBTLEX-UK at k=1 and 6.25% at k=5 (Full). That belongs in the "today" line for non-invasive systems.
   - Fix: cite it as [concurrent]. It cannot remove `ahead`, but add a bullet under "Where the claims outrun the evidence": the d'Ascoli decoder on LibriBrain100 subject 0 reaches 22.0% on a synthetic signal against 22.3% on MEG, so both the non-invasive Table 2 rows and the selection gain must be re-run with an isolated-window decoder. Qualify "the gain belongs to selection" as "belongs to selection for this decoder, whose accuracy is largely timing-driven". Add a question for the authors and a "What the field needs next" item: repeat Fig. 6 with an isolated-window decoder. Update `standing.today` to name the SimpleB2T OVMI values. Carry the caveat into `short` and linkedin.txt.

2. **Minor: two different metrics are presented side by side as if comparable.**
   - Text at fault: Verdict "the closest being 13.9 bits within distractors [1] ... on the new scale Card 2024 leads at 9.156 bits", and M12 "State of the art: before this paper, 13.9 bits per fMRI volume for open text".
   - Evidence: Antonello's 13.9 bits is per fMRI TR (one volume, about 2 s) for stimulus identification among more than 140,000 distractors, scored by an encoding model (Sec. 3). OVMI is bits per intended word against a reference distribution. Placing the two numbers in one sentence invites the reading that 13.9 > 9.156. Rules: no cross-metric comparisons, and a state-of-the-art line must be on the same step and condition.
   - Fix: in the Verdict, drop the number or write "13.9 bits per fMRI volume, a different unit from bits per word". In the M12 "State of the art" line, write that no earlier measure shares the unit, so there is no prior best on this scale.

3. **Minor: the "Table 2 mixes estimation bases" bullet misdescribes the rows.**
   - Text at fault: "Invasive rows turn published word error rates into P = 1 - WER, with coverage from the CMU dictionary (App. F.2, F.5); non-invasive rows are the authors' retrained decoders over three seeds".
   - Evidence: the isolated Moses (47.1%a) and Willett (94.0%) rows use isolated-word accuracy, not WER (App. F.2). CMU-dictionary coverage applies only to the two 125k-word systems (App. F.5). The Tang 2023 non-invasive row uses P = 1 - WER (6.7%w†) from the published study, and Sec. 5.1 says Tang "is included as a study in which the dataset and decoding method are reported together", so it is not a retrained decoder.
   - Fix: "Four invasive rows use P = 1 - WER and two use isolated-word accuracy; the 125k-word rows take coverage from the CMU dictionary. Three non-invasive rows are the authors' retrained decoders over three seeds, and Tang is converted from published WER."

4. **Minor: a duplicate study inflates the M07 population.**
   - Text at fault: "of 37 earlier brain decoders ... 21 take it from the stimuli or task", in the M07 section, the Appendix, slots.json M07 (n 37, matched 21) and linkedin.txt ("None of 37").
   - Evidence: pmc-12337102-sharedmotor and doi-10.1101-2025.04.24.25326368 are the same study, "Implications of shared motor and perceptual activations on the sensorimotor cortex for neu[roprostheses]". The preprint and the journal version are both included as stimulus- or task-defined.
   - Fix: merge them, giving 36 studies with 20 stimulus- or task-defined, and update the text, Appendix, slots.json, the audit design counts and linkedin.txt.

5. **Minor: the M07 population boundary is inconsistent.**
   - Text at fault: "4 rank by frequency [6], [11]" and "10 frequent syllables covering about 25.9% of characters [11]".
   - Evidence: Zhang 2024 picks 10 Mandarin syllables, not words. The M07 inclusion rule excludes "phoneme or character output" and covers "a fixed word set".
   - Fix: either exclude Zhang (giving frequency-ranked 3), or widen the rule explicitly to syllable sets and say so in the Appendix.

6. **Minor: the slot settings differ without an explicit justification.**
   - Text at fault: the M12 inclusion rule covers "any recorded signal" (it includes AlterEgo EMG, oa-W2992647453), while M07 covers "decoders of words or sentences from brain recordings".
   - Evidence: the rules require one setting definition across slots, or an explicit justification for a narrower one. The all-signal keyword sentence in the M07 Appendix partly covers this but does not state the boundary choice.
   - Fix: one Appendix sentence saying why M07 is restricted to brain decoders, for example that the use-time retrieval restriction is specific to contrastive brain decoders, and that the all-signal search bounds the absence claim.

7. **Minor: the closest prior information measure is not named.**
   - Text at fault: the M12 "Usual approach" names only speech decoders.
   - Evidence: the target itself (Sec. 2) presents Speier et al. 2013 (PLoS ONE), which replaces Wolpaw's uniform prior with empirical symbol frequencies, as the closest earlier refinement. The rules require naming priors from the target's own reference list. Speier 2013 is excluded as a speller, but it is the nearest design: a non-uniform prior, without coverage.
   - Fix: one clause such as "the nearest design outside speech decoding, a frequency-weighted prior for P300 spellers (Speier 2013, cited by the target), still has no coverage term". Add it to refs.

8. **Minor: the review's own arithmetic is worded confusingly.**
   - Text at fault: "its score is coverage times in-vocabulary accuracy summed over the chosen words<!--calc-->".
   - Evidence: the held-out accuracy with out-of-vocabulary words counted as errors is the sum over the chosen words of each word's test frequency times its accuracy. That equals coverage times the frequency-weighted in-vocabulary accuracy, and coverage here is under the test distribution, not the training-text p used for selection.
   - Fix: "its score is the test coverage of the chosen words times their frequency-weighted in-vocabulary accuracy".

9. **Minor: Mugler's figure is stated as a measured rate when it was hypothetical.**
   - Text at fault: "3.0 bits/s for ECoG word identification [8]".
   - Evidence: Mugler 2014 Results: "We calculated an information transfer rate of 3.0 bits/sec ... for a hypothetical BCI".
   - Fix: "a projected 3.0 bits/s for a hypothetical ECoG word-identification BCI [8]".

10. **Minor: the concurrent uptake is incomplete.**
    - Text at fault: "reused by the same group's [concurrent] LibriBrain100 [5]".
    - Evidence: two more same-group [concurrent] papers in the wiki also report OVMI: the 2026 PNPL competition paper (arXiv:2609.03231, 3 Sep 2026, Sec. on metrics: "as an auxiliary metric, we report ... OVMI") and arXiv:2609.40359 (Table 8).
    - Fix: "reported by three same-group [concurrent] papers [5], [n], [m]".

11. **Minor: reference label and author errors.**
    - Ref [3] (the target) carries "[concurrent]". The target is not concurrent with itself, so remove the label.
    - Ref [5] LibriBrain100 lists four authors with no "et al.", while the paper lists 15 authors. Add "et al." (bib: "and others").
    - Ref [12] Kunz: the second author is "Abramovich Krasa, B." (per the DOI record), not "Krasa, B. A.".
    - Ref [6] gives arXiv:2412.17829, whose v1 title is "Decoding individual words from non-invasive brain recordings across 723 participants". It is a true earlier version, but the differing title should be noted, for example "arXiv 2412.17829 (Dec 2024, preprint title differs)".
    - All DOIs resolve to the stated titles: the d'Ascoli, Kunz, Mugler, Card, Livezey and Zhang DOIs were checked, and the arXiv ids 2405.14055 and 2505.13446 were checked.

12. **Minor: linkedin.txt inherits findings 1 and 4.**
    - The post's numbers otherwise match the review (9.156 bits; 10/7; 16.3% over five seeds; missing coverage-times-accuracy baseline; peaks from one participant).
    - It omits the timing-shortcut confound (finding 1) and repeats "None of 37" (finding 4).
    - Fix: change to 36, and add one bullet: "The decoder used for the selection experiment was shown, in the same group's concurrent work, to reach almost the same accuracy without brain data; the gain needs re-testing with a shortcut-free decoder."

Checks that passed:
- Body length is 6,000 characters before the Appendix, not counting the rendered table.
- The text is English only, with no banned vocabulary before the Appendix.
- `short` is 199 characters and has no slot codes.
- There is no M12-seed section.
- The state-of-the-art cells are "–".
- The prior and concurrent windows are correct (MEG-XL 2026-02 counts as prior; LibriBrain100 2026-08 as [concurrent]).
- The quoted numbers 9.156/93.7%, 72.0%, 2.4/2.43%, 16.5/7.34%, 15.4/16.3/8.4%, P = 0.975/0.762, and "Sherlock seeds 0, 3, and 5" all match the source.

Count: 12 findings (1 major, 11 minor).
