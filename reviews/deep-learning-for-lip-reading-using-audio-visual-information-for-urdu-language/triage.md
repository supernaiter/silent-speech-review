# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LipBengal has "54 unique classes" from 150 speakers with up to 503 words, which is not the target's task shape. The Kannada VGG16 study reports "five Kannada words with 247 samples from 10 subjects is 91.90 percent" (Conclusion). | Verdict sentence 1, M01 State of the art line, M01 sota cell, standing.today, audit state_of_the_art and read keys for this slug; LipBengal reference dropped. Assamese study not added, to stay within the reading budget; Kannada is the closest-shaped result. |
| 2 | accept | Abstract: "it is possible to translate lip sequences into meaningful words" is a statement about the field, and the abstract also says "we have tried to train". Sec. 1: "we retrained it on our own dataset of Urdu". Sec. 6 says the training failed. | Verdict sentences 3-4; first claims bullet rewritten; new bullet on the Sec. 1 / Sec. 6 contradiction. |
| 3 | accept | 62% is audio-only and 63.88% is video-only. | Verdict sentence 1 now says the paper has no visual figure to compare; audio is set against Borde's 100% audio-only result with its 70/30 split. |
| 4 | accept | LipNet decodes with a "character 5-gram binarised language model"; the authors' own explanation is in Sec. 6 ("this may be because in the GRID dataset..."). | Verdict sentence 3 and the zero-shot bullet: "biased toward", credited to the authors. |
| 5 | accept | A decoder was implemented and run (Secs. 5-6). | One-line scope decision added to verification_status. |
| 6 | accept | The audit design for this slug ends with "split and visual result stated". | slots M01 field now gives the full descriptor; M01 closing verdict sentence replaced with the suggested wording. |
| 7 | accept | LipNet: "sentence-level word accuracy, in a overlapped speakers". The 0.8-point gap undoes no conclusion. | Bullet dropped. |
| 8 | accept | The table label for M01 is "Training-time action". | Heading renamed to "M01 Training-time action: Urdu corpus recording". |
| 9 | accept | The training regime is reported in Secs. 1, 5 and 6; the missing split is an evaluation item. | M03 changed to standard with a note on the regime; the split stays under M12 only. |
