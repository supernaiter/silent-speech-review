Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arXiv 2603.14002 v1 (14 Mar 2026), wiki pid arxiv-2603.14002 (manifest: arxiv.org/pdf/2603.14002v1, the target itself). Files evaluated: the review .md, verdict.json, slots.json, the review .json, extra.json, both audits, claims.md, notes.json, plan.json, linkedin.txt.

Verified as correct (no finding): every target number in the Verdict and component sections matches the source (Tables 1-3; Sec. 4.2: 5.01 / 2.36 / 2.08; Sec. 3.4.1: 4.9 GB 4-gram, 100,000 words). The arithmetic is right: 0.76, 0.09, 0.32, 3.00/1.95, 1.72/0.90, 0.34/0.54/0.25, 0.22-0.54, 34x/27x. The Sec. 3.4.2 vs App. F contradiction (training+validation vs training only; 1 vs 3 epochs) is real. BIT's 5.10% / 1.76% and the v1/v3 history match arXiv 2511.21740 (Sec. 5.1, App. H). Lessons 5.77% and Feghhi 2025's ~60 GB and 12.17/8.18 values are confirmed. The prior/[concurrent] labels are right: BIT v1 2025-11-21 is concurrent; Feghhi 2025 v1 2025-07-03, FlexCTC 2025-08-10 and Hori 2025-01-16 are prior. All five DOIs (Crossref) and all ten arXiv ids match their titles, venues and years. The text is English only, has no pipeline words before the Appendix, and `short` has no slot codes.

## Findings

1. **Major: the M07 `ahead` ignores a prior LLM-in-beam-search brain-to-text decoder, and part of its basis is not prior work.**
   Text at fault: "applying it to phoneme CTC output over a 100,000-word lexicon has no precedent among the 9 earlier decoders (Appendix) ... Verdict: ahead, by design and by matched ablation." Also the Verdict's "no earlier decoder on these recordings puts an LLM inside the first-pass search".
   Evidence: Jayalath, Landau & Parker Jones, "Unlocking Non-Invasive Brain-to-Text" (arXiv 2505.13446, May 2025, in the wiki, so prior) rescores "as part of a beam search where the score of a candidate beam at step i is ... + λ log P_rescorer(w1:i)", with "P_rescorer ... from Llama 3.2-1B". That is an LLM inside the first-pass search of a brain-to-text decoder, using the same 1B LLM. Hori et al. 2025 [8] (prior) did the same in ASR. The rules count precedents from any signal unless a narrower boundary is justified explicitly. The inclusion rule restricts the population to the Brain-to-Text recordings and gives no justification. Separately, "by matched ablation" compares LightBeam with itself (Table 3), not with prior work, so it cannot ground `ahead` under rule (b).
   Fix: name Jayalath 2025 (read; MEG/EEG, closed-vocabulary word classifier) and Hori 2025 as the closest priors. Then either (a) state the narrower boundary explicitly (phoneme-CTC, open-vocabulary, intracortical) with the reason, or (b) rest `ahead` on rule (c): first made to work for open-vocabulary phoneme CTC decoding from intracortical recordings, with Jayalath as the closest prior. Use the Table 3 ablation as supporting evidence only, not as a verdict basis. Apply the same change to the Verdict sentence, the table note and the LinkedIn text.

