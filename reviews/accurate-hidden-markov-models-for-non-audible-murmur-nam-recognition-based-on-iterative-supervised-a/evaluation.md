Evaluator: a language model separate from the writer

Evaluation of `accurate-hidden-markov-models-for-non-audible-murmur-nam-recognition-based-on-iterative-supervised-a.md` (Heracleous et al., ASRU 2003, doi:10.1109/ASRU.2003.1318406).

What I checked: the target PDF in the wiki folder (NAIST repository copy, sha256 54da9af7…; it is the ASRU 2003 article itself, pp. 265-267 of the printed proceedings). I rendered pages 2-4 at 110 and 300 dpi to read the figure data tables. I also checked Nakajima ICASSP 2003 and Eurospeech 2003 (Table 1, Sec. 4.5), Heracleous Interspeech 2004 (Secs. 1-2.4, Figs. 7-12), Heracleous sOc-EUSAI 2005 (both wiki copies), Tatara ICSLP 2002 (Sec. 5.3), Jou Interspeech 2004 (Sec. 3.7), Nakamura Interspeech 2006, the Itoh ASRU 2001 abstract (from OpenAlex, verbatim), and Crossref records for all eight DOIs. check_review.py: 0 FAIL, 0 WARN, body 6,794 characters.

## Answers to the specific questions

- **Is "below the best" vs Nakajima ICASSP 2003 (90.83%) on the same test set and design?** Same design, very probably the same set, but the set is not shown to be the same. Nakajima Table 1 has 24 sentences in each of three conditions (quiet, Bach music, TV news), 72 in total, pooled Acc 90.83, from one male speaker, scored with the Dictation Toolkit scripts and the Julius 20k 3-gram. The target uses "72 NAM utterances, recorded under several conditions (quite, background music, TV-news)" with the same toolkit (Secs. 3.1, 3.2). The review states this gap correctly in `standing.basis` and in the Appendix. The label is acceptable.
- **Is a retraining result with 6x data a fair yardstick?** For *standing* it is the right yardstick. Standing compares the headline with the best prior result on the same task and test, and amount of training data is the variable the paper trades on, not part of the test condition. The review says so openly ("with one sixth of the murmur data"). It is not a matched *method* comparison, though. No prior work retrains at 350 utterances, and model type differs as well (monophone vs 3,000-state PTM). The review overreaches in one place, where it calls this "the matched test" (finding 6).
- **"Best today 93.9% (2005)": conditions.** The conditions are reported correctly: silicone NAM microphone, MLLR+MAP over several iterations, 350 training and 48 clean test utterances, one male speaker, 88.9% with the stethoscopic microphone (sOc-EUSAI 2005, Sec. 2.1, Fig. 4). The comparison is not same-condition, though (different sensor, clean-only 48-utterance test), and for the stethoscopic sensor the review cites 88.9% when its own reference [5] reports 93.5% (finding 3).
- **Itoh 2001 from the abstract only: is the counterexample sound?** It is sound for what it is used for. The abstract (verified verbatim) says normal-speech HMMs adapted with whispered speech by MLLR reach 56% against 60% for whisper-trained HMMs and 63% with MLLR. That shows MLLR transfer from normal to unvoiced speech predates the target. The abstract cannot support the "0 of 3 repeat the adaptation pass" count (finding 4). The bigger gap is elsewhere: iterative MLLR itself predates the target, and the group says so (finding 1).

## Findings

1. **Major: novelty of repetition overstated; prior iterative MLLR missed.**
   - Text at fault: "what is new is repeating the adaptation pass on the same data. That repetition is the real finding" (Verdict / `position`). Also "None of the 3 earlier studies reports repeated adaptation passes" (M03).
   - Evidence: the same group's Interspeech 2004 paper [5] (Sec. 1, ¶ before Fig. 6) states: "the used method is similar to that proposed by Woodland et. al,[6], but the object is different". Its ref [6] is Woodland, Pye, Gales, "Iterative Unsupervised Adaptation Using Maximum Likelihood Linear Regression", ICSLP 1996, pp. 1133-1136. sOc-EUSAI 2005 repeats this (ref [12]). Iterating MLLR on the same data to refine the alignment was therefore an existing technique for normal speech. The target cites only Leggetter & Woodland 1995. The "0 of 3" count is true only inside the unvoiced-speech population.
   - Fix: reword along these lines: "What is new is applying repeated MLLR passes, known for normal speech [Woodland et al. 1996], to the large normal-to-murmur mismatch; the group itself later called the method similar to Woodland et al. (Interspeech 2004, Sec. 1)." Add Woodland 1996 as a prior (labelled as cited by [5]) and keep M03 `standard`. Keep "repeated adaptation passes 0 of 3" but state that the bound is unvoiced-speech recognizers.

2. **Major: misread figure value, which creates a false internal inconsistency and a wrong selection-effect size.**
   - Text at fault: "Figures disagree: five passes give 87.81% in Fig. 8 and 87.6% in Fig. 12". Also "The effect is under one point (87.81% at five passes, Fig. 8)". The latter is echoed in the plan and M12 note ("Selection moves the headline by under one point").
   - Evidence: the data table under Fig. 8 (p. 266, MV row) reads -0.81, 65.34, 80.85, 85.8, 87.17, **87.61**, 88.62. This is clear at 300 dpi. Fig. 12 gives 87.6, so the two figures agree. 88.62 - 87.61 = 1.01 points, which is just over one point. notes.json t-item at line 392 (5:87.81) and the "does not reconcile" note at line 756 are a misreading.
   - Fix: delete the Fig. 8/Fig. 12 clause; keep only the Fig. 9 one-utterance/one-class point. Change "under one point (87.81% …)" to "about one point (87.61% at five passes, Fig. 8)<!--calc-->". Correct the M12 slot note the same way, and correct notes.json.

