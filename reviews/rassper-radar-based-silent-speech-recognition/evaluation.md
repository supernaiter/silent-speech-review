Evaluator: a language model separate from the writer

# Evaluation: RaSSpeR: Radar-based Silent Speech Recognition (isca-ferreira21_interspeech)

Date: 2026-12-11. Inputs: rassper-radar-based-silent-speech-recognition.md, verdict.json, .slots.json, .json, extra.json, the three audits, claims.md, notes.json, plan.json. Sources checked: target source text (ISCA PDF text, sha256 20ab2c5c...), Shin and Seo 2016, Ferreira et al. 2022 (Sensors), Lee et al. 2023 (arXiv 2312.09572), Amini Digehsara et al. 2022, Wagner et al. 2022 (Sci. Rep., wiki doi-10.1038-s41598-022-07842-9), Hameed et al. 2022 (wiki pmc-9452506-rflip) reference list, Wen et al. 2020 abstract (Semantic Scholar / OpenAlex), Crossref for all nine DOIs.
Gate rerun: check_review.py 0 FAIL, 0 WARN, body 6,916 characters.

## Findings

1. **Major: the prior population leaves out known RF recognizers, so every "1 of 1" count is wrong.**
   Text at fault: Appendix "13 included studies besides the target: 1 prior ... Earlier RF studies outside the collection, known from citing papers: Eid and Wallace 2009, Birkholz et al. 2018, Wen et al. 2020"; M05/M06/M12 "1 of 1 prior study (confirmed)"; M05 Usual approach "The one earlier radar word recognizer in the Appendix population used IR-UWB ... other RF recognizers put a UWB antenna 1–2 cm from the mouth [7] or antennas on the skin [8]".
   Evidence: the inclusion rule covers microwave antennas and Wi-Fi channel sensing. Eid and Wallace 2009 ran a recognition experiment on ten words (digits) with template matching (Shin 2016 §1; Wagner 2022 Introduction: "proof-of-principle recognition experiment on ten english digits"). Birkholz et al. 2018 recognised 25 silent phonemes with on-skin antennas (89% in Ferreira 2022 Table 1; 93% subject-specific in Possamai de Menezes 2022 §1). Wang et al., "We can hear you with Wi-Fi!" (MobiCom 2014 / IEEE TMC 2016, doi 10.1109/TMC.2016.2517630, cited by Hameed 2022 ref. 22) is a prior Wi-Fi lip-motion word recognizer. The review's own M05 opening calls [7] and [8] "other RF recognizers", which contradicts "1 of 1" in the same section. The lessons say that known studies without source text must still be counted as studies without source text.
   Fix: count Eid 2009, Birkholz 2018 and Wang 2014 as prior studies without source text. That gives 4 prior studies, 1 of them with source text. Restate the designs over 4: contactless reflection radar 2 (Eid, Shin), on-skin transmission 1, Wi-Fi 1, FMCW 0; template matching 2 of 4 (Eid, Shin). Update slots `n`, extra.json and the Appendix. Rewrite "The one earlier radar word recognizer" so that it agrees.

2. **Major: Wen et al. 2020 is described more strongly than any source supports, and the open item from verification_status reaches the text as fact.**
   Text at fault: Verdict "FMCW millimetre-wave sensing of silent speech was shown in 2020 without a recognition test [4], [5], uncited"; M05 "Wen et al. sensed silent speech with a dual FMCW and continuous-wave millimetre-wave radar in 2020 [4], [5]"; M05 "The claim of 'a first exploration of FMCW radar' (§1) holds only for recognition"; slots M05 note "FMCW sensing of silent speech shown in 2020".
   Evidence: the only source for "FMCW" is one passage of a later paper (Lee 2023 §II: "a customized radar sensor capable of dual FMCW and CW modes", "speech movements"). Wagner 2022, also later, describes the same work as "qualitative CW interferometric displacement measurements during speech with a frequency of 120 GHz". Wen's own abstract says "a compact custom-designed 120 GHz interferometric radar system" and "silent-speech commands", and does not mention FMCW. So the FMCW attribution rests on one secondary description that another one contradicts. extra.json `open` concedes that Wen, Eid and Birkholz "are characterised from the passages of later papers", but the body states these points without qualification. "Uncited" is also ambiguous: [5] is [later] and could not have been cited.
   Fix: "Wen et al. 2020 tracked mouth displacement during silent commands with a 120 GHz interferometric radar and reported distinct patterns, without a recognition test [4]; the paper does not cite it." Drop "FMCW" from every Wen sentence and the slot note, or add an abstract-level source that supports it.

