# Triage of the evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Interspeech 2004 Sec. 1: "the used method is similar to that proposed by Woodland et. al,[6], but the object is different"; ref. [6] Woodland, Pye, Gales, ICSLP 1996, pp. 1133-1136 (doi:10.21437/ICSLP.1996-252). | Verdict; M03 evidence and verdict line; Appendix; refs (woodland1996iterative); slots M03 note; audit dated_counts (outside_population_prior); notes p17. M03 stays standard. |
| 2 | accept | Target PDF p. 266, Fig. 8 data table, MV row: 87.61 at five iterations (rendered page checked); Fig. 12 gives 87.6, so the figures agree. 88.62 - 87.61 = 1.01. | Claims section (Fig. 8/12 clause removed; "about one point (87.61%)"); slots M12 note; plan; notes t29 corrected, t57 removed, t63 added. |
| 3 | accept | Interspeech 2004 uses the stethoscopic NAM microphone (title, Abstract); 93.5% (Abstract; Sec. 2.3; Figs. 10-11), 710 adaptation and 24 clean test utterances. | Verdict first sentence; standing.today; M03 state-of-the-art line; slots M03 sota cell; audit state_of_the_art_stethoscopic key; notes p18-p20. |
| 4 | accept | Itoh 2001 is known from its abstract only, which gives no pass count. | M03 ("None of the 2 ... with a known pass count"); Appendix; audit prior_design; verification_status. |
| 5 | accept in part | Fig. 11 MLLR+MAP from normal-speech models: 0.5, 81.2, 89.7, 91.4, 93.5, 92.2, 92.7 for iterations 0-6, so the peak is at four passes, not three; 92.7 at six confirmed. | M03 ("93.5% with MAP added, peaking at four passes (92.7% at six)"); notes p18. |
| 6 | accept | The target does not state that its test matches Nakajima's. | M03 verdict line: "on the same 72-utterance test design". |
| 7 | accept | Fig. 5 legend reads MV (p. 266). | Claims section bullet now names data, passes and regression classes only; notes t64. |
| 8 | accept | Sec. 3.3: "might be considered to be comparable". | Full quote in the claims section; the Verdict calls it hedged comparability. |
| 9 | accept | Tatara reports a recognition rate on 4 other speakers; the target reports word accuracy. | M03: "(different metric and speakers)". |
| 10 | accept | [5] has the same five authors as the target. | Verdict: "taken up within a year" (no "others"). |
| 11 | no change | Confirmations only. | – |

Counts: 9 accepted, 1 accepted in part, 0 rejected, 1 no change needed. Standing unchanged: below the best at publication (88.62% against 90.83%); today 93.9% (silicone microphone) and 93.5% (stethoscopic microphone).
