# Triage of the evaluation

Accepted 20, rejected 0 (finding 17 accepted in part).

1. Accepted. Target §1 credits the group's earlier HMM work [28, 29], and [28] is Potamianos & Neti, ICIP 2001. Change: the Verdict now credits the authors and their limit to deep learning. The ICIP 2001 paper is a new reference, labelled in the Appendix as a same-group ROI prior whose design is not classified. The coverage count is unchanged.
2. Accepted. JSALT Table 3.2 is lattice rescoring on a subset of the SI test set, with a footnote that it is not visual-only, and the face side uses AAM features against mouth DCT features. Change: the sentence names noisy-audio lattice rescoring and the feature-type confound, says "HMM studies" instead of "AAM-HMM", and the notes entry condition now states this.
3. Accepted. 74 is the count of speaker-independent mentions only. Change: the M12 table cell now reads "SI named (mentions)", and the appended M12 usual design and the review JSON match it.
4. Accepted. The target states only a multi-speaker 77.4/22.6% split. Change: "seen speakers" and "same subjects" are removed from the Verdict, verdict position and M05 state of the art. In M12 the point is marked as inference from the earlier definition.
5. Accepted. §4.2 gives the authors' central-focus, mouth-scale explanation. Change: their explanation comes first. The 90×90 contrast is now worded as placement and height from one cell pair, not a settled ranking, and "placement matters more than size" is removed.
6. Accepted. Recomputed: 5 of 7 rank-adjacent gaps within rows fall below 0.5 points, while most printed-adjacent steps do not. Change: Verdict, verdict short and verdict position now state the rank-adjacent within-row figure.
7. Accepted. [5] gives the 1.6-point figure for its test-set size with no operating WER. Change: the 30% operating point now sits in the inference sentence, tied to that study's best WERs, and the notes entry no longer attaches 30% to the figure.
8. Accepted. §2.2 crops only the 96 and 64 resamples. Change: a clause notes that only 90×90 and 60×60 are inner crops, and a question asks whether the smaller cells are cropped.
9. Accepted. Lee & Kim 2001 compare DCT block sizes over one 16×16 window, and the other study compares pixel-averaging block sizes. Change: the resolution count goes from 4 to 3 in the body, the Appendix, the appended M05 entry and the review JSON. The inclusion rule now excludes DCT block sizes over one window.
10. Accepted. [6] describes a 50-subject subset of the IBM ViaVoice database. Change: the Appendix says "described in", and the reference note says "corpus description".
11. Accepted. [5] §2 says the mouth "and possibly" neighbouring lower face. Change: "a 64×64 mouth ROI that may include cheeks and jaw".
12. Accepted. [6] uses the held-out set to optimise the stream weight. Change: "a check set for fusion weights".
13. Accepted. Change: the M12 verdict now gives its reason, that fewer than half of prior decoders name SI testing (74 of 178) or spread (56).
14. Accepted. Noda et al. report no prominent word-level effect. Change: "agrees in direction ... at phoneme level", next to the existing "not prominent" quote.
15. Accepted. §4.2 calls 60×60 optimal. Change: the conflicting quote is removed; the text now says 60×60, called optimal, beats 90×90.
16. Accepted. Change: "No selection set is described (§4.1–4.2), so the reported best cell is the best test cell."
17. Accepted in part. Change: the M12 state of the art now names LRW, 500 words, no word boundaries and top-1 accuracy, and the table cell reads "LRW 93.2 ± 0.1%, 3 seeds". Not changed: published DOIs were not added to the three preprint references, for consistency with the published RoI-selection review, which also cites the preprints. The evaluation marks this part optional.
18. Accepted. Change: "fed to the decoder by 3, including ...", and the connected-digit count is labelled as a mention count over all periods, in the body, the Appendix and the appended state-of-the-art entry.
19. Accepted. Change: the Appendix and appended population text explain the wider filter (decoders whose records lack the task terms are included), which gives 178 before 2017-02 against 172 before 2019-09 in the published RoI-selection review.
20. Accepted. Change: verification_status, the notes target entry, the Appendix, the appended M05 and M12 entries and the plan population are reworded without the flagged terms. The appended key holding the classification of pattern matches is renamed to a classification key. The Appendix count labels and the fixed-version field are reworded the same way. Published keys and earlier entries are unchanged.
