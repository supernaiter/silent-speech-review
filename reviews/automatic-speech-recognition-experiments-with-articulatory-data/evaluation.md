Evaluator: a language model separate from the writer

Target: Uraga and Hain, Interspeech 2006 (doi:10.21437/Interspeech.2006-120). I checked the paper against papers/isca-uraga06_interspeech/source/sc_text.txt and checked the comparators against the source texts of isca-wrench00_icslp, isca-frankel00_icslp, doi-10.18653-v1-w15-5114 and isca-kim17g_interspeech. I checked DOIs against Crossref.

Checked and correct (no finding): the numbers from Tables 1-3 and 7 (36.2/30.3/31.8/29.1/29.9/28.4/28.9, MFCC39 30.0, WER 28.0/27.7/26.0, voicing 13.3 vs 14.5); the 16% EGG gain (36.2 to 30.3); the 1.6-point lead; the claim that the EPG "1.5% absolute" gain is missing from Table 2 (EPG deltas are tri 0.4/0.7 and mono 0.7/0.2, and no pair of systems gives 1.5); the claim that Art57 (EMA+EPG+EGG, no AcE) scores 29.9 against 30.0; the reading of AcE as the microphone's raw energy (Sec. 4.2); the contradiction between "independent information" (Sec. 6) and "not additive, implying redundancy" (Sec. 4.3); the 35.20% and 19.7% figures in Wang 2015 (Table 2 and Sec. 3.2, with the 92-sentence jackknife); the 33.9% and 22.8% figures in Kim 2017 (Table 2); the prior/[later] labels; and all seven DOIs, which match their titles, venues and pages. The target is not an arXiv paper (registration arxiv_id is null), and no linkedin.txt exists in the work dir or the paper folder. Before the Appendix the review contains no banned words or pipeline vocabulary.

## Findings

1. **Major: the standing and the M06 `ahead` treat Wrench and Richmond 2000 as matched, but the recognizer, label set and split differ.**
   Text at fault: Verdict, "sensors and HMM recognizer match the earlier MOCHA system"; Verdict and verdict.json, "same speaker and five-way split"; M06 section, "Against Wrench and Richmond on the same speaker, sensor set and five-way split, error falls from about 45% to 29.9%, a cut of about a third"; standing.basis, "Same corpus, speaker, sensors and five-way split".
   Evidence:
   - Different recognizer setup. Wrench and Richmond used HTK 2.1, 57 flat-start monophone models, no cepstral mean normalisation, and transcriptions they estimated to contain 5-10% errors (Sec. 2.1-2.2). The target uses a 46-symbol set with breath merged into silence, CMN, and a recipe tuned on TIMIT (Sec. 2-3).
   - A weaker acoustic baseline in the earlier paper. Its acoustic accuracy for fsew0 lies in the 57-66% range of Fig. 1. Its Conclusion says that the 2% gain equals "an error reduction of about 6%", which puts the earlier acoustic error at about 33-36%. The target's acoustic baseline is 30.0%.
   - The split is not shown to be the same. Wrench and Richmond used interleaved test groups (sentences 1, 6, 11, ...). The target only says "five equally-sized subsets" (Sec. 3).
   So the drop from 45% to 29.9% mixes a stronger recognizer and different labels with the front-end change, and it cannot be credited to the front-end as a matched result. The like-for-like evidence is the gap to each paper's own acoustic baseline: about 10 points in 2000 (articulatory 55% accuracy against roughly 64-65%), against 0.1 points here. That evidence still supports "new best" and an `ahead` for the front-end, but only as an inference across papers.
   Fix: delete "sensors and HMM recognizer match". Restate the standing basis as the gap to each paper's own acoustic baseline (about 10 points against 0.1)<!--calc-->, and name the differences in recognizer, phone set and transcription. Delete "a cut of about a third", or label it as not attributable to the front-end. In verdict.json `basis`, replace "five-way split" with "five-fold jackknife (split not stated in the target)".

