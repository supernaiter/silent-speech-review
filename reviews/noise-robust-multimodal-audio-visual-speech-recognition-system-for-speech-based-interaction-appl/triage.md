# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Target Sec. 3.1: "a list of words is output ... concatenated into a single vector"; [2] Sec. 4: "The five-word lists following the OSCR API were converted into vectors" (notes p10). | M03 evidence paragraph now says the target embeds a fixed list of returned words (five in [2]) with no recognizer scores; next-step item now says "fusion that keeps recognizer confidences". |
| 2 | accepted | The audit's design counts summed to 110 without the April 2022 paper, which has the target design. | Verdict "1 of 111"; Usual approach "108 of 111"; Appendix 111 population and 1 of 111 cloud fusion; slots M03 n=111; audit usual_approach and design_counts; extra.json. |
| 3 | accepted in part | Publication dates 2022-04-12 and 2022-10-12 are exactly six months apart, and the reference window uses months. The paper is the same authors' earlier work and is cited by the target. | Reference [2] note now reads "Prior: same authors, cited by the target"; the [concurrent] tag was removed from the .md and refs JSON. The window definition is unchanged. |
| 4 | accepted | [2] Sec. 4: "If the two words were found to be the same, the recognized word would be true" (notes p11). The target does not describe its scoring. | Verdict and the first "claims outrun" bullet credit the scoring procedure to [2]. |
| 5 | accepted | Sec. 4.1 puts repetitions 21-30, 51-60 and 81-90 in validation. | "Selection on the reported split" bullet. |
| 6 | accepted | Sec. 5.4 and 5.5 contain the confusion matrix and the noise tests. | "Contributions not shown" bullet now says Sec. 5 has no such comparison and no timing. |
| 7 | accepted in part | [2] reports the values per noise type. The text does not say whether each is the best over SNR, but they are noise-condition values, not clean ones. | Verdict and standing.basis: "under eight noise types, not clean audio". |
| 8 | accepted in part | [2] Sec. 3.2 names LipNet as its baseline (notes p12). The usual approach is a design count over the closed-set task, and that boundary is kept. | M06 sentence in the Verdict names LipNet via [2]; the Appendix states that the boundary follows the closed-set task. |
| 9 | accepted | The open item was a process note. | extra.json verification_status.open_items now names a gap in the paper (evaluation speaker count and what the ± values span). |
| 10 | accepted in part | The gate requires the topic table's recall value in the Appendix. | Reworded as data ("over the topic table's three seeds, 0.67"); the process history was removed. |
