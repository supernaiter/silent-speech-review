# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | Review Table 2 lists Motomura et al. (2020) bi-GRU+Att, sentence-level; arXiv 1908.05743 and 2006.01261 decode text from EEG recorded during listening (Sec. 1). The verdict stays ahead (design), but the claim is narrowed: of 9 earlier networks, 3 decode sentence or text labels from EEG, and none takes a phonetic or word-level speech stream as an input next to EEG. | Verdict, short, position, M06 usual approach and evidence, Appendix, audit (screen, design counts, verdict, reads), refs (krishna2019, krishna2020), linkedin.txt |
| 2 | accepted | Review Table 2: Sakthi et al. (2021) LSTM/GRU Se/P O, NER 2021 (2021-05). Counted as a [concurrent] network that decodes phoneme and sentence labels, not an input stream. | Appendix, audit design counts, extra.json |
| 3 | accepted in part | The forward encoding studies cited in §1 are still excluded from the count, but the M06 paragraph now says that the 30 are backward/CCA decoders and networks, and that the forward studies cited in §1 already modelled phonetic and linguistic features. | M06 usual approach |
| 4 | accepted in part | arXiv 2105.06844 v1 uses the two-candidate task with the imposter 1 s after the matched segment (Sec. II). It gives 5 s values only in Fig. 3, and the review's Table 2 gives 90.6% at 10 s on 48 listeners. It is now named as the [concurrent] comparator. The standing stays "no shared measure" because the window differs. The "no later result" clause is narrowed to what we found. | Verdict, standing, Appendix, refs (accou2021) |
| 5 | accepted | The 2020 and 2021 envelope results also differ in EEG front layer, listener set and mismatch placement. Reworded to an 8-point gap across several changes, four times the representation step. | M06 limits paragraph |
| 6 | accepted | Soman Table 2: baseline 65.23% on sentence segments with a random-sentence mismatch (Table 3), against 93.97%. | Verdict, State of the art, audit, extra.json, linkedin.txt |
| 7 | accepted | arXiv §2.1 defines VAD as frames above the 75th energy percentile. The silence reading is now credited to the authors and reframed as energy timing; the question is adjusted. | Verdict, short, Questions, linkedin.txt |
| 8 | accepted | §2.2: the mismatch starts 1 s after the end of the matched segment. | standing.task |
| 9 | accepted | First public 2022-09 is later than the window, so "Concurrent;" was removed from the note of reference accou2023. The Ciccarelli note was also corrected: it is the target's ref. 13. | refs.json |
| 10 | accepted | The field was changed so that the cell no longer repeats "(of 27)". | slots.json M06 |
| 11 | accepted | verification_status reduced to a version statement and open_items removed; the role of the 2023 review in this review's reads was set to "later". | extra.json, audit |