2. **Major: the review's own data contradicts "every system that beats the baseline carries that track".**
   Text at fault: Verdict, "every system that beats the baseline carries that track (Sec. 4.2)"; slots.json M05 note, "Every system that beats MFCCs includes the microphone's energy track".
   Evidence: Art57 has no AcE and scores 29.9 against 30.0 PER (Table 3). It also scores 27.7 against 28.0 WER (Table 7). Both are below the baseline. The review's substantive point, that the lead without AcE is 0.1-0.3 points and so amounts to parity, still holds. The categorical statement does not.
   Fix: "every system that beats the baseline by more than 0.1 point (PER) carries that track; without it the lead is 0.1 PER and 0.3 WER (Tables 3 and 7)."

3. **Minor: the review excludes the target's own stated comparator as a "corpus" without deciding it as a recognizer.**
   Text at fault: Appendix, "corpora (the target's reference 5)".
   Evidence: the target says it uses fsew0 "for comparison with previous work [5]" (Sec. 2) and cites "the experiments reported in [5]" with PCA on EMA (Sec. 4.4). Reference [5] is Wrench 2001, Proc. Inst. Acoust. (WISP) 23(3), 207-217, and it reports recognition experiments. It is therefore a candidate prior articulatory-only figure on fsew0, and it could be stronger than 55% accuracy. I found no other stronger prior articulatory-only recognition result on fsew0 from 2000-2006. Frankel et al. 2000 and Frankel and King 2001 report phone classification with given segments, not recognition.
   Fix: decide [5] as an included recognizer and give its fsew0 articulatory-only figure, citing the target's statement. Otherwise state that the 2000 figure is the best prior result the target itself compares against.

4. **Minor: the state-of-the-art cell and line are not like-for-like, and they use a subset rather than the best result.**
   Text at fault: M06 table cell "19.7% PER, fsew0, MFCC + EMA, DNN-HMM"; "The paper's EMA-only triphone system (36.2%) is 1.0 point behind the first".
   Evidence: the paper's task is recognition without spectral acoustics, so the 19.7% figure (which uses MFCC) is a different condition. Wang 2015's 35.20% comes from a five-coil subset. Its Sec. 3.2 says "When using all sensors' (including V) data together, a substantial improvement was obtained" (Fig. 2). The target's 36.2% uses all seven coils. The 1.0-point gap therefore compares the target with a five-coil subset rather than with Wang's own all-sensor articulatory-only result.
   Fix: put the all-sensor EMA-only DNN-HMM value from Wang's Fig. 2 in the cell, or state "five-coil subset; all-coil result lower". Move the MFCC+EMA figure into the prose and mark it as a different condition.

5. **Minor: the Kim 2017 comparison is stated as a fact although it crosses corpora.**
   Text at fault: "parity does not carry across speakers: with seven speakers and speaker-independent training, the best transformed articulatory features reach 33.9% against 22.8% for MFCCs [9]".
   Evidence: Kim 2017 is a different setup in several ways:
   - seven American speakers repeating 132 daily phrases, recorded with the Wave EMA system with four sensors, not MOCHA (Sec. 2);
   - trigram DNN-HMM (Table 2);
   - DCCA learns its transform with MFCC as a second view, and its own authors describe 33.9% as "close to the performance of acoustic features".
   This result does not test the target's front-end.
   Fix: word it as an inference ("a later speaker-independent study on another corpus suggests the parity may not carry over: ..."), and name the corpus and the DCCA training view.

6. **Minor: the review attributes the Frankel et al. gain to voicing alone.**
   Text at fault: "the voicing cue that lifted EMA-only phone classification from 49% to 59% in Frankel et al. [6]".
   Evidence: in Frankel et al. 2000, feature set B is "ema + zero crossings + voicing". The 10-point gain comes from the zero-crossing rate together with the voiced/unvoiced decision (Sec. 3.3 and Results).
   Fix: "the zero-crossing and voicing cues that lifted ...".

7. **Minor: the body is at the length cap.**
   Text at fault: the whole body.
   Evidence: from Verdict to the Appendix the raw text is about 7,006 characters, or 6,820 without link markup<!--calc-->. That is at or just above the 7,000 limit.
   Fix: the edits for findings 1 and 4 should shorten the M06 section. Keep the body below 7,000 characters.

7 findings: 2 major, 5 minor.
