Evaluator: a language model separate from the writer

# Evaluation: Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography (Wand and Schultz, BIOSIGNALS 2009)

Sources checked: the target's source text and rendered PDF page 6 (Figs. 4 and 5); the source texts of Jou et al. 2006 (Interspeech), Jou et al. 2007 (ICASSP, doi:10.1109/ICASSP.2007.366934), Wand et al. 2007, Walliczek et al. 2006, Maier-Hein et al. 2005, Manabe et al. 2003, Chan et al. 2002, Wrench and Richmond 2000, Suppes et al. 1997, Meltzner et al. 2008 (Interspeech, concurrent), Le et al. 2026 (arXiv 2609.21288v1) and Benster et al. 2024. I also checked all DOIs against the DOI records and ran check_review.py (0 FAIL, 1 WARN for the read budget, 6,892 body characters).

## Findings

1. **major: the "best earlier continuous EMG result" is wrong.**
   - Text at fault (Verdict, and `standing.basis` in verdict.json): "the best earlier continuous EMG result, 32% WER, is speaker-dependent with about 10 times the training data [2]".
   - Evidence: on the same speaker, the same 380/120-sentence data and the same 108-word decoding list, two earlier papers report lower WER:
     - Jou et al., ICASSP 2007 (doi:10.1109/ICASSP.2007.366934): "improve the word error rate by 11.8% relative from 33.9% to 29.9%" (Abstract). This paper is a member of the review's own prior population.
     - Wand et al., Interspeech 2007 [9]: "the best wavelet transform slightly outperforms the optimized features with 30.9% word error rate compared to 32%" (Abstract).
   - The 32% figure is the target's own phrase, "The baseline performance of the speaker-dependent EMG recognizer is 32% WER" (Sec. 1). It is Jou 2006's number, not the best one available before the target.
   - Fix: write "the best earlier continuous EMG result, 29.9% WER [Jou et al. 2007] (30.9% with wavelet features [9]), is speaker-dependent on one speaker with about 10 times the per-session training data". Add Jou 2007 to the references, and make the same change in verdict.json `basis`.

2. **minor: the first-demonstration `ahead` for M03 holds, but its basis has gaps and leaves out the authors' own claim.**
   - Text at fault: "none tests a speaker left out of training (Appendix)" and "Continuous decoding on a held-out speaker is thus a first demonstration (Appendix)".
   - Evidence that the claim holds:
     - The read priors are all per-speaker: Chan 2002 (two subjects), Manabe 2003 (three subjects), Maier-Hein 2005 (session adaptation within each speaker; "speaker independence is not crucial"), Jou 2006, Jou 2007 and Wand 2007 (one speaker each), and Walliczek 2006.
     - The concurrent Meltzner et al. 2008 (Interspeech, 9 speakers) is speaker-dependent and says "our ability to recognize voiced and mouthed speech is limited to the speaker-dependent case" (Sec. 4). It is useful supporting evidence that the review does not cite.
   - The gaps:
     - (a) Two multi-speaker sEMG priors are left "unresolved": Manabe and Zhang 2004 (10 speakers) and Jorgensen and Binsted 2005 (5 speakers, per Meltzner 2008, Sec. 1). Nothing in the review shows they tested only within speakers.
     - (b) Lee 2008 (IEEE TBME 55:930-940, 60 Korean words, 8 speakers) is missing from the prior population, although it is first public before the 2008-07 cutoff. So is Chan et al. 2001 (MBEC). I found no claim of a cross-speaker test in either, but neither is classified.
     - (c) The authors make this claim themselves: "This paper reports for the first time EMG-based recognition results on continuously spoken speech comparing speaker-dependent, speaker-adaptive, and speaker-independent acoustic models" (Sec. 1; also the Abstract). The review credits it only to its own Appendix.
   - Fix:
     - Resolve or classify Manabe and Zhang 2004, Jorgensen and Binsted 2005, Lee 2008 and Chan 2001. All are isolated-word systems, so at worst the claim narrows to continuous decoding, which the review already states.
     - Cite Meltzner 2008 as [concurrent].
     - Attribute the "first" claim to the authors (Sec. 1) and say the field search confirms it.

3. **minor: values read from Fig. 4 are not labelled as read from the plot.**
   - Text at fault (Verdict, M03 section, verdict.json `standing.paper`): "about 83% WER unadapted and about 66% after MLLR adaptation on one session ... (Fig. 4, Sec. 4.1)". The derived "adaptation is about 9 points worse<!--calc-->" rests on them.
   - Evidence: the text gives only 57.27% (Sec. 4.1). The Average markers in Fig. 4 sit at about 83% (cross-speaker) and about 66% (cross-speaker plus adaptation), so the values are right, but a reader cannot tell that they come from a chart. The slots.json M03 note "(Fig. 4)" has the same issue.
   - Fix: write "about 83% and about 66% WER (read from Fig. 4)" at first use, and in verdict.json.

