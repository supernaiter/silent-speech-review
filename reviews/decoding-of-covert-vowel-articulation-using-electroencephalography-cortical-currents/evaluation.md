# Evaluator: a language model separate from the writer

Review evaluated: Yoshimura et al., "Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents", Frontiers in Neuroscience 10:175 (2016), doi:10.3389/fnins.2016.00175.

Summary: 4 major, 14 minor, 2 notes.

Confirmed correct, no change needed:
- Dating. The journal record gives received 2015-12-09, accepted 2016-04-06 and published 2016-05-03, and there is no preprint. So first public 2016-05, prior before 2015-11 and [concurrent] 2015-11 to 2016-11 are right. Martin 2016 (2016-05) and the 2016-10 study are correctly labelled [concurrent].
- Target numbers match Results and Table 1. These are Bestcond 58.5, Unc001 48.5, Group 55.0, LOOgroup 48.8, RandLOOgroup 35.7 and sensors 39.5 (chance 33.3%). The source-against-sensor p values are 1.00e-04, 0.0018, 4.00e-04 and 0.0024, so "p ≤ 0.0024" holds. The pairwise p values are 0.91, 0.065, 0.39 and 0.050, and 15.5 points (+39%) and 9.3 points (+24%) are correctly derived.
- Table 1 counts. Eight of 10 Bestcond rows use a pair other than m0 = 10, γ0 = 1 (all except P7 and P10). Three rows use unequal area and activity thresholds (P1, P4 and P10).
- The two-class 82.5% (Group) and 87.7% (Bestcond) appear only in the Discussion, against the 70% threshold, with no protocol, chance level or test. The RandLOOgroup purpose and the 10,000-permutation description are correctly reported.
- State of the art (Zhang et al. 2026, Communications Biology). The paper gives 27.26% ± 6.97% (SD) over 57 participants, five covert phrases and a linear SVM with leave-one-block-out cross-validation within participant. Chance is 20%, and the empirical chance is 20.01% from labels permuted within block with 1000 full cross-validation reruns. Leave-one-participant-out gives 20.56% ± 3.62% (p = 0.246). The paper uses individualized head models with sLORETA and no fMRI prior, and its fMRI RSA covers 49 participants. All of this matches the review, and the "no ranking follows" caveat is right.
- All nine DOIs resolve at Crossref to the stated titles, authors, volumes and pages.
- M12 "behind" rule. Held-out session is 0 of 7 and EMG during the covert task 1 of 7 (Suppes 1997, read). Fewer than 3 priors meet either condition, so "standard" rather than "behind" is consistent. This 7-study population is the same as the pre-2015-11 subset of the published 16-study table.
- Length. The body is 6,998 characters, and the review gate gives 0 FAIL and 1 WARN. The WARN is the read budget (10 against 8), which comes from the reused M12 table, so it is acceptable.
- No Japanese, Chinese or Korean text and no banned wording appear in the review, compact, slots, verdict, refs, extra, row or plan files. Exceptions are listed in N1.

---

## M1. Major: M06, M03 and M12 populations leave out priors that the target itself cites, including a same-group decoder

- **Location:** "Against the field", M06 Usual approach ("All 8 prior …") and M03 Usual approach ("All 7 prior …"); Appendix, all three topics; the 13-components table counts.
- **Evidence:** The target's Introduction names four earlier scalp-EEG speech decoders. It gives "English vowels /a/ and /u/ (Dasalla et al., 2009); Dutch vowels /a/, /i/, and /u/ (Hausfeld et al., 2012); words 'yes' and 'no' (Lopez-Gordo et al., 2012); and Chinese characters for 'left' and 'one' (Wang et al., 2013)". None of these has a folder in the ledger, and the review names none of them.
  - DaSalla, Kambara, Sato and Koike (2009, Neural Networks 22:1334, doi:10.1016/j.neunet.2009.05.008) share two authors with the target (Kambara, Koike). It is the lab's own earlier EEG vowel-imagery decoder. Its title states the feature, "common spatial patterns", which is a supervised sensor-space spatial filter.
  - Wang et al. (2013, Biomed Signal Process Control 8:901, doi:10.1016/j.bspc.2013.07.011) is an imagined-speech EEG decoder, so it belongs in the M03 and M12 population as well.
  - Hausfeld et al. (2012, NeuroImage 59:3641, doi:10.1016/j.neuroimage.2011.11.056) is a perceived-vowel EEG decoder and falls inside the M06 inclusion rule.
  - The rules require the review to name same-group priors and priors from the target's reference list that are missing from the ledger. It must count same-group priors as distinct designs.
