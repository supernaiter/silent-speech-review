# Triage: Phoneme-to-viseme mappings: the good, the bad, and the ugly

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Cox et al. 2008 (isca-cox08_avsp) introduce AVLetters2, use whole-word HMMs and seven-fold cross-validation over repetitions, and state visual-only performance "very close" to audio-only for single speakers (Abstract, Sec. 4); values are plotted only (Fig. 3). | Verdict sentence 1; standing set to "below the best" with Cox 2008 as prior best; reference added |
| 2 | accepted | Bear and Harvey 2018 CSL (arxiv-1805.02948, doi:10.1016/j.csl.2018.05.001) reuse "the same speaker-dependent P2V maps as [31]" (Sec. 4.1); AVLetters2 14.06/11.87/42.08/32.75% (Table 12). | Verdict sentence 1; standing.today; Appendix; reference added [later] |
| 3 | accepted | arxiv-1710.01142 (2015) builds speaker-dependent classes from phonemes "confused during phoneme recognition" on the 12 LiLIR/RMAV speakers; the 2016 thesis (arxiv-1710.01288, Ch. 7) holds the target's AVLetters2 sentence. | M03 usual approach now 4 of 155 with all four cited; M03 body names the 2015 RMAV prior; M08 "continuous 120-map ranking is new"; audit note and slots M03 matched 4 |
| 4 | accepted in part | 31.55% is the Lee consonant mean (2014 Table 3), the benchmark. The standing is now "below the best" on the task as stated, and the viseme-unit result is called a re-report; the 31.55% figure stays only in the M08 body where it is labelled as Lee's mean. | Verdict; standing |
| 5 | accepted in part | arxiv-1805.02948 states a bigram word lattice for RMAV and gives 4.74-8.04% for the same per-speaker maps (Table 12, Sec. 3); adopted as the anchor. Rejected part: arxiv-1710.01142 Table 3 values 0.045-0.090 are phoneme correctness, not word correctness. | Claims bullet on RMAV score level |
| 6 | accepted | Target Sec. 4.3 names B1 best on continuous speech (Fig. 8); Sec. 6 names B2 for both. | Claims bullet on internal inconsistencies |
| 7 | accepted | Body trimmed; raw Verdict-to-Appendix 6,844 characters, gate count 6,633. | Throughout |
| 8 | accepted | Unit counts are keyword mentions; arxiv-1710.01142 derives its own classes and tests no published map. | M08 usual approach says "mention"; viseme-set comparison 5 -> 4 (continuous 3) in text, Appendix and audit |
| 9 | accepted | Open items restated as gaps in the paper. | extra.json verification_status |
