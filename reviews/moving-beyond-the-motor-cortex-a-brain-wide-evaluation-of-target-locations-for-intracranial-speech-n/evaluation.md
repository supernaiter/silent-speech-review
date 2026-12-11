Evaluator: a language model separate from the writer

# Evaluation: Moving beyond the motor cortex (Verwoert et al., Cell Reports 2025)

Checked: review .md, verdict.json, slots.json, both audits (slug keys), notes.json, extra.json, linkedin.txt; target text (wiki papers/doi-10.1016-j.celrep.2025.116241/source/text.txt, bioRxiv v1 render); Verwoert 2022 (pmc-9307753-spproddata), Soroush 2023 (doi-10.1101-2022.08.04.502829), Proix 2022, Petrosyan 2022, Chen 2024 (doi-10.1101-2024.03.11.584533), Feng 2026 (pmc-13194996-seeg-ssd); every DOI against Crossref, arXiv 2111.01457 against arXiv. Body length 6,754 characters (Verdict to Appendix); no banned wording before the Appendix; `short` has no slot codes; all 13 DOIs and the arXiv id match their titles, venues and years.

Verified correct: 30 participants / 3,249 contacts; 60.13% to 93.79%; 52.44% threshold; p = 0.51 / 0.82 / 0.78 (gyrus vs sulcus); p = 0.025 (grey vs white, shaft scale); 2/12 precentral contacts; right Heschl's gyrus top for accuracy; laptop microphone (HP Probook) in both the target and Verwoert 2022; Soroush "more than thirty five" of forty screened channels above threshold for overt speech; Feng 2026 "peak single-participant accuracies surpassing 90%", four participants; all three quotes from the target.

On the caller's M12 question. Verwoert 2022 does cover the same participants: the target says "The data from the first 10 participants (P01 to P10) have previously been published" (Methods, Participants) and calls them "the SWPD dataset (P01 to P10)"; the dataset paper ran the Roussel test and reports "We do not find any significant correlations (p > 0.01) on the diagonal of the contamination matrix for any of the participants." The recording hardware (Micromed amplifiers, laptop on-board microphone) is the same for P11-P30. So Verwoert 2022 does not undo the auditory-regions conclusion. It points the other way: for a third of the cohort, on the same hardware, it is evidence against acoustic pickup. Only the self-hearing argument is left (finding 1).

## Findings

1. **Major. The M12 "undoes" claim mixes up pickup and self-hearing and states an inference as fact.**
   Text: "That gap undoes the Conclusion's ranking of auditory regions as the most consistent targets, since self-hearing drives those contacts: more than 35 of 40 auditory-screened channels passed threshold for overt speech in a related study [[2]]" (Verdict). There is a parallel statement in the M12 section.
   Evidence:
   - (a) The contamination half of the "gap" is the weakest part. The group's own test on P01-P10, with the same microphone and amplifiers, found no contamination in any participant. That makes pickup an unlikely driver. The review uses this result only as the "state of the art" it is behind.
   - (b) "Self-hearing drives those contacts" comes from a different cohort (Soroush, UCSD) with a different screen: channels responsive to narrated sentences. It is an inference, but the review words it as fact. Soroush also found 7 and 3 of those 40 channels above threshold for mouthed and imagined speech.
   - (c) The Conclusion sentence is descriptive of overt speech: "the most consistent results derived from auditory regions". Self-hearing does not falsify it. What it leaves unsupported is the target inference: the Abstract's "best potential targets … transverse temporal gyrus (Heschls' gyrus)" and the Conclusion's "large potential for speech neuroprostheses even when the motor cortex cannot be targeted".
   - (d) The authors raise this themselves (Discussion): "As most of the significant regions are also known to be activated during speech or sound perception, the question is whether they will remain activated without or with a limited amount of overt speech." The Verdict presents it as the review's finding and credits the authors only in the M12 section.
   Fix: Rewrite the Verdict sentence along these lines: "The group's 2022 test found no acoustic pickup in P01-P10 on the same hardware [[6]], so pickup is unlikely, but no condition separates production from hearing one's own voice. Auditory channels screened this way in another cohort mostly decoded overt but not mouthed or imagined speech [[2]]. That leaves unsupported the Abstract's naming of Heschl's gyrus among the best targets for people who cannot speak, a question the authors raise themselves (§Discussion)." Keep `behind`: the ≥3 rule is met through Proix, Kohler and Petrosyan and through Soroush's screen. Base it on the missing screen or silent condition, not on contamination.

