Evaluator: a language model separate from the writer

# Evaluation: A hybrid ANN/HMM audio-visual speech recognition system (isca-heckmann01-annhmm)

Sources checked: target PDF (wiki isca-heckmann01-annhmm/source/paper.pdf, pages rendered for the math-font values the text layer drops), Heckmann et al. ICSLP 2000 (isca-heckmann00_icslp), Heckmann et al. Eurospeech 2001 (isca-heckmann01_eurospeech), Duchnowski et al. 1994 (isca-duchnowski94_icslp), Meier et al. 1997 (isca-meier97_avsp), Potamianos and Neti 2000 (isca-potamianos00c_icslp), Yu et al. 2022 (pmc-9370936-reliability-avsr), Crossref for all DOIs, OpenAlex/Semantic Scholar for the target's ref. 18 (ICASSP 2001).

Verified correct: 21.4% / 20.9% / 22.1% / 97.9% at -6 dB babble and 11.5% / 11.3% / 54.1% at 3 dB (Table 2); 7.9% vs 6.9% at 6 dB, 1.0/6.9 = 14.5% relative; 11.3 vs 22.1 is about half; 35.1% video-only in the 2000 paper's Table 1 and 25.9% in the target's Table 1; 0.6% (Sec. 3.2) vs 0.8% (Table 2) clean audio; five noises at 12 SNR values (Sec. 4.3); test-set-averaged entropy, applied frame by frame (Sec. 5); the 2000 system's manual weight with SNR "assumed ... known"; the companion paper's 60 conditions and "by adapting the fusion parameter manually"; Yu et al. 2022 51% relative WER reduction and "outperforms oracle dynamic stream-weighting" on LRS2/LRS3. All five DOIs resolve to the stated titles and venues. Labels: Potamianos and Neti (Oct 2000) prior, Eurospeech 2001 (Sept 2001) [concurrent], Yu 2022 [later], all right. The "previously unseen noise" finding is correct in substance: babble and car are both among the five fitting noises (Sec. 4.3), and no held-out noise is reported.

## Findings

