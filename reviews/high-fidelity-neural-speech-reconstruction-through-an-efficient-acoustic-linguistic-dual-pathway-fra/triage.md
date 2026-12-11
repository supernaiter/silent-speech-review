# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Li et al. 2024 Results: recognizer scores raw speech at "18.9% ± 8.2%"; target Results: −5 dB noisy speech at 6.0±1.5% PER. The 28.6% vs 12.0% comparison mixes scorers. | Verdict sentence 1 and State of the art now use 28.1% → 12.0% under one scorer and state the 18.9% floor; `short`, `standing` (prior_best, basis) rewritten; "close to Neural2Speech's 0.286" dropped; M06 table cell names the scorer. |
| 2 | accept in part | Linguistic path alone 17.7% WER / 11.0% PER (Results); Fig. 4 legend: error structure "largely inherited" from the TTS prior. `ahead` kept: no earlier heard-speech intracranial decoder voices decoded text (Appendix: Card 2024 is attempted speech), and it beats the acoustic-only design under one scorer. | Heading, slot choice and note now attribute `ahead` to the word-token decoder plus text-to-speech; text states that the merge adds R², not intelligibility, and does not earn the verdict. |
| 3 | accept | Results 599 vs Methods 499; random trial split (Methods); Moses et al. 2016, same stimulus set: "Most stimuli were presented to each subject multiple times". | Claims bullet now links possible sentence repeats to the M06 word-decoder result; Verdict last sentence; M12 note. |
| 4 | accept | Li et al. 2024 reports PER 28.6% ± 11.0%, best 26.1% ± 10.3%, raw 18.9% ± 8.2%, identical to Neural2Speech Sec. 3.2.2. | Audit: merged as one experiment (29 prior, 26 acoustic-only); state of the art moved to Neural2Speech (2023); Li 2024 kept for the 18.9% floor and listener figure; text, table, extra.json updated. |
| 5 | accept | Moses et al. 2016 (pmc-5031534-nsr): phoneme decoding of heard 499-sentence TIMIT, scored by PER, no audio. | One sentence in M06; Appendix names the exclusion; reference added. |
| 6 | accept | Paper: "PER drops by 58%"; 3.956/2.878 matches 37.4% only by inference. | 57% replaced by the paper's 58%; 37.4% sentence worded as a match and marked as own arithmetic. |
| 7 | accept | Evaluator reports the noise control and latency limitation as added in revision; the article history in the version of record lists a revised reviewed preprint (2026-02). | Appendix states that the version of record is reviewed with headline numbers unchanged; noise-control bullet notes "added in revision"; real-time bullet split into preprint and revised text; verification_status updated. |
| 8 | accept | Results: linguistic-path MOS above ground truth (4.234) attributed to noisy TIMIT recordings. | M06 paragraph credits the authors' explanation and gives 4.234. |
| 9 | accept | Rule: integer n only when matched is set. Gate accepts n = null. | `n` set to null on every slot with matched null; M06 n 29, matched 26. |
| 10 | accept | Card quote: "designed to sound like his pre-ALS voice". | Verdict now says "voiced to sound like a participant's pre-ALS voice". |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