2. **Major. The cohort-size claim is counted inconsistently, and a larger prior cohort breaks it.**
   Text: "30 participants against 1 to 13 in the 17 earlier depth-electrode speech decoders with a stated cohort size" (Verdict); "The cohort is larger than any of the 17 earlier ones with a stated size (30 against at most 13)" (M05); "largest Proix et al. [[10]], grids with some depth contacts" (Appendix). The same claim appears in `short` and linkedin.txt.
   Evidence: Proix is counted by its whole cohort (13, "grid, depth and strip electrode arrays"). Chen et al. 2024 (D16, bioRxiv 2024-03, prior) is counted as 9, its sEEG-only subset. Its cohort is 43 grid participants, of whom "some subjects had additional electrode strips outside the 8x8 grid and/or depth electrodes" and 39 used additional strip, depth or grid electrodes, plus 9 sEEG-only participants: 52 in all. Under the stated population rule ("sEEG shafts or depth microwires, alone or with grids"), Chen's cohort exceeds 30.
   Fix: Use one rule for every study:
   - either count only depth-only cohorts, where the largest earlier one is Du-IN at 12 (Chen 9, Verwoert 2022 10), and write "the largest sEEG-only cohort (30 against at most 12)";
   - or count whole mixed cohorts and drop "larger than any", since Chen et al. 2024 had 52 participants, some with depth electrodes.
   Then update the Verdict, M05, the Appendix, `short` and linkedin.txt, and add Chen 2024 to the references if it is named.

3. **Major. All target facts come from preprint v1, not the published version.**
   Text: The header cites Cell Reports 44(9), 116241. The review quotes "§Conclusion" and "(Abstract)", and states "No test is reported for the 20 new participants (§Methods to §Discussion)".
   Evidence:
   - The wiki source (manifest) is the Europe PMC render of bioRxiv v1 (PPR948587). The bioRxiv API lists only v1 (2024-12-03).
   - The peer-reviewed Cell Reports version (2025-09, gold OA per OpenAlex, with STAR Methods) was never compared. The publisher and ScienceDirect return 403 from this environment, and PMC has no copy.
   - The M12 verdict is an absence claim. A contamination or auditory analysis added in revision is plausible for a reviewer-facing confound, and it would reverse the verdict.
   Fix: Get the published text from an OA copy, for example the publisher PDF through a browser or a repository copy. Check the STAR Methods for an acoustic-contamination or perception analysis, and recheck the numbers and quoted sentences. Until that is done, the absence claim and section locations should refer to the preprint.

4. **Minor. The M12 contamination-test count omits Soroush.**
   Text: "a contamination test in 4 [[10]], [[11]], [[6]], [[12]]".
   Evidence: Soroush 2023 (Data Pre-processing): "the sEEG data were analyzed for potential spatio-temporal correlations with the sound produced by the participants or present in the environment to verify the recordings were not subject to audio contamination".
   Fix: Change the count to 5 by adding [[2]], and do the same in the audit `design_counts`. "Either 7" is unchanged. Say that the categories overlap: Proix has 2 controls and Soroush 3. Otherwise 4+1+4 reads as 9 out of 7.

5. **Minor. The same-group count is understated.**
   Text: "7 of 18 earlier studies had a control, 2 from this group on the same setup".
   Evidence: By the audit's own `same_group` note, Angrick 2021 (imagined condition) and Soroush (screen; Herff is a co-author) also share authors with the target and had a control.
   Fix: Write "4 sharing authors with the target, 2 of them with a contamination test on the same hardware."

