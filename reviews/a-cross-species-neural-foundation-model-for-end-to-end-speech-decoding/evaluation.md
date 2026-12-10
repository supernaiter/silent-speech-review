# Evaluation: A cross-species neural foundation model for end-to-end speech decoding

Evaluator: a language model separate from the writer
Date: 2026-12-10
Review evaluated: a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding.md (revision of 2026-12-10), with compact.md, claims.md, notes.json, slots.json, verdict.json, extra.json, refs.json, the plan, row and audits.
Sources checked: target arXiv 2511.21740 v5 (wiki text) and v1 (work-aux copy, sha256 404ef5a3…); Willett et al. 2024 (arXiv 2412.17227); Li et al. 2024 DCoND (arXiv 2411.10657); Feghhi et al. 2025 time-masked Transformer (arXiv 2507.02800 v2); Feghhi et al. 2026 LightBeam (arXiv 2603.14002); MAS-BIT (arXiv 2611.29457 v1, text in the MAS-BIT work-aux copy); BrainWhisperer (arXiv 2603.13321); POSSM (arXiv 2506.05320).
Gates rerun: check_review.py 0 FAIL, 1 WARN (13 papers read besides the target); verify_quotes.py 144 found, 0 missing, 20 unchecked.

Findings: 22 (high 3, medium 10, low 9).

## What holds (checked, no fix needed)

