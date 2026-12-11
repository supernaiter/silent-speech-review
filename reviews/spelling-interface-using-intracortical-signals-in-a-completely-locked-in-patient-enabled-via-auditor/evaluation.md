Evaluator: a language model separate from the writer

Target: Chaudhary et al., Nature Communications 13:1236 (2022), first public medRxiv 10.1101/2020.06.10.20122408 v1, 12 Jun 2020 (dates and titles checked against the DOI records). Source checked: papers/pmc-8941070-clisspelling/source/text.txt (version of record). The medRxiv v1 full text returned 403; the v1 numbers (0.92 characters/min, 20 of 42 days) could not be re-checked here and are taken from the notes.

Overall: the standing ("first of its kind", spelled text vs yes/no in CLIS) holds, and the M08 `ahead` (rule c) survives the counterexample hunt: no earlier or later CLIS study found reports spelled text. The problems are an unsupported "author-rated" claim that carries the Verdict, a "today" anchor with no CLIS participant, and an incomplete CLIS prior population.

## Findings

1. **Major. "Author-rated" intelligibility is not in the paper.**
   Text at fault: "Intelligibility was rated on a 0–2 scale by three authors (Methods), with no blinded rater" (claims section); Verdict "the author-rated intelligibility carry the main claim"; `short` "author-rated output"; M11 table cell "Intelligibility rated 0 to 2 by three authors"; slots note "Raters are authors".
   Evidence: the paper says "The patient produced intelligible output, as rated independently by three observers, on 44 of 107 days" and "The speller output was rated 0 for unintelligible by raters, 1 for partially intelligible, 2 for intelligible" (both Results, Speller sessions). Neither sentence, nor any other in the text, says who the raters were. The 0–2 scale is in the Results, not the Methods. Notes entry t32 says "three authors", but its quote does not.
   Fix: write "rated by three observers whose identity and blinding are not reported (Results)". Move "who rated the output, and were they blind to the target?" to the Questions section. Change `short`, the Verdict, the M11 cell and the slot note to match.

2. **Major. The "today" anchor and the M08 state-of-the-art cell cite a study with no CLIS participant, and a matched later CLIS study is missing.**
   Text at fault: "none of the 12 later locked-in communication studies (Appendix) reports spelling in CLIS [3]"; "As of 2024, no later study among the 12 ... reports text from a person in CLIS; the [later] auditory yes/no study reports most patients at chance online [3]"; table M08 "No later spelled output in CLIS; [3] (2024)"; `standing.today`.
   Evidence: Séguin et al. 2024 [3] describe their patients as "clearly conscious and with residual means of communication" (Discussion). They mention CLIS only through other people's work. Citing [3] for a claim about CLIS output is a misattribution. A matched later study exists: Liu, Racz, Lalji, Millán, "EEG-Based Auditory BCI for Communication in a Completely Locked-In Patient Using Volitional Frequency Band Modulation", arXiv:2507.00305 (30 Jun 2025) [later]. In it, an ALS patient in CLIS gave auditory-guided yes/no answers only: assistive questions were above chance in every session, and general-knowledge questions were at chance in two of four. This study supports the standing, but the review neither names it nor brings "today" past 2024.
   Fix: cite arXiv:2507.00305 as the [later] CLIS comparator in the Verdict, the M08 state-of-the-art line, the table cell and `standing.today` ("a 2025 auditory EEG study in CLIS still reports yes/no answers only"). Keep [3] only as a non-CLIS auditory result, worded that way. Replace "As of 2024" with the current date.

3. **Major. The CLIS prior count is wrong and incomplete. It is the headline usual-approach count.**
   Text at fault: "All 5 earlier studies with a participant in CLIS obtained binary answers at most"; Appendix "Prior studies with a CLIS participant: 5, all binary answers ... Usual design: binary answers, 5 of 5 (confirmed)"; table M08 "Binary yes/no answers; of 5 prior CLIS studies (5)".
   Evidence: the audit's own note says one of the five (Murguialday et al. 2011) had no communication. So "all binary answers, 5 of 5" contradicts the audit; the true figure is binary answers 4 of 5, none 1. At least one earlier CLIS communication study is also missing: De Massari et al., "Brain communication in the locked-in state", Brain 136(6):1989–2000 (2013). It used EEG semantic classical conditioning with a CLIS patient, with accuracies up to about 70% in some sessions. Hill et al. 2006 (IEEE TNSRE; EEG/ECoG in completely paralysed users, no communication) is a further candidate. The five also include the retracted Chaudhary 2017; the prose says so, but the count does not. The verdict does not change, because none of these studies spelled text.
   Fix: screen De Massari 2013 and Hill 2006 by the inclusion rule. Recount as, e.g., "6 earlier CLIS studies: binary answers 4 (one retracted), no communication 2, text 0". Update the table cell (matched/n), the Appendix and `standing.basis`.