4. **minor: the 31.9% "today" figure is not like-for-like.**
   - Text at fault: "today held-out-speaker sEMG decoding reaches 31.9% WER after calibration, on a closed 50-sentence corpus where it rises to 99.9% once the test sentences leave training [3]". The M03 table cell reads "31.9% WER on held-out speakers, closed 50-sentence corpus".
   - Evidence: in Le et al. 2026, 31.9% is measured on test sentences that also appear in training (Table "Held-out trials, closed-corpus condition"). The data are Aloud plus Mimed, and decoding uses an external KenLM with fixed weights (Sec. on decoding). The target tests on sentences outside its training set ("base" sentences, Sec. 2) with a decoding list of 101 test words and a trigram LM of perplexity 24.24 (Sec. 3.5).
   - The closer condition is therefore Le's unseen-sentence figure, 99.9% WER. Even that differs in LM and vocabulary, so neither Le figure is directly comparable to the target's about 66%. The review reports both numbers, which is good. But it leads with 31.9%, and the table shows only 31.9%, which implies progress on the target's condition.
   - Fix: lead with "no like-for-like later result". Give 99.9% (unseen sentences, open KenLM) as the nearest condition and 31.9% as the seen-sentence closed-corpus figure. In the table, either add "(test sentences seen in training)" or use "–".

5. **minor: M06 is consistent with Walliczek 2006, but its usual-approach count is inconsistent and the strongest Walliczek figure is omitted.**
   - Checked and correct:
     - Walliczek et al. 2006 trained context-dependent triphone and clustered (CL) phoneme models on non-audible EMG words (Secs. 4.4, 5.1, Table 2).
     - The target cites it only for frame size (Sec. 3.2), and it shares a co-author (Schultz).
     - So "the first report ever on context-dependent modeling for an EMG recognizer" (Sec. 4.5) is contradicted, and the `standard` verdict with "new is the use in continuous surface-EMG decoding" does not contradict that statement; it follows from it.
   - Issues:
     - (a) The table's usual-approach cell, "Whole-word or context-independent units (7)", conflicts with the prose. The prose counts 7 whole-word or isolated-unit systems plus 3 context-independent continuous systems, which is 10 of 11.
     - (b) The quoted "from 60.5% to 69.1% word accuracy (Table 2 there)" is the feature-A row. With feature B, the clustered models go from 67.3% to 79.8%.
     - (c) Rule c in SKILL.md allows `ahead` for a first demonstration. The section should say in one clause why context-dependent units in continuous EMG decoding are not counted as one: they were transferred from Walliczek 2006 and Wrench 2000, and the gain was shown only on a pooled model with no spread.
   - Fix: change the cell to "Whole-word or isolated units (7 of 11); context-independent phones in continuous decoding (3 of 11)". Cite "60.5% to 69.1% (feature A) and 67.3% to 79.8% (feature B)". Add the one-clause reason.

6. **minor: the known-item recall counts the target itself.**
   - Text at fault (Appendix, M03): "Known-item recall 1.0 (4 of 4 surface-EMG decoders known to test held-out speakers after pretraining on others)".
   - Evidence: the audit's seed list includes doi-10.5220-0001549601550162, the target, alongside fnbot 2022, Scheck and Le 2026.
   - Fix: report "3 of 3 (target excluded)", or state that the target is one of the seeds.

7. **minor: the archive link for reference 6 points to a different work.**
   - Text at fault: reference 6 is Scheck et al., EMBC 2024 (doi:10.1109/EMBC53108.2024.10781707, DOI verified), but its archive link goes to doi-10.26092-elib.5498, a 2026 dissertation.
   - Fix: link the dissertation as a separate source, or drop the link and state that the EMBC paper is summarized in the dissertation.

Other checks, no finding:
- All 11 DOIs and arXiv ids match their titles, venues and years.
- 57.27%, 68.92%, 60.97%, 11.5%, 32.0%, 108 words, 380 sentences, 24.24 perplexity, the Suppes 16 and 18 of 35, and Benster's 3.7% and 12.2% all match their sources.
- Fig. 5 shows adaptation better only at 10 sentences (about 75% against 80%).
- "Speaker-dependent ... better ... for most of the speakers and sessions" is quoted correctly (Sec. 4.3). In my reading of Fig. 4, adaptation wins in about 6 of 26 sessions.
- The Sec. 4.4 "120 words" against sentences point is correct.
- There is no banned wording before the Appendix or in the JSON values, and `short` has no slot codes.

Count: 7 findings (1 major, 6 minor).
