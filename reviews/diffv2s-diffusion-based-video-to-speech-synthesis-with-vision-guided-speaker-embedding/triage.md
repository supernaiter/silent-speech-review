# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | The published M06 table video-to-speech-one-to-many-decoder covers the same population and already names diffusion decoders as a design class. | New topic removed; the M06 values are appended to the published table under slug-suffixed keys only (inclusion rule, population, dated design counts, usual approach at target time, state of the art, deciding priors note, known-item recall, recall sample, read entries); published keys unchanged apart from used_by. Appendix, extra.json and plan.json renamed; the sentence on agreement with the flow-matching table (RobustL2S, Sec. 6) is added. The decoders the table records as read are cited in the Appendix. |
| 2 | accepted | No system before 2023-02 has a diffusion decoder; ReVISE was read and lacks it. | M06 verdict line and Verdict: "ahead by design (0 of 26 earlier systems, Appendix)". |
| 3 | accepted | The Appendix gives no hit before 2023-02, and the earliest is LipVoicer (2023-06). | M06 body: no study before [concurrent] LipVoicer (2023-06) uses diffusion. |
| 4 | accepted | ReVISE Sec. 5: its recognizer gives 5.6% on LRS3; Intelligible Sec. 3.1: 2.5%. | Verdict sentence 1 and verdict.json standing (prior_best, basis). |
| 5 | accepted | V2SFlow Sec. IV-B: the concatenation row gives "further performance degradation", so it is cumulative on top of DDIM. | M06 body wording. |
| 6 | accepted | Table 3: 0.581 against 0.558 on LRS2, 0.625 against 0.623 on LRS3. | Claims section, SECS bullet. |
| 7 | accepted | The target cites VisageSynTalk in Sec. 2.1; it is a same-group earlier system that derives speaker features from video. | Verdict and M07 usual-approach line; reference added (ECCV 2022, doi:10.1007/978-3-031-20059-5_26). |
| 8 | accepted | The DOI's proceedings title ends in "Speech Regeneration". | refs.json title; note dropped. |
| 9 | accepted | Rule 9 requires the standing first in `short`. | verdict.json short (188 characters). |
| 10 | accepted in part | The reference-1 note is reworded to "arXiv v1, 15 Aug 2023." The role labels are kept: the audit schema allows only target, sota or prior for a read entry, so LipVoicer and Intelligible keep role prior. Their [concurrent] status is stated in the deciding-priors note and in the references. | refs.json; M06 deciding_priors_note. |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Standing unchanged (below the best at publication; 28.5% for V2SFlow-V today).