4. **Minor. The M04 population misses earlier auditory-only spellers and auditory BCIs in ALS, so "auditory 5 of 20" undercounts.**
   Text at fault: "Auditory operation preceded this paper in 5"; Appendix "visual 14, auditory 5".
   Evidence: there are earlier ALS studies with auditory-only operation, for example Kübler et al. 2009, "A brain–computer interface controlled auditory event-related potential (P300) spelling system for locked-in patients", Ann. N. Y. Acad. Sci. 1157:90–100, and Nijboer et al. 2008, "An auditory brain–computer interface (BCI)", J. Neurosci. Methods 167:43–50. Both fall under the stated inclusion rule. Kübler 2009 is an auditory-only speller in ALS, which is the closest prior to this paper's M04 design and strengthens `standard`.
   Fix: add these studies, recount (or bound the denominator as a lower limit) and name Kübler 2009 as the closest auditory-speller prior.

5. **Minor. The M04 state-of-the-art line and cell do not name a best result.**
   Text at fault: "In 2024 the [later] auditory study [3] reached 100% online only in two people with ALS, with most patients at chance"; table M04 "[3] (2024): auditory yes/no, most patients at chance".
   Evidence: this is a mostly negative non-CLIS result, not the best auditory-operation result on the same task and condition.
   Fix: name the best matched auditory result (for example, the 2025 CLIS study in finding 2 for CLIS, or the best auditory speller in ALS for LIS). Otherwise set the cell to "–".

6. **Minor. The outside-CLIS rate comparison is stale.**
   Text at fault: "Outside CLIS, intracortical typing by a person with ALS reached 24.4 correct characters per minute in 2017 [8]".
   Evidence: later intracortical speech BCIs in people with ALS are far faster: Willett et al. 2023, Nature 620:1031 (62 words/min), and Card et al. 2024, NEJM 391:609. A "State of the art" line must give the best result today.
   Fix: say "in 2017" explicitly as the prior anchor and add the [later] ALS speech-BCI rates. Or drop the outside-CLIS state-of-the-art sentence, since that condition is not matched.

7. **Minor. Quote fidelity for the first public version.**
   Text at fault: "intelligible on 20 of 42 speller days".
   Evidence: the notes p2 quote says "comprehensible output ... on 20 of 42 days".
   Fix: write "comprehensible" for v1, or say that the v1 wording differs.

8. **Minor. Feedback mapping wording.**
   Text at fault: "maps a spike-rate average of one to four channels to a tone (Discussion)".
   Evidence: Methods: "Selected channels' normalized SRMs were then summed and linearly mapped to the range of 120–480 Hz".
   Fix: write "the summed normalized spike rate of one to four channels (Methods)".

9. **Minor. Appendix figures do not reconcile.**
   Text at fault: "Candidates: 248 records (... 139 records, 101 unique studies; a further 94 records ...; works in the target's reference list)"; M04 "Known-item recall: 1.0".
   Evidence: 139 + 94 = 233 <!--calc-->. The remaining 15 records are not stated, and the M04 recall has no denominator.
   Fix: give the reference-list count so that the parts sum to 248, and give the M04 recall as "k of n".

10. **Minor. Length check.**
    Evidence: counting everything before "## Appendix" with the 13-components table and citation links shortened to [n] gives about 7,190 characters <!--calc-->.
    Fix: confirm that the gate's count excludes the table. If it does not, trim to 7,000 or fewer; the fixes above would also shorten the Verdict.

Checked and correct:
- All nine DOIs and arXiv/medRxiv/bioRxiv ids match their titles, venues and years. The PLOS Biology retraction is doi:10.1371/journal.pbio.3000607, dated December 2019.
- Guger 2017: 3 CLIS patients, VT3 9/10 and 7/10, 38 s per question. The target does not cite it; Okahara 2018 is cited.
- Pandarinath T6 free typing 24.4 ccpm; Vansteensel 33 s per letter with word prediction; the ratios 1.7× and 23×.
- The 250 ms vs 500 ms hold, the EOG last-use date, and the authors' own caveats on the CLIS definition and on multichannel decoding.
- Willett 2021 is correctly labelled [concurrent] (bioRxiv, 2 Jul 2020).
- No pipeline vocabulary before the Appendix; no M12 section.

Count: 10 findings (3 major, 7 minor).
