# Triage: synchronous-bidirectional-learning-for-multilingual-lip-reading

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LRW-1000 Abstract: each class is the syllable string of a Mandarin word, so a toneless phoneme string does not merge classes; exact match of a free phoneme string is no more lenient than top-1. | Verdict caveat rewritten to extra training data; toneless-homophone bullet and question removed; `short`, M11/M12 notes, linkedin.txt. |
| 2 | accept | SyncVSR Table 1: 58.2% on LRW-1000 with no word-boundary input; 59.41% in SwinLip needs word boundaries, 48.09% without. | Verdict, verdict.json `today`, linkedin.txt; 59.41% kept only in the M06 state-of-the-art line with its condition. |
| 3 | accept | Courtney 2019 85.2% (LRS2 pre-training); LRW-1000 paper Table IV 38.19%; Weng 2019 Table 1 84.07%. | Verdict sentence 1; `prior_best`; notes p11-p13. |
| 4 | accept | Angrick 2019, Wand 2016, LipNet, Koumparoulis 2017 contain no LRW or LRW-1000 experiment; Afouras 2018 is excluded by this review's own dated population. | Appendix further-studies lists for M06 and M03 removed; ten references dropped; population sentence restricted to the LRW and LRW-1000 records. With these out, the M06 "ahead" fails the citation rule for prior reads, so M06 is now standard (see 8). |
| 5 | accept | Table 3: LRW-1000 baseline 41.83% exceeds the prior 38.19%; LRW baseline 76.22% is 6.78 points below 83.0%. | M03 section and Verdict: weak baseline limited to LRW; +2.75 on LRW-1000 added. |
| 6 | accept | Sec. 1 and Sec. 5 state multilingual lip reading as a first; no earlier joint LRW + LRW-1000 training found. | M03 sentence credits the authors and the Appendix; M03 stays ahead. |
| 7 | accept in part | Ma 2022 and Zinonos 2023 train one model per language, not one shared model; MuAViC trains one shared audio-visual model. | M03 state-of-the-art line cites Ma 2022 and Zinonos 2023 as per-language and MuAViC as shared, all [later], plus SyncVSR as single-language. |
| 8 | accept in part | The target cites no bidirectional decoding work; the match with SB-NMT is an inference. The ASR and NMT precedents (Mimura 2018, Liu 2016) were not read, so they are not cited. The "ahead" did not stand: once the out-of-population prior reads were removed (finding 4), the gate could not pass without them, so M06 was rated standard instead. | M06 wording "design matches ... uncited"; M06 verdict standard in slots, extra.json, audit. |
| 9 | accept | arXiv 2001.08702 v1 23 Jan 2020; target v1 8 May 2020. | M06 text: "three and a half months earlier". |
| 10 | accept | The arXiv DataCite DOI is not a BMVC DOI. | refs.json: DOI dropped from Weng 2019, arXiv id kept. |
| 11 | accept in part | The link already followed the correct pattern; the wording carried the errors of 1 and 2 and the M06 "ahead". | linkedin.txt rewritten: 58.2% without word boundaries, scorer and tone sentences replaced by extra training data, M06 standard. |
