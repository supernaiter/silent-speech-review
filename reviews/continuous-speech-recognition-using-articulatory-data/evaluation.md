Evaluator: a language model separate from the writer

# Evaluation: Wrench & Richmond, ICSLP 2000 (isca-wrench00_icslp, doi:10.21437/ICSLP.2000-772)

Source checked: wiki `papers/isca-wrench00_icslp/source/sc_text.txt` (ISCA Archive PDF, sha256 0984…1799); comparators `isca-canevari15_interspeech`, `isca-canevari13_interspeech`, `isca-uraga06_interspeech`, `isca-frankel00_icslp`, `isca-molina11_interspeech`, `isca-duchnowski94_icslp`, `isca-meier97_avsp`, `isca-dupont98_icslp`; Zlokarnik, Eurospeech 1993 (ISCA Archive PDF, doi:10.21437/Eurospeech.1993-497, page images read); 5th Speech Production Seminar abstract of Hardcastle & Wrench 2000 (phonetik.uni-muenchen.de SPS5 abstracts/03_abs.html); Crossref for all seven DOIs.

## Findings

1. **major — the "first" claim is not bounded to the sensors it is true for; earlier continuous audio-visual recognizers gained from measured lip articulation.**
   Text: "this was the first continuous-sentence phone recognizer to gain from directly measured articulation over an acoustic baseline on the same recordings" (Verdict; `position`, `expert_take_long`); "the paper is the first to show a gain on coarticulated sentences against a recognizer tuned for acoustics alone" (M05).
   Evidence: Duchnowski et al., ICSLP 1994 (wiki `isca-duchnowski94_icslp`), continuous spelling with lip images added to acoustics: "Error rate reduction varied from 30% for clean data to 37% for noisy speech". Meier et al., AVSP 1997 (`isca-meier97_avsp`) report clean 98.4% acoustic to 99.5% combined on continuous spelling. Dupont & Luettin, ICSLP 1998 ("Using the multi-stream approach for continuous audio-visual speech recognition"), cited by the target itself in Sec. 6.4 as [6], is continuous AV recognition. The audit excluded these as "lip video", which is consistent with the inclusion rule (flesh-point tracking, EPG, laryngograph), but the published sentence says "directly measured articulation" without that boundary. Lip reading is a main scope of this collection, so readers will take the claim to cover it. None of these is read sentences with internal articulators, so the verdict survives once the claim is bounded.
   Fix: write "the first continuous-sentence recognizer to gain from measured internal articulation (tongue, velum and palate contact by EMA and EPG, with laryngograph voicing)". Add one sentence in M05: "Lip images had already cut errors on continuous spelling, by 30% on clean audio [Duchnowski et al. 1994], and on continuous AV digits [Dupont & Luettin 1998, cited by the target]; what the paper adds is the tongue, velum and palate contact data." In the Appendix, list AV lip-image recognizers as excluded by the boundary and say why.

2. **major — the prior population misses Zlokarnik 1993, so it is 3 studies, not 2 of 2, and the Verdict cites only "the two earlier gains".**
   Text: "Both earlier studies with measured articulation and an acoustic baseline…"; "None of the 2 scores continuous sentences"; Appendix "2 of 2; continuous sentences 0 of 2"; slots.json M05 `n: 2, matched: 2`; Verdict "the two earlier gains".
   Evidence: I. Zlokarnik, "Experiments with an articulatory speech recognizer", Eurospeech 1993, pp. 2215-2218, doi:10.21437/Eurospeech.1993-497. Sec. 4 "Recognition with measured articulation", Table 1: speaker-dependent word recognition of 165 German /V1CV2/ nonsense words, one male and one female speaker; ACOU 89.4 / 83.3, ACOU+ART 96.9 / 91.1. This is a distinct, earlier design by the same author as [2]: speaker-dependent, with no discriminant weighting of derivatives. The 1995 abstract, as the target describes it, was speaker-independent. It is also the only Zlokarnik report with numbers that can be checked against a source. [2] rests entirely on the target's description.
   Fix: add Zlokarnik 1993 as a prior with its Table 1 numbers. Population 3, isolated words 3 of 3, continuous 0 of 3. Update slots.json M05 to `n: 3, matched: 3`, the Appendix and the Verdict ("the three earlier gains … were all on isolated nonsense words"). Better still, anchor the Zlokarnik line on the 1993 paper, which can be checked, rather than only on the abstract.

3. **minor — the same-group concurrent ASR report on MOCHA is not named.**
   Text: Appendix "1 [concurrent] [[7]]". The audit excludes Wrench & Hardcastle 2000 as "same-group report on the same corpus cited by the target for EPG processing".
   Evidence: its title is "A multichannel articulatory speech database and its application for automatic speech recognition" (5th Seminar on Speech Production, Kloster Seeon, May 2000, pp. 305-308; target ref [4]). The seminar abstract reports phone recognition on MOCHA from PCA-reduced EMA+EPG plus laryngograph voicing, "relatively poor when compared with a standard acoustic feature vector". So it is a same-group recognizer with measured articulation, within ±6 months (concurrent), scored against an acoustic baseline. The abstract reports no combination with acoustics, so it does not take away the claim of a first gain.
   Fix: name it as [concurrent], same group, articulatory-only phone recognition on the same corpus with no fusion result. It strengthens the PCA criticism: the authors already say there that PCA "favours tongue movement variance rather than phone discrimination".

