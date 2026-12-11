Evaluator: a language model separate from the writer

# Evaluation: see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading

Target: Duchnowski, Meier, Waibel, ICSLP 94 (wiki pid isca-duchnowski94_icslp; source text checked: ISCA Archive PDF, sha256 f2949270..., the published article itself, so the version is right). Gates rerun read-only: check_review.py 0 FAIL, 0 WARN, body 6,901 characters. All five DOIs in the reference list resolve to the stated titles, authors and venues (Crossref).

## Findings

**1. major. Missed later same-task comparator that decides both the M06 state of the art and the M12 fusion-level point.**
Text at fault: M06 "**State of the art:** The best later result on this task is the group's 1997 system, 50% visual-only word accuracy on one speaker with 16 discriminant parameters or gray levels [[3]]"; Verdict "The group later chose phone-level fusion [[3]], as the data here support."
Evidence: Meier, Hürst, Duchnowski, "Adaptive bimodal sensor fusion for automatic speechreading", ICASSP 1996, doi:10.1109/ICASSP.1996.543250 (Crossref-confirmed; open copy at publikationen.bibliothek.kit.edu/328896/2485). Same group, same task (speaker-dependent continuous German spelling), same split shape (170 training / 30 test sequences, one speaker), visual input "Linear Discriminant Analysis coefficients of the gray-scale pictures of the lip region (top 32 coefficients per image frame)" (Sec. 2). It reports "The recognition rate on the visual data (without acoustic information) was 55%" (Sec. 5), higher than the 50% the review names as the best later value, and it reruns exactly the target's fusion-level comparison (input, hidden and phone layer, Fig. 3-4, seven noise conditions): "We obtain the best results using the combination on the phonetic layer" and "the hidden- and input-combination recognition performance suffers more in these cases" (Sec. 5). It also trained the networks with 16 dB noisy audio (Fig. 5), the experiment the review lists under "What the field needs next" (M03). The 1997 sentence the review relies on ("Combining visual and acoustic data on the phonetic level has shown to give the best results") is a one-line statement that most likely summarises this 1996 test. Note also that the 1997 table itself gives 55% visual-only at 16 and 8 dB SNR, so "50%" is the lowest of its three visual-only cells.
Fix: replace the M06 state-of-the-art line with "[later] Meier et al. 1996, same task and one-speaker split shape, 32 LDA coefficients: 55% visual-only, level with the target's best gray-level score (55, mumi-2) and above its LDA scores (52-53)"; update slots.json M06 `sota`, verdict.json `today` and the Appendix later count (2 later decoders on the same task, not 1). Cite the 1996 test, not the 1997 sentence, for "the group later found phone-level fusion best"; replace the M03 "next" item (already done in 1996) with a still-open one (e.g. multi-speaker or held-out-speaker fusion comparison). Also check Duchnowski, Hunke, Büsching, Meier, Waibel, ICASSP 1995, doi:10.1109/ICASSP.1995.479285 (same group, later, LDA input with face tracking) as another later same-task point.

**2. major. The M06 `ahead` rests on 0 of 2 classified priors while 6 of the 8 prior decoders are left unclassified; the counterexample hunt is not shown.**
Text at fault: "a phone-supervised linear discriminant projection of lip pixels, absent from the two classified earlier decoders (Appendix)"; "None of the 2 classified earlier decoders uses a learned projection of lip pixels (Appendix), so the design is ahead."; table "of 2 classified (2)".
Evidence: Rule (a) asks that none of the N earlier studies has the design. Here N is effectively 2 out of a population of 8 that the review itself defines. The six cited decoders are well-described in the field and can be classified from the target's and Bregler 1993's own descriptions plus their known designs: Petajan 1984 (thresholded binary mouth images, geometric measures and image templates), Yuhas et al. 1989 (downsampled gray-level mouth images fed directly to a network), Stork et al. 1992 (lip markers; Bregler 1993 Sec. 6: "used artificial markers on the lips. No visual feature extraction was integrated"), Mase and Pentland 1991 (optical flow in mouth windows), Silsbee and Bovik 1993 (vowel task, image-based features), Goldschen 1993 (geometric oral-cavity features, with principal components used to rank those features, i.e. a learned projection of geometry, not of pixels). The closest counterexamples a reader will raise are (i) Goldschen's PCA over geometric features and (ii) Petajan et al. 1988 (CHI, cited by the same group's ICNN 1993 paper), which coded mouth images with a learned vector-quantization codebook. Neither is a supervised linear projection of lip pixels, so the verdict likely survives, but the review must say so. My own hunt (Eigenlips [concurrent, PCA], Bregler et al. ICNN 1993 = same experiment as ref. 2, Wolff/Prasad/Stork/Hennecke NIPS-6) found no earlier supervised linear discriminant projection of lip pixels; the verdict is plausible, the stated basis is not enough.
Fix: classify all 8 priors (state "0 of 8 prior decoders use a supervised projection of lip pixels; 0 use any linear projection of pixels; one projects geometric features (Goldschen), one uses a learned image codebook (Petajan et al. 1988)") and narrow the claim to "supervised (phone-labelled) linear projection of lip pixels". Change the table cell to a count with its real denominator ("... 2 of 8, 6 classified from descriptions" or the full 8 of 8).

