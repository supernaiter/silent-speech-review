# Evaluator: a language model separate from the writer

Target: Hueber et al., "Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface", ICASSP 2007, doi:10.1109/ICASSP.2007.366140. Date: 2026-11-30.
Sources checked: the target (papers/icassp2007-hueber-eigentongue-ssi/source/paper.pdf, page 3 rendered with layout for Table 1), the review .md, claims.md, slots.json, row.json, .bib, refs, both audit JSONs, and the full texts in the wiki for refs [2], [5], [6], [7], [8], [9], [10], [11], plus isca-kaburagi98_icslp, isca-potamianos97_avsp, isca-cai11_interspeech and doi-10.1016-j.specom.2018.02.002. DOIs checked on Crossref.

Version check: the wiki source is the author-hosted manuscript of the ICASSP 2007 paper (4 pages, I-1245 to I-1248, IEEE copyright line on page 1). It matches the Crossref record for the target DOI. Correct version.

## Claim table

| Claim | Where checked | Result | Note |
|---|---|---|---|
| Table 1 per-LSF values quoted in claims t13 | Target p. 3, Table 1 (layout render) | correct | All 36 cells match. Column headers: Tongue Contour, Eigentongue, Eigentongue + history. Unit: % of total dynamic range. |
| Mean 14.7% to 13.0% of the LSF range, 11% relative (inference) | Table 1 | correct | Means are 14.72, 13.04 and 12.48. Relative change is 11.4%. |
| 6 tongue features against 20 Eigentongue components | Sec. 4 | correct | 15 features in total against 29 in total; the 9 lip features are the same in both arms. |
| 15% of frames failed tracking and were removed from training | Sec. 3.1.1 (15%); Sec. 4.1 (removal) | correct, wrong location | The removal from training is stated in Sec. 4.1, not 3.1.1. See finding 11. |
| 971 validation frames used also for model selection | Sec. 4 | correct | "independent set of 971 frames for model selection and validation". 71502 + 971 = 72473. |
| 72473 frames, "one hour", about 40 min | Sec. 2.1, Abstract, Sec. 1 | correct | 72473 / 30 Hz = 40.3 min. The 43 min in [8] (Sec. 3) does not fit the frame count either. See finding 15. |
| History: LSF 5 rises from 11.5 to 11.9, LSF 8 from 11.8 to 12.1; mean falls 4% | Table 1; Sec. 4.2 | correct | 13.04 to 12.48 is a 4.3% fall. The authors list improvements only for LSFs 2, 4, 6, 7 and 11. |
| Bars of ±0.2 to ±0.4 assume Gaussian; 971 frames is about 32 s | Table 1 caption; Sec. 4 | correct, but "consecutive" is unsupported | The paper does not say that the frames are consecutive. See finding 10. |
| Authors concede that SSI adequacy is open | Sec. 5 | correct | Credited. |
| Eigentongues encode the hyoid bone and muscles | Sec. 3.1.2 (top of p. 3) | correct | Credited to the authors. |
| Eigenfaces credited, Eigenlips not | Sec. 3.1.2; reference list | correct | The target has no Eigenlips or lip-reading reference. |
| Area-based mouth features beat contours [2] | Lucey 2005, Sec. 1 | insufficient / misattributed | This is Lucey's summary of Potamianos et al. 1998 (Lucey's ref [3]). Lucey runs no contour-vs-area experiment. See finding 3. |
| PCA mouth features separated speakers more than words [2] | Lucey 2005, Sec. 5 | correct | The statement covers PCA and DCT features on multi-speaker data. |
| Barker 1999: neural LSP correlation 0.49 to 0.54 with dynamic features | Barker Table 5, Neural Net, All Data | correct | Static 0.49, Combined 0.54. |
| Barker 1999: three-fold rotation | Barker Sec. 3.1 | correct | Utterances were randomly divided into three equal sets and the sets were rotated. |
| Engwall 2005: jackknife rotation and informal listening | Engwall Secs. 4–5 | correct | EMA plus optical motion capture, one female Swedish speaker. |
| Li 2019: 6.17% against 6.45% WER | Li Table 2 | correct numbers, not like-for-like | DCAE at length 60 against DCT at length 30. LM conditions are missing. See finding 6. |
| Gosztolya 2019: NMSE 0.377 against 0.534 | Gosztolya Table I | correct numbers, not like-for-like | AE with 13 frames against raw pixels with 1 frame. See finding 7. |
| Sonkar 2026: 15.93% WER on TaL1 | Sonkar abstract | correct | ASR model (Whisper Medium) is not stated in the review. See finding 8. |
| Florescu 2010: 75.3% to 45.7% | Florescu Table 2 | correct | Portable system, isolated words, vocalized reference with vocalized test against vocalized reference with silent test. |
| [8]: phone-class basis frames; 43 minutes | [8] Secs. 3–4 | correct | |
| No ultrasound-to-speech study precedes the target (M12, Appendix) | Target Sec. 1, refs [3], [4] | wrong | Contradicted by the target's own references. See finding 1. |
| "behind needs three" (M12) | Wiki: isca-kaburagi98_icslp | insufficient | A third comparable earlier mapping is in the wiki. See finding 2. |
| 32 of 39 "mentioning PCA or EigenTongues" against the Appendix "PCA/EigenTongue or 2D-DCT, 32 of 39" | M06 audit note | contradiction | The audit note gives PCA/EigenTongue 32 and DCT 13. See finding 4. |
| DOIs of [1], [3], [4], [5], [6], [8], [9], [10], [11] | Crossref | correct | Every DOI resolves to the stated title, authors and pages. 10.21437/Interspeech.2010-195 is Florescu et al., pp. 450–453. |

