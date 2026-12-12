Evaluator: a language model separate from the writer

Evaluation of the review of Liu, Zhao, Pi, Liang, Nefian, "Audio-Visual Continuous Speech Recognition Using a Coupled Hidden Markov Model", ICSLP 2002 (wiki pid isca-liu02_icslp).

Version check: I checked the target against the ISCA Archive PDF (liu02_icslp.pdf, DOI 10.21437/ICSLP.2002-123, pp. 213-216). The author order (Liu, Zhao, Pi, Liang, Nefian) matches the PDF and the ISCA citation metadata. Table 1 matches: 24.62 / 15.71 / 9.47 / 5.13 / 2.95 / 1.86 / 1.59 / 1.14% WER. I rendered Fig. 2 from the PDF. Audio-only is about 80% at 0 dB, 60% at 5, 36% at 10, 19% at 15, 12% at 20, 10% at 25 and 8% at 30 dB, and about 1% at the clean point, which is plotted at x=35. Video-only is flat at about 42%. So the review's "about 80%", "about 8% at 30 dB", "about 1% clean" and "the two curves meet" readings are correct. The quotes from Sec. 1, 2, 4, 5 and 6 are all in the PDF. Chu and Huang 2000 (ISCA PDF in the aux dir): the "opposite chain" quote (Sec. 2.1), 100 speakers, cross-validation, white noise and Table 1 (A 12.4 / A+V 36.6 / CHMM 53.3 at 0 dB) all match, and 100 − 53.3 = 46.7 is marked <!--calc-->. The Dupont and Luettin quotes ("slight improvement ... is not significant", "Results concerning asynchrony modeling are thus mitigated", the noise-matched development set) are all in the source text. The Potamianos 2003 numbers (4.1% at −2.2 dB, 35% and 79%, "referred to as the coupled HMM", "All HMMs are trained in matched noise conditions") all match the ISCA PDF.

## Findings

1. **Major: the standing misses a later result on the same split and noise (Seymour et al. 2007).**
   - Text at fault: Verdict, "had no earlier result on the same split and has no matched later one". M06 State of the art, "No result shares the target's corpus, split and noise, so no gap can be measured". verdict.json `today: null`, with basis "later XM2VTS digit work changes the recogniser or the noise". Appendix, "[7] keeps the 200/95 speaker split and white noise with its own recogniser and features".
   - Evidence: Seymour, Stewart and Ming (Interspeech 2007, ref. 7) use the same corpus with the same speaker split ("divided into 200 speakers for training and 95 speakers for testing", Sec. 3). They add white noise to the test data only (Sec. 4.1, −20 to 30 dB) and report WER. A different recogniser and different features are the thing a state-of-the-art comparison measures, not a change of condition.
   - From the rendered Fig. 2 of the ISCA PDF: MWSP is about 5.5% WER at 0 dB (MSP and PUM about 6%), against the target's 24.62%. Their video-only system alone gives a constant 14.82% WER (stated in Sec. 4.1), already below the target's audio-visual 0 dB figure. Their stream weights are also chosen without knowing the noise level, which is a harder setting than the target's per-SNR exponents.
   - Real differences remain. The test material is not identical: Seymour has 15,200 test tokens from the 95 speakers, while the target uses 700 sequences from the same 95 speakers, and the target does not say how it picked them. Seymour uses whole-word models. The values are read from a plot.
   - Fix: fill `today` with Seymour 2007, about 5.5% WER at 0 dB (MWSP, read from Fig. 2), on the 200/95 XM2VTS speaker split with white noise on the test audio, and name the remaining differences. Rewrite the first Verdict sentence and the M06 State-of-the-art line: first on its split at publication, and roughly four times the word error of a later system on the same split and noise at 0 dB<!--calc-->. Update `short` the same way.

2. **Major: wrong statement about how the target cites its reference 8.**
   - Text at fault: M06, "embedded joint training of phone-level asynchronous models was already in its own reference 8, cited only for the viseme table [3]".
   - Evidence: the target cites [8] four times. In Sec. 1 it is cited for feature fusion ("followed by a dimensionality reduction transform [8]") and for concatenative models ("models that require the concatenation of the audio and visual observations [8]"). In Sec. 2 it is cited for the phoneme-viseme pairs ("as defined in [8]"), and in Sec. 3 for the correspondence tables ("tables [8]").
   - Fix: "cited for feature fusion and the phoneme-viseme table, never for its product HMM".

