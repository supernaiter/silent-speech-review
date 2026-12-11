Evaluator: a language model separate from the writer

# Evaluation: Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM (Hueber, Bailly, Denby, Interspeech 2012)

Sources checked: target source text (wiki papers/doi-10.21437-interspeech.2012-225/source/sc_text.txt, all four pages incl. Table 1 and references); Hueber et al. 2011 (papers/doi-10.21437-interspeech.2011-239/source/sc_text.txt, Sec. 4.2 and 5); Hueber & Bailly CSL 2016 preprint (papers/doi-10.1016-j.csl.2015.09.008/source/sc_text.txt); the M06 audit; claims.md; slots.json; verdict.json; extra.json. DOIs checked against the DOI registry for all ten references.

Overall: numbers in the body match the paper and the 2011 paper (6.01/5.68, 5.97/5.60, 5.76/5.46; 68.4%/78.3%; 3.9%/4.2%; 80%, sigma 9%, 10 listeners, 15 sentences; 2011: 5.8/5.6 dB at 62%/70%, 4.6 dB phones given, 150-sentence test, 3k-word dictionary in Sec. 4.2). Own arithmetic (0.33/0.37/0.30 dB; 5.5/6.2/5.2%; 0.22 vs 0.25 dB; 0.21-1.16 dB) is correct and marked. No banned or pipeline words before the Appendix; body about 6,950 characters; English only; table SOTA cells are "–" as required. Points checked on request:

- "Level with the best" against the 2011 5.6 dB: numerically right (5.60 vs 5.6 +/- 0.02 dB, same speaker, corpus, 3k-word decoder, MCD without c0), and the split difference is stated. Two wording problems (finding 2).
- Later work on this corpus: none found. The 2016 CSL extension [8] uses two new French speakers (CSL abstract, Sec. on data: "two French speakers (one male, one female)"), so it reports nothing on the English CMU Arctic ultrasound corpus; a search of the collection for ultrasound + CMU Arctic + MCD returns only the 2011 and 2012 papers (others are PMA/EMG or surveys). "Unranked today" holds.
- M06 "standard": the verdict is right (cross-signal precedent exists: Toda 2008 GMM+MLPG on EMA articulatory-to-acoustic, Zen 2011 trajectory-HMM mapping), but the evidence chain rests on an unread paper (finding 3).

## Findings

1. **major** — `short` in verdict.json: "frame-conditioned generation beats a re-run baseline, but mostly with correct phones, not after decoding errors."
   Evidence: Table 1 gains are 0.33 dB (unconstrained, 68.4%), 0.37 dB (constrained, 78.3%) and 0.30 dB (forced alignment, 100%). The gain is slightly *larger* after decoding errors, not "mostly with correct phones". The body says it correctly ("the gain is as large with the phone sequence given ... as at 68.4%"); the public one-liner inverts it.
   Fix: "Level with the group's 2011 result on the same corpus (5.60 vs 5.6 dB); frame-conditioned generation beats a re-run of the older method by about 0.3 dB, but no more after decoding errors than with correct phones, so the decoding-error problem it targets is not solved."

2. **minor** — Verdict sentence 1: "At publication the paper's best figure, 5.60 dB ...".
   Evidence: The paper's lowest MCD1 is 5.46 dB (forced alignment, Table 1); 5.60 dB is the best figure from decoded input. In the phones-given condition the 2011 report has 4.6 dB [2] (Sec. 5), 0.86 dB better than 5.46 dB<!--calc-->, so "level" only holds for decoded input; the only matched-split comparison is the paper's own re-run (5.97 dB). The body mentions 4.6 dB in the claims section, but the standing sentence and `standing.basis` do not.
   Fix: "the paper's best figure from decoded input, 5.60 dB ..."; add to `standing.basis`: "with phones given the 2011 report is lower (4.6 vs 5.46 dB); no prior result shares this split."