## Findings (ordered by impact)

**1. Major. Location: M12 Usual approach ("No ultrasound-to-speech study precedes the target (0 of 51 …)"); Appendix M12 ("0 earlier ultrasound-to-speech studies"); table row M12 ("0 earlier ultrasound studies").**
Evidence: the target cites two earlier ultrasound-to-speech mappings by its own group: [4] Denby and Stone 2004, "Speech Synthesis from Real Time Ultrasound Images of the Tongue", and [3] Denby et al. 2006 (target Sec. 1; Sec. 3.1.1: "As in [3] and [4] …"). The review cites both in M06 as the usual contour practice. The M06 audit records "neither is in the wiki". The zero is therefore a gap in the ledger, not an absence in the field, and the review contradicts itself across slots. The rules require the target's reference list to be checked for priors missing from the ledger, and those priors to be named.
Fix: "No earlier ultrasound-to-speech study is in the ledger (0 of 51, pattern match). The target's [3] and [4] are earlier ultrasound-to-speech mappings by the group (as described in the target, Sec. 3.1.1); their evaluation protocol was not read." Make the same change in the Appendix and the table cell.

**2. Major. Location: M12 verdict ("the protocol is weaker than both prior mappings, but behind needs three"); Appendix M12.**
Evidence: the review takes its M12 comparison set across signals (Barker 1999, video lip parameters; Engwall 2005, EMA). Under that setting the wiki holds a third earlier comparable mapping: Kaburagi and Honda, ICSLP 1998 (isca-kaburagi98_icslp), "Determination of the vocal tract spectrum from the articulatory movements …". It holds out one of 488 utterances at a time, rotates over the whole set, and scores a 30-order cepstrum distance. That gives three earlier ledger papers in the review's own setting. All three rotate held-out utterances, and none reuses its test set for model selection. "Behind needs three" is stated without counting, and the count appears to reach three. Kaburagi's spectral-distance scoring is also closer to the target's frame-wise spectral error than Barker's correlation.
Fix: read Kaburagi 1998 and count the earlier comparable papers (Kaburagi 1998, Barker 1999, Engwall 2005). Then either give "behind", naming the best prior read and stating how the rule is met, or explain why Kaburagi falls outside the setting. Update the table row, verdict.json and the Appendix.

