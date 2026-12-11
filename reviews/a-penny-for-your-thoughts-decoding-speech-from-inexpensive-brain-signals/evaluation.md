Evaluator: a language model separate from the writer

Evaluation of `a-penny-for-your-thoughts-decoding-speech-from-inexpensive-brain-signals.md` (target arXiv 2511.04691v1, 28 Oct 2025), with verdict.json, slots.json, the review JSON, the M03 audit, claims.md, notes.json, plan.json and linkedin.txt. Date: 2026-12-11.

Checked and correct: the wiki source is the target itself (v1, SHA-256 as in extra.json). All Table 2 values (25.75, 30.51, 34.98, 33.27, 38.41, 28.64, 30.66, 30.96) and the quotes from Sec. 3, 6, 7, 8, 9 match the paper. The arithmetic is right: 0.15, 0.45, 4.76, 5.5, 1.18, and 2.9/0.45 = 6.4 and 2.9/0.15 = 19.3. The Défossez values match the source: 25.7 ± 2.9, 5.3% random, 190 test segments (Table 1), 26.8 ± 0.7 without spatial-attention dropout, 20.2 without the subject layer, and one matrix per subject (Sec. 2.2). The upstream Meta grid `bm/grids/nmi/ablation_final.py` in facebookresearch/brainmagick does contain `norm.max_scale: 100`, `subject_layers: False, subject_dim: 64` and `merger_dropout: 0.`. In the repository README the 0.29% / 1.28% / 6.13% figures appear as quoted. Klein et al. is MEG (Gwilliams) with three seeds, and the 71.18 vs 70.00 figures are correct. Chen et al. v1 (8 Jan 2025) already contains Sec. 7.2 with 26.82% and the high-frequency-token remark, so it is a valid prior. Chronology labels are correct: Klein (9 Oct 2025) is concurrent and Chen, Fan, d'Ascoli and Wang are prior. All arXiv ids match their titles and authors. DOI 10.1038/s41467-025-65499-0 matches d'Ascoli et al., Nat. Commun. 16, 2025, with "Bel, C." correct. check_review.py gives 0 FAIL, 0 WARN, body 6,920 characters. No `ahead` is claimed. The standing is "no shared measure", and that holds: no later result on the Brennan EEG data uses the top-10 segment measure. MindVoice (2026) uses Brennan for reconstruction, and HDND (2026) does not use Brennan.

## Findings

1. **major. The run-spread argument moves a spread from one measure to another, and the `behind` verdict mixes two grounds.**
   Text at fault: "the run spread of the same model on this dataset is 2.9 points, 6 to 19 times larger<!--calc-->" (M12). Verdict: "The evaluation is behind and undoes the main claim: ... while the same model varies by ± 2.9 points across three runs on these data". The same claim is in verdict.short and in linkedin.txt.
   Evidence: the 2.9 is the spread of Défossez's top-10 segment accuracy over 190 test segments with 33 listeners. The review itself says the paper's Accuracy (Vocab) column "shares no definition" with that measure. The spread is also unstable inside [2]. Table 2 calls it "the standard deviation across three random initializations", while Table 3 gives the same 25.7 ± 2.9 as "SEM over 3 runs". The Brennan spreads in Table 3 range from 0.7 to 4.4. The paper reports no spread for its own measure. So "the run spread of the same model ... is 2.9 points" is stated as a fact when it is an inference across measures. The `behind` verdict also rests on chance reporting (10 of 20), while the "undoes the main claim" argument rests on run spread, which only 1 of 20 earlier studies reports. That falls short of the three-work rule for that element.
   Fix: "On Meta's top-10 segment measure the same model's spread over three initializations on these data is 2.9 points (0.7 to 4.4 across its Brennan ablations, Tables 2-3 of [2]). The paper gives no spread for its own measure, so gains of 0.15 and 0.45 points from one run each cannot carry the Sec. 8 conclusion<!--calc-->." Base `behind` on chance (10 of 20, best read [2]) and treat the missing spread as the reason the named conclusion fails. Make the same change in the Verdict, `short` and linkedin.txt ("about 2.9 points on Meta's measure").

2. **minor. "Accuracy reported as WER" misreads the paper's own definition and the README.**
   Text at fault: "The abstract's "+0.15% WER improvement" and "+0.45%" are accuracy differences from Table 2; the repository README gives 0.29%, 1.28% and 6.13% for the same changes."
   Evidence: Sec. 6 defines "Accuracy Vocab is calculated as 100 − WER Vocab". A 0.15-point gain in accuracy is therefore a 0.15-point fall in WER Vocab, and the abstract's "WER improvement" agrees with that definition. The real faults are "%" used for points and the unqualified "WER", which suggests WER General, a measure with no values. The README says these figures are "improvement relative to baseline". 6.13% equals 1.87/30.51<!--calc-->, so it agrees with Table 2. Only 0.29% and 1.28% disagree with the relative values 0.49% and 1.47% from Table 2<!--calc-->.
   Fix: "The abstract's "+0.15% WER improvement" is a 0.15-point change in WER Vocab (= 100 − Accuracy Vocab, Sec. 6), labelled as a percentage and easily read as WER General, which Table 2 does not report. The README's relative figures, 0.29% and 1.28%, do not match the 0.49% and 1.47% implied by Table 2, although 6.13% does<!--calc-->."

