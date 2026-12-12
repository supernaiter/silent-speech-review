Evaluator: a language model separate from the writer

# Evaluation: LipGER (in24-lipger, arXiv 2406.04432)

Sources checked: the target (wiki papers/in24-lipger/source/sc_text.txt, ISCA version, Table 1, Sec. 2, 3.1, 3.2.2, 4.1, 4.2, 5, Fig. 1); Auto-AVSR (arxiv-2303.14307, Tables 3-4); AVUR-LLM (arxiv-2603.03811, Table 1); DualHyp (arxiv-2510-13281-twoheads, Table 3a/3b, App. B); Whisper-Flamingo (arxiv-2406.10082); the M07 audit in the work dir; arXiv 2303.10160 abstract page; doi.org resolution for every DOI in the references.

Verified without finding: 16.9 -> 12.2 vs GER 16.0 (Auto-AVSR, LRS3 test-simu); Whisper 20.2 -> 16.1, WavLM 17.7 -> 18.5 vs 14.6; relative cuts 20% and 24%; clean LRS3 Auto-AVSR 1.1 for +LMscore, +GER and LipGER; right half of Table 1: Auto-AVSR 10.3 vs LipGER 12.2 on LRS3, EasyCom 63.9 vs 82.3; (12.2-10.3)/10.3 = 18.4%; LRS2 test-real WavLM 5.4 vs 5.6 = 3.6%; both quoted ranges ("1.9%-18.4%", "6.3%-44.0%") and "LipGER without visual cues" are exact; ~100M (Fig. 1) vs ≈200M (Sec. 3.2.2); 0-40 dB noise (Sec. 3.1.2); TinyLlama 1.1B / Phi-1.5 1.3B with no statement of which produced Table 1; DualHyp Table 3a LipGER 24.7 vs GER 24.6 (LRS2); Whispering LLaMA eight months earlier (arXiv Oct 2023); prior/concurrent/later labels for [4]-[10] (UADF Feb 2024 and Whisper-Flamingo Jun 2024 concurrent, AVGER Jan 2025 and DualHyp Oct 2025 later). The audit supports "0 of 187 prior" as worded (184 + 3 prior records labelled no LLM on hypotheses). DOIs all resolve to the matching venue page (Interspeech 2024-1918 and 2018-2359, Auto-AVSR and Whispering LLaMA titles confirmed). Body 6,807 characters; no banned wording before the Appendix. linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/lipger-visually-conditioned-generative-error-correction-for-robust-automatic-speech-recognition and its numbers and claims match the body.

## Findings

1. **Major. Standing: clean LRS3 is not "the only shared measure", and the omitted one favours the paper.**
   Text: "on clean LRS3, the only shared measure, its 1.1% trailed the 0.9% of the audio-visual Auto-AVSR" (Verdict; same in verdict.json `task`/`basis`, linkedin.txt "the only shared measure").
   Evidence: the target also reports clean LRS2 (test-real, Auto-AVSR first pass): LipGER 1.4%, GER 1.5% (Table 1 left). Auto-AVSR's own audio-visual model on LRS2 is 1.5% at 3,448 h (Auto-AVSR Sec. 4, Table 3: "audio-visual models further push the state-of-the-art performance to a WER of 14.6 %, 1.5 % and 1.5 %"). So on the second shared public test the paper is level with, nominally 0.1 point below, the best prior audio-visual result; on LRS3 it trails by 0.2.
   Fix: "On the two shared clean tests it is level with the best earlier audio-visual recogniser: 1.4% against 1.5% on LRS2 and 1.1% against 0.9% on LRS3 (Auto-AVSR, same training corpora as the first pass), differences of a few words per test set." Update verdict.json `task`, `paper`, `prior_best`, `basis` and linkedin.txt accordingly.

2. **Major. "Today" understates the state of the art from the very source cited.**
   Text: "today an LLM second pass reaches 0.75% [3]" (Verdict, verdict.json `today`); M07 "0.75% WER at 433 labelled hours".
   Evidence: AVUR-LLM Table 1 lists itself at 0.75 (433 h) and 0.68 (1759 h, LRS3+VoxCeleb2); MMS-LLaMA 0.72 at 1759 h in the same table. The publication-time anchor (Auto-AVSR 0.9%) and LipGER's own first pass use 3,448 h, so the scale-matched "today" figure is 0.68%, not the 433 h figure.
   Fix: "today an LLM second pass reaches 0.68% with 1,759 labelled hours (0.75% at 433 h) [3]"; same in verdict.json `today` and the M07 state-of-the-art line/table cell.

