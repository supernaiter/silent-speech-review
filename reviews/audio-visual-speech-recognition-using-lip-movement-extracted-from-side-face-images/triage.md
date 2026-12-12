# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Iwano, Yoshinaga, Tamura, Furui, EURASIP JASMP 2007, doi:10.1155/2007/64506, read in its open-access PDF: same 38-speaker side-face corpus; 5 dB audio-only 28.4%, lip-contour plus motion features 39.3% (Table 1), weights optimised a posteriori (Sec. 5.3.1); visual-only 24.0-26.0%. | Verdict sentence 1; M05 State of the art; What the field needs next (M05, M06); verdict.json standing.today and short; audit state_of_the_art (slug key); refs, notes l9-l17. |
| 2 | accepted in part | US 6,185,529 B1 (IBM, filed 1998-09-14) read in the patent PDF: a headset camera captures a lateral profile image of the mouth for use in speech recognition; no recognition accuracy. The Fain 2001 thesis was not added: its side-view camera result is not established by the finding itself. | M05 verdict moved from design to first demonstration; Verdict sentences 1-2; patent cited as closest prior design; standing basis; audit deciding-priors note; notes p4. |
| 3 | accepted | Fig. 4 (rendered PDF p. 4): at 20 dB the audio-visual curve is above 89.6% from about 0.45 to 0.95 audio weight. | Verdict last sentence and the first claims bullet now restrict the selection point to the clean condition. |
| 4 | accepted in part | Lucey 2007 Sec. 4.2 cites its MMSP 2006 predecessor (39.90% profile WER on the same data); the room-camera measure is now labelled as using another front end. The later-works list was removed from the M05 body (kept in the Appendix), so no 2006/2007 start date is stated. | M05 State of the art; Appendix. |
| 5 | accepted | Iwano 2007 Sec. 1: "our previous work on audio-visual speech recognition using frontal-face images [9, 10]". | Verdict sentence 3 now cites the 2007 paper for the frontal origin. |
| 6 | accepted | No count supports held-out weights as usual; the 2007 extension also tunes weights per condition. | M12 table cell: "stream weights often tuned per SNR". |
| 7 | accepted | Wording before the Appendix. | M05: "None of the 352 papers ... describes"; "6 whose view is unknown". |
| 8 | accepted in part | §4.3: utterances "were segmented by either of these models" and noisy and clean onsets compared; the reference is the models' clean segmentation. | Onset bullet now says "against the models' segmentation of the clean utterance (§4.3)"; notes t37. |
| 9 | accepted | Body was near the cap. | Later-works list, one question and several clauses removed; body 6,818 characters. |

Counts: 6 accepted, 3 accepted in part, 0 rejected.