- First public 2025-11 (v1 dated 21 Nov 2025, different title "Decoding inner speech with an end-to-end brain-to-text neural interface"); reference [1] states both.
- Labels: time-masked Transformer (2025-07) [concurrent], LightBeam (2026-03) [concurrent], BrainWhisperer (2026-03) [concurrent], MAS-BIT (2026-11) [later]; DCoND (2024-11), Lessons (2024-12), Feng (2024-06), Benster (2024-03) and Card (2024) are prior. All correct.
- 8.00% is the lowest earlier single-model '24 holdout WER with 5-gram + OPT. Lessons gives 8.00% (Linderman, Sec. 2.3), about 8.09% (single DCoND RNN, Sec. 5.2), 8.89% and 9.16% (TeamCyber single models, Sec. 4.2) and a 9.7% baseline. DCoND's own paper gives 8.06% (Table 1) and 8.39 ± 0.22 over 5 seeds (App. Table 4). No lower earlier single-model value was found.
- Ensemble 5.10% against 5.77%: matched (10 seeds each, fine-tuned GPT-3.5 merger with phoneme input in both; target App. G/H, Lessons Sec. 5.2).
- End-to-end 15.67% against 24.69% (target Table 1); 37% relative is correct.
- MAS-BIT: 6.929% ('24 holdout), 3.606% ('25 public) and 3.892% ('25 private); one jointly trained model, greedy decoding, no WFST, n-gram or rescoring; encoders initialised from released BIT checkpoints (abstract; Sec. 3.1; Sec. 5.2). LightBeam's 5.01% ('24) is the seed mean of LLM error correction over 10 encoder seeds with an 8B model (Sec. 3.5, 4.2).
- '25 ensemble: v1 2.21% from ten models; v5 1.76% from 29 models with a fine-tuned GPT-4 merger (v1 Sec. 5.1 / App. H; v5 Table 2 / App. H).
- Table 4 arithmetic: pretraining 17.26−14.39 = 2.87 (T12) and 8.87−7.12 = 1.75 (T15); architecture 18.67−17.26 = 1.41 and 9.64−8.87 = 0.77; monkey effect 0.49 to 1.56 across the four cells. 21% relative (1.65/8.00) and 0.76 (8.00−7.24) are correct.
- Standing comes first, with numbers. Other rule checks pass:
  - `short` has no slot codes.
  - The body is 6,666 characters.
  - There is no pipeline vocabulary or internal tag name before the Appendix.
  - "single run" does not appear.
  - Every sentence with the reviewer's own arithmetic carries `<!--calc-->`.
  - `matched` is null for every slot without an audit.
  - The review text has no Japanese and no tool model names.

## Findings

### 1. High: the rule (b) margin collapses under the clean condition by the review's own spread yardstick
- Location: M03 section, sentence "On the same holdout, decoder and single model, 6.35% beats 8.00% … over twice the seed spread implied by the [concurrent] 0.22-point standard error"; Verdict sentence 2; slots M03 `ahead`.
- Evidence:
  - The spread used is the time-masked Transformer's SEM of 0.22 over 10 seeds (arXiv 2507.02800 Table 1 caption "mean ± SEM across seeds"), which implies a seed SD of about 0.70.
  - The review's own clean comparison is pretraining without the human speech data (Table 8a): 7.24% against 8.00%, a 0.76-point lead. On that yardstick it is about one SD, not "over twice".
  - The review gives 7.24% but never tests it against the spread it uses to award `ahead`.
  - Both sides are single draws, so the SD of their difference is about 0.98, and even the 1.65-point lead is only about 1.7 times it.
- Fix: use the prior, same-decoder spread instead: DCoND-L WER 8.39 ± 0.22 (SD, 5 seeds; arXiv 2411.10657 App. A.1, Table 4) [8]. On that yardstick both the 1.65-point and the 0.76-point leads clear the spread. Say this in the M03 section, and state that `ahead` rests on the clean 7.24% figure as well as on the published 6.35%.

### 2. High: the [later] reproduction of the cascade is missing from the standing and from M03
- Location: Verdict sentence 1 ("it is still the lowest single-model '24 figure"); M03 State of the art; verdict.json `standing.today`; `short` ("and still is").
- Evidence:
  - MAS-BIT reproduces the BIT cascade from the released BIT encoders with 5-gram + OPT-6.7B. It gets 7.877% on the '24 holdout at K = 100 (arXiv 2611.29457 Sec. 5.2; App. C; Table 15: "Reproduced cascade + OPT (Zhang et al., 2026) 100 7.877") and 5.969% / 6.026% on '25 public / private.
  - Its authors note that the phoneme-level encoders behind the published 6.35% "are not part of the public release, so the reproduced and published cascades are not expected to coincide" (App. C).
  - With the released artifacts, the lead over 8.00% is 0.12 points.
- Fix: keep "new best" at first public, since it rests on the paper's own submission. Add one sentence to M03 and a clause to `standing.basis`: the published 6.35% comes from unreleased encoders, and a [later] reproduction from the released checkpoints gives 7.877% [3]. Add a question for the authors asking them to release the phoneme-level checkpoints.

### 3. High: the label-matched PER gain is not exposure-matched
- Location: Verdict sentence 2 ("with the same labels it cuts validation PER by 2.87 and 1.75 points"); M03 "It belongs to pretraining …".
- Evidence:
  - Table 4 reports validation PER ("The metrics shown are the validation PER", App. C).
  - App. A.4: label-free pretraining can incorporate "all neural data from the datasets … including the evaluation (validation) and holdout datasets provided by the Brain-to-Text '24 and '25 benchmarks", and the validation recordings select the pretraining checkpoint.
  - BIT-All therefore saw the unlabeled validation recordings on which its PER is scored; BIT-TFS did not. The labels match; the exposure to the scored recordings does not.
  - The review raises this exposure only for the holdout WER, not for the ablation it uses to credit M03.
- Fix: state that the 2.87 / 1.75 PER gains include transductive exposure to the scored recordings, and that the only exposure-free evidence is Table 8a (7.24% / 4.36%). Add a question asking for the validation PER of BIT-All pretrained without the T12 / T15 recordings.

### 4. Medium: "the gain sits in pretraining" over-attributes on the review's own numbers
- Location: Verdict sentence 2; M03 "It belongs to pretraining".
- Evidence:
  - By the review's PER decomposition, the from-scratch Transformer already accounts for 1.41 of 4.28 points on T12 and 0.77 of 2.52 on T15, about a third in each case.
  - The authors themselves say the step from the RNN to BIT-TFS "reflects both architectural and training objective differences" (Sec. 5.1).
  - The holdout WER of BIT-TFS (Fig. 2A) is not given as a number, so how far the from-scratch Transformer alone gets against 8.00% is unknown.
- Fix: write "most of the gain (about two thirds of the PER improvement) sits in pretraining", credit the share of the architecture and time masking, and ask for the BIT-TFS holdout WER.

### 5. Medium: the 7.24% condition is mis-described, and the authors' reading of it goes unchallenged
- Location: M03 "without the participants' own recordings the cascade scores 7.24% (Table 8a)"; row `en.limitations`.
- Evidence:
  - App. P text: "we also repeated pretraining while excluding all human speech datasets". Table 8 caption: "excluding fine-tuning datasets".
  - The paper is internally inconsistent here, and the review's "participants' own recordings" matches neither wording.
  - The authors conclude that including or excluding these data "leads to no substantial difference in attempted speech decoding performance" (App. P). Yet T12 moves from 6.35% to 7.24%: 0.89 points, or 14% relative, more than half of the 1.65-point lead.
- Fix: quote the App. P wording, note the caption mismatch as a paper inconsistency, and add a bullet on "no substantial difference" under "Where the claims outrun the evidence".

### 6. Medium: the seed-spread arguments mix models and metrics
- Location: M03 seed-spread sentence; M12 "One run per cell leaves the 1.65-point lead intact but not the 0.49-point monkey gain at T15 (Table 4)".
- Evidence:
  - The 0.22 SEM is a WER spread on T12 for a causal Transformer [9]. M12 applies it to a PER difference on T15 validation for a different model.
  - A prior PER spread exists: DCoND-L PER 15.44 ± 0.46 (SD, 5 seeds, T12; arXiv 2411.10657 App. Table 4).
  - The [concurrent] POSSM reports PER with "All SDs<0.1%" over 3 seeds on the same T12 data (arXiv 2506.05320 Table 3).
  - With PER spreads ranging from below 0.1 to 0.46, the claim that one run per cell cannot support the 0.49-point gain is not established either way.
- Fix: use a PER spread for PER differences, naming [8] and POSSM (labelled [concurrent]). If the monkey-gain point is kept, phrase it as "within the 0.46-point PER seed SD reported for the same data [8]".

### 7. Medium: the M12 section does not earn its place as written
- Location: `### M12 Evaluation: hidden-label holdouts`; slots M12 `sota`.
- Evidence:
  - Rule 10 allows an M12 section only when the missing element undoes a named conclusion.
  - The conclusion it targets, the monkey contribution, is already argued in the Verdict and in the first bullet of "Where the claims outrun the evidence", and its spread argument is the one faulted in finding 6.
  - Its Usual approach line (21 of 145 studies name a sentence-disjoint test) is about overlap between training and test sentences, not about seeds, so neither bold line supports the section's point.
  - The State of the art cell ("10 seeds, mean ± SEM") is a protocol, not a result on the slot's own step.
- Fix: preferably, drop the section and keep M12 as a table row (standard, "one value per cell"), with the monkey-gain point in the claims bullet. Otherwise, rebuild the section around seeds, using a count of seed reporting among the Brain-to-Text decoders and a PER spread. Put "–" in the SOTA cell unless a result is given.

### 8. Medium: usual-approach counts for M06, M07 and M12 are all-years counts
- Location: M06, M07 and M12 Usual approach lines; table; Appendix.
- Evidence:
  - The reused audits (dated 2025-11-20 in the work folder, wiki commit 730b0b4) have no date cut.
  - The example studies listed for each count are 2026 works: M06 (arxiv-2604-16441, arxiv-2609.04455, arxiv-2609.33538), M07 (arxiv-2601.20447 … arxiv-2603.17109) and M12 (arxiv-2604.16370, arxiv-2607.18749, …).
  - M12's own `pattern_counts_by_period` puts 13 of the 21 sentence-disjoint matches in "2023 onward", with no cut at 2025-11.
  - The rules require the usual approach as it stood at the target's time.
- Fix: recount using only studies first public before 2025-11 (or before 2025-05), or state the cut and give the counts by period in the Appendix.

### 9. Medium: the M06 usual-approach count misreads a ledger tag and is circular
- Location: M06 Usual approach "a separate decode step after the encoder, 61 of 96 decoders with a recorded design"; table; Appendix M06.
- Evidence:
  - The counted value is `ProcessingStep.step_role=decode`, which marks any decoding step. It does not distinguish a cascade from an end-to-end decoder.
  - The topic's inclusion rule already requires conversion "to words with an n-gram or neural language model", so every included study is a cascade by construction.
  - The Appendix gives 97 matches but 96 in the denominator, without stating the one unclassified study.
- Fix: use the design count the review already has at the target's time: of the 5 earlier Brain-to-Text decoders, 4 decode through 5-gram + OPT and 1 is end to end [6]. Keep the wider count only in the Appendix, labelled correctly, with the unclassified study stated.

### 10. Medium: two M06 comparator values carry the wrong citation
- Location: M06 "the baseline RNN [5] at 9.76%, the DCoND single RNN [8] at about 8.09%".
- Evidence:
  - 9.76% comes from the target's Table 1 row "RNN (Baseline) 9.76%" (notes entry r24d quotes the target, not [5]). The Nature paper [5] predates the '24 holdout scores; Lessons gives the baseline as 9.7% (Sec. 1).
  - [8] reports 8.06% (Table 1) and 8.39 ± 0.22 over 5 seeds (App. Table 4). "About 8.09%" is the Lessons figure ([2] Sec. 5.2).
- Fix: write "the benchmark baseline at 9.76% (Table 1 of [1]; 9.7% in [2])" and "the single DCoND RNN at 8.06% [8] (about 8.09% in [2])".

### 11. Medium: priors and concurrent work the target itself cites are not named, and the narrow boundary is not justified
- Location: Verdict "none of the 5 earlier benchmark decoders pretrains beyond the benchmark participant (Appendix)"; M03 Usual approach; Appendix M03.
- Evidence:
  - The target's Sec. 2 cites large-scale cross-subject pretraining on spiking data (Azabou et al. 2023, 2024; Ye et al. 2023, 2025). It also states "POSSM (Ryoo et al., 2025) has demonstrated cross-species transfer from monkey to human imagined handwriting".
  - POSSM (arXiv 2506.05320, June 2025, in the wiki as arxiv-2506.05320) is [concurrent]. It reports "the first successful cross-species transfer … from NHP motor cortex to human clinical data" (Sec. 5). It decodes T12 attempted speech after spike-reconstruction pretraining on the same participant's data (Sec. 3.3).
  - POSSM is also in this review's own seed list, where the M06 and M07 recall runs missed it.
  - The rules ask for precedents from any signal, or an explicit justification of a narrower boundary. The review limits the population to benchmark decoders without saying why.
- Fix: add one sentence to M03. It should say that cross-subject and cross-species pretraining of intracortical encoders precedes the paper in motor decoding (the works cited in Sec. 2 of [1]), and that POSSM [concurrent] transfers monkey pretraining to human handwriting. It should also say that this paper is the first to apply such pretraining to sentence-level speech decoding on the benchmark (Appendix). Name the narrower boundary in the Appendix.

### 12. Medium: the M03 audit does not support its "confirmed" 5 of 5
- Location: slots M03 `matched_tier: "confirmed (unique studies)"`; Appendix "5 of 5 (confirmed …)"; M03 audit.
- Evidence:
  - The M03 audit has no `tally` key, because audit_tally.py was not run with --write. Rerun without writing, it reports `"confirmed_unique": 0`.
  - The 41 candidates carry no include or exclude decisions.
  - Two of the five population members (doi-10.1038-s41586-023-06377-x, arxiv-2406.11568) are not among the candidates.
  - Only [2] and [6] have `read_fulltext` with role `prior`; the design of [5], [7] and [8] rests on [2]'s descriptions.
  - Card 2024 [10] trains on T15 only and its T15 data define the '25 benchmark, yet it is outside the population with no stated decision.
- Fix: record a decision for every candidate, add the population pids, run audit_tally.py --write, and label the tier as what the audit supports. State the decision on Card 2024.

### 13. Medium: published JSON contradicts the review's state of the art and mislabels chronology
- Location: extra.json and `<slug>.json` `component_review.topics.*.state_of_the_art`; notes.json s06.
- Evidence:
  - M06 and M07 list Card 2024, "online WER, 125,000-word vocabulary", 2.5%, `timing: "later"`.
  - M12 lists Willett 2023, 23.8%, `timing: "later"`.
  - Both works are prior to 2025-11, neither is on the review's task, and the review's cells name MAS-BIT [3], LightBeam [4] and [9] instead.
  - notes.json s06 gives the [concurrent] time-masked Transformer `role: "prior"`.
- Fix: set the JSON state of the art to the values the review states (or "–"), correct the timing labels, and give s06 a non-prior role.

### 14. Low: the authors' own comparator is not credited
- Location: M03 section; Verdict sentence 1.
- Evidence:
  - v1 and v5 both say "BIT Cascaded achieves a SOTA WER of 6.35% for non-ensembled models, surpassing the previous best of 7.98% (Feghhi et al., 2025)" (Sec. 5.1; Table 1 row "Feghhi et al. (2025) 7.98%"). They compare the ensemble with "the prior 5.68%".
  - The review uses 8.00% [2] and 8.18 ± 0.22% [9] without saying that the authors' comparator is a [concurrent] work.
  - The row's evidence[1] repeats "previous best 7.98%" as a metric.
- Fix: add one clause: "the authors compare with the [concurrent] 7.98% [9]; the best prior single model is 8.00% [2]".

### 15. Low: the '25 ensemble version change omits the merger change
- Location: M07 "the '25 ensemble was 2.21% from ten models at first public and 1.76% from 29 later, two systems under one name".
- Evidence:
  - v1 App. G: candidates go "to the fine-tuned GPT-3.5"; v1 App. H ('25): ten models.
  - v5 App. H: "We fine-tune GPT-4 to merge the phoneme and sentence outputs from these 29 models."
  - verdict.json states the GPT-4 merger; the review text does not.
- Fix: write "2.21% from ten models merged by fine-tuned GPT-3.5 at first public, 1.76% from 29 models merged by fine-tuned GPT-4 in the final version".

### 16. Low: Verdict labels and conditions
- Location: Verdict sentence 1.
- Evidence:
  - [3] carries [later] inline, but [4] lacks [concurrent].
  - "its own 1.76%" names neither its holdout ('25 public) nor its version (29 models, final version; 2.21% at first public).
  - The M06 Verdict sentence measures the decoder against its own cascade (6.35%), not against the prior yardstick that decides `behind` (8.00% [2]).
- Fix: add "[concurrent]" after [4] and "('25 public, final version)" after 1.76%. Name 8.00% [2] as the yardstick in the M06 Verdict sentence.

### 17. Low: authors' own caveats presented as the review's findings
- Location: "Where the claims outrun the evidence", bullets 1 and 4.
- Evidence:
  - The latency (0.95 s against 0.24 s) and the bidirectional encoder are limitations the authors state themselves (Sec. 6: "inefficient for real-time BCIs"; "rendering it unsuitable for online decoding").
  - The tie in Table 9 is also the authors' own finding (App. P: "we find no substantial performance difference between SL and SSL pretraining").
  - That finding contradicts their Sec. 5.1 claim that "cross-subject, label-free SSL pretraining yields larger transfer gains than same-subject, cross-task supervised pretraining". The review does not name this as an internal inconsistency.
- Fix: credit both points to the authors ("the authors note …") and state the inconsistency between Sec. 5.1 and App. P explicitly. Move the latency bullet out of "claims outrun" unless a claim it undercuts is named, for example the Broader-impact sentence "easier to optimize and deploy in real-time applications" (Sec. 6).

### 18. Low: Appendix M03 mixes units
- Location: Appendix M03 "14 pattern match (unique studies) plus 21 entries matched in the main text only".
- Evidence: the 21 is the audit's `fulltext_only_folders`, a count of folders rather than unique studies. The rest of the Appendix uses unique studies.
- Fix: give the unique-study count, or label the 21 as entries that include versions.

### 19. Low: "Read in full" lists disagree with the state-of-the-art lines
- Location: Appendix M06 ("[10] (online state of the art)") and M12 ("[5] (online state of the art)").
- Evidence: the M06 State of the art line cites MAS-BIT [3], and the M12 cell cites [9]. [3] carries the "today" claims in the Verdict but is not listed as read under any topic.
- Fix: list [3] as read (role state of the art) under M06 and M03, and drop the "online state of the art" labels that the text no longer uses.

### 20. Low: banned or process vocabulary in published JSON and plan keys
- Location and evidence:
  - `<slug>.plan.json`: the keys "inherited" and "fulltext_pattern", and the field "changes_from_first_plan", which holds process notes ("instead of the cross-subject pooled-training table", "M05 kept unchanged without a topic table").
  - extra.json and `<slug>.json`: the keys "fulltext_only_folders".
  - `<slug>.json` and the row: `review_basis: "full_text"`, `evidence[].evidence_kind: "full_text"` and `evidence[7].section_or_location: "Full text"`.
  - The M12 inclusion rule in the plan names an internal topic ("Same population as neural-text-output-unit").
- Fix: rename or drop these where the schema allows (for example "unchanged" for "inherited", and "main text only" for the folder count). Remove "changes_from_first_plan" from anything published, and replace "Full text" locations with section names.

### 21. Low: M07 population label overstates what was counted
- Location: M07 Usual approach "152 of 1,162 language-model studies".
- Evidence: the 1,162 are matches for "vocabular|language model|lexicon" across the whole collection and all years, including lip-reading and acoustic work. They are not all language-model studies.
- Fix: write "152 of 1,162 studies that mention a vocabulary, language model or lexicon (Appendix)", and apply the date cut from finding 8.

### 22. Low: the M06 SOTA reasoning reads more into a later work than it shows
- Location: M06 "MAS-BIT later beats the cascade on '25 public [3], so the shortfall is this decoder's, not end-to-end decoding's."
- Evidence:
  - MAS-BIT still trails the published cascade on '24 (6.929% against 6.35%), and it adapts the encoder.
  - A cascade on its adapted encoder gives 7.295% ('24) and 4.696% ('25 public) (Sec. 5.2; Table 15).
  - Its authors attribute the gain to "encoder adaptation and multi-agent decoding".
- Fix: write "a [later] end-to-end decoder on an adapted version of this encoder passes the cascade on '25 public and comes within 0.58 points on '24 [3]".

## Required fixes in order of impact
1. Findings 1, 2 and 3: rebuild the M03 `ahead` argument on the exposure-free 7.24% figure with the prior same-decoder spread [8], and add the [later] reproduction (7.877% from released checkpoints) to the standing and to M03.
2. Findings 4 and 5: scope the attribution (about two thirds to pretraining), describe the 7.24% condition in the paper's words, and flag "no substantial difference".
3. Findings 8, 9 and 12: recount the usual approach at the target's time, replace the tag-based M06 count with the Brain-to-Text design count, and make the M03 audit support its tier.
4. Findings 6 and 7: fix the spread metric, then drop or rebuild the M12 section.
5. Findings 10, 11 and 13: correct the comparator citations, name the cited cross-species and cross-subject pretraining work (POSSM [concurrent]), and align the JSON state of the art and labels.
6. Findings 14 to 22: wording, labels, Appendix units and JSON vocabulary.

## Scores
- Procedure: 6/10. Dates, labels, matched comparators and arithmetic are sound. The audits are stale, untallied or count all years, and the [later] reproduction, which bears directly on the standing, was missed.
- Final text: 7/10. The standing and positions are clear; the `ahead` margin and the attribution to pretraining need the exposure and reproduction caveats.
