# Evaluator: a language model separate from the writer

Review: a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition (target arXiv:2403.05583 v1, first public 2024-03-02; v1 is the only arXiv version, so the wiki text is the right version). Date: 2026-12-07.
Sources checked: target `source/text.txt` (Abstract, Sec. 2, 4.5, 4.6, 5, 6, 7, Tables 3, 4, 6, 7, App. A.3 and A.4); arxiv-2412.17227 (Abstract, Sec. 1, 3, 5, 6); arxiv-2603.14002 (Sec. 3.5, 4.3); isca-lee26r_interspeech (Sec. 3, 4.1); arxiv-2302.10915 (Abstract, Sec. 4, plus the v1 abstract on arXiv); arxiv-2104.05418 (Sec. 1); arxiv-2203.07996 (Sec. 3); the four audit files; slots, verdict, extra and bib files; Crossref and DataCite for every DOI; arXiv metadata for the acoustic-ASR counterexamples. Gate rerun: check_review.py 0 FAIL, 1 WARN (16 papers read besides the target, budget 8).

Counts: 3 high, 9 medium, 7 low (19 findings).

Body length is 6,992 of 7,000 characters. Each fix below either replaces text of about the same length or names a cut that pays for it (F14 and F17 free about 160 characters).

---

## F1. High. M07 "ahead" ignores prior LLM correction of N-best lists in acoustic ASR, and the narrower setting is not justified
**Location:** Verdict, sentence 3; M07 section ("No earlier study merges ... (0 of 1,260, Appendix)", "Verdict: ahead"); slots.json M07 (`verdict`, `note`); verdict.json `short` and `position`; extra.json `verdicts.M07`; Appendix M07 paragraph.
**Evidence:**
- Prior, before 2023-09. Ma, Qian, Manakul, Gales, Knill, "Can Generative Large Language Models Perform ASR Error Correction?", arXiv:2307.04172 (v1 2023-07-09). Abstract: "we investigate using ChatGPT, a generative LLM, for ASR error correction. Based on the ASR N-best output, we propose both unconstrained and constrained, where a member of the N-best list is selected, approaches." LISA's prompt ("Choose the transcription that is most accurate", Sec. 4.5) and its "Direct top 10 beams" row (Table 4) use this design.
- Prior. Ma, Gales, Knill, Qian, "N-best T5", arXiv:2303.00456 (2023-03, Interspeech 2023): a pretrained LM rewrites the transcript from an N-best list. Leng et al., "FastCorrect 2", arXiv:2109.14420 (2021-09, Findings of EMNLP 2021): correction from multiple ASR candidates.
- [concurrent], 2023-09 to 2024-09. HyPoradise / GER, Chen et al., arXiv:2309.15701 (2023-09-27, NeurIPS 2023). Yang et al., arXiv:2309.15649 (2023-09-27, ASRU 2023). Whispering LLaMA, Radhakrishnan et al., arXiv:2310.06434 (2023-10, EMNLP 2023).
- The writer's own audit (`dated_counts_<slug>.neural_or_large_lm_rescoring_of_one_decoder_hypotheses.outside_setting`) records that arxiv-2402.05457 "describes it as established". The Appendix even lists that acoustic paper among the population's [concurrent] hits, which contradicts the population's own exclusion of acoustic-only decoders.
- rules.txt: "published reviews count precedents from any signal when deciding novelty — follow that, or justify a narrower boundary explicitly." Published reviews name out-of-population precedents that bound a novelty claim. For example, the M06 generative-text-decoder-vsr topic names SALMONN as an audio-only speech LLM. The review gives no reason why acoustic precedents do not count. The target itself says it draws on the ASR literature: "we look to the machine learning ASR literature for inspiration" (Sec. 2).
- After these precedents, only one element is new: the hypotheses come from ten differently seeded decoders rather than one beam. Combining several decoders is itself prior. The review's own count is 4 prior ROVER or vote combinations ([12], arxiv-2308.06533 on sEMG), and Willett et al. [11] already rescored with OPT.
**Fix:** Set M07 to standard. Replace the M07 verdict paragraph's first sentence with: "LLM selection over an N-best list was in use for acoustic ASR before the target (Ma et al., arXiv:2307.04172, 2023-07); new is drawing the hypotheses from ten seeds, whose gain over ROVER is untested (Table 4)." Name Ma et al. 2023 as a prior read outside the population in the Appendix, and move arxiv-2402.05457 out of the population's [concurrent] list into an "outside the population" clause. Update the Verdict sentence, verdict.short (for example "LLM merge of ten seeds (M07) applies acoustic N-best correction to silent EMG; standard, as are crossCon and LibriSpeech training. Headline 12.2% is a selected ensemble."), slots.json M07, and extra.json. The fix is roughly length-neutral if "the gain repeats on intracortical data" (see F2) is dropped from the Verdict.

