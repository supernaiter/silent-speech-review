# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Tan et al. (arXiv 1909.07352 v1, 2019-09; target ref [31]) use a nine-microphone linear array with the target's and interferers' lip streams and score the output with Google's Mandarin recognizer (Sec. II; Table II, 46.17% relative WER improvement). It is prior (8 months earlier) and same group. Its DOI is 10.1109/JSTSP.2020.2987209 (IEEE JSTSP 14(3) 542-553); 10.1109/TASLP.2019.2947418 does not resolve. | Verdict sentences 2-3; M06 usual approach, verdict paragraph; slots M06 note; verdict.json short and standing.basis; audit design counts; reference added |
| 2 | accepted | Gu et al. arXiv 2003.07032 v1 Sec. V-E and Table IV: Yitu recognizer, speaker-attributed WER 10.3% with direction and lips (48.8% mixture). | M06 verdict paragraph; Appendix moves Gu from excluded to [concurrent] included; reference note |
| 3 | accepted (option a) | Rule "scored by a recognizer, own or external" applied to all: Afouras 2018 (Google ASR WER) and Afouras 2019 (Google Cloud ASR WER, interfering voices) added after a further check of separation and enhancement records reporting WER; Tan 2019 and Maganti 2007 (abstract: audio-visual tracker steering array beamforming, recognition including overlapping speech) added. Prior 12: one channel 9, arrays 3 (2 location-steered, 1 lip-steered), lips into a recognizer behind an array 0, joint training 1. Ephrat 2018 (qualitative captions only) and Li and Qian 2020 (signal measures) stay excluded. Tan added to recall seeds (4 of 4). | Appendix, M06 usual approach, table cell, slots n/matched, audit slug keys |
| 4 | accepted | The authors compare rows where video enters both parts; the gap is a missing control. Recognizer-side video behind delay-and-sum removes 19.88 of 27.49 replay points (lines 3, 7, 10). | Verdict last sentence; first bullet of the claims section |
| 5 | accepted | Journal Sec. V-A: 14.2k training utterances; approximated DOA on the replayed set. | State of the art line and table cell |
| 6 | accepted | Sec. 5.1 does not state the replayed video source. | Replayed-robustness bullet reworded as an inference |
| 7 | accepted | The M06 counts are per-study classifications. | slots M06 tier "confirmed"; audit usual_approach tier; Appendix wording |

Counts: 7 accepted, 0 accepted in part, 0 rejected.
