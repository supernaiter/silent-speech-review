# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | MuAViC Table 3 (B2 AV) publishes 33.8% clean and Table 4 52.7% noisy on the same test and metric; mWhisper-Flamingo Table I lists the released model at 39.1%, also below the target's 39.45% | Standing set to "below the best"; short, Verdict first sentence, basis, third claims bullet, author question rewritten |
| 2 | accept | Table 1 has no configuration without prompts; it shows only that the attention-only model is worse than the baseline | Verdict attribution sentence |
| 3 | accept | 436/708 = 0.62 adds 62% to the scored-language hours | M03 section |
| 4 | accept | 26.4% is the non-English average printed in mWhisper-Flamingo Table I; XLAVS-R's own average includes English | M03 state-of-the-art line cites both; standing.today |
| 5 | accept | mWhisper-Flamingo Sec. I (680k hours) and Table I (1.39B; audio-only fine-tuned Whisper Medium 20.1%) | M03 state-of-the-art line; slots M03 sota |
| 6 | accept in part | Within the lip-video population the count (0 of 14) and verdict stand; the audio precedent is added as a clause, without a citation, labelled outside the population | M03 section |
| 7 | accept | Kim et al. Sec. 1 and Sec. 3: padding prompts in all CNN layers, concatenation prompts at the Transformer input; not every Transformer layer | M03 section wording; Appendix read locations; notes k2, k3 |
| 8 | accept in part | Section headings now use the component names "Use-time lexicon and auxiliary information" and "Training and adaptation"; the table labels are generated and left unchanged | Section headings |
| 9 | accept | Sec. 3.2 defers to MuAViC's protocol (babble at SNR 0 for test) | Question replaced by one on the training noise mix |