## F2. High. The "repetition" behind M07 "ahead" does not isolate the merge
**Location:** Verdict ("the gain repeats on intracortical data"); M07 section ("The gain repeats on intracortical data (8.9% against a 9.8% leaderboard top, Sec. 5)").
**Evidence:**
- The 9.8% is the organisers' single-model baseline (RNN, 5-gram and OPT). The [later] report [4] gives it as "The baseline algorithm achieved a 9.7% word error rate" (Sec. 1). LISA "was the first submission to beat the PyTorch RNN baseline performance" (Sec. 3). So 8.9% against 9.8% compares a ten-model ensemble with a fine-tuned LLM against one model. It does not separate the ensemble from the LLM.
- The same section of [4] gives the only ablation on intracortical data: seeds averaged "14.6%" and "LISA without finetuning improved this to 13.7% for 10 models x top1 beams" (test partition). That is a 0.9-point gain (6% relative, inference). The 8.9% after fine-tuning is on a different partition (competition). In the target, the 10.4% validation figure is "train / evaluation on same samples" (Sec. 6).
- On Gaddy, 13.1% against 18.0% is one validation run per row (Table 4). The only test repetition is the three overlapping ensembles of Table 6 (13.2%, 12.7% and 12.8% without fine-tuning). Neither has a ROVER or vote baseline, which the review itself concedes ("No ROVER or vote baseline isolates the LLM's share (Table 4)").
- rules.txt: "'ahead' needs repetition ... A single-participant study needs another form of repetition to be judged — state which." The review names the second dataset but not an ablation repeated on it.
**Fix:** Replace "The gain repeats on intracortical data (8.9% against a 9.8% leaderboard top, Sec. 5)." with "On Brain-to-Text '24 the unfine-tuned merge moved 14.6% to 13.7%; the 8.9% adds a fine-tuned LLM against a one-model 9.8% baseline [4] (Sec. 3)." (about +40 characters, paid by F14). This also supports the standard verdict in F1.

## F3. High. "The top three Brain-to-Text '24 entries adopted it" counts the target's own entry
**Location:** Verdict, sentence 3; M07 section ("The [later] competition report finds the merge used 'by all 3 top entrants'"); slots.json M07 `note` ("adopted by the 3 top Brain-to-Text 24 entries"); verdict.short ("was adopted on Brain-to-Text '24").
**Evidence:** [4] Sec. 3 is headed "LISA: 3rd Place Entry". LISA is the target's method, submitted by the same group, so only two other top entries took it up. The quote itself is exact ("an approach used by all 3 top entrants", Abstract). The report also says the idea "quickly inspired other entries" (Sec. 6).
**Fix:** Verdict: "...and two other top-3 Brain-to-Text '24 entries took it up beside the authors' own 3rd-place entry [later] [4]." M07 section: "...used 'by all 3 top entrants', LISA itself 3rd [4]." Change slots `note` the same way.

## F4. Medium. "All results come from one speaker" is wrong and cites the wrong source
**Location:** Verdict, last sentence.
**Evidence:** The Brain-to-Text result comes from a second person, "an individual with late-stage Amyotrophic Lateral Sclerosis (ALS)" (Sec. 5). The review relies on that result as a second dataset, so the sentence contradicts the review. The citation [6] (GETS, [later]) is used for a property of the target's own corpus, which the target states itself ("for a single speaker", Sec. 7).
**Fix:** "Each corpus has one participant (Gaddy one speaker, Sec. 7; Brain-to-Text one ALS participant, Sec. 5)." This is about the same length. Drop [6] from this sentence.