3. **Major: "today" for the paper's own sensor understated; [5] gives 93.5% with the stethoscopic microphone.**
   - Text at fault: "where the stethoscopic microphone used here gave 88.9% [3]" (Verdict, `standing.today`). Also the M03 State-of-the-art line, "With this paper's stethoscopic microphone it reports 88.9%."
   - Evidence: Interspeech 2004 [5] uses the stethoscopic NAM microphone (Fig. 6, "NAM microphone (Nakajima et al. 2003)"), 710 adaptation and 24 clean test utterances from a male speaker. It reaches 93.5% with iterative MAP from NAM-retrained PTMs (Sec. 2.3, Fig. 10), and 93.5% at three passes of MLLR+MAP from normal-speech PTMs (Fig. 11, 92.7% at six). The best stethoscopic-sensor dictation result is therefore 93.5% (2004), not 88.9%. The M03 State-of-the-art cell (93.9%, silicone sensor, clean 48-utterance test) is also not the same condition as the target's pooled noisy 72-utterance stethoscopic test.
   - Fix: write "today: 93.9% (silicone microphone, 48 clean test utterances, 2005) [3]; with the stethoscopic microphone, 93.5% from 710 adaptation utterances (24 clean test utterances, 2004) [5]". Name both conditions in the M03 state-of-the-art line and in the table cell.

4. **Minor: the design count treats an abstract-only study as a known zero.**
   - Text at fault: "repeated adaptation passes 0 of 3" (Appendix) and "None of the 3 earlier studies reports repeated adaptation passes" (M03).
   - Evidence: for Itoh 2001 only the abstract was available, and it gives no pass count. The JSON `prior_design_note` admits this ("its abstract gives no iteration count").
   - Fix: "0 of 2 with known pass count; 1 (Itoh 2001) unknown". Alternatively, state that the Itoh entry rests on its abstract.

5. **Minor: misdescription of [5]'s 93.5% result.**
   - Text at fault: "normal-speech initial models reached 90.3% against 89.7% from murmur-retrained ones, and 93.5% with MAP added [5]" (M03).
   - Evidence: in [5], MLLR+MAP from normal-speech models peaks at 93.5% after three iterations and falls to 92.7% at six (Fig. 11). Iterative MAP alone from NAM-retrained models gives 93.5% at six (Fig. 10). The reader would assume six iterations and a normal-speech start.
   - Fix: "and 93.5% after three passes with MAP added (92.7% at six; the same 93.5% from murmur-retrained models with MAP alone)".

6. **Minor: "matched test" overclaims.**
   - Text at fault: "Verdict: standard: MLLR transfer to unvoiced speech predates the paper, and on the matched test the result stays below retraining" (M03).
   - Evidence: as the review itself says in `standing.basis`, the target does not state that its test utterances or speaker match Nakajima's. Model type (monophone vs PTM) and data (2,100 vs 350) also differ.
   - Fix: "on the same 72-utterance test design".

7. **Minor: wrong claim that the transform type differs between the monophone and tied-mixture headlines.**
   - Text at fault: "The headline pair differs in data, passes and transform (350, six, means and variances against 200, five)" (claims section).
   - Evidence: the Fig. 5 monophone iteration chart is labelled "MV" (p. 266), so both transform means and variances.
   - Fix: "differs in data and passes (350 and six against 200 and five) and in regression classes".

8. **Minor: the "comparable" claim is quoted without the authors' hedge.**
   - Text at fault: "The weakest claim is that murmur and normal speech end "comparable" (Sec. 3.3)".
   - Evidence: Sec. 3.3 reads: "the best results of the two cases might be considered to be comparable". The lessons require claims quoted in full.
   - Fix: quote it as "might be considered to be comparable". The error-rate point (2.6 times<!--calc-->: 11.38/4.3) stands.

9. **Minor: cross-metric and cross-task comparison.**
   - Text at fault: "Unadapted tied-mixture models score -0.81% (Fig. 8), a mismatch worse than the 27% that normal-speech models gave on whisper [7]".
   - Evidence: Tatara Sec. 5.3 reports a speaker-independent "recognition rate" (metric undefined; on 200 sentences from 4 speakers). The target reports word accuracy with insertions, which allows negative values. These are not like-for-like.
   - Fix: add "(different metric and speakers)". Alternatively, drop the comparison.

10. **Minor: [5] is described as "others".**
    - Text at fault: "and others took it up within a year [5], [6] [later]" (Verdict).
    - Evidence: [5] has the same five authors as the target.
    - Fix: "the group and others took it up within a year".

11. **Minor (no change needed, recorded for the writer).** Every other number checked agrees with the paper:
    - Figure values: 65.34, -0.81, 43.47, 71.09, 70.36, 41.55, 95.4→93.8, 95.7, Fig. 9 94.8 at one class.
    - Own arithmetic: errors cut by two-thirds (34.66→11.38); 2.21 points; one sixth; 2.6×.
    - Comparator values: Jou ~50 iterations; Nakamura 6.4→64.7 (text; that paper's Table 1 prints 2.4).
    - Citation metadata: all eight DOIs match title, venue and year in Crossref; the Tatara DOI resolves to the ISCA archive page.
    - Prior/[later] labels are right: Nakajima ICASSP 2003-04 is prior; Interspeech 2004-10, sOc-EUSAI 2005-10 and Interspeech 2006 are later.
    - No banned or pipeline vocabulary appears before the Appendix.

11 findings (3 major, 8 minor).