2. **Major: the '25 standing misses the Brain-to-Text '25 Kaggle final standings, which predate the target and are below its result on the same hidden test set.**
   Text at fault: Verdict sentence 1, "its '25 public 2.08% was 0.32 points behind the 1.76% the [concurrent] work had posted"; verdict.json `standing.today` "on '25 public 1.76% [@zhang2025bit]"; M07 state of the art "'25 public: the [concurrent] BIT's 1.76%".
   Evidence: BrainWhisperer (Boccato et al., arXiv 2603.13321, Mar 2026, in the wiki and in this review's own [concurrent] list) says: "An extension of our high-compute pipeline secured 4th place out of 466 teams in the Brain-to-Text '25 Kaggle challenge". A Tether sponsor page (techcrunch.com, sponsored article) gives that 4th-place entry as "1.78% WER, only 0.25% WER short of first place", so first place was about 1.53%<calc>. The competition ran about five months from mid-August 2025 (IEEE Spectrum, 16 Aug 2025), so it closed before the target appeared. At least four entries were therefore below LightBeam's 2.36% private and 2.08% public, on the same task, data, split, metric and scorer. The review counts the target 0.32 points behind the best result, but the field's best on '25 is about 0.8 points lower than the target's private value<calc>.
   Fix: confirm the winning private-leaderboard WER on kaggle.com/competitions/brain-to-text-25. Add it, labelled as a competition leaderboard entry, to the standing (`today` and `basis`), the M07 state-of-the-art line and the first claims bullet, and say that the paper's "new SOTA relative to published results" excludes the competition entries. If no source better than the sponsor page can be found, cite BrainWhisperer's "4th place out of 466 teams" and state only that at least three leaderboard entries scored better than its ensemble.

3. **Minor: Willett 2023 is mislabelled, which changes the M07 design counts.**
   Text at fault: Appendix "n-gram first pass alone, 2 of 9"; "6 of 9"; table "Second pass after n-gram, of 9 (6)"; the audit label for willett2023, "n-gram first pass only (Kaldi trigram online)".
   Evidence: the target, Sec. 3.3, says the baseline it re-implements is "the baseline WFST-based decoder described by Willett et al. [2]", with OPT 6.7B rescoring of the top 100 beams. Lessons (arXiv 2412.17227) says "we followed the baseline method using 5-gram + OPT [3]", where [3] is Willett 2023. Willett 2023 Table 1 reports an offline "improved LM" row (17.4% / 11.8%).
   Fix: relabel Willett 2023 as n-gram first pass with LLM rescoring after it. The counts become 7 of 9, 1 of 9 (Fiedler) and 1 of 9 (end-to-end). Update the text, the table, `matched` (7) and the audit key.

4. **Minor: "a tie" rests on a spread from a different system.**
   Text at fault: "On '24 the 0.09-point lead tests a 10-seed mean against one merged submission of unknown spread [3], below the earlier single-model seed SEM of 0.22 [9]: a tie."
   Evidence: 0.22 is the SEM of a single time-masked Transformer with the 5-gram setup at 8.18% WER (Feghhi 2025, Table 1). It is not the spread of LLM-merged ensembles near 5%. The paper reports p<0.05 (one-sample t-test, Sec. 4.2). The valid objection is that BIT's value is one run, so its spread is unknown; the 0.22 figure does not show a tie.
   Fix: "On '24 the 0.09-point lead compares a 10-seed mean with one merged submission whose spread is unknown [3]; a one-sample test against a single value does not establish the lead." Drop "a tie" and the 0.22 comparison, or mark it as the reviewer's estimate with <!--calc-->.

5. **Minor: the confound argument compares validation gains with test leads in absolute points without saying so.**
   Text at fault: "in-domain fine-tuning of the LLM, worth 1.72 and 0.90 validation points, more than the test leads over the WFST decoder (0.34, 0.54, 0.25)". The LinkedIn text repeats it ("smaller than the gain from fine-tuning").
   Evidence: the ablation starts from 14.17% / 6.36% on validation (Table 3); the test leads start from 9.71% / 6.31% / 6.72% (Table 1). These are different sets and starting points (SKILL: give relative as well as absolute changes). Relative values: 1.72/15.89 ≈ 10.8% and 0.90/7.26 ≈ 12.4%, against 0.34/9.71 ≈ 3.5% and 0.54/6.31 ≈ 8.6%<calc>. The direction holds on '24 but is closer on '25.
   Fix: give the relative values, name the two sets, and word the conclusion as the reviewer's inference (<!--calc-->).

6. **Minor: the M06 attribution of the memory result is unsupported.**
   Text at fault: "Its lexicon table and homophone sub-beams carry the memory result".
   Evidence: the paper attributes the RAM reduction to dropping the large 5-gram: "we reduce the computational burden ... on the N-gram LM, and replace the large 5-gram LM with a relatively small 4-gram LM" (Sec. 1). The 4-gram is 4.9 GB (Sec. 3.4.1). The vectorized lexicon is motivated by CPU-GPU synchronization (App. E.2), not by memory.
   Fix: "The memory result comes from replacing the 5-gram WFST graph with a 4.9 GB 4-gram, which the LLM fusion makes affordable (Sec. 1); the vectorized lexicon serves GPU speed (App. E.2)."

7. **Minor: the M06 state-of-the-art cell is not a result on this task.**
   Text at fault: the table cell "FlexCTC [4]" and the line "**State of the art:** the same search on the GPU, FlexCTC (2025) [4]".
   Evidence: FlexCTC is an ASR decoder with no result on the Brain-to-Text data. The rule allows a state-of-the-art cell only for the same task and condition, otherwise "–".
   Fix: set the cell to "–". In the bold line, name the best decoding search on these recordings (the WFST decoder in Table 1) and its WER/RAM, and keep FlexCTC as the source of the design.

8. **Minor: M13 `ahead` names no counterexample, and one ratio is off for '25.**
   Text at fault: "Verdict: ahead, by result on a matched condition"; "and 6 times less than the 3-gram setup".
   Evidence: Feng 2024 [7] (prior) avoided the n-gram/WFST memory entirely by decoding end to end, at 24.69% WER on '24 (BIT Sec. 5.1). That is low memory without WFST-level accuracy, so it does not take the verdict away, but it is the counterexample to name. The ratio 60/9.4 ≈ 6.4 holds for '24, but 60/11.6 ≈ 5.2 for '25<calc>.
   Fix: add one clause ("the end-to-end decoder [7] needs no n-gram graph but trails by about 15 points on '24") and write "5 to 6 times less".

9. **Minor: the fusion interval copies an internal inconsistency in the paper.**
   Text at fault: "every 1 to 1.25 s".
   Evidence: Sec. 3.4.2 says "1.25s for B2T '25". Table A5 gives 15 encoder frames at 80 ms per frame (Fig. 2 caption), which is 1.2 s, and Sec. 4.3 says "1.2 s".
   Fix: write "every 1 to 1.2 s", and optionally add it to the claims list as a minor inconsistency.

10. **Minor: the RTF caveat attributes a statement the paper does not make.**
    Text at fault: "and all timing is offline replay (App. H)".
    Evidence: App. H defines RTF and reports RTF<1 on the test set; it does not describe replay. That the timing is offline follows from the study design, which is an inference.
    Fix: "the paper reports no online use; RTF is measured on recorded test trials (App. H)".

11. **Minor: process wording in the Appendix and length at the cap.**
    Text at fault: "Topic table (index commit 730b0b4)", "every candidate has a recorded decision", "each labelled from its text", "are added as known items", and "19 pattern match" (twice).
    Evidence: writer_lessons asks for "keyword matches" instead of "pattern match" outside the rendered tier label, and bans process notes in the Appendix. The body measures 7,051 characters from the title to the Appendix (6,747 from `## Verdict`), with citations counted as [n]. That is at or over the 7,000 cap depending on where the count starts.
    Fix: rewrite as plain data ("keyword matches (unique studies)"; drop the commit and the decision/labelling notes). Trim about 200 characters, for example by shortening the M06 section after fix 6.

12. **Minor: linkedin.txt inherits findings 1, 2 and 5.**
    Text at fault: "No earlier decoder on these recordings put an LLM into the first-pass search"; "Its 5.01% on Brain-to-Text '24 was the best published result when it appeared and still is" (correct as stated); "the competing BIT ensemble had reported 1.76% two weeks earlier"; "The test lead over the WFST decoder (0.22 to 0.54 points) is smaller than the gain from fine-tuning".
    Evidence: as in findings 1, 2 and 5. The other LinkedIn statements (10 GB vs about 320 GB, 3.00/1.95 points, the different systems behind the 10 GB and record claims) match the paper and the review.
    Fix: add "first in intracortical phoneme decoding; a 2025 non-invasive decoder already scored beams with a 1B LLM" (or the wording chosen under finding 1). Add that Kaggle '25 entries were below the paper's '25 result. Say that the fine-tuning gain is a validation-set figure.

Count: 12 findings (2 major, 10 minor).
