# Triage of the evaluation (2026-12-12)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | AVGER: LLM generative error correction (Abstract) and its own re-split, "a new 270h training set" with the 0.9 h test set kept (Sec. 4). The 433 h label figure and AV-HuBERT's SNR definition for AVGER were not found in its text and are not stated. [4]: VoxCeleb2 plus 430 h (Sec. V.A). UniVPM (2306.10563) is [concurrent] to the 2023-12 target, not prior, so it is not used. | Verdict, M03 and M06 State of the art lines, table cells (now MSRL at 30 h), standing.today, linkedin.txt |
| 2 | accept | The paper says only "the same input data from the official testset" (Sec. 4). | Verdict ("on the same test inputs"), standing, linkedin.txt |
| 3 | accept | MSRL Large, 30 h, MUSAN babble 0 dB: 6.36 (arxiv-2212.05301, Table 2; columns -15 to 5 dB). Standing noted as not matched on pretraining. | Verdict, standing.prior_best, M03 State of the art, table cells, refs, audit |
| 4 | accept | [4] Table I: AV-Fusion small FFT 4.7 against AV-HuBERT large* 5.8, the latter copied from the official paper on different splits (Sec. V.A). | Verdict, standing.today |
| 5 | accept | [4] states no pause handling in its SNR. | What the field needs next (M12) |
| 6 | accept | Rule (a) is met only within AVSR; cross-signal priors [7], [8] already have the mechanism. | M03 Usual approach ("in AVSR") and verdict sentence |
| 7 | accept | V-CAFE builds a mask from visual context to enhance noisy audio features (Abstract); prior (2022-07). | M06 Usual approach, refs, audit read entry |
| 8 | accept | Auto-AVSR uses a pretrained ASR model to generate transcripts (Sec. 1); cited by the target as [22]. | M03 section (M02 sentence), refs, audit read entry |
| 9 | accept | The paper does not define the averaging. | "The 8.3% average" ("It matches the mean") |
| 10 | accept | The base pair favours the paper (21.2 against 22.9). | verdict short ("pooled mean error") |
| 11 | accept | 15 noisy cells per row. | Verdict, linkedin.txt |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