3. **Major: the M05 verdict `standard` conflicts with the review's own concession and the verdict rule.**
   Text at fault: M05 "The claim of 'a first exploration of FMCW radar' (§1) holds only for recognition ... Verdict: standard"; Verdict "it is standard: contactless radar word recognition existed".
   Evidence: the review grants that FMCW radar word recognition is new. Its own Appendix gives "FMCW 0 of 1", which is 0 of 4 after finding 1. SKILL.md step 4 says that a component which existed elsewhere but is first made to work for this task is `ahead` under (c) or (a), not `standard`. "Contactless radar recognition existed" is an argument about capability, but the topic was defined as "radar waveform and placement", so the design is the unit being judged.
   Fix: either set M05 to `ahead` (first demonstration of FMCW radar word recognition, with Shin 2016 as the closest prior and Wen 2020 as sensing without recognition; one-session repetition over 3 speakers), or redefine the topic as "contactless radar" in the plan and the Appendix and say explicitly why the waveform change does not count as a design difference. The same choice applies to `short`.

4. **Major: "Bagging leads Random Forest by 0.010 against a fold spread of 0.092" uses the wrong yardstick, and "fail" goes further than the evidence.**
   Text at fault: Verdict "Both comparative conclusions fail (M12): Bagging leads Random Forest by 0.010 against a fold spread of 0.092"; M12 "Two named conclusions fail".
   Evidence: the Table 1 caption says M, SD and max are computed "while considering the results for three speakers". The 0.092 SD therefore pools speakers and folds, and the speaker gap (0.915 vs 0.740) dominates it. It is not a fold spread and not a paired spread. Stronger evidence exists in Table 1: RF beats BAG for Speaker 2 (0.760 vs 0.740). Without the author-speaker, RF averages 0.783 against BAG 0.781<!--calc-->, so the ranking flips.
   Fix: "Bagging's lead over Random Forest (0.826 vs 0.816) reverses for Speaker 2 and without the author-speaker, and was picked from five classifiers with no held-out selection data (Table 1); 'best' is not established." Replace "fail" with "are not supported".

5. **Major: the "comparable or superior" critique misreads the claim and misses the paper's own contrary numbers.**
   Text at fault: M12 "The 'comparable or superior' claim (§5) sets 0.826 against 75% ... and 83% ... and the 83% is higher"; Verdict "'comparable or superior' to other modalities rests on numbers with no stated protocol".
   Evidence: 82.6% vs 83% is "comparable" as worded, so that number does not undo the claim. The review misses two things in the paper. First, §2 reports 93.8% for the multimodal combination "on the same corpus", which is far above 0.826 and left out of the §5 comparison. Second, there is an internal inconsistency: §2 gives 71.4% "for the Video and Depth combination", while §5 gives 71.4% for Video alone. §2 also says DTW and KNN were used on the same corpus, so "no stated protocol" should read "no stated speakers, sessions or splits".
   Fix: base the M12 point on the protocol mismatch, the omitted 93.8% and the §2/§5 inconsistency, and add the inconsistency to "Where the claims outrun the evidence".

6. **Major: the concurrent extension's held-out-speaker results are reported selectively.**
   Text at fault: Verdict "two held-out speakers at 47.30% and 43.40% [6]".
   Evidence: Ferreira 2022 §4.3 and notes entry f8 give the other two held-out speakers at 80.50% (Speaker 1, BAG) and 81.80% (Speaker 4, BAG). Quoting only the two lowest of four results overstates the collapse. Hameed 2022 and Possamai de Menezes 2022 cite the 81.80% figure as the extension's speaker-independent result.
   Fix: "held-out speakers ranged from 43.40% to 81.80% (two of four below 50%) [6]".

