# Triage of the evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Hueber 2008 Abstract ("The phonetic target constrains the search for the optimal sequence of diphones"); Tran 2009 Sec. 3 ("HMM-based synthesis of the recognized context..."); Metzger 2023 Methods (discrete speech units, 2023-08, concurrent). Verdict M06 kept standard, now grounded in precedents; intracranial cut justified for synthesis topics, any-signal precedents named | Verdict s3; Appendix setting; synthesis topic; notes p32-p34; refs hueber2008, tran2009, metzger2023; slots M06 note; audit concurrent key |
| 2 | applied | Methods name decoder outputs as synthesizer input; Results: synthesized IA 81.7-92.3% across four tones, ground truth 85.3-93.1%, r = 0.70, n = 160; best run 91.4% (PA5) | Verdict s5-s6; claims bullet 1 ("would rarely"); Question 1 |
| 3 | applied | Zhang 2024 is brain-to-text WER, no synthesis. Replaced by Berezutskaya et al. (bioRxiv 2022-08): spectrogram r, VAD and STOI against data-shift and word-permutation nulls with an original-audio ceiling; the 92-100% word identification is not cited because the released code scores target spectrograms by default (published review of Berezutskaya 2023) | M12 SOTA line; table; extra.json; M12 audit state_of_the_art key; notes p35-p36 |
| 4 | applied | Crossref: bioRxiv 10.1101/2022.08.02.502503 posted 2022-08-04; Results: tests "based on a non-parametric permutation test". Population 14; M12 null 10 of 12 classified; spectrogram regression 8 of 14. Verdicts unchanged | Verdict; M06, M12 sections; Appendix; slots M12 (n 12, matched 10); audits; extra.json |
| 5 | applied | Discussion para. 2 sentence quoted in full; Tan 2023 (arXiv 2305) named concurrent; ledger scan found no prior intracranial tonal-language decoder | Verdict s2; Appendix tone topic; refs tan2023; tone audit key |
| 6 | applied | Crossref: Zhang, Li and Chen, EMBC 2020, 10.1109/EMBC44109.2020.9176608 | Appendix tone topic; refs zhang2020eegtones |
| 7 | applied | Inclusion rule requires the tone term three or more times; implicit-tone word decoders fall under mentions | M06 usual approach; Appendix inclusion rule; tone audit note |
| 8 | applied | Curated later set: Zhang 2024 preprint and journal versions merged; Wu 2023 bioRxiv 2023-11-13 (Crossref) | Appendix counts and concurrent list; refs wu2023 |
| 9 | applied | Fields stated in the paper (Methods, Results) | row.json en via en.json |
| 10 | applied | Methods, Experimental task: "60 repetitions (20 trials x 3 repetitions per trial) per tonal syllable"; Lu clause dropped | claims bullet 3; notes t43 |
| 11 | applied | Wording about the work, not the paper | slots matched_tier and notes; extra.json open_items; Appendix labels |
| 12 | applied | 2 of 14 unclassified | M12 usual approach "10 of 12 classified (14 in the population)"; slots n = 12 |
| 13 | applied | CSSMCM Sec. 1: tone predicted from video and pinyin | Verdict s2; M06 usual approach ("cascades") |
| 14 | applied | No precedent count for discriminability-based selection | Verdict s1 phrase removed |
| 15 | applied | Four classes | Feng range now "four tones, chance 25%" |

Cuts: CSSMCM CER sentence, 4 x 416 bullet, class-mean MCD question and inference sentence (kept in "needs next" M12), Lu clause, M04 bullet shortened.
