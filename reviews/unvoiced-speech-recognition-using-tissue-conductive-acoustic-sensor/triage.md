# Triage: Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Interspeech 2005 "Applications", sOc-EUSAI 2005 and SPECOM 2005 report the same 350/48-utterance silicon/stethoscope experiment (abstracts, Sec. 3). ASRU 2003 (72 test utterances, PTM MLLR, 88.62%) and Interspeech 2004 (710 adaptation, 24 test, MAP, 93.5%) are different experiments and stay separate. | Population merged; prior 16 (14 body-conducted); M05 9 of 14, M04 15 of 16, M03 12 of 16; slots matched; audits; Appendix |
| 2 | accept | The murmur live-noise test (Sec. 3.2) has no conventional-microphone control; Table 3 and Takenae 2005 support relative robustness for audible speech. | Verdict, short, first claims bullet |
| 3 | accept | Interspeech 2005 (Sep 2005, doi:10.21437/Interspeech.2005-149) abstract reports 93.9%. | Verdict, M05 state of the art, standing, new reference |
| 4 | accept | Takenae thesis Sec. 5.4.1: adaptation data given spectral subtraction and superimposed noise. | Population design; M03 usual approach (3 add noise) |
| 5 | accept | Takenae 2005-02 uses the soft-silicone microphone. | M05 usual approach; audit note |
| 6 | accept | EUSIPCO 2004 has the same Table 3 setup and numbers; Lombard Interspeech 2005 has the Sec. 4.1 test. | Repeated-results bullet; Table 3 bullet |
| 7 | accept | Sec. 5 line: "after conducting several experiments to select the optimal ones". | Table 3 bullet |
| 8 | accept | Sec. 3.1 male, Sec. 3.2 and Sec. 4.1 different female speakers; concessions Sec. 5 and Sec. 7. | Verdict last sentence |
| 9 | accept | Multi-style training (Lippmann et al., ICASSP 1987, doi:10.1109/ICASSP.1987.1169544) trains on Lombard speech for normal speech. Synonym check over all 16 prior studies found hits only in the 5 already decided studies. | M03 section and verdict wording "new for murmur"; reference added; recall_check in M03 and M04 audits; Appendix |
| 10 | accept | Field text and count both rendered. | slots.json field strings without counts |
| 11 | accept | Page ranges confirmed in DOI records (93-97, 329-332 from target ref. [14], 809-812, 1493-1496). | refs.json |
| 12 | accept | Skeleton carried candidate links. | claims.md relinked to the notes entries for each claim |

Accepted 12, accepted in part 0, rejected 0.
