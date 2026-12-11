# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | AVWhisper Table 1: zero-shot Whisper Large-V2 4.22% clean; Whisper-Flamingo Table 3: zero-shot Whisper-Large 2.3%, fine-tuned 1.0% at 433 h. Different scoring; 0.56% is not like-for-like. | Verdict; standing; short; M06 state of the art; M06 cell; verification_status |
| 2 | accept | Prior best under shared scoring: MMS-LLaMA 0.90% (433 h), 0.72% (1,759 h). 0.15-point lead at 433 h exceeds the 0.1-point seed SD of USR 2.0 (App. Table 13); 0.04 at 1,759 h does not. | standing = new best; M07 ahead by result (b) with run-spread argument |
| 3 | accept | Table 3 staged: 1.30/6.70 -> 0.97/5.50 -> 0.75/1.70; rescoring is 0.22 of 0.55 clean, 3.8 of 5.0 at 0 dB. | Verdict; LinkedIn |
| 4 | accept | Counts are keyword matches (upper bounds); only the 3 LLM-correction systems were read as designs. | Body wording ("at most ... mention"); M06 and M12 matched set to null; M07 matched = 3 |
| 5 | accept | AVGER Table 1: 3.7% at 0 dB MUSAN babble; 5.8% is a comparator value. | M12 bold line; M12 cell "–"; audit key |
| 6 | accept | AVGER re-divides LRS3 into a 270 h training set; target Table 2 caption says "433 h setting". | M07 state of the art and cell; new bullet in claims section |
| 7 | accept | The Appendix notes citations of Gravier 2002. | M06: "since at least Lee and Park" |
| 8 | accept | Whisper-Flamingo Sec. 8.2 ranks MuAViC, LRS3, MUSAN only; NOISEX not ranked. | Verdict: "not shown ... different babble files, MUSAN against NOISEX"; "easiest" removed |
| 9 | accept | 1.02% comes from the AVWhisper scoring questioned in #1. | Anchor removed; audio-only point kept |
| 10 | accept | ISCA archive su26_interspeech: Interspeech 2026, pp. 7506-7510, DOI 10.21437/Interspeech.2026-1277 (resolves). | Header line; reference 1; extra.json fixed_version |
| 11 | accept | M2S-AVSR Table III: 0.82/0.68% (433/1,759 h), 0.65% with multi-view synthesized data; same group, [concurrent]. | Verdict; standing.today; M06 cell |
| 12 | accept | Process-style entries replaced with open items; en.speaker and en.mode set. | extra.json; row |
| 13 | accept | Abstract wording "37% relative improvement over the baseline system". | linkedin.txt rewritten |
