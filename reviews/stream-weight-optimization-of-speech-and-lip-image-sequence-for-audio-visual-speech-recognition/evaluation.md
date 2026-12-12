Evaluator: a language model separate from the writer

Evaluation of the review of Nakamura, Ito, Shikano, "Stream weight optimization of speech and lip image sequence for audio-visual speech recognition", ICSLP 2000 (doi:10.21437/ICSLP.2000-468).

Version check: the source text is the ICSLP 2000 paper itself (NAIST repository PDF, sha256 8392cc56..., pp. 20-23). The PDF was rendered page by page and checked; the OCR text has gaps in the figures, so the figure values below come from the page images. Gates rerun read-only: check_review 0 FAIL / 0 WARN (body 6,521 characters, 7 references); verify_quotes 35 found, 0 missing. No linkedin.txt in the work dir; this is correct, because the target is not on arXiv.

## Findings

1. **Major. Standing basis is false: a same-group, same-corpus prior is missing.**
   Text at fault: Verdict, "no other audio-visual recognizer has used this corpus (Appendix)"; verdict.json `standing.basis`, "No other audio-visual recognizer has reported on this corpus before or since"; Appendix, "Same-group priors: the group's earlier audio-visual papers in the collection are speech-to-lip synthesis studies".
   Evidence: Nakamura, S., Nagai, R., Shikano, K., "Improved bimodal speech recognition using tied-mixture HMMs and 5000 word audio-visual synchronous database", Eurospeech 1997, pp. 1623-1626, doi:10.21437/Eurospeech.1997-464 (ISCA archive page and PDF checked). The ISCA abstract describes a "collection of image and speech synchronous data of 5240 words" with 2-D mouth power-spectrum features, which is the target's Table 1 corpus and front end. The PDF reports 4740 training words and 100- and 500-word tests (Sec. 3, Tables 3-4: lipreading 85.0% on 100 words, 60.4% on 500 words, tied-mixture, open). It also runs early integration with stream weights "changed according to SNR", swept over the full range at each SNR (Figs. 5-6), with white Gaussian noise. The target does not cite it. The collection does not hold it, so the corpus check in the Appendix could not find it; the published sentence still claims something absolute. The same group's [later] ICASSP 2002 paper (Nakamura, Kumatani, Tamura, "Robust bi-modal speech recognition based on state synchronous modeling and stream weight optimization") also proposes GPD stream-weight optimization and probably uses the same data, so "or since" is doubtful too.
   Fix: Name the 1997 paper as a same-group prior in the Verdict, M03 and the Appendix. The standing may stay "no shared measure" only if the test conditions differ. The 1997 AV figure appears to use the 100-word test (visual-only near 85%), while the target's visual-only is 54.8%, which is closer to the 500-word test (60.4%), so state that as an inference. Rewrite `standing.basis` to name the 1997 result and explain why it is not like-for-like. Add the 1997 paper to the M03 population as "manually per condition": 9 of 14, not 9 of 13. The M03 verdict stays standard. Also note that the 1997 paper already supplies the per-SNR best-weight sweep on this corpus. The target leaves that sweep out of its own results, which makes the missing oracle row a sharper point.

2. **Major. Cox et al. quoted against their own text.**
   Text at fault: M03, "Cox et al.'s entropy weight 'does not require an estimate of the SNR to be made' [4]".
   Evidence: In Cox 1997 that clause describes the general confidence ratio a = cA/(cA+cV) (Sec. 4). For the method actually tested, Cox state "The EDCM technique requires an estimation of the SNR": they classify the test signal as one of the 6 training SNRs from audio-likelihood distributions, then smooth the result (Sec. 5). The contrast with the target's need for a known, sampled noise condition is therefore much weaker than the review says. Cox still needs no adaptation words from the test environment, but they do need an SNR classifier trained on the same SNR set.
   Fix: Replace the sentence with: Cox et al.'s EDCM weight needs no adaptation words but still "requires an estimation of the SNR", obtained by classifying the test signal into one of the training SNRs [4]. Keep "close to ideal" in the Verdict, but drop the implication that Cox avoided per-condition knowledge.

3. **Major. A claim that outruns the evidence is missed, and the review repeats the authors' wording.**
   Text at fault: The "Where the claims outrun the evidence" section does not address the authors' sentence "The proposed method outperforms each audio-only and visual-only speech recognition system, even in SNR 0dB and Clean conditions" (Sec. 4.4).
   Evidence: Fig. 6, right panel, 1000-word dictionary, gives the values from which the abstract's gains are computed: audio-only clean 98.2, 30 dB 97.0, 20 dB 74.6, 10 dB 15.8, 0 dB 1.4; visual-only 54.8; proposal clean 98.2, 30 dB 96.6, 20 dB 89.8, 10 dB 72.0, 0 dB 56.6. The abstract's 55.2, 56.2 and 15.2 are exactly proposal minus audio-only<!--calc-->. With estimated weights the system ties audio-only when clean and falls 0.4 points below it at 30 dB<!--calc-->. At 0 dB it is only 1.8 points above visual-only<!--calc-->. The review's general sentence that the gains "measure the visual stream as much as the estimator" is right, but the numbers that prove it are in the paper and not used.
   Fix: Add a bullet quoting Sec. 4.4 in full. Then give the Fig. 6 values: no gain when clean, a loss at 30 dB, and +1.8 over visual-only at 0 dB. Use these to back the Verdict sentence on the visual stream.