4. **minor — the state-of-the-art value is attributed to the wrong paper.**
   Text: "Canevari et al. [[4]] [later] (2015) report 22.5% phone error … five folds on MOCHA msak0".
   Evidence: in Canevari 2015, Table 3 caption: "We also reported the FwCa and the PER previously obtained on the msak0 voice of the MOCHA-TIMIT and the mngu0 corpus (day 1) ([8])". Its [8] is Canevari, Badino, Fadiga, Metta, "Cross-corpus and cross-linguistic evaluation of speaker-dependent DNN-HMM ASR system using EMA data", SPASR workshop, Lyon 2013. The 2015 paper's own five-fold experiment is on the Italian speaker cnz.
   Fix: attribute 30.0→22.5 to Canevari et al. 2013 (SPASR) as re-reported in [4], or write "Canevari et al. report, in [4], their earlier msak0 result…". Drop "five folds" for msak0 unless the SPASR paper confirms it. Also check Badino et al. 2016 (Computer Speech & Language, "Integrating articulatory data in deep neural network-based acoustic modeling") for a lower msak0 PER with measured EMA before keeping 22.5% as "today".

5. **minor — an inference about the cause is stated as fact.**
   Text: "on the evidence of later work without PCA, the articulatory-only system stalls at 55% because of the parameterisation, not the signal" (Verdict); "The gain is small because of how the channels are combined, not because the signal is weak" (M05).
   Evidence: Uraga & Hain's articulatory system differs from the target in more than PCA: triphone tying tuned per system, a MOCHA bigram, different channel sets, and Art57 = EMA+EPG+EGG at 29.9% PER. Their EMA-only Art42 is 36.2% against MFCC 30.0% (Table 3), so EMA alone without PCA still trails. The metrics also differ: NIST accuracy against PER. Uraga's PCA remark refers to their ref [5], Wrench 2001, not to this paper.
   Fix: "later work without PCA suggests the parameterisation, more than the signal, holds the articulatory-only system at 55%: Uraga and Hain reach parity with MFCCs once EPG and voicing are added (29.9% against 30.0% PER), though EMA alone still trails (36.2%)".

6. **minor — "replicated" overstates Frankel et al.**
   Text: "so the result replicated within months".
   Evidence: Frankel et al. 2000 (Sec. 4) is phone classification with segments given, from the same lab, on the same MOCHA data (65% against 68%). It is neither the same task nor independent data.
   Fix: "the same lab saw the same direction in phone classification with given segments [7] [concurrent]".

7. **minor — the slot choice is right, but the M05 prose works against it.**
   Text: "Against prior work the step is the task, not the sensors" followed by "The verdict is ahead" under M05 Sensors.
   Evidence: the paper's change is the input signal set (velum coil, full-palate EPG and laryngograph are new against [2] and [3]), and `ahead` (c) is the first demonstration that this sensor input helps on continuous speech. M05 is the right slot. The sentence reads as if the advance belongs to M01/M04.
   Fix: "Against prior work the sensors are partly new (velum, full-palate EPG, laryngograph); the decisive step is showing they help on continuous sentences".

8. **minor — the target's own inconsistency is missed.**
   Evidence: Sec. 1 promises "a baseline speaker independent continuous speech recognition system tuned to provide state-of-the-art performance", but every experiment is speaker-dependent (Sec. 6, Sec. 7). This adds to the "state-of-the-art" overreach point.
   Fix: add it to "Where the claims outrun the evidence", quoting Sec. 1 against Sec. 7.

9. **minor — the reference annotations contradict the Appendix, and process wording remains.**
   Text: Ref 3: "values as described by the target (Sec. 1)", while the Appendix says [3] was "read at the proceedings copy". The Appendix also has "known through the target description", "(new topic)" and "every one decided".
   Fix: Ref 3: "one speaker, 1536 CVCV words, speaker-dependent (Sec. 3)". Ref 2: "values from the target's account (Sec. 1)". Drop "(new topic)" and "every one decided".

10. **minor — placeholders in the row JSON are wrong.**
    Text: `<slug>.json` `en`: `"speaker": "Not stated"`, `"session": "Not stated"`, `"mode": "Not stated"`, with `task`, `key_result` and `vocabulary` empty.
    Evidence: the paper states two speakers, speaker-dependent (Sec. 2.1, 6), overt read TIMIT sentences, and the 460-sentence five-fold jackknife (Sec. 2.2).
    Fix: speaker "2 (1 male, 1 female), speaker-dependent"; mode "overt read speech"; task "continuous phone recognition"; key_result "about 2% phone accuracy gain, about 6% error reduction".

11. **minor — length.**
    Evidence: the text before the Appendix is 7,274 characters with the rendered 13-components table, and 3,989 without it. If the 2,500-7,000 limit applies to the rendered body, it is over by about 270.
    Fix: confirm which count check_review.py uses. If it is the rendered body, trim the M05 state-of-the-art paragraph, for example by dropping the duplicated 2013 figures already in the Verdict's `today`.

Checked and correct: all seven DOIs match their titles, venues and years (Crossref). The target's numbers match the paper: 2%, 6%, 55%, the 1.0 and 8.0 weights tuned on the first fold, a bigram on all 460 sentences, "convenient but fairly crude" (Sec. 6.2), and 95% limits for the six-mixture case only for msak0. Also verified: Canevari 2013 32.2→23.7 and "26.4% PER reduction"; Uraga Table 3 MFCC39 30.0 and Art57 29.9, "PCA was found to degrade performance"; Frankel 65%/68%; Molina 53.1%/61%. The [concurrent]/[later] labels are right (ICSLP 2000, 16 Oct 2000). Kirchhoff 1998 and Papcun-style inversion are correctly excluded as estimated articulation. No X-ray microbeam recognizer with an acoustic baseline before 2000 was found. Standing "first of its kind" holds once bounded per finding 1. No banned words appear before the Appendix, and `short` has no slot codes (194 characters).

Count: 11 findings (2 major, 9 minor).