## F5. Medium. "No LISA test number carries a spread" conflicts with Table 6, which the review cites
**Location:** Verdict, last clause; M12 section.
**Evidence:** Table 6 gives test WER for three LISA ensembles: 13.2%, 12.7% and 12.8% without fine-tuning, and 12.2%, 9.1% and 8.0% with it. The review uses these values itself. What is actually missing is a spread over independent ensembles, because the three share members: (a) and (c) share the same 10 models, and (b) re-uses most of them (Sec. 6).
**Fix:** "...and the three LISA test values (8.0% to 12.2%, Table 6) come from ensembles that share members." Merge this with the earlier "worst of three" clause to stay length-neutral.

## F6. Medium. The authors' own caveats are presented as the reviewer's findings
**Location:** Verdict ("The headline 12.2% comes from the ensemble chosen ... worst of three on test"); "Where the claims outrun the evidence", bullets 2 and 3.
**Evidence:** The authors state these limits themselves:
- On selection, Sec. 6: "the benefit from fine-tuning on GPT-3.5-turbo generalized poorly on silent EMG data" and "Since the fine-tuned model on (a) had the lowest WER on the witheld validation utterances, we selected that model for final test set evaluation per our selection criteria".
- On transfer between ensembles, App. A.3: "they do not generalize well from ensemble-to-ensemble".
- On Brain-to-Text, Sec. 6: "10.4% WER on validation after fine-tuning (train / evaluation on same samples)".
rules.txt: "Credit claims, caveats and recommendations the authors make themselves (with section locations) ... don't present authors' caveats as your findings."
**Fix:** In the Verdict add "as the authors report (Sec. 6)". Bullets 2 and 3 become "As the authors note, ..." (+20 characters each). Keep the reviewer's own point: the abstract still advertises the selected 12.2% without that caveat.

## F7. Medium. M02 and M03 "standard" cite precedent, not the verdict rule
**Location:** Verdict, sentence 2 ("are standard: lip reading used both years earlier"); M02 and M03 verdict lines.
**Evidence:** The review's own usual approach says the field does not do either. The counts are 1,259 of 1,260 for M02 and 1,255 of 1,260 for M03, as complements of the pattern hits. One or five precedents rule out "ahead". They do not make the design the usual approach. Under SKILL.md, "standard" needs "matches the usual approach" or "the difference is not supported well enough to call". The second basis exists but is not stated:
- M02: "Without inclusion of the LibriSpeech dataset, crossCon provides no benefit over the EMG + Audio model (Figure 4)" (Sec. 5). The ablation uses validation means of five seeds only, one speaker, and no test ablation.
- M03: 27.6% to 25.5% on validation only.
**Fix:** Verdict: "...are standard: the gains rest on one speaker's validation data, and lip reading had both before [2], [3]." M02 line: "Verdict: standard (gain unsupported on test and absent without LibriSpeech)." This is about the same length.

## F8. Medium. Counts in the components table count non-matches, and the M07 usual approach is not the modal design
**Location:** slots.json M02 `matched` 1259, M03 1255 and M12 48, all tier "pattern match"; rendered table cells "pattern match 1,259", "pattern match 1,255" and "pattern match 48"; M07 cell "n-gram beam search, among 1,260 prior (pattern match 124)".
**Evidence:**
- The M02, M03 and M12 numbers are complements of pattern hits. Most of them have no hit at all: 1,247, 1,249 and 40 are "unclassified by reading" in the audits. The writer brief (2026-11-25) says: "A count in the table must be a design count ... For a slot with no audit of its own, set matched to null", and rules.txt says "mention/pattern counts labelled as such (or matched=null)".
- M12: "Closed or unstated vocabulary ... 48" asserts a design for 40 studies whose text was never classified.
- M07: 124 is a mention count. The rendered table drops "mention count". Also, 339 of 1,260 name any language model, so n-gram decoding (124) is not the most common design in that denominator.
**Fix:** M02, M03, M12: report the design count of the departure instead, "1 of 1,260", "5 of 1,260" and "3 of 51 name open vocabulary (pattern match)", or set `matched` to null. M07: field "n-gram or WFST named in 124 of 1,260 prior (mention count)", with the tier text "mention count". Body text: change "1,259 of 1,260 prior text decoders show no contrastive alignment" to "1 of 1,260 prior text decoders shows contrastive audio alignment" (shorter).

