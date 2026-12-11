# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | DLLM-VSR Table 1: "AV-HuBERT Dream-7B 1,759 433 21.9"; 19.4% only with the USR 2.0 encoder at 3,305 h | M06 State of the art (21.9% vs 25.7% at matched hours, 19.4% with its conditions); M06 slot cell; audit and extra state of the art |
| 2 | accept | Chang et al. abstract: "a new state-of-the-art of 12.8% WER for visual speech recognition" (about 100,000 labelled hours) | M06 State of the art: the 17.6% "without an external language model" wording removed; overall 12.8% named |
| 3 | accept | DLLM-VSR Sec. 5.1: WER falls "24.9% to 21.9%" with the same AV-HuBERT encoder; 24.9% is Cappellazzo et al. 2026 (Omni-AVSR) as listed in DLLM-VSR Table 1 | New bullet "Decoder-only gains elsewhere" (labelled [later] / [concurrent]) |
| 4 | accept | USR 2.0 uses pseudo-labels, excluded by the declared task | verdict standing.today and Verdict sentence 1: 21.9% [later] under the rule; 17.6% labelled as the pseudo-label condition |
| 5 | accept | Audit marks 198/193/91 as overlapping mentions | M06 Usual approach rewritten without the counts; slot matched set to null; Appendix labels the counts as overlapping mentions |
| 6 | accept | Notes c27, c29: VALLR 18.7% in text, 22.1% in the Table 2 caption | M06 State of the art clause, VALLR [concurrent] added to references |
| 7 | accept | USR (2024) Sec. 5.2: "Our top model obtains 22.3% WER for" VSR at 433 labelled hours | M03 State of the art and slot cell name USR 22.3% (prior); USR 2.0 kept as [concurrent] |
| 8 | accept | Sec. 4.1 reports the 657 h gain | Verdict wording now "than the abstract and Sec. 5 convey" |
| 9 | accept | Sec. 4.4 freezes the encoder for Table 5 | Verdict names the frozen-encoder comparison and its 0.2-point gap |
| 10 | accept | M12 is a protocol slot; M02 value used pseudo-labels | M12 and M02 state-of-the-art cells set to "–"; M03 cell labelled "with pseudo-labels" |
| 11 | accept | not_reported needs an empty-statement cell | M07 cell "Decoding and LM settings not reported" |
| 12 | accept | Process note on collection scope | Appendix and verification_status: "BRAVEn values are those listed in the target's Table 1" |
| 13 | accept | arXiv comment for 2605.28456: "Accepted to EMNLP 2026" | Reference venue "Proc. EMNLP 2026 (accepted)" |
