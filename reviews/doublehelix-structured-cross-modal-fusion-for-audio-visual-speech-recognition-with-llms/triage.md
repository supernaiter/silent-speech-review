# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | arXiv:2603.03811 v1 (2026-03): "Under the 1759 h setting, AVUR-LLM achieves 0.68% WER"; 0.75% at 433 h; Whisper Medium and AV-HuBERT Large, frozen; LLaMA2-7B (Secs. 3.1, 3.3.1). Target LRS3-only 0.83% (Table 1). [Concurrent]; standing label "level with the best" kept. | Verdict sentence 1; M06 State of the art; table M06 cell; verdict.json standing.today and short; refs; audit; linkedin.txt |
| 2 | accepted | AVGER's own values give a 4.75% mean and Llama-AVSR's 433 h row about 5.95%; DoubleHelix's 4.3% still ranks first. The ranking is unsupported as a matched comparison (different training data and babble sources), not reversed. | M12 second point reworded; "Three conclusions are not supported" |
| 3 | accepted | DCIM-AVSR (target ref [28], called "single-pass", Sec. 1) stacks N interaction modules, Eq. 1, "facilitating efficient cross-modal information exchange" (Sec. II-B). Classification covers 181 decoders with source text. Whisper-Flamingo recorded as a borderline one-direction case. | M06 text, Verdict, table cell (5 designs), Appendix, audit |
| 4 | accepted | Ablation rows are separately trained; the no-enhancement / no-HelixReplication pair is the stronger evidence. | Verdict "hard to reconcile"; M12 third point reordered, training-only gap marked as own inference; linkedin.txt |
| 5 | accepted | The turn ablation exists only at -5 dB (Tables 3-4). | M06 sentence reworded |
| 6 | accepted | M2S-AVSR Table III caption: results of all methods reproduced from official open-source code. | M12 State of the art line and table cell |
| 7 | accepted | Target v1 is 2026-07-31; window 2026-01-31 to 2027-01-31; no label changes. | Appendix dating, audits, extra.json |
| 8 | accepted | Same as 1 and 4. | linkedin.txt |

Counts: 8 findings, 8 accepted, 0 in part, 0 rejected.