- **Fix:**
  - Name DaSalla 2009, Wang 2013 and Hausfeld 2012 (Lopez-Gordo 2012 is an auditory-attention BCI; state why it is excluded) in the Appendix as "described through the target's citation".
  - Report the counts as ledger plus cited, for example "0 of 8 ledger priors and 0 of 3 cited priors use source-space features (the cited ones by title or the target's description)". For M03 and M12, add the two cited imagined-speech EEG decoders.
  - Name DaSalla 2009 in the M06 section as the same lab's sensor-space (CSP) vowel-imagery decoder. Its existence also bears on M2.

## M2. Major: "ahead" for M06 conflicts with the review's own weaknesses and with the standard the review applies to M03

- **Location:** Verdict ("M06 is ahead for speech decoding"); M06 section, last paragraph; slots M06; the verdict file and the row's short and long takes.
- **Evidence:** The only measured gain is against raw 32-channel sensor EEG. That baseline has no spatial filter and no supervised channel selection. The source conditions all carry a spatial prior from labelled /a/-against-/i/ fMRI contrasts (Table 1), and the review itself says the gain is "not split from a label-informed spatial prior".
  - The usual sensor-space pipeline in this population used spatial filters: SOBI components in Deng 2010 [3] and CSP in the same lab's DaSalla 2009 (M1). The paper therefore does not show that the design beats the usual approach as practised. It shows only that it beats an untreated sensor baseline.
  - The verdict rule does not cover fairness of the comparison explicitly, but the brief asks to "judge the protocol, not results".
  - For M03 the review writes "The design is new (0 of 7 priors), its benefit unshown. Verdict: standard". M06 is in the same position: new (0 of 8), with benefit over a comparable sensor pipeline unshown. Yet it is called ahead.
  - The unequal protocol (nested cross-validation for sources, plain 5 × 10-fold for sensors) does not inflate the sources. Still, the fixed m0 = 10, γ0 = 1 used for Group and LOOgroup were chosen from validation accuracy pooled over all participants (Fig. 3, Results "Comparison of hyper-parameters"). That is a mild selection on the same data that the sensor arm did not get.
- **Fix:** Preferred: set M06 to "standard". Use the M03 wording ("new in 0 of 8 ledger and 0 of 3 cited priors; benefit over a spatially filtered sensor baseline unshown"), and keep the 55.0 / 48.8 against 39.5 figures as evidence for a gain over raw sensors only. If "ahead" is kept, the M06 paragraph must say how the rule is met: novelty count, repetition across 10 participants with a permutation test, and deciding priors read. It must also bound the claim: "ahead of raw-sensor features; not shown against spatially filtered sensor features". Update the Verdict, slots, verdict file and row.

## M3. Major: "0 a permutation null for accuracy" is wrong; at least two of the seven priors build a randomization null for decoding performance

- **Location:** M12 Usual approach ("0 a permutation null for accuracy"); Appendix M12 ("accuracy permutation null 0 (the one reshuffling term among the priors tests electrode-map overlap)"); the appended entry in the published M12 table (design counts and note).
- **Evidence:**
  - Pei et al. 2011 (ledger prior; J Neural Eng 8:046028) set the four-class chance distribution "using a randomization test. In this test, we produced 10000 subsets of samples, where each sample had one of four random labels. We then calculated the accuracy of each subset". That is a random-label null for accuracy, separate from its electrode-reshuffling map test.
  - Martin et al. 2014 (ledger prior; Front Neuroeng 7:14) assess covert-speech identification "using a randomization test … We shuffled the segment label in the candidate set 10,000 times".
  - The count is therefore at least 2 of 7. The target's own test, as described, may be of the same kind: neither the review nor the paper establishes that the target reruns cross-validation under permuted labels (Questions for the authors).
- **Fix:** Correct the count to "label-randomization null for decoding performance 2 of 7 (Pei 2011; Martin 2014)" in the M12 section, the Appendix and the appended table entry. Drop or reword the note that the only reshuffling term tests map overlap. Make sure the M12 text does not imply that the target's permutation null was unprecedented.

## M4. Major: the novelty and absence claims lack the full-text step and a meaningful recall check

- **Location:** Appendix M06 and M03 ("source-space features 0 of 8", "fMRI prior 0"; "Known-item recall 1.0 (1 of 1)"); M06 and M03 verdict paragraphs.
- **Evidence:**
  - Both new topics count over the ledger text only. The M06 and M03 topic records show no full-text pattern and an empty recall sample.
  - The rules require, for an "ahead" verdict or an absence claim, a full-text pattern over the whole wiki and a read recall sample.
  - The M06 known-item recall is 1 of 1, but the item is not named. If it is the target itself, the figure says nothing about recall of source-space priors.
- **Fix:**
  - Run a full-text pattern over the whole wiki for source-space terms co-occurring with EEG or MEG and speech decoding terms (source space or level, inverse solution, minimum norm, (s)LORETA, beamformer, dSPM, VBMEG, cortical current). Restrict it to first public before 2015-11, read the recall sample, and report hits, recall-sample size and outcome in the Appendix.
  - Do the same for the fMRI-prior and group-prior terms in M03.
  - Name the known-item seed. If it is the target, replace it with an independent known item or drop the figure.

