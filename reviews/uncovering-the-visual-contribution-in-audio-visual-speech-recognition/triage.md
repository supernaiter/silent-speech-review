# Triage of the evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The target states no decoder or LM for any system; it says only that AVEC is CTC-only (§II.B.2). The 6-gram LM and Transformer rescoring come from the AVEC paper (Sec. 3.2). | Claims bullet 1 rewritten to attribute the decoder to AVEC's own paper and to name M07; reference note for AVEC reworded. |
| 2 | applied | §IV.A calls Auto-AVSR's LRS3 gain "the lowest" and then AV-RelScore's 2.3 dB "the lowest"; §VII says "the best WER had the lowest effective SNR gain". | New claims bullet quoting both §IV.A statements and the §VII sentence. |
| 3 | applied | The target cites Sterpu et al. 2018 (AV Align, ICMI) as ref. 6 in §I among works showing gains over audio-only systems. That paper is not among the ledger studies. | Masks paragraph and Appendix name the 2018 paper; same-group priors 4; known-item recall 0.875 (7 of 8), with the missing work named; appended table entries updated. |
| 4 | applied | Potamianos et al. 2001 (Sec. 1) report earlier human gains of 16 dB and 11 dB. The target describes MacLeod and Summerfield's dB difference between auditory-only and audio-visual SRTs (§II.A.1). | Verdict now calls it the dB-shift measure of human benefit, applied to AVSR in 2001. Gain paragraph adds the pre-2001 human gains. |
| 5 | applied | Potamianos et al. 2003 (Sec. 5.4) report 7.5 dB, 9 dB for the three-stream hybrid, and about 10 dB for the product HMM. | Gain paragraph and reference note give 7.5, 9 and about 10 dB. |
| 6 | applied | Gains are read from each system's audio-only WER at 0 dB (§IV). Table I gives audio-visual WER, and the audio-only values exist only in Fig. 1. | The Verdict now frames the confound as unequal systems (data, objective, overall WER), uses Table I only as overall strength, and marks the conclusion (inference). A question asks for the audio-only WERs at 0 dB. |
| 7 | applied | §II.B.3: AV-RelScore "introduced audio-visual corruption modelling, including lip occlusions". | Masks paragraph: AV-RelScore alone was trained on occluded lips, so its flat 65% response is not comparable with the other two. |
| 8 | applied | The authors note the data advantage (§IV.A), flag the 593-word overlap (§VI.A), apply the more-than-six filter (§VI.A) and report the 10 dB result (§IV.A). | Gain and MaFI paragraphs now credit each statement before criticising. |
| 9 | applied | Jain and Harte: four video-only models; isolated MaFI words; responses from the MaFI participants; Spearman correlations; training frequency as log LRS3 counts (Secs. 2.1, 4.2). | State-of-the-art line, table cell, appended state-of-the-art entry and reference note now carry these conditions. |
| 10 | applied | Fernandez-Lopez et al. 2017 (Abstract): 24 human lipreaders against a visual-only system on the same database, with the gap attributed to "the use of context". | Cited as a prior in the state-of-the-art paragraph; the Appendix and the appended entry justify the AVSR-only count boundary and name visual-only precedents. |
| 11 | applied | 125 is the audio-only comparison count; stated SNRs is 79. | Appended usual-approach label and extra JSON corrected. Published keys and earlier entries unchanged. |
| 12 | applied | None of the 30 hits is a test-time mask inside each word; they include training-time masks and segmentation masks. | Appendix and appended read outcome reworded. |
| 13 | applied | Unique studies besides the target: the norms, two perception studies and the [later] VSR study. | Appendix and appended read outcome give 4 unique studies and name each. |
| 14 | applied | The 400 ms 'drive' example comes from Karas et al. (§II.A.2). | Claims bullet now attributes it. |
| 15 | applied | Sterpu et al. 2020 (Sec. IV-H) call their reimplementation AV Cat instead of WLAS. | "a WLAS-style model". |
| 16 | applied | Krason et al. use lexical frequency; Jain and Harte use LRS3 training-corpus counts. | MaFI paragraph separates the two measures. |
| 17 | applied | Krason et al. (Results, Part 1): phonetic and viseme features add to MaFI beyond lexical variables. | "though not only by it". |
| 18 | applied | 13 of 161 is a pattern-match mention count, too few to be typical of the field. | Closing verdict line explains why the result is not behind and names bootstrap over test items. |
| 19 | applied | The source has lower case. | "[L]ow" and "[A]" brackets. |
| 20 | applied | The review quote contained a ligature, and reference 5's title ended in a question mark followed by a period. | Plain letters in the review, the claim table and the appended quotes; doubled mark removed in the reference list and JSON citations. |

Counts: 20 applied, 0 rejected, 0 unverified.