6. **Minor. Four studies are cited with one reference, and one is classified from its title only.**
   Text: "a silent or imagined condition in 4 [[8]]".
   Evidence: The audit members are Angrick, Proix, Meng (title only, no source text) and Soroush.
   Fix: Cite [[8]], [[10]] and [[2]], and say that Meng 2021 is classified from its title.

7. **Minor. The "sulcal depth" basis is overstated.**
   Text: "The case for 'reaching the sulcal depth' (Abstract) rests on 2 of 12 significant contacts in one precentral gyrus, not on the category tests."
   Evidence: The Abstract sentence follows the regional ranking ("(sub)central sulcus, transverse temporal gyrus …, parts of the insula" within "the depth of and surrounding the lateral fissure"). The 2/12 contrast is the Discussion's motor-cortex argument.
   Fix: Write "rests on the regional ranking and the 2-of-12 precentral contrast (§Discussion), not on the gyral-sulcal tests, which are null."

8. **Minor. The Fig. 4F point is the authors' own caveat, and the duration claim is wrong for the word tasks.**
   Text: "The peak of significant channels just before alignment (Fig. 4F) does not separate the two, because within utterances lasting seconds most speech frames are flanked by speech frames<!--calc-->."
   Evidence: The authors write (Discussion): "we could not distinguish pre- and post-articulation signals due to the continuous nature of our analysis and different temporal dynamics between our speech tasks." Two of the three tasks are single words (UW, RW), not utterances lasting seconds. There is no arithmetic for the `<!--calc-->` marker to mark.
   Fix: Credit the authors and replace "utterances lasting seconds" with "words and sentences longer than the 200-300 ms offsets". Remove the calc marker or add the arithmetic.

9. **Minor. "No shared measure" in the standing line is too strong.**
   Text: "had no shared measure with earlier work" (Verdict; `standing.at_publication`).
   Evidence: The metric and task are shared with Soroush 2022/2023: balanced accuracy of speech activity detection from sEEG, 70-170 Hz, 10-fold CV. What is missing is shared data and a reported cohort-level number, since Soroush shows results in figures only.
   Fix: Write "no matched prior result: the same metric on other cohorts, reported only in figures".

10. **Minor. The subcortical result is called a null.**
    Text: "The subcortical null is a 70-170 Hz result".
    Evidence: The paper reports subcortical significantly lower than cortical (t(51) = 9.20, p < 0.001, global) with "a few significant channels". That is a weak result, not a null.
    Fix: Write "The weak subcortical result".

11. **Minor. Reference [7] lacks its journal version.**
    Text: "*bioRxiv*, 2023. doi:10.1101/2023.11.05.562313".
    Evidence: It was published as Cyborg and Bionic Systems 6 (2025), doi:10.34133/cbsystems.0257 (Crossref; wiki pmc-12038182-seeg-mandarin).
    Fix: Add the journal version and keep the preprint as the first-public date.

12. **Minor. linkedin.txt has the same two errors.**
    Text: "the cohort is larger than any earlier depth-electrode speech-decoding cohort with a stated size"; "all speech was overt, with no acoustic-contamination or self-hearing control".
    Evidence: See findings 2 and 1. The first ten participants were tested for contamination in 2022 and none was found. The linkedin wording ("not yet supported") is milder than the review's "undoes", so the two are inconsistent.
    Fix: Write "the largest sEEG-only cohort to date" or drop the superlative. Then write: "all speech was overt and no condition separates speaking from hearing one's own voice (an earlier acoustic-pickup test on the first ten participants was negative), so the case for auditory regions as targets for people who cannot speak is not yet supported."

13. **Minor. The label-shuffle concern stays only in the Questions.**
    Text: "Does the label-shuffle null preserve the temporal autocorrelation of predictions …" (Questions).
    Evidence: The null scores shuffled labels against the original labels (Methods, Significance threshold). It is not a classifier trained on autocorrelated data. Per-channel significance, and so the regional "consistency" ranking that the auditory claim rests on, depends on it.
    Fix: Add one line under "Where the claims outrun the evidence" saying that the significant-channel percentages in Fig. 3C/3D depend on a null that ignores temporal autocorrelation. Suggest circular-shift or block permutation as the test.

Count: 13 findings (3 major, 10 minor).