## m1. Minor: "no EMG was recorded" states more than the paper shows

- **Location:** "Where the claims outrun the evidence", last bullet.
- **Evidence:** The supporting note records only that no EMG or articulator monitoring is reported in the Methods sections checked. The paper does not say that none was recorded.
- **Fix:** Write "no EMG is reported".

## m2. Minor: the ECoG comparison is not "other tasks" for all three cited studies

- **Location:** "Where the claims outrun the evidence", third bullet.
- **Evidence:** The target cites Leuthardt 2011, Pei 2011 and Ikeda 2014 for this comparison (Discussion, first paragraph). Ikeda 2014 (a ledger prior) decodes single vowels during covert articulation with ECoG, which is the same task family. The weakness lies elsewhere: a different class set (/a/, /i/, /u/ against /a/, /i/ and no-imagery), electrode-wise decoding in patients, different chance levels, and no matched number in the target.
- **Fix:** For example: "'comparable to existing findings using semi-invasive ECoG' (§ Conclusion) rests on different class sets, electrode-wise patient analyses and chance levels, with no number compared."

## m3. Minor: quote the authors' dimensionality claim in full, with its hedge

- **Location:** "Where the claims outrun the evidence", first bullet.
- **Evidence:** The review quotes the fragment "meaningful information being extracted by EEG cortical current estimation". The full claim (Results) is "accuracy increases using EEG cortical currents likely could not be attributed to increased data dimensionality but rather to meaningful information being extracted by EEG cortical current estimation". The fragment drops "likely", which the rules require to be kept ("quote claims in full").
- **Fix:** Quote the whole clause, including "likely".

## m4. Minor: the stimulus confound is wider than the review states

- **Location:** "Where the claims outrun the evidence", last bullet.
- **Evidence:** The no-imagery class is cued by white noise, not a vowel (Experimental tasks), so three-class accuracy also separates speech from noise perception. Each fMRI trial used six repetitions of the heard vowel or noise, while each EEG trial used one 300 ms stimulus (Experimental tasks; Fig. 1). The /a/-against-/i/ fMRI contrast that builds the prior therefore also includes the response to hearing different vowels. This strengthens the review's label-prior confound.
- **Fix:** Add one clause covering the white-noise cue for the control class and the perceptual content of the fMRI contrast.

## m5. Minor: Table 1 shows a search wider than the paper describes, and the M03 comparison condition is unclear

- **Location:** M12 section ("unequal area and activity thresholds for 3"); M03 section ("Unc001 (own fMRI, same threshold)").
- **Evidence:**
  - The Table 1 footnote says the single-activation conditions use "the same p-values for area and activity". Yet Bestcond rows P1 and P4 (0.01 / 0.001) and P10 (0.1 / 0.01) use unequal pairs that are not among the five listed conditions, so the per-participant search covered more settings than the paper describes.
  - The footnote also says nine inverse filters were computed for every Unc condition. The text says m0 = 10, γ0 = 1 was used for the prior comparison. It is therefore unclear whether Unc001 (48.5%) used the fixed pair or a nested selection, which matters for the 48.5 against 48.8 comparison.
- **Fix:** Say why the unequal thresholds matter: they fall outside the stated search. Add the Unc001 ambiguity to the existing Bestcond question.

## m6. Minor: some of the authors' own caveats and claims are not credited

- **Location:** M12 and M06 sections; "What the field needs next".
- **Evidence:**
  - The authors concede that "we may need more parameter tuning at the individual level, because Bestcond showed that highest accuracies and contributive areas differed between participants". They also state that "classification accuracy must be increased for practical use" and that "the number of syllables to be classified must be increased" (Challenges and future prospects).
  - The M06 verdict tests the authors' own claim, "This study provides the first demonstration of covert vowel articulation classification using EEG cortical currents" (Conclusion), but does not quote it.
  - The authors' own suggestion to add anatomical information because vertex count correlates with accuracy (Discussion) is used without credit.
- **Fix:** Quote the first-demonstration claim in the M06 section as the claim being checked. Credit the individual-tuning caveat where Bestcond is discussed, and the vertex-count suggestion where R = 0.73 is cited.

## m7. Minor: "per-user fMRI shows no gain" is too broad

- **Location:** The verdict file short take and the row's summary.
- **Evidence:** Own-fMRI alone (Unc001, 48.5%) equals the other-participant prior (LOOgroup, 48.8%; p = 0.91). However, the Group prior, which includes the participant's own fMRI among all 10, reaches 55.0% (against LOOgroup p = 0.065; against Unc001 p = 0.050).
- **Fix:** For example: "own fMRI alone adds nothing over other participants' fMRI (p = 0.91)".

