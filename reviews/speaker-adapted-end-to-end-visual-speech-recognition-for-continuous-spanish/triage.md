# Triage: speaker-adapted-end-to-end-visual-speech-recognition-for-continuous-spanish

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. 6.1 and 6.6: each speaker's 15 training minutes are inside the 9-hour set used for the multi-speaker model; the authors claim a smaller deterioration, not a 26.8-point gain | Verdict sentence 4 ("not 26.8" removed); data-scarcity bullet now says no speaker is data-scarce and the smaller deterioration is a training-set effect |
| 2 | accepted | Design labels cover the 53 keyword-screened studies; the other 274 of 327 prior name no technique in the main text, so 27 of 327 apply a design and 300 of 327 none | M03 Usual approach; table cell (300 of 327); Appendix; audit usual_approach key; extra.json |
| 3 | accepted in part | Applied Sciences published 26 May 2023, 6 months and 12 days after 14 Nov 2022; the window is month-granular, under which it is [concurrent]; no verdict depends on it | Inline [concurrent] tag dropped from the State of the art line; Appendix states the month-granular window and the boundary case |
| 4 | accepted | 2025 paper Table 2: 32.3 ± 1.2% without augmentation, 34.5 ± 1.2% main configuration | Verdict sentence 1, State of the art line, Appendix, verdict.json standing.today |
| 5 | accepted | "About 80%" is the HMM baseline (target Sec. 2); the released model alone gives about 78% on the 20 speakers (extension Sec. 7.1) | Verdict sentence 3 now uses 78% and the 42 / 11.5-point split |
| 6 | accepted | arXiv 2208.04498 abstract: per-speaker user-dependent padding for a pre-trained lip reader; LRW-ID and GRID | One clause in the M03 evidence paragraph; reference added ([concurrent]); notes entry c6 |
| 7 | accepted | Crossref: pp. 1293-1296 for doi:10.21437/Eurospeech.2003-410 | refs.json pages |
