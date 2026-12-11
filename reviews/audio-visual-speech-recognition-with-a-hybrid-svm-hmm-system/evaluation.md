Evaluator: a language model separate from the writer

# Evaluation: Audio-Visual Speech Recognition with a Hybrid SVM-HMM System (doi-10.5281/zenodo.38970)

What the evaluator checked: the target text (wiki source sc_text.txt, sha256 c636db56...; the author manuscript of the EUSIPCO 2005 paper), review .md, verdict.json, slots.json, the M06 and M03 audits, the Makkook 2007 thesis (oa-W2257285929), Vanegas 1998, Heckmann 2001 (isca-heckmann01-annhmm), Niyogi 1999 (isca-niyogi99_avsp), and two Movellan papers fetched from the publishers' open copies: Movellan & Chadderdon, "Cognition and the Statistics of Natural Signals", Proc. CogSci 18, 1996 (escholarship.org/uc/item/36s1c43c), and Movellan & Mineiro, "Robust Sensor Fusion: Analysis and Application to Audio Visual Speech Recognition", Machine Learning 32:85-100, 1998 (doi:10.1023/A:1007468413059). check_review.py: 0 FAIL, 0 WARN, body 6,748 characters. DOIs [3], [6]-[11] match their titles, venues and years at Crossref. The 10.5281 DOI is a Zenodo (DataCite) DOI.

The first-public date holds. EUSIPCO 2005 ran 4-8 September 2005, and the EPFL Infoscience record 87309 lists no earlier version. The 2005-09 anchor and the 2005-03 to 2006-03 concurrent window are right.

## Findings

1. **major: Standing. An earlier Tulips1 audio-visual result under added audio noise exists, so "no earlier match" is wrong.**
   - Text at fault: Verdict sentence 1, "has no earlier match, since none of the 31 classified earlier audio-visual recognizers reports Tulips1 with added noise (Appendix)". Also verdict.json `standing.at_publication: "no shared measure"` and `prior_best: null`.
   - Evidence:
     - Movellan & Mineiro 1998 (Machine Learning 32, Sec. 4, Table 1) uses Tulips1 with leave-one-speaker-out ("Models were trained with 11 subjects, leaving a different subject out for generalization testing"). It trains on clean data and adds car noise to the audio at 12, 6, 0, -6 and -12 dB, with HMMs per modality. With clean video and robustified fusion it reports 97.92% at 12 dB, 94.80% at 6 dB, 90.62% at 0 dB, 89.58% at -6 dB and 81.25% at -12 dB. Video-only is 84.37% and audio-only clean is 95.83%.
     - Movellan & Chadderdon 1996 (CogSci 18, Table 1) is also on Tulips1 with leave-one-speaker-out. It tests audio at 0/6/12/18 dB and clean, and reports 92-98.7% audio-visual against 89.4% video-only.
     - The target's 91% at 10 dB white noise sits below both earlier systems at the bracketing SNRs (94.80% at 6 dB, 97.92% at 12 dB). The noise type differs (car vs white Gaussian), so this is close but not identical.
     - The earlier systems' video-only figures (84.4%, 89.4%) also beat the target's video stream, which is near 80%.
   - Fix:
     - Rewrite the standing as: "At publication the 91% at 10 dB trails earlier Tulips1 audio-visual results under added audio noise (94.8% at 6 dB and 97.9% at 12 dB car noise, leave one speaker out, [Movellan & Mineiro 1998]); noise types differ."
     - Set `at_publication` to "behind", fill `prior_best`, and add Movellan & Mineiro 1998 as a reference with DOI 10.1023/A:1007468413059.
     - Replace NATO ref [11] with, or add, the CogSci 1996 paper.

2. **major: M03. The best matched prior on the same corpus was missed, and one comparable work is left unclassified.**
   - Text at fault:
     - M03 section, "the best of them read", where [5] (Heckmann, a different corpus) is the deciding prior.
     - Appendix, "Movellan and Chadderdon 1996 [11], unclassified".
     - The Question to the authors on Movellan and Chadderdon.
   - Evidence:
     - Movellan & Mineiro 1998 is an earlier audio-visual recognizer on Tulips1 with an automatic, test-time stream reliability adjustment (variance re-estimated by EM at test time, Sec. 4). It does not drop to video level: at -6 dB it gets 89.58% against 84.37% video-only. The target reports falling to video-only level at low SNR (Sec. 5).
     - The same paper reports a fixed weight tuned once (video × 0.18), citing Chadderdon & Movellan 1995.
     - Movellan & Chadderdon 1996 has an open text (CogSci version). Its design is a bank of Gaussian-mixture HMMs with summed log-likelihoods, which is generative and has no weight.
     - Neither paper is in the 1,432-candidate M06/M03 lists. The writer asks the authors to make a comparison the review should have made itself.
   - Fix:
     - Add both Movellan papers to the population: Mineiro 1998 is generative, automatic; Chadderdon 1996 is generative, fixed/none.
     - Recount: M06 becomes generative 24 of 33 (SVM still 0). M03 becomes automatic 14, fixed or none 6, of 33.
     - Name Movellan & Mineiro 1998 as the same-corpus deciding prior for the `behind` verdict, next to Heckmann.
     - Drop the Question to the authors about Movellan and Chadderdon, or turn it into a finding.