## m8. Minor: a published key in the reused M12 table was overwritten

- **Location:** The appended entry for the published M12 test-partition table.
- **Evidence:** The ledger tally block differs from the published table: its list of design values was recomputed. All 460 candidate decisions, the published state of the art, the read entries and the earlier target entries are unchanged, and the new target-specific keys were only added. Reuse is meant to be append-only.
- **Fix:** Restore the published ledger tally block and keep any recomputed tally under a key specific to this target.

## m9. Minor: the appended M12 "usual approach" label mixes three properties under one count

- **Location:** The usual-approach entry for this target in the appended M12 table, and the M12 topic in the review metadata.
- **Evidence:** The label is "within-participant random trial split or k-fold; no held-out session; no EMG during the covert task" with n = 5. The 5 applies only to the split term. "No held-out session" holds for 7 of 7 and "no EMG" for 6 of 7.
- **Fix:** Keep the design label to the split (n = 5 of 7) and give the session and EMG counts separately, as the design counts already do.

## m10. Minor: the Appendix "fMRI-informed source-prior term 3" includes a reference-list match

- **Location:** Appendix M06 ("fMRI-informed source-prior term 3 (the target, one MEG study, one review)").
- **Evidence:** The MEG match is a 2026 MEG study of word, phrase and sentence time courses (Neurobiology of Language). It hits the pattern only through a cited title on fMRI-constrained MEG in its reference list, not through its own design. The target also has two folders.
- **Fix:** Report it as "the target (two folders), plus one reference-list mention and one review", or remove reference lists before matching.

## m11. Minor: the list of earlier cortical-current decoders is incomplete

- **Location:** M06 section ("Cortical currents were already decoded for movement, muscle activity … and attention").
- **Evidence:** The target cites the same hierarchical-prior method as already applied to "visual processing (Shibata et al., 2008)" (Introduction), alongside Toda 2011, Yoshimura 2012 and Morioka 2014.
- **Fix:** Add visual processing (Shibata 2008, Cerebral Cortex 18:1664, doi:10.1093/cercor/bhm194), named through the target's citation.

## m12. Minor: say which way the unequal evaluation protocol cuts, and credit nested selection

- **Location:** M12 section ("Sources are scored by nested cross-validation …, sensors by plain 5 × 10-fold").
- **Evidence:** As written, a reader may take the unequal protocol as favouring the sources. Nested selection is the stricter protocol, and a published review of a later imagined-speech EEG paper cites this target as the precedent for nested hyper-parameter selection. The relevant selection risks are Bestcond and the fixed pair chosen from pooled validation accuracy (M2).
- **Fix:** Add one clause: nested selection for sources is stricter and uncommon among the priors; the selection risk lies in Bestcond and the pooled choice of m0 and γ0.

## m13. Minor: the M06 boundary "speech units" is not justified against the discovery scope

- **Location:** Appendix, M06 inclusion rule.
- **Evidence:** The project scope includes neural language decoding from listening and reading, and the rules allow precedents from any signal when judging novelty. The rule limits M06 to "speech units" and so leaves out EEG and MEG decoders of words or word semantics. Some of these used source-space features before 2015-11, and well-known MEG speech-decoding work of that period (for example Suppes-group MEG classification, 2007) is not considered.
- **Fix:** Either justify the narrower boundary in one sentence, or widen the rule to EEG and MEG decoders of words and language units and recheck the count.

## m14. Minor: a claim-table row names a script

- **Location:** Claim table, last row (Appendix dating claim).
- **Evidence:** The row cites a tally script by name and "the topic audit" as its source. That is process wording in a published companion file.
- **Fix:** Cite "topic record (M06), at-target-time values" without the script name.

## N1. Note: CJK characters and one listed word appear only inside wiki paper titles in the M03 and M06 candidate lists

- **Location:** M03 and M06 topic records (candidate titles).
- **Evidence:** Two Chinese-language titles and one English title (a 2026 leakage benchmark of cross-subject auditory EEG) that contains a word on the wording list are titles of wiki papers, not review prose or notes. 73 published component tables already carry CJK titles.
- **Fix:** None needed for titles, unless the language sweep is meant to cover candidate titles. In that case, add an English title field and keep the original.

## N2. Note: the dimensionality argument could be stated more directly

- **Location:** "Where the claims outrun the evidence", second bullet.
- **Evidence:** The point is that a label-shuffled RandLOOgroup tests only whether accuracy arises without labels. It does not test whether more features, given labels, raise accuracy. The vertex-count correlation (R = 0.73) points that way. The bullet is correct but terse.
- **Fix:** Optional. For example: "label shuffling cannot test a dimensionality effect that needs labels; the vertex-count correlation (R = 0.73, p = 0.016) points the other way".