4. **Minor. The headline numbers are attributed to the wrong figure, and one question is answered by the paper.**
   Text at fault: "The gains over audio-only (Abstract, Fig. 7)"; Questions, "Are the gains in the Abstract absolute percentage points?"; extra.json `verification_status`, "Fig. 7 gives curves only".
   Evidence: Fig. 6, right panel, prints the values, and the abstract's gains are absolute differences of them (see finding 3).
   Fix: Cite Fig. 6 for the numbers and delete the question. Also note that Fig. 6 averages five random sets of 15 adaptation words (Sec. 4.4). That averaging is the paper's only repetition and should be credited to the authors. Fig. 6 also shows that the 500- and 1000-word dictionaries differ by at most about 1 point at 1000. So the "chosen from test accuracy" bullet is a real protocol flaw but has little numerical effect; say so.

5. **Minor. The Appendix population wording conflates two sets of 16.**
   Text at fault: "Prior population 23: 16 in the collection and 7 known only from citing papers. Of the 16 classified ...".
   Evidence: The audit decisions show that the 16 classified include Potamianos & Graf 1998, which is not in the collection, and exclude Movellan 1996, which is in the collection but has no source text. Adjoudani & Benoit 1996 is classified "automatic" with "no source text ... as described in the topic table".
   Fix: State "16 in the collection (15 classified, 1 with no source text) and 7 known only from citing papers (1 classified from the target's Sec. 1)". Label Adjoudani as classified from a citing description.

6. **Minor. Audit decision reasons are carried over from another target.**
   Text at fault: The decisions in this review's suffixed audit key give "target ref 3" for Stork 1992, "target ref 4" for Bregler 1993, "target ref 6" for Silsbee, "target ref 8" for Rogozan 1998, "target ref 9" for Teissier, "target ref 10" for Dupont 2000 and "target ref 18" for Heckmann 2001. Every [later] exclusion reads "first public after 2002-03".
   Evidence: This target's refs. 3, 4 and 6 are Cox 1997, Hernando 1997 and Rahim & Juang 1996. The window in this review is "[later] after 2001-04". These reasons belong to the 2001 hybrid ANN/HMM review, and they are merged into the published components table.
   Fix: Rewrite the reasons under this review's key, for example "cited by the 2001 hybrid ANN/HMM study", and use the 2001-04 boundary.

7. **Minor. Miyajima 2000 is labelled inconsistently.**
   Text at fault: The audit `read_fulltext` lists isca-miyajima00_icslp with role "prior", and `tally.read_prior` includes it.
   Evidence: Miyajima appeared at the same conference (ICSLP 2000, October 2000), and the review correctly labels it [concurrent].
   Fix: Change the role to "concurrent" and remove it from read_prior.

8. **Minor. The M03 ahead/standard judgment is right but needs one sentence.**
   Text at fault: The M03 verdict line.
   Evidence: The verdict checks out. Jourlin 1997 maximises the correct model's likelihood ratio against the others on a learning set (Sec. 2.1.2). Potamianos & Graf 1998 train exponents by GPD (MCE). The target calls its own method an approximation of MCE (Sec. 3). The new elements are a binary interval search and the use of 15 words. Both are a novel component shown once, with no matched comparison, so the verdict is standard under the rules. All dates are correct: Cox and Jourlin are from AVSP, September 1997; Potamianos & Graf from ICASSP, May 1998; Miyajima from ICSLP, October 2000, [concurrent].
   Fix: None required beyond findings 1 and 2. Optionally add "the few-word binary search is new, but it is never compared with any other estimator" to make the basis for standard explicit.

9. **Minor. Reference metadata is incomplete.**
   Text at fault: refs entries for Potamianos & Graf 1998 and Duchnowski 1994.
   Evidence: Crossref gives 10.1109/ICASSP.1998.679695 as "Discriminative training of HMM stream exponents for audio-visual speech recognition", ICASSP '98, vol. 6, pp. 3733-3736. The title, authors and DOI match. Crossref gives 10.21437/ICSLP.1994-139 pages as 547-550. `"pid": null` in refs.json (and `""` in <slug>.refs.json) is handled by build_refs.py (`r.get('pid') or []`) and check_review.py (`if x else []`). The gates pass and publish_review.py does not read the reference pid, so a reference outside the collection is acceptable.
   Fix: Add volume 6 to Potamianos & Graf and pages 547-550 to Duchnowski. Leave the pid empty.

10. **Minor. Wording close to process notes.**
    Text at fault: M03, "the read priors use other speakers and vocabularies".
    Evidence: "read priors" describes the review's own process rather than the field.
    Fix: Write "the earlier weighting studies [2], [4] use other speakers and vocabularies".

Checked and correct:
- Every quote from the target, Cox, Jourlin, Miyajima and Yu 2022 appears in the source.
- 15 adaptation words, weights "tied for all phonemes and states", the stop at 0.05, the 1000-word estimation dictionary, and Table 1 (one female speaker, 5240 ATR words, 160x120, 30 frames/s) are all correct.
- Yu 2022 does report that the DFN beats oracle dynamic stream weighting, with a 51% relative WER reduction over hybrid audio-only.
- DOIs for the target, Miyajima (10.21437/ICSLP.2000-446) and Yu (10.3390/s22155501) are correct.
- English only. `short` has no slot codes. There is no M12 section. State-of-the-art cells are "–".

Count: 10 findings (3 major, 7 minor).