## F9. Medium. The M12 open-vocabulary test is inherited from the Gaddy benchmark, and the 3 of 51 framing hides this
**Location:** M12 section ("Usual approach: 3 of 51 ... name an open-vocabulary test"); Appendix M12.
**Evidence:** The audit's `benchmark_lineage` says "Gaddy & Klein 2020 open-vocabulary corpus (one speaker) and Gaddy 2022 thesis (28.8% silent text WER)". Gaddy & Klein 2021 (doi-10.18653-v1-2021.acl-short.23) was read as an open-vocabulary prior for the published table, but the setting boundary leaves this lineage out ("synthesis-only studies scored by ASR (the Gaddy & Klein lineage) are outside the population"). So the target inherits its test vocabulary from its baseline lineage. It did not choose it against the field.
The question was whether a count is meaningful when 40 of 51 are unclassified. It is meaningful only as "named in the text" (a lower bound on open-vocabulary tests, upper bound on nothing). It is not evidence that 48 use closed vocabularies.
**Fix:** "**Usual approach:** the open-vocabulary test is inherited from the Gaddy benchmark [7]; outside that lineage 3 of 51 prior sEMG text decoders name one (pattern match; 40 without a hit)." This is about +40 characters, paid by F14.

## F10. Medium. The "first below 15%" quote is not exact, and the counterexample omits its conditions
**Location:** Verdict, sentence 5.
**Evidence:**
- The target's exact words (Abstract) are: "this work represents the first instance where noninvasive silent speech recognition on an open vocabulary has cleared the threshold of 15% WER". The review's "First below 15% WER" is presented as a quote but is not one. rules.txt says "quote claims in full".
- The counterexample [5] (12.8%, v1 2023-02-17, prior; the v1 abstract holds the same figure) is TED-LRS3, speaker-independent, video of voiced speech, with an RNN-T model trained on 100k hours of non-public YouTube video (Sec. 4). The target's result is one speaker's silent EMG trained on Gaddy plus LibriSpeech. The two are not like-for-like as performance. The valid point is about scope: the target counts lip reading among silent-speech interfaces (Sec. 2).
- The review quotes only half of the authors' Sec. 2 ranking. The full sentence qualifies it: "Lip reading currently shows the best performance in open vocabulary settings when trained extensively, although its accuracy decreases with reduced training data, underperforming EMG trained on fewer hours of data".
**Fix:** "The claim of 'the first instance ... cleared the threshold of 15% WER' (Abstract) holds only for silent articulation: voiced-speech lip reading, which the authors count as silent speech (Sec. 2), reached 12.8% on LRS3, speaker-independent, with 100k h of training video [5]." About +60 characters, paid by F14 and F17.

## F11. Medium. State-of-the-art lines are the target itself, use a different metric, or come from another setting
**Location:** M02, M03, M07 and M12 "State of the art" lines; slots.json `sota` for the same slots.
**Evidence:**
- M02. One side is the target itself (22.2%). The other is GETS 11.89%, which is Whisper-medium WER on synthesized speech guided by MONA LISA text (isca-lee26r Sec. 5.1). That is a different metric, and the review half-concedes this.
- M03. 8.93% is MONA LISA, the target's own system, as re-reported by GETS ("We employ the pre-trained MONA-LISA ... MONA-LISA obtains a WER of 8.93%"). The figure is not in v1 (v1 gives 9.2%, App. A.3), and GETS states no test condition for it. This is the known "target itself as SOTA" defect.
- M12. LightBeam is an intracortical Brain-to-Text result, not an sEMG one.
- M07. LightBeam's 5.01% against LISA's 8.9% omits the conditions: a noncausal Transformer encoder, a fine-tuned Llama 3.1 8B, mean of 10 seeds (Sec. 4.3). So the gap is not specific to the merge. [4] also reports a 5.8% top entrant in 2024.
**Fix:**
- M03: "State of the art: no later sEMG decoder in the audit adds audio-only data; the best Gaddy silent figure is the target's own system, 8.93% as re-reported [later] [6]."
- M07: add "(noncausal Transformer, fine-tuned Llama 3.1 8B)".
- M12: label it as "protocol, intracortical".

