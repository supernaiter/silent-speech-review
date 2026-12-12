# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Target Table 1 (left), LRS2 test-real, Auto-AVSR row: LipGER 1.4%; Auto-AVSR Sec. 4: audio-visual LRS2 WER 1.5% | Verdict sentence 1; verdict.json standing and short; Appendix standing line; linkedin.txt |
| 2 | applied | AVUR-LLM Sec. 3.3.1: "Under the 1759 h setting, AVUR-LLM achieves 0.68% WER" | Verdict; M07 State of the art; table cell; standing.today; audit state_of_the_art for this review |
| 3 | applied | arXiv 2303.10160 abstract (v1 16 Mar 2023): gated fusion and image captions as prompts for ASR error correction; DOI 10.1109/ICASSP49357.2023.10095539 resolves | Verdict closest designs; Usual approach; claims-outrun bullet on "multi-modal GEC"; Appendix; refs; audit decision (excluded, scene images) |
| 4 | applied in part | The 187 count stays (true as worded); added that none of the three earlier LLM or visual-context correctors reads lip video | Verdict sentence 2 |
| 5 | applied | DualHyp Table 3(a) caption: random noise -10 to 10 dB, 50% segment occluded; Table 3(b) LipGER 24.3 vs GER 23.9; Whisper-large-v3 head | Verdict sentence 5 (corrupted video); M07 evidence paragraph with conditions and the robustness caveat |
| 6 | applied | Table 1 (left) has test-real and test-simu for LRS2, LRS3, Facestar plus EasyCom test-real: seven test sets | M07 evidence paragraph |
| 7 | applied | 63.9 equals EasyCom test-real cell; LR rows imply per-dataset splits (Sec. 4.1) | Claims-outrun bullet 1 |
| 8 | rejected | The test condition of the audio-visual comparison and its baselines' training data are needed for that comparison and are not stated (Table 1 right; Sec. 4.1), so not_reported is the rule's verdict | none |
| 9 | applied | Process wording in verification_status | extra.json verification_status reworded |
