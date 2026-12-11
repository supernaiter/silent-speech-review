Evaluator: a language model separate from the writer

# Evaluation: BrainWhisperer (arxiv-2603.13321)

Version check: the wiki source is arXiv 2603.13321v1 (4 Mar 2026), the target itself; it is the only version. BIT (arXiv 2511.21740) was checked in v1 (21 Nov 2025), v3 (28 Feb 2026, the version current at the target's release) and v5 (13 May 2026, the wiki copy). Published reviews compared: BIT and MAS-BIT on origin/main of silent-speech-review (6d4d5a9).

## Findings

1. **major. M06 `ahead` has no valid basis under rules (a), (b) or (c), and conflicts with the published BIT and MAS-BIT reviews.**
   Text at fault: "The decoder (M06) is ahead as a first demonstration at this accuracy" and "Verdict: ahead, as the first single model below 10% WER on these recordings without an external language model (Appendix)".
   Evidence: (a) design fails: the review itself names a pretrained Whisper decoding MEG [6] and wav2vec 2.0 fine-tuned on T12 [5] as prior precedents, and the recall sample found 2 of 30 more such matches. (c) fails: rule (c) is "a capability no prior system showed at any accuracy". End-to-end text decoding from these arrays was already shown by Feng 2024 (24.69%) and Fiedler 2025. "Below 10%" is an accuracy threshold, so it belongs under (b). (b) fails: no end-to-end result on T15 predates the window, as the standing basis itself says. The 24.69% and 30.97% are on another participant (T12) and on different splits: 24.69% is the '24 hidden holdout, and 30.97% is Fiedler's own test split built from the training blocks (arxiv-2501.09459, lines 154-158). The 1.46 vs 2.84 ratio is a cross-benchmark inference, not a matched result. The only same-split comparator, BIT, is [concurrent], and the label-matched lead over it is 0.86 points, one run each. That is within the seed SD of about 0.4-0.8 points that the published MAS-BIT review derives for these holdouts from LightBeam. Consistency: the published MAS-BIT review rates the best end-to-end decoder on both benchmarks (3.606%) `standard` and lists BrainWhisperer as an end-to-end precedent. The published BIT review rates BIT's end-to-end decoder `behind` against the best cascade. Narrowing the condition to "single model, no external LM" so that this paper alone is `ahead` uses a different setting boundary from both reviews, and the review does not justify it (rules.txt: apply one setting definition or justify a narrower boundary).
   Fix: set M06 to `standard`. Keep the end-to-end record in the standing sentence ("lowest reported single-model end-to-end WER at release"). Reword the M06 verdict line to: "Verdict: standard. The design has prior precedents [6], [5], and the label-matched lead over the [concurrent] BIT single model (0.86 points, one run each) is within the seed spread reported on these holdouts." If `ahead` is kept, state explicitly that the boundary differs from the MAS-BIT review and why, and that the comparator is concurrent. Update slots.json, extra.json verdicts, the table row and the LinkedIn text ("we rate the decoder ahead").

2. **major. Standing "new best" is set against a [concurrent] result, and the comparison is not training-data matched.**
   Text at fault: verdict.json `"at_publication": "new best"`, `"prior_best": "11.06% single model, BIT ... ([concurrent] ...)"`. Verdict: "was the lowest for one model with no external language model, 2.36 points under the [concurrent] BIT single model (11.06%)".
   Evidence: the qualifier itself is fair. BIT's 7.76% merges 10 (v1) or 29 (v3+) seed models through a separately fine-tuned GPT, which is an external LLM plus an ensemble, and BIT's own Table 2 separates ensembles from single entries "for fairness". Splitting single models from LLM-merged ensembles is a legitimate matched condition. Three problems remain. (i) The `prior_best` field holds a concurrent value; no prior end-to-end T15 value exists. (ii) The 2.36-point lead compares the pooled model (Card+Willett+Kunz labels, about 1.6 times the labels) with BIT fine-tuned on T15 labels only. On matched labels the lead is 0.86 points, one run each, within run spread. (iii) The paper does not say whether its competition score is public or private (the review's own first question), while 11.06% and 7.76% are public-leaderboard values.
   Fix: in `prior_best`, write "none prior on T15 end to end; [concurrent] BIT 11.06% single, 7.76% LLM-merged ensemble". In `basis`, add: "the 2.36-point lead uses about 1.6 times the labelled data; on matched labels the lead is 0.86 points, one run each; the competition subset is unstated". In the Verdict, write "lowest reported for one model with no external language model, against concurrent work only" and add "(subset unstated)" after 8.7%.

3. **minor. Wrong ensemble description for November 2025.**
   Text at fault: "above BIT's 29-seed ensemble merged by GPT-4 (7.76%), both posted in November 2025". notes.json: "29 encoders merged by a fine-tuned GPT-4; present in arXiv v1".
   Evidence: BIT v1 (21 Nov 2025) App. H: '25 entries use "ten cross-species, cross-task pretrained encoders" merged by "the finetuned GPT-3.5". The 29-encoder GPT-4 description first appears in v3 (28 Feb 2026). The value 7.76% is the same in v1 to v5.
   Fix: write "above BIT's LLM-merged seed ensemble (7.76%), both posted in November 2025". Fix the same wording in linkedin.txt and in the notes condition.

4. **minor. Wrong date for the 1.76% value.**
   Text at fault: "with any decoder, BIT's merged cascade (2025) at 1.76% [[2]]".
   Evidence: v1 and v2 report 2.21% for the '25 ensemble; 1.76% first appears in v3, posted 28 Feb 2026.
   Fix: change "(2025)" to "(2026)". Also correct extra.json `any_decoder.year`.

5. **minor. Wrong posting date for the same-group paper.**
   Text at fault: "the same authors posted joint Willett and Card training five days earlier [[7]]" and ref 7, "posted 2026-02-27". linkedin.txt: "five days earlier".
   Evidence: Crossref `posted` for 10.64898/2026.02.27.708564 is 2026-03-02, and the wiki source URL is biorxiv.org/content/early/2026/03/02/. The DOI date 2026.02.27 is the submission date. The paper was posted two days before the target (4 Mar 2026).
   Fix: change "five days earlier" to "two days earlier" (review and LinkedIn), and in ref 7 write "posted 2026-03-02".

6. **minor. Same-group prior not counted as a prior (M03 and M06 denominators).**
   Text at fault: Appendix M03, "pooled labels 0 of 9", with [[7]] listed as [concurrent]. M03 usual approach: "none pools labels across participants".
   Evidence: writer_lessons: "Count the same group's earlier papers as priors." [7] is the authors' own earlier paper and has a pooled Willett+Card design. It should enter both populations as a same-group prior: M03 pooled 1 of 10, M06 scratch-encoder design 7 of 10.
   Fix: in the Appendix, write "9 prior plus 1 same-group prior [[7]]; pooled labels 1 of 10 (same group)". Rewrite the M03 usual-approach sentence to match. Adjust slots.json n/matched.

7. **minor. Mislabelled chronology in the Appendix.**
   Text at fault: M03 Appendix, "Read in full: [[7]] (state of the art; same authors), [[12]], [[2]] (prior)".
   Evidence: [2] BIT is [concurrent] (21 Nov 2025, within six months of 4 Mar 2026).
   Fix: write "[[12]] (prior), [[2]] ([concurrent])".

8. **minor. Number attributed to the wrong source.**
   Text at fault: "earlier end-to-end decoders on these recordings stood at 24.69% [[4]]" (Verdict and M06).
   Evidence: Feng et al. [4] report "(WER) of 26.3% on the test dataset" (arxiv-2406.11568). 24.69% is Feng's '24 leaderboard entry as listed in BIT Table 1 (arxiv-2511.21740, line 462).
   Fix: cite as "24.69% on the '24 holdout [[4]] (leaderboard entry, listed in [[2]])", or use 26.3% with its test-split condition. Also state that 30.97% [5] is on Fiedler's own split.

9. **minor. linkedin.txt carries findings 1, 3 and 5, and has one more loose phrase.**
   Text at fault: "so we rate the decoder ahead at this accuracy"; "BIT's 29-seed ensemble merged by GPT-4 had already reached 7.76%"; "posted joint training five days earlier"; "Earlier end-to-end decoders on these recordings stood at 24.69% and 30.97%". Those two earlier decoders used T12 data, while the 8.7% is on T15.
   Fix: apply fixes 1, 3 and 5. Write "earlier end-to-end decoders on the '24 (T12) recordings stood at 24.69% and 30.97%".

Checked and correct: every Table 1 number (10.2, 8.7, 9.8, 8.9, 5.9, 5.2, 5.4, 8.6, 9.5); the quotes on p. 1 and p. 2; layer 3 vs layer 5 vs App. A.2; beam search (Fig. 1) vs greedy (Methods); 2 GB/50 ms vs 300 GB/750 ms; ablations without numbers; 11.06, 7.76, 4.06, 9.76, 6.67, 10,948, 712, 17.4 to 14.5 against sources; arithmetic 2.36, 0.94, 5.1, 1.46/2.84, 1.64, 1.14, 0.86, all marked <!--calc-->; MAS-BIT 3.606/3.892. All arXiv ids and DOIs match their titles, venues and years (arXiv API, Crossref). No banned or pipeline words appear before the Appendix or in the JSON. `short` is 196 characters with no slot codes. The section order is correct. The SOTA cells (M06, M07) state their condition. The phoneme-path, M03-gain, "unprecedented" and latency criticisms are sound and agree with the source.

Count: 9 findings (2 major, 7 minor).