3. **minor: M06 counterexample hunt. One earlier SVM audio-visual paper is in the collection but in no candidate list.**
   - Text at fault: Appendix M06, "1 earlier (an IBM overview ...)".
   - Evidence:
     - isca-niyogi99_avsp (Niyogi, Petajan, Zhong, AVSP 1999, "Feature Based Representation for Audio-Visual Speech Recognition") proposes audio-visual integration at the distinctive-feature level. It uses an SVM detector for stop consonants (Fig. 6, "optimal non-linear operator (Support Vector Machine; SVM)").
     - The SVM is acoustic-only, and no audio-visual recognizer is evaluated, so `ahead` for M06 survives.
     - The paper is missing from the candidates, and the keyword check's "1 earlier" match count misses it. Liu et al. 2002 (isca-liu02_icslp) also uses SVMs, but only for mouth detection, which the boundary rule excludes. The Appendix should give that decision.
     - A web search for other earlier SVM audio-visual recognizers found none before 2005-09. Saenko et al. 2004/2005 is visual-only. Gordan 2002 is visual-only. Ganapathiraju 2000 and Krüger 2005 are audio-only. Topkaya & Erdogan is later.
   - Fix: record Niyogi 1999 as excluded ("SVM used only as an acoustic feature detector; no audio-visual recognition result") and Liu 2002 as excluded under the detection boundary. Correct the keyword-check earlier-match count.

4. **minor: M03 table count is presented as the usual approach without its share.**
   - Text at fault: table cell "Weights set automatically or trained (13)" and slots.json `matched: 13, n: 31`.
   - Evidence: 13 of 31 is 42%. Of the 22 that state a rule, it is 13, and 9 state none.
   - Fix: write "13 of the 22 earlier systems that state a rule (9 unstated)" in the M03 opening and the Appendix. Update after finding 2.

5. **minor: Wording conflict on held-out speakers.**
   - Text at fault: Verdict, "With no held-out speakers described (Sec. 5, Fig. 8)", against M06, "results averaged over 12 held-out speakers (Sec. 5)".
   - Evidence: Sec. 5 uses leave-one-speaker-out, so test speakers are held out. What is missing is a separate tuning split for α.
   - Fix: "With α tuned manually per SNR and no tuning split separate from the test speaker described (Sec. 5, Fig. 8), ...". Apply the same fix in "Where the claims outrun the evidence", bullet 1.

6. **minor: Source of the 94.8% is misattributed.**
   - Text at fault: Appendix, "prior 94.8% [2] and 90.6% [3] as tabulated in [4]".
   - Evidence: Makkook's Table 5.7 lists 90.6% for the delta-features/SVM method of [30]=Gordan, but it does not list Vanegas. The 94.8% comes from Vanegas 1998 Sec. 5 (Tulips1, leave one speaker out).
   - Fix: "94.8% [2] (Sec. 5) and 90.6% [3] as tabulated in [4] (Table 5.7)".

7. **minor: An inference is stated as fact.**
   - Text at fault: Verdict, "the SVM lip-reader whose features it adopts". M06, "Gordan-style pixel features".
   - Evidence: The target says only that its pixel-plus-temporal-difference features "were proven to perform well in conjunction with SVMs [6]" (Sec. 3). It does not say they are Gordan's features.
   - Fix: "whose feature type it follows (Sec. 3)".

8. **minor: The "today" anchor is not at a matched condition.**
   - Text at fault: Verdict and `standing.today`, "72% against 64% video-only at -12 dB [4]".
   - Evidence: The target gives no figure at -12 dB. Makkook reports the full SNR grid, including 10 dB with NOISEX white noise. That noise type matches the target's white Gaussian noise more closely, so a 10 dB white-noise figure from Makkook Sec. 6.6.2 is the like-for-like anchor. If 10 dB white is not tabulated, say so and keep -12 dB as a robustness comparison only.
   - Fix: anchor "today" at 10 dB, and white noise if available. Otherwise label the -12 dB comparison as a different condition.

Count: 8 findings (2 major, 6 minor).
