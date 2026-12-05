# Triage of the evaluator findings

22 findings: 22 accepted, 0 rejected.

- H1 accepted: the M06 novelty is now "cross-attention in both directions at several depths". The [concurrent] designs are described as audio-dominated (CMFE, its own words) or visual-only queries on the audio output (Hourglass). The Appendix, the M06 audit read_outcome, verdict.json and the field-needs bullet ("two-way against one-way") now say the same. New notes d3, d4 and h6.
- H2 accepted: Query Vision is a multi-talker AVSR decoder and is now in the prior subset, giving 257 AVSR studies, 135 of them prior. M06 prior counts are concatenation 90, cross-attention 11, and in-encoder 3 hits with 1 design on reading (Query Vision). The Verdict states "1 of 135 prior decoders (Query Vision, Appendix)". Known-item recall is now 0.75. The slots, extra, audits, Appendix and verdict.json were updated, and only VE-KWS stays outside the subset.
- M1 accepted: the line now reads "trails it by 2.02 points (7.1% relative), and after ROVER (29.13% vs 28.06%) by 1.07 points (3.8%)", with the relative values computed on the state-of-the-art base.
- M2 accepted: the 9 [later] MISP matches were classified on reading (MISP2021 results, MISP-Meeting, or MISP named or cited only). None reports a MISP2022 result. Their ids and outcomes are in the M12 audit (dated_pattern_counts pids for the later bin and read_outcome.later) and in the Appendix. "Now" is dropped from the Verdict and verdict.json.
- M3 accepted: the body gives "3,300 h [5] (3,498 h in [8]) against about 1,300 for MLCA". New note h5 records the 3,498 h figure.
- M4 accepted: M06 Usual approach now says "90 name concatenation and 11 cross-attention (pattern match, overlapping; the rest not assigned a design)" and adds "early fusion into a shared encoder also exists (target Sec. 1)". New note t76 covers this, and the M06 audit design text was updated.
- M5 accepted: M02 now reads "134 of 135 have no intermediate-CTC match" and M07 reads "ROVER is named in 3 of 135". In slots.json both M02 and M07 have matched null and the tier "pattern match (complement of N match(es), not a design count)". The audit usual_approach entries have n null and a complement design text, and the Appendix gives the complements (134, 132) as no-match counts.
- M6 accepted: the Verdict now says "which no baseline is stated to receive".
- M7 accepted: the Verdict now says "rests on ROVER ..., as the Abstract and Sec. 3.3.4 state and Sec. 1 omits", and the claims bullet now says "new SOTA in Sec. 1 drops the ROVER condition". The "first attempt" claim is quoted in full with "To the best of our knowledge". New notes t71 to t74.
- M8 accepted: the text now reads "the authors' own VE-KWS paired self- and cross-attention in a single layer per modality; the paper cites both as fusion of fully encoded representations (Sec. 1)". New note t75.
- M9 accepted: M07 adds "(inference); diarization differs and the rank-1 combination state is not stated".
- M10 accepted: the SoA line now reads "after ROVER over three named systems, one audio-only". The M07 audit SoA metric and the Appendix were updated, and new note b11 was added.
- L1 accepted: "own diarization, 1,000 h" was added to the Verdict, "own diarization, far-field" to M12, and the Eval channel to the Questions. M02 relies on the M06 and Verdict conditions to stay within the length limit.
- L2 accepted: the Verdict now says "places an improved form of the authors' cross-attention block", and verdict.json uses the same wording. New note t77.
- L3 accepted: M12 now says "Every 'relative' gain (Abstract, Secs. 3.3.1-3.3.4) is an absolute difference". The Verdict sentence was moved there to save length.
- L4 accepted: the Add/MLP sentence was cut from M06.
- L5 accepted: M06 SoA now cites "N = 3 fusion layers after the CMFE recipe [7] (Sec. 6 of [5])". The Verdict no longer claims in-encoder design for [5]. New notes b8 and b12 were added, and b7 location was corrected to Sec. 6.
- L6 accepted: the Appendix Dating line and the audit cutoffs now say "month from the earlier of arXiv id and venue", and the extra.json dating note was updated.
- L7 accepted: Wei et al. (APSIPA 2020, proceedings URL, no Crossref DOI), Li et al. (ICASSP 2023, doi 10.1109/ICASSP49357.2023.10096893) and DKU (ICASSP 2022, doi 10.1109/ICASSP43922.2022.9747216) are now named by citation in the Appendix, as the target describes them. Their DOIs were checked on Crossref, and the M06 audit named_by_citation was updated.
- L8 accepted: notes t69 now refers to the target's refs [13, 14] and quotes the "In [13, 14] ..." sentence.
- L9 accepted: the plan pattern field now describes the AVSR subset rule in words, with no path. "Removed by title or on reading" became "removed when the title or text shows it" in the Appendix and all four audit cutoffs. The ref [5] note now says "best reported". Known-item recall keys now use "matched", and the slots tier no longer says "pattern match then read".
- L10 accepted: verdict.json (short and position) and its copy, the row and the JSON were regenerated after H1, H2 and M2.
