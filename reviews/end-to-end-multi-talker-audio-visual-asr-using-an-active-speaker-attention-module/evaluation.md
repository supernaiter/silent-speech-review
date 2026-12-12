Evaluator: a language model separate from the writer

# Evaluation: End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module (Rose and Siohan, Interspeech 2022; arXiv 2204.00652)

Sources checked: target text in the wiki folder `isca-rose22-activespeaker/source/text.txt` (Interspeech version; arXiv v1 numbers 14.5/14.1/17.4/95.8/27.7/3601 identical), Rose et al. Interspeech 2021 (`isca-rose21-overlapav/source/text.txt`), Braga and Siohan (arXiv 2205.05684v1 text in the aux folder), Makishima et al. 2026 (wiki), Crossref for all eight DOIs, arXiv API for all four arXiv ids.

Points confirmed:
- Authors are Rose and Siohan in the header, reference 1, .bib and <slug>.json (correct per PDF and Crossref). The wiki registration for this pid lists wrong authors ("Sivasankaran", "Magimai-Doss"); the review does not carry that error.
- Table 1 (14.5 / 14.1, "3% reduction"), Table 2 (17.4 -> 14.5, "approximately 16 percent"), 95.8% mAP, 27.7% overlapped frames, 20k hours, TwoFace half, filler frames "not synchronized with the audio", the "two pass training procedure described in Section 2.1" inconsistency, and the quote "far more constrained than other ASD tasks" all match the paper.
- Arithmetic: 17.4 -> 14.5 = 2.9 points, 14.5 -> 14.1 = 0.4 points; (17.2-16.2)/17.2 = 5.8%; 16%/3% ~ 5x. All correct and marked.
- The target does not cite Braga and Siohan 2021 (Braga appears only in the acknowledgements). Braga and Siohan Table 1: YTDEV18, Overlap row, 2 tracks, attention top-1 = 0.88 (SS model 0.95); overlap built by adding another utterance "to the beginning and end of each utterance" (Sec. 3.1). The 0.88 figure and the condition are quoted correctly.
- All DOIs and arXiv ids resolve to the stated titles, authors, pages and years. Prior / [concurrent] / [later] labels are right against 2022-04-01 (arXiv v1): Rose 2021 and Wu 2021 (Interspeech, 2021-08-30) and Braga and Siohan (ICASSP 2021-06) are prior; Li et al. (arXiv 2022-04-05) concurrent; Makishima 2026 later.
- "Level with the best" for 14.1% vs 14.5% (0.4 points, one run each, an in-paper rebuild as the comparator) is a fair reading; calling it `ahead` would not be supported. M06 `standard` correctly attributes most of the gain to the transformer encoder swap (Table 2) rather than the attention module.
- Format: English only; Verdict has 5 sentences; no banned phrases before the Appendix; `short` has no slot codes; no M12 section; state-of-the-art cells are "–" except the same-test-set M06 cell.

## Findings

1. **major** - The "matched baseline is missing" argument omits that the 2021 direct-input variant is an oracle, by its authors' own description, and was run on a different test set.
   - Text at fault (Verdict): "The matched baseline is missing: like VCAM, the 2021 direct-input variant gives each channel one face, and it beat attention weighting, 16.2% against 17.2% [[2]](#ref-2), yet only the weaker variant is rerun." Similar wording in M06 ("In 2021 the direct-input variant beat attention across faces by about 6% relative") and in verdict.json `standing.basis`.
   - Evidence: Rose et al. 2021, Sec. 4.2: the direct-input result "represents an ideal case since, as mentioned in Section 2.2, this scenario assumes that decoding is preceded by an active speaker detection module. It is assumed in this result that this module is error free." The 2021 overlap test set has 3135 utterances (2021 Sec. 4); the target's has 3601 (Sec. 3.1), and the 2021 figures use LSTM encoders. So the 16.2% figure is an oracle-assignment upper bound with a different encoder on a different test set. It is not a skipped stronger competitor on equal terms. The point that VCAM may gain from per-face conditioning still holds. But a reader of the Verdict will take the DI variant as a fair baseline the authors chose not to rerun.
   - Fix: "The closest control is missing: the 2021 direct-input variant, which its authors describe as an ideal case that assumes error-free active speaker detection, also gives each channel one face and beat attention weighting, 16.2% against 17.2% on the 2021 test set with LSTM encoders [2]; it is not rebuilt with the new encoders, so how much of VCAM's 0.4 points comes from per-face conditioning, rather than attention over time, is unknown." Make the same change in M06 and `standing.basis`.