3. **minor. A finding is attributed to [7] beyond what [7] says.**
   Text at fault: "Such a score rewards frequent words, as the same group's uncited earlier study on these data found [7]."
   Evidence: Chen et al. Sec. 7.2 reports that a 601-class word classifier's "predictions were skewed toward high-frequency tokens (e.g., "she", "the", "was", "it", "and")". They did not study a vocabulary-membership score. That such a score rewards frequent words is the reviewer's inference.
   Fix: "On these data the same group's uncited earlier decoder predicted mostly frequent words ("she", "the", "was") [7]; a score that counts predicted words found in the target vocabulary credits such output<!--calc-->."

4. **minor. "Not credited contributions" overlooks Sec. 7.**
   Text at fault (Verdict): "a higher clamp (34.98%) and a subject embedding (38.41%), are settings in the Meta ablation grid the repository ships (ablation_final.py), not credited contributions". linkedin.txt says: "neither is among the claimed contributions".
   Evidence: Sec. 7 says "Three modifications consistently improved accuracy: increasing the signal clamp value, using subject-specific layers, and integrating attention mechanisms". Only the abstract and Sec. 8 leave them out. The point is stronger than the review makes it: [2] Sec. 3.4 says the subject-layer gain "is modest when compared to performance obtained with the subject embedding we introduced recently".
   Fix: "... are settings already in Meta's released ablation grid, and [2] already reports that a subject embedding outperforms its subject layer (Sec. 3.4). Sec. 7 lists them as improvements, but the abstract and Sec. 8 do not claim them." Make the matching change in linkedin.txt.

5. **minor. The prior population misses a decoder on the same data.**
   Evidence: BrainECHO (Li et al., arXiv 2410.14971, v1 19 Oct 2024; Findings of ACL 2025, doi:10.18653/v1/2025.findings-acl.142) decodes heard speech from the Brennan EEG data and the Gwilliams MEG data, with subject-based splits. It is prior and meets the inclusion rule, but it is not among the 20 studies. It reports BLEU and ROUGE, so the standing does not change. It does change the denominators (21) and the claim that [2] and [7] are the only earlier decoders on these data.
   Fix: classify it, update the 20-study counts in the text, table and Appendix, and name it as another prior on the Brennan data with no shared measure.

6. **minor. The `standard` verdict for M03 rests on a broader class than the paper's design.**
   Text at fault: "Both changed components are standard: 4 of 20 earlier heard-speech decoders already pool listeners with participant-specific parameters (Appendix)".
   Evidence: none of the four ([2], [3], [4], [5]) is shown to have a spatial-attention map per participant. The review's own M03 section gives the true reason: a 0.45-point gain from one run.
   Fix: "standard: a per-listener spatial map has no prior among the 20 studies, but its 0.45-point gain from one run does not establish it, and participant-specific parameters as such already appear in 4 of 20."

7. **minor. The Usual approach counts for M03 do not add up to the denominator.**
   Text at fault: "of 20 earlier decoders ..., 9 pool ..., 5 train per participant and 4 pool with participant-specific layers or embeddings".
   Evidence: these counts sum to 18. The Appendix adds 1 single-participant study and 1 unresolved study.
   Fix: append "; 1 single-participant study and 1 unresolved".

8. **minor. `standing.prior_best` mixes values that cannot be compared.**
   Text at fault (verdict.json): "25.7 ± 2.9% top-10 among 190 test segments ... ; 26.82% top-10 over 601 words, validation set [@chen2025eeg]".
   Evidence: these are two different measures, and the second is on a validation set. A reader could take 26.82 as the better prior.
   Fix: keep only the Défossez value in `prior_best`, and move Chen et al. into `basis` as a different measure.

9. **minor. The claim table is unfilled.**
   Evidence: every mapping row in claims.md still carries the "?" placeholders from the skeleton (for example rows 1-22). No entry is confirmed and no quote or location is filled. Step 8 is not complete.
   Fix: fill and confirm each mapping, using d1-d9 for the Défossez claims and k2/k3/k7 for the repository claims.

10. **minor. linkedin.txt carries findings 1 and 4.** Apart from those, it matches the review: authors, date, the 25.7 ± 2.9 / 30.51 framing, the 4 of 20 count and the next step.
    Fix: "while on Meta's measure the same model varies by about 2.9 points across three runs", and "settings already in Meta's own ablation grid; the paper lists them as improvements but does not claim them as its contributions".

Count: 10 findings (1 major, 9 minor).