## F12. Medium. The absence and novelty claims lack the recall sample, and date-unresolved hits are left undecided
**Location:** M02 ("none of 51 prior sEMG decoders matches (Appendix)"); M07 ("0 of 1,260, Appendix"); Appendix.
**Evidence:**
- `recall_sample` is empty in the M02, M03 and M07 audits, and M02 has `fulltext_pattern` null.
- M07's known-item recall is 0.5: it missed arxiv-2509.04507, an LLM correction paper.
- 276 date-unresolved studies are outside every "of 1,260" count. M02 records 8 date-unresolved hits with no decision.
- rules.txt: "Absence/novelty claims need read priors plus the full-text step in its usual form (fulltext_pattern, recall sample)."
- The population totals add up: 1,260 + 80 + 630 + 276 + 1 = 2,247, and the sEMG subset is 51 + 3 + 27 + 6 = 87.
**Fix:** Run the recall sample for the M07 combination regex and the M02 regex. Decide the date-unresolved hits. Report both in the Appendix, for example "date unresolved: 8 hits, n with the design". If F1 is applied, the M07 absence claim is withdrawn anyway.

## F13. Medium. The M03 "5 of 1,260" undercounts, because the regex misses "pretrained on <corpus>" wording
**Location:** M03 Usual approach; Appendix M03.
**Evidence:**
- The M03 pattern requires the corpus name before "train": `(...LibriSpeech|Libri-?Light...)[^|]{0,140}(train|pre-?train|joint)`.
- Pan et al. 2022 (arxiv-2203.07996, ACL 2022, prior, AVSR) uses "wav2vec 2.0 ... pre-trained on Libri-Light" as its audio front-end (Sec. 3). It has no M03 decision.
- The audit includes u-HuBERT (2207.07036) and VATLM (2211.11275) for untranscribed audio-only pretraining. By that standard Pan et al. qualifies, unless the "transcribed" boundary is applied to all three alike.
- On sEMG, no prior sEMG text decoder in the wiki was found using an audio-only corpus. Gaddy & Klein 2021 use a LibriSpeech-trained ASR only to score output. So "0 of 51" and the standard verdict stand.
**Fix:** Write "at least 5 of 1,260 (pattern match)". Either add Pan et al. 2022 or state in the inclusion rule that self-supervised audio pretraining is excluded, and then drop 2207.07036 and 2211.11275 consistently.

## F14. Low. A bullet under "Where the claims outrun the evidence" is not an overreach and repeats M12
**Location:** "Where the claims outrun the evidence", bullet 1 ("The 15% threshold (Abstract) is met without fine-tuning (13.2%, Table 6).").
**Evidence:** The bullet supports the abstract claim rather than showing it overreaches. M12 already says "Fine-tuning gains 1.0 test point (13.2% to 12.2%)".
**Fix:** Delete the bullet (about −75 characters), or replace it with "The fine-tuned LLM credited for the record adds 1.0 test point (13.2% to 12.2%, Table 6)" and delete the M12 sentence.

## F15. Low. A quote drops "most" and turns a tendency into a universal
**Location:** M07 section: "Beams of one model differ 'by only one word' (Sec. 5)".
**Evidence:** The source reads "with most beams differing by only one word" (Sec. 5).
**Fix:** "Most beams of one model differ 'by only one word' (Sec. 5)."

## F16. Low. In M02, "frame-level form" is not new, and Chung et al. 2020 is left out of the count
**Location:** M02 section: "New is the frame-level form on EMG".
**Evidence:** Ma et al. [2] already define a temporally local audio-visual contrastive objective: "a spatially-global/temporally-local subspace" (Sec. 1). The audit names Chung et al. 2020, a contrastive audio-visual synchronisation loss for word lip reading, as a prior by citation, but the "1 of 1,260" count omits it.
**Fix:** "New is its use on EMG with paired audio." Appendix: "1 in the ledger, plus Chung et al. (2020) named by citation".