3. **Major. Missed earlier visually conditioned ASR error correction; the rebuttal of the authors' "first to explore multi-modal GEC" is incomplete.**
   Text: "the closest earlier designs rescored lattices with visual-unit posteriors [4] or corrected lists from text or audio alone [5], [6]" (Verdict); "The claim to have explored 'multi-modal GEC' before anyone (Sec. 2) holds for lip video only: Whispering LLaMA fused acoustic features ... [6]".
   Evidence: Kumar, Cheng, Peng, Zhang, "Visual Information Matters for ASR Error Correction", ICASSP 2023 (arXiv 2303.10160, v1 16 Mar 2023; doi:10.1109/ICASSP49357.2023.10095539) corrects ASR output with visual context (gated fusion of image features, and image captions as prompts) on a Visual-ASR-EC benchmark. It is 15 months earlier, visual, and an error corrector, so the authors' Sec. 2 claim is contradicted by a visual prior, not only an acoustic one. It uses scene images rather than lip video and its abstract does not present an LLM over an N-best list, so the narrow standing ("first LLM N-best corrector conditioned on lip video") survives, and no other pre-2023-12 lip-conditioned LLM corrector was found (web search; audit 0 of 187 prior, 0 of 43 concurrent).
   Fix: add it as a prior reference; in the Verdict name it among the closest earlier designs ("... or corrected transcripts with scene images [n]"); in "claims outrun" write "holds only for lip video and LLM correction of N-best lists: visual-context error correction [n] and acoustic-feature LLM correction [6] came 15 and 8 months earlier"; list it in the Appendix beside [5], [6] as an earlier corrector outside the population.

4. **Minor. The 187 denominator carries little weight for "ahead by design".**
   Text: "none of the 187 earlier audio-visual recognition studies conditions an LLM corrector on lip features".
   Evidence: the population is audio-visual recognisers, almost all from before LLM correctors existed; the audit labels 312 of 360 records with the same default "no LLM applied". The design question is decided by the few earlier correctors (HyPoradise, Whispering LLaMA, Kumar 2023; RobustGER is [concurrent]). The claim is true as worded.
   Fix: add one clause: "and none of the three earlier error correctors that use an LLM or visual context conditions on lip video [5], [6], [n]."

5. **Minor. The later rerun is cited without its conditions and is a weak test of "content vs capacity".**
   Text: "a [later] rerun with half-occluded video gave 24.7% against 24.6% for text-only correction [7]" (Verdict and M07; linkedin "found no gain").
   Evidence: DualHyp Table 3a is LRS2, Whisper-large-v3 first pass, random noise from -10 to 10 dB, 50% of the video occluded by an object, all correctors retrained on the same corrupted data, one evaluation run. Table 3b (0 dB speech noise, four visual corruptions) gives LipGER 24.3 vs GER 23.9. Deliberately corrupted video removes lip content, so these results show no robustness to corrupted video rather than settling whether clean lip content carries the gain. The dating ([later], arXiv Oct 2025) is right.
   Fix: "in a [later] rerun on LRS2 with a Whisper-large-v3 first pass, heavy noise and half of each video occluded, LipGER gave 24.7% against 24.6% for text-only correction, and 24.3% against 23.9% under other video corruptions [7]"; keep the blank-video control as the open question.

6. **Minor. Test-set count.**
   Text: "across three first passes and four test sets".
   Evidence: Table 1 (left) has seven test sets (test-real and test-simu for LRS2, LRS3, Facestar; EasyCom test-real only) across four datasets. The "at or below in every cell" statement itself is correct.
   Fix: "across three first passes and seven test sets from four datasets".

7. **Minor. Right half of Table 1 described slightly too strongly.**
   Text: "its LipGER entries equal the simulated-noise Auto-AVSR cells" and "its baselines were 're-trained' (Sec. 4.1) on unstated data".
   Evidence: 21.1, 12.2, 41.5 equal the test-simu cells, but 63.9 equals the EasyCom test-real cell (EasyCom has no simulated set). The right half has "LR" rows for every baseline, which implies per-dataset full and low-resource splits (Sec. 4.1: LRS3 407 h / 30 h, LRS2 195 h / 29 h), so the data are implied though not stated outright.
   Fix: "its LipGER entries equal the Auto-AVSR test-simu cells (EasyCom: test-real)"; "re-trained, apparently on the per-dataset full or low-resource splits (the LR rows), while LipGER's first pass saw four corpora".

8. **Minor. M12 table verdict.**
   Text: M12 row "WER per test set; audio-visual baselines retrained | Shared noisy protocol | – | not reported".
   Evidence: the evaluation is reported; "not reported" fits M13, not a slot whose content is described. The body raises no M12 point that undoes a named conclusion beyond the noise-protocol bullet.
   Fix: set M12 to "standard" (or "behind" only with three earlier works using a shared noisy protocol, named), keeping the cell text.

9. **Minor. Process note in JSON.**
   Text: verification_status "no rerun with clean video exists in the collection".
   Evidence: describes the review's search scope, not the paper.
   Fix: delete, or reword as "No published rerun of LipGER with clean video is known."

Count: 9 findings (3 major, 6 minor).