**3. Major. Location: Verdict ("where area-based features had already beaten contours [2]"); M06 ("Eigenlips followed Eigenfaces, and area-based mouth features outperformed contours and resisted visual noise [2]"); bib/ref note for [2] ("area-based PCA/DCT against contour features in lip reading").**
Evidence: Lucey et al. 2005 compare only area-based variants (PCA, MRPCA, DCT, MRDCT). The contour-vs-area result is a sentence in its Sec. 1 that summarises Potamianos et al. 1998 (Lucey's ref [3]). Eigenlips is Bregler and Konig, ICASSP 1994 (Lucey's ref [5]). The M06 verdict therefore rests on secondary descriptions of papers that were not read, and the reference note misdescribes Lucey's own experiments. A direct, readable prior is in the wiki. Potamianos, Cosatto, Graf and Roe, AVSP 1997 (isca-potamianos97_avsp), report that "the DWT based visual front end is superior to the geometric feature based approach" (Sec. 5, Table 3, visual-only test-set word accuracy).
Fix: cite Potamianos et al. 1997 (read) for the area-over-contour result. Cite Bregler and Konig 1994 for Eigenlips, or write "Eigenlips (Bregler and Konig 1994, as described in [2])". Rewrite the [2] note as "Prior; summarises the area-vs-contour and Eigenlips precedents (Sec. 1); speaker-over-word separation of PCA/DCT features (Sec. 5)."

**4. Major. Location: M06 State of the art ("whole-image coding itself survived, with 32 of 39 unique studies mentioning PCA or EigenTongues"); M06 verdict ("the transfer became the field's default"); Appendix M06 ("PCA/EigenTongue or 2D-DCT, 32 of 39").**
Evidence: (a) The body and the Appendix label the same count differently. The M06 audit note reads "PCA/EigenTongue 32, DCT 13, autoencoder 13, raw-image CNN 2", so 32 is the PCA mention count, not "PCA or DCT". (b) It is a full-text mention count over all years. Li 2019 [5], for example, mentions EigenTongue only as background. It cannot show that PCA "became the default". (c) The review leaves out within-ultrasound evidence that PCA was replaced. Cai et al., Interspeech 2011 (isca-cai11_interspeech, listed as read in the M06 audit), Sec. 5.2: "a significant increase (about 5%) of the recognition accuracy was introduced by using DCT features". Ji et al. 2018, Speech Communication 98 (doi-10.1016-j.specom.2018.02.002), Sec. 3.3: DCT gave better scores than Eigentongues, and the SSC benchmark moved to DCT. Li 2019 [5], Sec. 1: DCT features "are more effective than EigenTongue features". The year-blind count is labelled "(pattern match, all years)", which is honest, but the conclusion drawn from it is stronger than the count supports.
Fix: "Image-level coding became the default, but PCA itself gave way to 2D-DCT within the group's own benchmark (Cai et al. 2011; Ji et al. 2018) and then to learned encoders [5] [6]; 32 of 39 unique studies mention PCA/EigenTongues (pattern match, all years)." Correct the Appendix label to "PCA/EigenTongue 32, DCT 13 of 39 (mentions)".

**5. Minor. Location: M06 Usual approach and verdict; M12 Usual approach.**
Evidence: the M06 usual approach uses an ultrasound-only setting (tongue contour). M06 novelty uses a cross-signal setting (Eigenlips), and so does the M12 usual approach (Barker, Engwall). The rules require one setting definition across slots, or an explicit reason for a narrower one. The M06 verdict ("standard") is consistent with the any-signal novelty rule: Eigenlips (1994) is an earlier image-level PCA design, and "ahead" would also need repetition, which one speaker and one split do not give. The text, however, never states which boundary it applies.
Fix: add one sentence, for example: "Novelty and protocol are judged across visual and articulatory-to-acoustic mapping; the usual feature at the time within ultrasound was the contour."

**6. Minor. Location: M06 State of the art (Li 2019).**
Evidence: Li Table 2 gives DCAE 6.17% at length 60 and DCT 6.45% at length 30. At equal length the figures are 6.17 against 6.58 (length 60) and 6.24 against 6.45 (length 30). Conditions that decide the result are missing: Kaldi DNN-HMM, WSJ language model (5k bigram according to the audit), and concatenated tongue and lip features (Li Sec. 3.3). The gap is 0.28 points from one run.
Fix: "6.17% WER with denoising CAE features against 6.58% for DCT at equal length 60 (DNN-HMM, WSJ language model, tongue and lip streams, single-speaker SSC; 2019, [later])".