3. **Minor: the target misdescribes its reference 10, and the review drops it from the population instead of counting it.**
   - Text at fault: Appendix, "reference 10 (Potamianos et al., ICASSP 2001) has no source text in the collection and is excluded from the count". The audit says "described by the target as state-synchronous".
   - Evidence: Crossref gives 10.1109/ICASSP.2001.940794, "Asynchronous stream modeling for large vocabulary audio-visual speech recognition", by Luettin, Potamianos and Neti (first author Luettin), pp. 169-172. The title says it is an asynchronous-stream (product HMM) paper. Yet the target's Sec. 1 says [10] "assumes the audio and video sequences are state synchronous", which is an internal misattribution that the review repeats in its audit. Under the writer rules ("Do not drop known studies ... count them as having no source text"), it belongs in the population as unclassified, giving 40 prior with 12 unclassified.
   - Fix: correct the first author. Count it as unclassified, or label it from its title and abstract as out of step if that passage can be found. Add one line under "Where the claims outrun the evidence" saying that the target's Sec. 1 calls its own ref. 10 state-synchronous although that paper is about asynchronous stream modelling. That strengthens the "standard" verdict.

4. **Minor: Dean et al. 2007 is described wrongly.**
   - Text at fault: Appendix, "[8] splits by session and uses babble noise". Reference 8 annotation, "session split".
   - Evidence: Dean et al. (Sec. 3.2) train on the 200 'client' speakers and test on the 95 'impostors' ("to ensure that none of the test speakers were used in training"). Within that, sessions 1-2 are used for training, session 3 for tuning and session 4 for testing. So the 200/95 speaker split is the same as the target's; what differs is the noise (speech babble at 0, 6, 12 and 18 dB) and the restriction to sessions. Their 0 dB audio-visual WER is not on white noise, so it cannot fill `today`, but the reason given is wrong.
   - Fix: "[8] keeps the 200/95 speaker split but trains on sessions 1-2, tests on session 4 and uses babble noise".

5. **Minor: the inference about the tuned exponents is stated as fact, and the oracle-SNR point is missing.**
   - Text at fault: Verdict, "Exponents tuned per noise level on unnamed data (§4) make Table 1 an optimistic bound."
   - Evidence: §4 says only that the exponents "are obtained experimentally to minimize the average word error rate". The paper does not say they were tuned on the test set, so the optimism is an inference and should be worded as one. The reservation is also incomplete: per-SNR exponents mean the decoder is given the true test SNR, which neither the paper nor the review mentions. Seymour 2007 (ref. 7) estimates weights per frame "assum[ing] no prior knowledge of the noise type or level", which is a ready contrast.
   - Fix: "Exponents chosen per noise level with no held-out data named (§4), and with the test SNR known to the decoder, probably make Table 1 optimistic."

6. **Minor: the Dean et al. citation is close to gate filler.**
   - Text at fault: Appendix, "[8] splits by session and uses babble noise" (its only use).
   - Evidence: Dean et al. 2007 is cited only to be set aside, and the reason given is wrong (finding 4). Chu and Huang [2], the JHU report [3], Dupont and Luettin [4] and Potamianos 2003 [5] each carry an argument. Ref. 6 serves a real question to the authors.
   - Fix: keep [8] only with the corrected description from finding 4, as the nearest later same-speaker-split result under a different noise, or drop it.

7. **Minor: reference entries are incomplete.**
   - Evidence: Crossref gives pages for Chu and Huang 2000 (vol. 2, pp. 747-750) and Dean et al. 2007 (pp. 666-669), and the review gives none for either.
   - Fix: add the pages. All DOIs I checked match their titles and authors: 10.21437/ICSLP.2002-123, 10.21437/ICSLP.2000-377, 10.1109/6046.865479, 10.1109/ICME.2002.1035365, 10.21437/Interspeech.2007-282 and 10.21437/Interspeech.2007-285.

8. **Minor: the body is close to the cap.**
   - Evidence: from "## Verdict" to the Appendix the body is 7,014 characters with link markup and about 6,870 rendered. If the checker counts raw markup, this breaks the 2,500-7,000 range.
   - Fix: trim when rewriting for finding 1. For example, the "Weak reference" bullet can lose its second clause, since the noise-matched contrast is already made in M06.

Points checked with no fault found:
- M06 "standard". Chu and Huang 2000 (cross-chain coupling, read), the JHU 2000 phone-synchronous jointly trained product HMM (read) and Dupont and Luettin 2000 are real priors. 7 of 28 is a design count with its denominator and 11 unclassified. I spot-checked the four 1997-98 out-of-step members (André-Obrecht 1997 master-slave or product HMM, Rogozan 1997 product models, Dupont 1998 multi-stream asynchrony, Jourlin 1997) and they are plausible.
- The absence check is bounded to its terms, Chu and Huang (outside the collection) is added explicitly, and the prior / concurrent / later labels follow the 2002-09 first-public date. Nefian ICASSP 2002 and Liang ICME 2002 are rightly concurrent.
- No banned or pipeline wording before the Appendix. `short` has no slot codes. There is no M12 section, and every state-of-the-art cell is "–".

Count: 8 findings (2 major, 6 minor).