2. **minor** - The Verdict says Braga and Siohan measured frame-level face activity. They measured selection of the face that matches the audio.
   - Text at fault (Verdict): "frame-level face activity read off a recognizer's attention was measured by the same group in 2021 [[3]](#ref-3)".
   - Evidence: Braga and Siohan Table 1 caption: "Top-1 Face track selection accuracy at the frame level. For each time step, we check if the model selection matches the ground truth track." Every distractor face is also speaking (Sec. 3.1: "all faces are always speaking here"), and no face is ever scored as silent. The target instead thresholds per-face attention into active or inactive and reports mAP. The M08 section words this correctly ("frame-level face selection"), so the Verdict sentence overstates the prior and does not match M08.
   - Fix: "and frame-level selection of the speaking face from a recognizer's attention was measured by the same group in 2021 [3], a paper the target does not cite".

3. **minor** - The original source of the attention-as-speaker-selector finding is missing.
   - Text at fault (M08): "Braga and Siohan read frame-level face selection off a recognizer's attention ..." and ref 3 note "frame-level face selection from the recognizer's attention".
   - Evidence: Braga and Siohan's Sec. 1 credits the finding to their ref. [9], Braga, Makino, Siohan, Liao, "End-to-end multi-person audio/visual automatic speech recognition", ICASSP 2020, pp. 6994-6998: "One interesting finding of this proposal was that the attention appears to indirectly learn the association between the audio and the speaking face." That is the earlier group prior for reading the active face off a recognizer's attention. The 2021 paper is the first to score it frame by frame, so citing 2021 for the measured number is right. But the group prior chain should start at 2020. The target cites neither paper.
   - Fix: add one clause: "a finding first reported by Braga et al. at ICASSP 2020 and measured frame by frame in 2021 [3]". Add the 2020 paper as a prior reference after checking its DOI. Neither paper is in the collection, so state the citation through Braga and Siohan's reference list.

4. **minor** - The standing does not say that the test set is unreleased, which is why no later comparison exists.
   - Text at fault: "no later system reports on this test set" (Verdict, M06 State of the art, M06 table cell); verdict.json `standing.today` is null while the body says the result is still the best on its test set.
   - Evidence: target Sec. 3.2: "The data and models developed in this work are restricted to a small group of researchers working on this project". The test set is also new (3601 utterances against 3135 in 2021), so no published prior exists on it either.
   - Fix: "no later system can report on this unreleased test set". Fill `standing.today` with "level with the best: 14.1% remains the only result on this unreleased test set" (or similar) so that it matches the body.

5. **minor** - The comparison wording in the second Verdict sentence can be read as a comparison with the published 2021 number.
   - Text at fault: "Most of the gain over the 2021 system is the encoder swap, 17.4% to 14.5%".
   - Evidence: 17.4% is the target's own LSTM rerun on the new test set (Table 2). The 2021 paper's published attention-weighted figure is 17.2% on a different test set. The arithmetic is right, but the source of the 17.4% is ambiguous.
   - Fix: "Most of the gain over the 2021 design, rerun here with LSTM encoders at 17.4%, is the encoder swap to 14.5% ...".

Count: 5 findings (1 major, 4 minor).
