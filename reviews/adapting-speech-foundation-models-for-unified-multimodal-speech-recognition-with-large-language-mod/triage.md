# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The Omni-AVSR review judges one LLM-decoded model for three inputs as standard against the same five one-model priors (Makino, u-HuBERT, AV-CPL, Burchi, USR). An LLM decoder on that recipe joins two earlier designs (one-model training; LLM decoding after Llama-AVSR). The lead over USR Large comes with WavLM-large, Qwen 2.5-7B and a distilled visual encoder, so it does not meet the matched-condition rule. M03 set to standard, with the boundary worded as in the Omni-AVSR review. | Verdict; M03 section; slots M03; verdict.json; extra.json |
| 2 | accepted | USR 2.0 Table 2: 21.5/1.3/1.0 at 433 h; 23.7/2.3/2.2 at 30 h; Table 13 seed SD 0.5 to 0.7. | Verdict sentence 1; M03 state of the art and evidence; standing.today; short; linkedin.txt |
| 3 | accepted | Makino et al.: 33.6% and 4.5% come from modality-specific systems; the dropout-trained shared model reaches 50.3% on video (Table 3). Table II's mark is correct. | Bullet and question removed; Appendix note on Makino |
| 4 | accepted | The Table V full-model row equals UASR-LLM-B* (visual-injection pre-training 433 h). | M03 evidence reworded; USR Base comparison dropped |
| 5 | accepted | Sec. IV-E2 concedes better ASR but worse VSR for separate models; sharing gains on AVSR (0.78 against 0.91). | Claims bullet rewritten, crediting the authors first |
| 6 | accepted | Llama-AVSR's own paper reports 0.79% ASR; Whisper-Large is outside the "comparable audio-visual data" scope. | Verdict and claims bullet use 0.79% (0.81% as listed); Whisper-Large dropped |
| 7 | accepted | Sec. IV-B: "rivaling or surpassing". | Claims bullet credits the hedge; the overreach is placed in the introduction |
| 8 | accepted | 0.72% is the 1,759-hour value; UASR-LLM-L reaches 0.69% there. | Verdict; linkedin.txt |
| 9 | accepted | The future-work sentence is in Sec. V. | M06 section |
| 10 | accepted | Facial images, no lip crop (Sec. IV-A). | slots M06 choice; linkedin.txt |

Counts: 10 accepted, 0 accepted in part, 0 rejected.