## F17. Low. References miss DOIs and published venues
**Location:** References and .bib entries [5], [10], [12], [13] and [2].
**Evidence:** All six existing DOIs resolve to the right records: 10.48550/arXiv.2403.05583 on DataCite; 10.1109/CVPR.2017.367, 10.21437/Interspeech.2026-1938, 10.1038/s42256-023-00714-5, 10.1109/CVPR52688.2022.00510 and 10.1038/s41586-023-06377-x on Crossref, with titles, authors and pages matching. Missing, all confirmed on Crossref:
- [10] Sankar et al., Interspeech 2023: 10.21437/Interspeech.2023-1669, pp. 4978–4982.
- [12] Guo et al. is ICASSP 2023, not an arXiv preprint: 10.1109/ICASSP49357.2023.10097011.
- [13] LightBeam is Interspeech 2026: 10.21437/Interspeech.2026-2947.
- [5] Chang et al. was published at ICASSP 2024 as "Conformer is All You Need for Visual Speech Recognition": 10.1109/ICASSP48485.2024.10446532. Keep the arXiv v1 date (2023-02) for chronology.
- [2] Ma et al. 2021 appeared at NeurIPS 2021 (no DOI).
**Fix:** Add the DOIs and venues in refs.json and rerun build_refs.py. References are outside the body count.

## F18. Low. The question about the API model is partly answered by the paper
**Location:** Questions for the authors, item 3.
**Evidence:** Sec. 4.5 names "gpt-3.5-turbo-16k-0613" and "gpt-4-0125-preview", and Sec. 6 says the fine-tuning was on GPT-3.5-turbo. What is missing is the snapshot used as the fine-tuning base and the decoding temperature.
**Fix:** "Which GPT-3.5 snapshot was fine-tuned for Table 3, and at what temperature?"

## F19. Low. JSON wording and read-list inconsistencies
**Location:** extra.json and <slug>.json `usual_approach.note` ("unclassified by reading"); audit fields `usual_approach_at_target_time_<slug>` and `tally_<slug>` (same phrase); extra.json `verification_status.reading` ("Tables 1-6"); extra.json `papers_read_fulltext`.
**Evidence:**
- "by reading" is process wording in published JSON.
- The review cites Table 7 (rho 0.22), but `reading` lists Tables 1–6.
- `papers_read_fulltext` lists 10 papers and omits arxiv-2110.07603, which is in the M07 `read_prior` and cited as [9]. The gate counts 16 papers read besides the target, against a budget of 8.
- No Japanese characters or tool model names were found in any md, JSON, bib, claims or compact file. The GPT and Llama names refer to systems in the papers.
**Fix:** Change "unclassified by reading" to "without a pattern hit". Change "Tables 1-6" to "Tables 1-7". Add arxiv-2110.07603 to `papers_read_fulltext`. Answer the budget WARN in the hand-off.

---

## Checked and correct (no change)
- 12.2% chosen on validation; test values 8.0%, 9.1% and 12.2%; validation 7.3% and 7.6% (Table 6, Sec. 6).
- 9.2% after the 270-example LibriSpeech fine-tune; 15.0% and 21.1% transfer (App. A.3).
- 13.1% against 18.0% validation (Table 4); rho 0.22, p 0.56 (Table 7).
- 30.4%, 27.6%, 25.5% and 23.3% as five-seed validation means (Sec. 5); MONA 22.2% against 28.8% (Table 3); 8.9% against 9.8% (Abstract, Sec. 5).
- Exact quotes: "Without inclusion of the LibriSpeech dataset, crossCon provides no benefit" (truncated at a clause boundary, Sec. 5); "the lexicon of the provided predictions" (Sec. 6); "by all 3 top entrants" ([4] Abstract).
- LightBeam 5.01%, 10 seeds, paired t-tests ([13] Sec. 4.3); GETS 11.89% and 8.93% ([6]).
- M03 "5 of 1,260" matches the audit decisions (subject to F13). Chung et al. 2017 states "we prepare an auxiliary audio-only training dataset" (Sec. 4.1).
- M02: Ma et al. 2021 does contrast video with audio ("two cross-modal contrastive objectives") and evaluates lip reading.
- Population arithmetic: 2,247 and 87 (F12).
- Two corpus books removed from LibriSpeech (Sec. 4).
