# Triage: enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction

Evaluation: 12 findings (5 major, 7 minor). Accepted 12, rejected 0. Each finding was checked against the source before it was accepted.

1. Major, accepted. Table II: CB-2 has 11.21/11.11/11.28 dB and 22.33/21.97/22.20 Mel-Corr. Table III: CB-2 beats both EEG2TEXT variants in all nine cells. Sec. IV-C states the trade-off. Changes: M08 rewritten; the claims-outrun bullet now says the abstract claim holds for CB-2 but its phoneme lead is reference-conditioned.
2. Major, accepted. SENSE Table 1 "Audio" row: SENSE 10.44/28.50 (WER 1.0375); FE-Phoneme rerun 10.73/26.53 (1.1360); FESDE 11.71/19.14. Changes: standing "today", the Verdict, M02 and the slots now use the held-out-sentence split. The rerun lead is now 0.98 dB (was 1.28 on the "Both" split).
3. Major, accepted. Thesis Table 7.2 (full fine-tuning): 9.87/51.89 unseen speech, 10.07/52.21 unseen both. LaBraM is pretrained on about 2,500 h of EEG (Sec. 5). Changes: the thesis is named in the Verdict, the M02 state-of-the-art line and standing.today. The Appendix states why it is not the matched comparison: external pretraining, a baseline copied from this paper, ± ranges not defined, and an implausible unseen-subject 5.63 dB / 83.48. I did not call it a single run.
4. Major, accepted. Downloaded arXiv v1 (sha256 1c72432a…, in work-aux mad-v1/): 10.44 free-running, 3.87 noise, 12.93 teacher-forced, plus the "inflated assessment" sentence. Changes: Verdict, notes (ma5–ma7), M12 audit and an Appendix note on v2.
5. Major, accepted. M12 compares phoneme/text scoring and input controls; SENSE's WER scores speech intelligibility. Changes: the M12 cell, state-of-the-art line and audit are now "–".
6. Minor, accepted. Table A.10 shows the subject split: 10.50/27.24 without CTC against 9.93/32.07 with it. Change: "on held-out subjects" added.
7. Minor, accepted. SENSE's "open challenge" sentence was verified. Change: WER is now in %, with 104% for SENSE credited to its authors, on the matched split (114% for the rerun).
8. Minor, accepted. Verified Gaddy's Sec. 1 attribution, Anumanchipalli's place-manner features and NeuroTalk's CTC through ASR. Both added as references (Crossref-checked DOIs) and to the M02 boundary in the Appendix. The verdict is unchanged.
9. Minor, accepted. Confirmed that no released script calls get_next_topk or topk_search, that models.py:399 uses teacher_forcing_ratio=0.0, and that beam search exists. Changes: wording now reads "the released next-phoneme scorer", adds that training is free-running, and the question now asks about the beam-search free-running error rate. "Only" was dropped (unsupported absolute).
10. Minor, accepted. The question now says "worse than" and cites VANILLA at 11.67 dB (FESDE Table 1).
11. Minor, accepted. Verified FESDE Sec. 3.2 (pretrained ljs.pth and EEG module) and that the target config leaves both pretrained paths empty. Change: the "conservative bar" clause was added.
12. Minor, accepted (merged with 2). The M02 cell now reads "SENSE 10.44 dB, 28.50 Mel-Corr, held-out sentences, five seeds, 2026".

Verdicts are unchanged: M02 ahead, M08 standard, M12 behind.