1. **Major. The M03 `behind` verdict is not justified as argued; two of the three named "best comparable" works need per-condition knowledge that the target does away with.**
   Text at fault: "Verdict: behind, against the best comparable work: at least 3 earlier recognizers update the weight from local reliability during recognition, Duchnowski et al. "dynamically during recognition" [3], Meier et al. from network activations [4], and, best of them, Potamianos and Neti ..." and the Verdict sentence "but is behind the best comparable work, which computed entropy or confidence weights locally during recognition [3], [4], [5]".
   Evidence: Duchnowski et al. 1994, footnote to Sec. 3: "The bias parameter b in Eq. 2 was set to the empirical optimum for each parameterization and noise condition. In practice it would be guided by an automatic noise level estimation algorithm". Meier et al. 1997, Sec. 2: "The bias b pre-skews the weight to favor one of the modalities. This bias is set depending on the signal-to-noise-ration (SNR) ... We used a piecewise-linear mapping to adjust bias b as a function of the SNR." So both systems add a frame-level entropy term to an offset that is hand-tuned per noise condition or needs the true SNR. The target's mapping needs neither (Sec. 4.3; its own 2000 predecessor assumed the SNR known). Potamianos and Neti 2000 is the only fully automatic local scheme of the three, but it is phonetic classification (not word recognition) on clean audio only: the abstract's 20% is "over the improvement that global stream exponents add to clean audio-only phonetic classification", and the paper adds no noise. None of the three therefore shows local weights beating a well-chosen global weight under acoustic noise. The comparison is mixed (local but partly oracle vs global but noise-blind), which the rules count as `standard` ("the difference is not supported well enough to call"). The "11 automatic" count also files [3] and [4] as automatic although part of their weight is set per condition or from the known SNR.
   Fix: change M03 to `standard` and keep the local-versus-global point as a finding: "Earlier entropy weights were frame-level but took a per-condition [3] or SNR-driven [4] offset; the target removes that offset at the price of one weight per test set. No earlier work shows local weights beating a global weight in noise ([5] is clean-audio phone classification)." If `behind` is kept, name a prior that is both fully automatic and local and tested in noise (for example, check Movellan and Mineiro 1998, which is in the M03 population and adapts to noise at test time, or Meier et al. 1996, the target's ref. 5), state the denominator (how many of the 17 use local weights), and still state the two offsets above. Update `short`, verdict.json `position`, slots.json M03 and extra.json accordingly.

2. **Major. `short` says "First babble-noise results on its one-speaker number corpus", but the group's ICASSP 2001 paper on the same corpus is missing from the review.**
   Text at fault: verdict.json `short`; Appendix "every recognizer the target cites added"; M06 "The paper recasts its weighted posterior product as geometric weighting".
   Evidence: the target's ref. 18 is Heckmann, Berthommier, Kroschel, "Optimal weighting of posteriors for audio-visual speech recognition", ICASSP 2001 (doi:10.1109/ICASSP.2001.940792, published 2001-05-07, so [concurrent]). Its abstract: geometric weighting "a new weighting scheme is developed" and "Recognition tests were performed in a continuous number recognition task on a single speaker database containing 1712 utterances with two different types of noise added." This is the same AVNB95 corpus and the origin of the geometric weighting that the target cites for it (Sec. 4.2, "Geometric Weighting[18]"). Its noise types are not visible from the abstract, so "first babble-noise results" cannot be backed by the Appendix, and the inclusion rule's "every recognizer the target cites added" is not met. It does not change `prior_best` (concurrent work), but it does change what the target itself adds in M06.
   Fix: add the ICASSP 2001 paper as a [concurrent] reference and Appendix entry, credit geometric weighting to it in M06 ("introduced in the group's [concurrent] ICASSP paper [n]"), and drop "First" from `short`, e.g. "Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises."

3. **Minor. [5] is cited for a claim it does not test, and the 20% figure loses its condition.**
   Text at fault: "gain an additional 20% in phone classification from local over global exponents on a 260-subject corpus [5]. One weight per test set leaves noise that changes within a session untracked [5]."
   Evidence: Potamianos and Neti 2000 report clean audio only; nothing on noise that changes within a session. The 20% is a relative gain on top of the global-exponent gain over clean audio-only.
   Fix: "gain a further 20% phone classification accuracy over global exponents on clean audio [5]. One weight per test set cannot follow noise that changes within a session." (write the second sentence as the reviewer's inference, without [5]).

4. **Minor. The "previously unseen" sentence quotes a stated design aim as if it were a result claim.**
   Text at fault: "The claim that the method suits "new, previously unseen noise conditions" (Sec. 7) is untested".
   Evidence: Sec. 7 in full: "During the development we considered a wide range of noise types and SNR values to make it also applicable to new, previously unseen noise conditions." The finding (both tested noises were in the fitting set) stands, but the authors state an intention.
   Fix: "The stated aim that the mapping be "applicable to new, previously unseen noise conditions" (Sec. 7) is untested: ..." and quote the full sentence in "Where the claims outrun the evidence".

5. **Minor. "both audio-visual curves are upper bounds" is an inference stated as fact.**
   Text at fault: "neither paper names the data on which the optimal weights and the mapping were obtained, so both audio-visual curves are upper bounds."
   Evidence: the paper does not say where the optimum was found; the curves are upper bounds only if it was the test half.
   Fix: "... so if, as nothing in either paper excludes, the optimum was chosen on the test half, both audio-visual curves are optimistic."

6. **Minor. "No shared measure" holds for the headline condition but not for the paper as a whole.**
   Text at fault: verdict.json `standing.at_publication` "no shared measure".
   Evidence: video-only WER on the same recordings is noise-independent and is reported in both papers: 35.1% (2000, Table 1) vs 25.9% at the same labelling step (target Table 1) and 22.1% after refinements (Sec. 3.2). The review itself uses this comparison in M06. The headline (AV in babble) indeed has no earlier counterpart; white noise in 2000 vs babble/car here, and the 2000 AV values are figure-only.
   Fix: keep "no shared measure" for the headline but add to `basis`: "The only shared number is video-only WER on the same recordings, 35.1% in 2000 against 25.9% at the same labelling step here (Table 1)."

7. **Minor. The "at most 1.0 point" gap covers only the tabulated SNRs.**
   Text at fault: "Under babble noise the automatic weight trails the hand-set one by at most 1.0 point (...; Table 2)".
   Evidence: Table 2 gives five SNRs plus clean; Fig. 2 spans -12 to 18 dB, and the gap at -12 and -9 dB is not tabulated.
   Fix: "at the five tabulated SNRs the automatic weight trails the hand-set one by at most 1.0 point".

8. **Minor. M03 denominator differs between slots.json and the text.**
   Text at fault: slots.json M03 `"n": 20, "matched": 11` against the table and text "of 17 stating a rule (11)".
   Evidence: Appendix: 20 classified, 17 state a rule, 11 automatic.
   Fix: set `n` to 17 (or write "of 20 classified" in the field), consistently in the table, text and extra.json. Re-count after finding 1.

9. **Minor. Body length at the cap.**
   Text at fault: the body before the Appendix.
   Evidence: 7,060 characters with the table and comments stripped (own count); the limit is 7,000. If the gate counts differently and passes, ignore.
   Fix: trim, for example the second M06 state-of-the-art line, which repeats the M03 one.

Count: 9 findings (2 major, 7 minor).