7. **Minor: the closer later state of the art on the matched condition is not named, and the M12 SOTA cell compares a different condition.**
   Text at fault: Verdict "today a learned IR-UWB network reaches 91.1% on 50 words with sessions held out, for one participant [3]"; State-of-the-art cells for M05, M06 and M12.
   Evidence: Lee et al. 2023 [5] (Table 2, upper position, FERASEC + DNN–HMM) report 88.95% on 25 silently spoken words over 4 participants, with per-speaker LOOCV within a session. That is the same kind of protocol as the target (multi-speaker, within session). Lee 2025 is one participant with held-out sessions. In the M12 cell, a held-out-session single-participant result is not the target's condition.
   Fix: give both in the Verdict (matched condition: 88.95%, 25 words, 4 speakers [5]; hardest protocol: 91.1%, 50 words, held-out sessions, one participant [3]). Set the M12 cell to "–" or label the condition explicitly.

8. **Minor: the Appendix contains process wording and whole-collection totals.**
   Text at fault: "Earlier RF studies outside the collection, known from citing papers"; "Counts: slot-filled 7,329 (M05), 7,345 (M06) and 6,960 (M12) unique studies".
   Evidence: these are process notes (the lessons list "outside the count" and similar phrases). Whole-collection slot totals are not design counts for this population (writer brief, 2026-11-25).
   Fix: list these works as prior studies without source text (finding 1) and drop the whole-collection totals, or label them as unrelated to the design counts.

9. **Minor: `short` and the M04 wording.**
   Text at fault: `short` "the paper never states the speech was silent".
   Evidence: the paper calls the task silent speech throughout (title, §1, §5). What it never states is whether the words were mouthed or voiced. The M04 `not_reported` verdict itself is correct: §3.2 says "only asked to speak at a normal rhythm", and there is no voicing instruction or audio. The text could support it further with §3.3 "while still speaking in a normal way", §5 "received no other indication than to speak normally", and the same instruction in the concurrent extension ("speakers were asked to speak at a normal rhythm").
   Fix: "...and the paper never says whether the words were mouthed or voiced." Add the §3.3 and §5 quotes to the M04 bullet.

10. **Minor: the critique of the best-fold value is overstated.**
    Text at fault: "The best single fold, 0.955 (§4), is reported as a result; a maximum over folds is not an estimate."
    Evidence: §4 labels it as "the maximum accuracy of 0.955 for a specific k-fold iteration", and the abstract and conclusions use 0.826. The authors label it honestly.
    Fix: drop the bullet, or keep it only as a note that a max column carries no information.

11. **Minor: an inference is stated as fact.**
    Text at fault: "picked from five classifiers on the same folds with no held-out selection data".
    Evidence: the paper does not say that the folds were shared across classifiers (notes t32 records that fold construction is unstated).
    Fix: drop "on the same folds", or mark it as an inference.

12. **Minor: the audit read entries conflict with the Appendix.**
    Text at fault: the M05 audit `read_fulltext` lists arxiv-2312.09572 and isca-aminidigehsara22-radarheadset with role `prior`, but the Appendix says "at the passage" and extra.json `papers_read_fulltext` omits them.
    Evidence: these two entries are secondary passages about Wen and Birkholz, not deciding priors read in full.
    Fix: label them as passage reads in the audit so that the read count and the deciding-prior status agree.

13. **Minor (verified, no change needed): citations.** All nine DOIs match their titles, venues and years in Crossref (Eid and Wallace, AWPL 8, 2009, 1414–1417; Wen, IMS 2020, 779–782; Birkholz, TASLP 26(12), 2018; Lee and Yu, ICCE-Asia 2025; and the others). The [concurrent] label for Ferreira 2022 (published 2022-01-14) and the [later] labels are correct against the 2021-08 first-public date. Wen 2020 (2020-08) is correctly prior.

Count: 13 findings (6 major, 7 minor, of which 1 is a no-change confirmation).