**7. Minor. Location: M06 State of the art (Gosztolya 2019).**
Evidence: Table I gives 0.377 for AE N=256 over 13 frames and 0.534 for raw pixels over 1 frame. This mixes the feature stage with temporal context, which is the same confound the review criticises in the target. At one frame, AE N=256 gives 0.435 and N=512 gives 0.429, against 0.534. At five frames, raw pixels give 0.530 and AE N=512 gives 0.391.
Fix: quote the single-frame comparison (0.435 against 0.534), or state the frame counts on both sides.

**8. Minor. Location: M12 State of the art (Sonkar 2026); Appendix M12 ("state of the art from the topic table").**
Evidence: Sonkar scores synthesized speech with Whisper Medium ASR (Sec. 5; no task LM). TaL1 is one male speaker over six sessions. The headline result in the audit is 31.64% on multi-speaker TaL80. "From the topic table" is a process note.
Fix: "15.93% WER from Whisper-Medium transcription of synthesized speech, single TaL1 speaker (31.64% multi-speaker TaL80; 2026, [later])". In the Appendix, replace "from the topic table" with "[10] read for the result and its conditions" if it was read, or drop the phrase.

**9. Minor. Location: M12 State of the art ("Audio is scored now, MCD in 21 …").**
Evidence: MCD is a frame-wise mel-cepstral distance, usually computed on predicted parameters. It is the same family of measure as the target's range-normalised LSF error, not a score of audio. The contrast is real only for MUSHRA (14 of 51) and ASR or listener transcription (a few studies, per the audit note).
Fix: "Frame-wise spectral distance remains the common measure (MCD, 21 of 51), now usually with MUSHRA listening tests (14 of 51); few studies score intelligibility (pattern match)."

**10. Minor. Location: M12 ("971 consecutive frames cover about 32 s").**
Evidence: Sec. 4 does not say how the 971 frames were drawn. The review's own Question 2 asks whether they were whole held-out sentences. "Consecutive" is an assumption presented as fact.
Fix: "If the 971 frames are about ten contiguous sentences (about 32 s; inference), adjacent frames are correlated and the bars are too narrow …". If they were interleaved with training frames instead, say that this would be worse, through leakage.

**11. Minor. Location: Verdict ("trained without the 15% of frames where tracking failed (Sec. 3.1.1)").**
Evidence: the 15% figure is in Sec. 3.1.1. The removal from the training set is in Sec. 4.1.
Fix: "(Secs. 3.1.1, 4.1)".

**12. Minor. Location: M06 ("The history inputs (Sec. 4.2) follow Barker and Berthommier").**
Evidence: the target does not cite Barker and Berthommier. Barker's dynamic features are derived lip-marker dynamics for one French speaker on VCVCV words, and the target stacks frames n-1 and n-2. "Follow" implies a lineage that the paper does not show.
Fix: "Barker and Berthommier had already shown that dynamic visual features raise a neural LSP mapping from correlation 0.49 to 0.54 [7]."