3. **major** — M06 verdict ("Verdict: standard. The design was in use on other signals (Sec. 1) ...") and Verdict sentence 2 ("which the authors call almost identical to the trajectory-HMM mapping of Zen et al. [3], so it is standard").
   Evidence: The deciding prior [3] (Zen et al. 2011) and [10] (Toda et al. 2008) are not among the papers read (Appendix: "Read at the matching passage: [2] (prior); [9] (state of the art)"; audit read_fulltext has no entry for either). rules.txt: "Do not rest a verdict on a paper you have not read." Also the paper's full sentence limits Zen's use: "An almost identical approach has been proposed by Zen in [10] for voice conversion and acoustic-to-articulatory mapping" (Sec. 1); the review drops the task qualifier, so a reader cannot see that the precedent was in other directions/tasks.
   Fix: read Zen et al. 2011 (experimental sections; voice conversion and inversion) and Toda et al. 2008 (articulatory-to-acoustic GMM with dynamic features on EMA), add both to the Appendix read list, and quote the authors' sentence in full ("... for voice conversion and acoustic-to-articulatory mapping"). The verdict `standard` is expected to survive: Toda 2008 already generates acoustic trajectories conditioned on articulatory frames, and Zen 2011 adds the state-dependent full-covariance form.

4. **minor** — Appendix / M06 Usual approach: "Of the 5 ultrasound-to-speech studies first public before 2012-03 ... 0 of 5".
   Evidence: two earlier ultrasound-to-speech studies by the same group are missing from the population: Denby & Stone, "Speech synthesis from real time ultrasound images of the tongue", ICASSP 2004 (doi:10.1109/ICASSP.2004.1326078), and Denby et al., "Prospects for a Silent Speech Interface using Ultrasound Imaging", ICASSP 2006 (doi:10.1109/ICASSP.2006.1660033). Both are frame-wise image-to-acoustic mappings with neural networks. Neither is in the collection or in the target's reference list, but they belong to the lineage the Appendix describes ("all ... have Hueber or Denby among the authors").
   Fix: add them as prior studies without source text in the collection (denominator 7), report "phone-HMM decoding before synthesis 4 of 7, frame-wise neural mapping 3 of 7, frame-conditioned generation after decoding 0 of 7", or justify the exclusion in the Appendix. The M06 verdict does not change.

5. **minor** — Verdict sentence 3: "0.30 to 0.37 dB MCD1 in every decoding scenario, p<0.001".
   Evidence: Sec. 4: the t-tests were significant "for each of the two decoding scenarios (and for both MCD0 and MCD1, with p<0.001)". No test is reported for the forced-alignment condition (0.30 dB), which is not a decoding scenario.
   Fix: "0.30 to 0.37 dB MCD1 in all three conditions, p<0.001 in the two decoding scenarios".

6. **minor** — slots.json M03 choice: "Speaker-dependent; cross-validation over 37 lists".
   Evidence: Sec. 4: 1110 sentences in 37 lists of 30; two lists held out as validation; each remaining list used once as test with 34 lists for training, i.e. 35 folds.
   Fix: "Speaker-dependent; 35-fold cross-validation over 30-sentence lists (2 further lists for validation)".

7. **minor** — verdict.json `standing.basis`: "the best later ultrasound-to-speech result (15.93% ASR WER, TaL corpus)".
   Evidence: The review shows only that Tongue2Speech reports 15.93% WER and is the lowest within its own Table 1 [9]; no comparison across later ultrasound-to-speech work (other corpora, metrics, silent vs vocalized) supports "the best later" result. The body wording ("Tongue2Speech (2026, [later]) reaches 15.93% ... another corpus and metric") is safe.
   Fix: "a recent ultrasound-to-speech result (15.93% ASR WER on TaL, 2026) is on another corpus and metric."

8. **minor** — Appendix: "0 in the [concurrent] window 2012-03 to 2013-03".
   Evidence: the same group's "Cross-speaker acoustic-to-articulatory inversion using phone-based trajectory HMM for pronunciation training" (Interspeech 2012; collection id isca-hueber12b_interspeech) uses the same phone-based trajectory HMM in the inverse direction within the window. It is correctly outside the population (inversion), but it is direct evidence for M06 `standard` and its exclusion is not recorded.
   Fix: name it as [concurrent], excluded as inversion, in the Appendix; optionally one clause in the M06 section ("the same group applied the model to inversion in the same year [concurrent]").

9. **minor** — Reference 8: DOI 10.1016/j.csl.2015.03.005 (correct per the DOI registry: CSL 36, 274-293, 2016) is paired with the collection page "doi-10.1016-j.csl.2015.09.008", whose DOI does not resolve.
   Evidence: the collection entry carries a wrong DOI in its id and manifest; the review's own DOI is right. A reader following both links sees two different DOIs for one paper.
   Fix: keep the correct DOI; record the collection-side mismatch as an open item in `verification_status` (the review cannot change the collection id).

Count: 9 findings (2 major, 7 minor).