**3. major. "The fusion-level conclusion does not hold" overstates what the target's data show and does not credit the authors' own caveat.**
Text at fault: Verdict "The coding result holds; the fusion-level conclusion does not."; M12 "Read together, these facts undo the abstract's conclusion on fusion level."; Claims bullet "'Integration of higher order input features works best' (Abstract) contradicts the authors' own finding that only Net-P always beats both single modalities (Section 3.2)."
Evidence: The authors themselves write "Comparison of different net structures yields more equivocal conclusions" and "neither Net-I nor Net-H have been optimized at this time (for instance, the number of hidden units, 15 was inherited from Net-P)" (Sec. 3.2), and they attribute Net-H's loss at the highest noise level to training without noisy audio. The abstract's wording is "Results suggest". On the target's own data the claim is unsupported (unresolved), not refuted; "best scores" and "always better than either single modality" are different criteria, so "contradicts" is wrong. What does undo the conclusion is the group's own later test (finding 1), which found phone-level fusion best on 30 test sequences.
Fix: Verdict: "The fusion-level conclusion is not supported here, as the authors' own Sec. 3.2 concedes ('more equivocal conclusions'), and the group's 1996 rerun on 30 test sequences found phone-level fusion best [Meier 1996]." Claims bullet: "The abstract's 'Results suggest that integration of higher order input features works best' is stronger than Sec. 3.2, where the authors call the comparison 'more equivocal' and note that only Net-P always beats both single modalities." Keep M12 as a section only if it is phrased as the reason the ranking is undecided (test size, per-condition bias) with the 1996 result as the deciding later evidence.

**4. minor. Standing omits the one shared measure that does exist and that does not favour the target.**
Text at fault: Verdict first sentence "There is no shared measure for the headline ..."; verdict.json `at_publication: "no shared measure"`.
Evidence: Bregler et al. 1993 (notes b4) report relative error reduction on the same task and architecture: noisy error 52.8% to 24.4% for speaker msm, a 54% reduction<!--calc-->, and 11.2% to 6.8% clean, a 39% reduction<!--calc-->; the target reports 30-37% (mumi-2) and 40% (mum9-10). Speakers differ, so not like-for-like, but the reader should be told that the earlier system's error reductions were at least as large.
Fix: add one clause: "the 1993 system's relative error reductions on its speakers (39% clean, 54% noisy<!--calc-->) were as large or larger than the 30-40% here."

**5. minor. The abstract's visual-only range is itself an overreach that the review does not flag.**
Text at fault: absent; the review states "38-55% across input codings (Table 1)" without noting the abstract's figure.
Evidence: Abstract: "visual-alone recognition of 45-55%"; Table 1 contains 44 (gray levels, mum9-10) and 38 (DFT ring, mum9-10). Sec. 3.1 also reports 72% under "optimal lighting and recording conditions" with no table.
Fix: add a bullet to "Where the claims outrun the evidence": the abstract's 45-55% leaves out two of eight Table 1 cells (44 and 38); the 72% figure has no test-set description.

**6. minor. Author-stated limitations presented as the review's finding.**
Text at fault: "The claim of a practical, non-invasive capture (Sec. 1) still requires the speaker to hold the lips inside an on-screen rectangle (Sec. 2.1), and the authors report that lip size changes of 10-20% cause severe degradation (Sec. 4)."
Evidence: Sec. 4: "The present system, however, is still fairly restrictive (though non-invasive). It is also not sufficiently robust against relatively small changes in the visual input."
Fix: credit it: "The authors concede (Sec. 4) that the system 'is still fairly restrictive' ...", or drop the bullet since it adds nothing beyond the authors' own text.

**7. minor. "decisive test" overstates the authors' wording.**
Text at fault: "which the authors name as the decisive test (Sec. 3.2)".
Evidence: Sec. 3.2: "A better test of whether the smaller parameter count benefits generalization might be speaker-independent recognition which we intend to test."
Fix: "which the authors name as a better test (Sec. 3.2)".

**8. minor. Inference worded as fact.**
Text at fault: Verdict "rests on plotted margins of a few letters on 15 test sequences"; slots.json M12 note "Margins of a few letters decide the fusion ranking."
Evidence: Fig. 4 gives no numbers (notes Q2); "marginally best" is the authors' word, but "a few letters" is the reviewer's reading of the plot combined with the ~90-letter estimate.
Fix: "rests on margins the authors call 'marginal', shown only in Fig. 4, on about 90 test letters<!--calc-->".

**9. minor. Table count cells hide the denominator.**
Text at fault: M06 "Raw gray levels, FFT or lip geometry, of 2 classified (2)"; M12 "Speaker-dependent, two speakers, of 2 classified (2)".
Evidence: The population is 8 prior decoders; the cells read as 2 of 2.
Fix: after finding 2, show "n of 8"; until then write "2 of 8 prior (6 unclassified)".

**10. minor. Reference 4 lacks pages; heading name mismatch.**
Text at fault: ref. 4 "Proc. 1st International Conference on Spoken Language Processing (ICSLP 90), 1990." ; section heading "### M06 Decoder: visual input coding and fusion level" vs table "M06 Processing and decoding".
Evidence: Crossref gives pages 1373-1376 for doi:10.21437/ICSLP.1990-207.
Fix: add "1373-1376"; use the same component name in heading and table.

Checked and correct: target title, authors, venue, year, pages and DOI; ±6-month labels (Eigenlips ICASSP April 1994 = concurrent; 1996 and 1997 = later); Table 1 numbers (55/44, 52/45, 53/52, 50/38); 384 to 32 = factor 12; 30-37% and 40% error reductions; 170/15/15 split; footnote on bias b; Net-I below audio-only on clean speech; "marginally best ... except at the highest noise level"; 1993 values 31.6/46.9 and 39/150 test sequences; 1997 values 50/66.5/36.2 and 30 test sequences; the 1.1-point calc. No banned or pipeline wording before the Appendix; English only; `short` has no slot codes; state-of-the-art cells only on the same task.

Count: 10 findings (3 major, 7 minor).
