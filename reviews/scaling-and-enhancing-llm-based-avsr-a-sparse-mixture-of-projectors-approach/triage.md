# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | AVUR-LLM (arXiv 2603.03811, Interspeech 2026): "attains a WER of 0.75% with LRS3 (433 h setting)" (Sec. 4), Whisper Medium and LLaMA2-7B (Sec. 3.1); Llama-MTSK SS (4,2) 0.9% at 433 h (its Table II). | Verdict sentence 1; M06 State of the art (AVUR-LLM 0.75%, DoubleHelix 0.83% kept for the same layout, 0.21-point gap); M06 table cell; standing.today and basis (Llama-MTSK added); short; audit state_of_the_art; refs; linkedin.txt |
| 2 | accept | Llama-AVSR Table III (433 h, clean): 1.1% at 3/3 and 0.9% at 4/2; the target uses 3/3 for all methods (Sec. 3.1). | Verdict sentence 3; first claims-outrun bullet; M12 cell and note; short; linkedin.txt |
| 3 | accept | Lead over MM-Fuser at 1B is 0.14 points with no spread; DCI and MM-Fuser are the authors' own adaptations (Sec. 3.1); design count 0 of 5 stands. | Verdict sentence 2 and M06 verdict line restated as ahead by design with consistent matched gains |
| 4 | accept | Inclusion rule excludes audio-only recognisers. | M06 Usual approach: "new to visual and audio-visual recognition with a language-model decoder" |
| 5 | accept in part | Target Sec. 3.5 cites [57] as an MoE-based model; it is not in the collection and, as cited, not a speech recogniser. Its task description beyond that was not checked against its source, so only the exclusion is stated. | Appendix |
| 6 | accept | Table 2 audio rows: SMoP-4 6.1/9.8/18.3 vs MM-Fuser 5.8/9.3/17.6 at 7.5/5/2.5 dB; Sec. 3.3 "For both tasks". | Noise bullet |
| 7 | accept | Sec. 3.2: Whisper Base for 1B and 3B, Whisper Medium for 8B. | M06 matched-evidence paragraph |
| 8 | accept | Sec. 3.1 lists flipping, cropping and time masking only; training noise not stated. | M04 table cell |
| 9 | accept | AVWhisper-LoRA table: audio-only Whisper large-v2 0.54% beside AV 0.56%. | Dropped from standing basis; qualified in State of the art |
| 10 | accept | Crossref 10.1109/SLT61566.2024.10832196 resolves to the EVA title. | refs.json, .bib, References |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