**13. Minor. Location: Verdict; M12.**
Evidence (authors' own statements not credited): (a) the authors call the main Eigentongue gain "small, but statistically significant" (Sec. 4.1), and the Verdict cites the gain without that qualifier. (b) Sec. 3.3 computes voicing and F0 so that predicted LSFs can be resynthesised for "a qualitative, audible comparison … if desired". Synthesis was therefore possible but no result is reported, which is more precise than "No synthesized speech is scored".
Fix: add "which the authors call small (Sec. 4.1)" to the Verdict. In M12, write "LPC resynthesis is offered for informal listening (Sec. 3.3) but no listening or spectral-distance result on audio is reported."

**14. Minor. Location: M12 ("The paper's 11–16% range errors (Sec. 5)").**
Evidence: Sec. 5 states errors "ranging from 11% to 16%". Table 1 ranges from 11.2 to 16.9 for the static Eigentongue arm and from 10.6 to 16.4 with history. This is a small internal inconsistency in the target, and the review repeats it.
Fix: "11–16% in Sec. 5; 10.6–16.4% in Table 1 with history".

**15. Minor. Location: Where the claims outrun the evidence, Corpus length.**
Evidence: 43 min at 30 Hz is 77,400 frames, so the 43 minutes given in [8] does not match 72473 frames either. Presenting it as support for 40 min is loose. The "one-hour" wording also appears in the Abstract.
Fix: "Neither 'one hour' (Abstract, Sec. 1) nor the 43 minutes of [8] matches 72473 frames at 30 Hz, about 40 min (inference)."

**16. Minor. Location: Where the claims outrun the evidence, What the basis encodes.**
Evidence: Lucey's speaker-over-word separation comes from multi-speaker data. In a one-speaker corpus the risk is failure to transfer across speakers and probe placements, not confusion between speakers within the data.
Fix: "… so the basis may not transfer across speakers or probe placements; on multi-speaker lip data, PCA features separated speakers more than words [2]."

**17. Minor. Location: Where the claims outrun the evidence, Silent speech (Florescu 2010) and ref [11].**
Evidence: the numbers are correct (Table 2: portable system, 70% tongue and 30% lip weighting, four French speakers, isolated-word DTW recognition). The task is recognition, not spectral mapping, and the review does not say so. The fixed system dropped further, from 81% to 33.8%. The DOI 10.21437/Interspeech.2010-195 is correct on Crossref. One of the three linked wiki folders, isca-florescu10_interspeech, carries the wrong DOI 10.21437/Interspeech.2010-96, which on Crossref is Fayolle et al.
Fix: "isolated-word recognition accuracy fell from 75.3% to 45.7% (portable system, four speakers) …". Drop the link to isca-florescu10_interspeech or have the wiki manifest corrected.

**18. Minor. Location: Appendix ("(topic table: 0.75)", "Known-item recall of the topic table: 0.57").**
Evidence: "topic table" is internal process vocabulary. No other process notes were found in the review, the references, the BibTeX, refs.json or row.json. The phrase "(reviewer's mean of Table 1)" in row.json is an acceptable label for inference.
Fix: replace it with "known-item recall of the search: 0.75 / 0.57".

## Checks with no error found

- The target DOI 10.1109/ICASSP.2007.366140 matches Crossref (pages I-1245 to I-1248, April 2007). All other DOIs resolve to the stated works.
- Chronology: [5], [6], [10] and [11] are correctly labelled [later], and [8] is correctly labelled [concurrent] (Interspeech, August 2007).
- The M06 verdict "standard" is defensible under the any-signal novelty rule, and "ahead" would also need repetition the paper does not give (one speaker, one split). The weakness is how the deciding prior is sourced (finding 3), not the verdict.
- The usual approach at the target's time (tongue contour) is sourced from the target's own statement about [3] and [4] (Sec. 3.1.1), as the rules allow, and the Appendix labels it.
- No stronger later ultrasound feature-stage result on a like-for-like protocol is known to this evaluator beyond Ji et al. 2018 (SSC 6.4% WER with DCT and DNN-HMM, the baseline in [5]). End-to-end 2D and 3D CNNs (Csapó et al. 2017 onward; Tóth and Shandiz 2020) remove the separate feature stage, so they fall outside the review's inclusion rule. That is consistent. Unverified: any SSC result below 6.17% after 2019.

## Scores

- Procedure: 6/10. The target's numbers were checked well, and the Barker and Engwall descriptions are accurate. The slot populations, however, miss the target's own prior references (M12), a third comparable prior in the wiki (Kaburagi 1998), and a read within-ultrasound PCA-vs-DCT result (Cai 2011).
- Final text: 6/10. The prose is clear and the authors' caveats are mostly credited. Two absence and count statements are wrong or overreach, the deciding M06 prior is second-hand, and two state-of-the-art comparisons are not like-for-like.

Counts: 4 major, 14 minor.
