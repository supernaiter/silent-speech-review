# Evaluator: a language model separate from the writer

Review: "Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs" (Cappellazzo, Kim, Petridis; arXiv 2503.06362, first public 2025-03; IEEE ASRU 2025). Evaluated against the target text (arXiv v2), the named papers' text, the slot table, the topic tables and the published M03 and M12 tables. Date: 2026-12-05.

Severity: major = changes a verdict or a central claim; moderate = a wrong or one-sided statement a reader would act on; minor = labelling, consistency or wording.

Totals: 4 major, 10 moderate, 10 minor (24 findings).

## Findings

### 1. Major: M06 "ahead" is contradicted by a 2020 VSR system in the same population
- Location: Verdict, sentence 2; M06 section ("Usual approach", third paragraph, "Verdict: ahead"); slot table M06; verdict short and position; row summary.
- Evidence: Koumparoulis, Potamianos, Thomas, Morais, "Resource-adaptive Deep Learning for Visual Speech Recognition", Interspeech 2020, pp. 3652–3656, doi:10.21437/Interspeech.2020-3003 (wiki ids isca-koumparoulis20_interspeech and isca-koumparoulis20-resource, two versions of one paper). It is sentence-level speaker-independent VSR with WER on TCD-TIMIT, so it falls inside the review's own M06 population, and it is one of the M06 candidates. Its MultiRate Ensemble is one trained system that serves several frame rates chosen at deployment: "During training, the decimation factor is selected uniformly over a 1-9 range, remaining constant within a batch" (Sec. 3.1), with a decimation-factor embedding, and accuracy is traded for compute "by varying the frame rate of the second CNN" (Sec. 3). Table 2 reports that one system at d = 1, 3, 5, 7, 9: WER 44.86, 45.99, 48.01, 51.01, 53.67% at 26.29, 13.57, 11.05, 9.98, 9.38 M CNN FLOPs per frame. This is the M06 design (one model, several temporal rates, rate picked at inference for a compute budget) five years before the target. The Matryoshka and elastic-inference regexes cannot match its wording, the M06 topic has no full-text pattern and an empty recall sample, and the paper has no year in the candidate list, so it stays outside the 427 dated priors. The rule for "ahead" (no ledger paper with the same design, deciding priors read) is not met.
- Fix: change M06 to standard. Name the 2020 paper as a prior [n] with Sec. 3.1 and Table 2, and state the real difference: an LLM decoder, a loss averaged over all rate pairs, rate-specific projectors and LoRA, and joint audio and video rates. Credit the authors' scoped claim, "the first Matryoshka-based Multimodal LLM for AVSR" (Abstract), which still holds. Update the Verdict, the slot table, the verdict short and position, the row summary and the Appendix (elastic multi-rate prior: at least 1 design). Before any absence claim, run the full-text step with a recall sample on wording such as "frame rate" or "decimation" near "single model" or "operating point".

### 2. Major: the M06 usual-approach count assigns "one model per token rate" to all 427 prior studies
- Location: slot table M06 (matched 427 of n 427, cell "One model per token rate (pattern match 427)"); M06 "Usual approach" first clause.
- Evidence: the Appendix's own M06 line gives prior "compression rate 2 hits (0 designs), LLM decoder 8 hits (2 systems)". Almost none of the 427 has a token-rate setting at all, so 427 is the number of studies without a Matryoshka match, not the number using per-rate models. That is an absence count shown as a design count, and finding 1 shows the absence itself fails.
- Fix: set matched to null, or give the field as "fixed encoder frame rate; no token-rate choice" with a real design count. Keep "one model per rate" only for the few LLM decoders that compress (Llama-AVSR, VSP-LLM).

### 3. Major: the repetition behind "ahead" is overstated and incomplete
- Location: M06 third paragraph ("13 of 16 cells, two datasets and two backbones"); verdict position; Verdict sentence 4.
- Evidence: 13 of 16 checks out for SS (Table I LRS3 4/4, LRS2 3/4; Table IV LRS3 2/4, LRS2 4/4). But 4 of the 13 are exact ties (Table I LRS3 (16,2) 3.3 vs 3.3; Table IV LRS3 (4,2) 0.9 vs 0.9; Table IV LRS2 (4,2) 2.4 vs 2.4 and (16,2) 2.9 vs 2.9). SS is lower in 9 cells, lower by more than 0.1 point in 7, and within 0.1 point in 8 of 16, with no spread. The other layouts: MSS matches or beats in 8 of 16, MS in 7 of 16. SS is the best of three layouts picked after the fact. The setups are not "two backbones": Table I uses Whisper Small with Llama 3.2-1B (LRS3) and Llama 3.2-3B (LRS2), and Table IV uses Whisper Medium with Llama 3.1-8B, so there are two encoder setups and three LLM sizes. The ASR and VSR figures (Fig. 3, 4, 6) also count as repetition but are not mentioned.
- Fix: replace the sentence with "SS matches or beats the per-rate model in 13 of 16 cells (9 lower, 4 tied; 8 within 0.1 point), MSS in 8 and MS in 7 (Tables I and IV) (inference)". Use "two encoder–LLM setups". Net change about +60 characters.

### 4. Major: the "at least 1982 hours" contradiction misreads the authors
- Location: M12 third paragraph; slot table M12 choice ("LRS2 text contradicts tables"); verdict position ("contradict Tables I and II"); row limitations.
- Evidence: the sentence comes right after "our methods perform as well as or better than CM-seq2seq and Efficient Conformer but slightly underperform other SOTA methods" (Sec. III-B). The methods the target trails on LRS2 are auto-avsr (3448 h), Whisper-Flamingo (1982 h) and USR (1982 h) in Table II, all at 1982 h or more. Read in context, "competing" refers to those methods, and the claim agrees with Table II. A real contradiction with Table II is elsewhere: "with its SS variant surpassing Llama-AVSR" (Sec. III-B, LRS3), while Table II gives 0.9% for both. The quote is also capitalised ("All"), although the source has "all" in mid-sentence.
- Fix: delete the 1982 sentence and quote "its SS variant surpassing Llama-AVSR" (Sec. III-B) against the 0.9% vs 0.9% LRS3 tie in Table II. This is shorter by about 120 characters, and the claim "contradict Tables I and II" then holds.

### 5. Moderate: Llama-AVSR is called a prior in the text but is tallied and tagged as [concurrent]
- Location: M06 "Usual approach"; M03 "Usual approach"; Appendix M06 [Concurrent] line; References [5]; topic-table read entries.
- Evidence: counting the same group's earlier design as a prior is consistent with the same-group rule. But reference [5] carries both "counted as a prior" and the [concurrent] tag. The Appendix puts it under [concurrent] ("compression rate 2 (Llama-AVSR; Llama-SMoP at one rate)"), and the M03 dated counts list it in the [concurrent] LoRA bin (11), not in prior LoRA (4). So "none of 427 prior" and "4 name LoRA" leave out the one prior the text relies on. In the M06 topic table, MMS-LLaMA's read entry has role "prior" with timing "concurrent".
- Fix: either move Llama-AVSR into the prior counts (428 studies; LoRA 5; compression-rate designs 1) or state once in the Appendix "same-group prior; first public 2024-09, tallied under [concurrent]". Drop the [concurrent] tag on [5], and give MMS-LLaMA's read entry the role "concurrent".

### 6. Moderate: the other same-author priors are not identified
- Location: M03 and M06 "Usual approach"; References [4].
- Evidence: VSP-LLM (Yeo, Han, Kim, Ro, 2024-02) shares Minsu Kim with the target. The prior LoRA hits include Kim et al., "Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition" (arXiv 2302.08102), a same-author parameter-efficient VSR design. The rule requires the authors' own earlier designs to be counted as same-group priors and labelled.
- Fix: label [4] "same-author prior (M. Kim)" and add "two same-author priors (VSP-LLM, prompt-tuned VSR)" to the M03 Appendix line. About +40 characters in the body.

### 7. Moderate: priors from the target's own reference list are missing, and the authors' own usual-approach claim is not credited
- Location: M06 "Usual approach".
- Evidence: the authors state the usual approach themselves. Methods that stack tokens ([19], [21], [22], [26]) or use a fixed number of Q-Former queries ([20], [39], [50], [51]) fix the rate: "However, all these methods need to decide the compression rate to apply beforehand" (Sec. II-B). These include SLAM-ASR (arXiv 2402.08846), Fathullah et al. (ICASSP 2024), Yu et al. (ICASSP 2024) and SALMONN (arXiv 2310.13289), all prior LLM-ASR systems. MatFormer [29] (elastic inference, prior) is also cited. None of them is named, and the review does not say that the authors make this claim.
- Fix: add "as the authors note for LLM-based ASR (Sec. II-B, via its refs. [19]–[22], [51])". About +70 characters.

### 8. Moderate: MMS-LLaMA is described only through a later paper's summary
- Location: M06 "Usual approach", last sentence.
- Evidence: MMS-LLaMA's own text says its AV Q-Former aims "to dynamically adjust the number of queries based on the input length" (Sec. 3.2), with a speech-rate predictor. The M06 topic table's read outcome records this ("allocates a speaking-rate-dependent query count with one trained query frequency"). The review gives only MoME's "retraining for each specific token rate", so a [concurrent] adaptive token count goes unmentioned.
- Fix: "MMS-LLaMA [6] [concurrent] varies the query count per input at one trained query rate (Sec. 3.2); a new budget still needs retraining [7] (Sec. 2.3)." About the same length.

### 9. Moderate: the Verdict ties the cost analysis to the LRS2 failure of MS
- Location: Verdict sentence 4 ("MS, used for the cost analysis, trails the per-rate baseline at every LRS2 rate pair").
- Evidence: the Fig. 5 WERs (about 1.0 to 1.6%) match Table IV LRS3 MS (1.0/1.1/1.5/1.6) with Whisper Medium and Llama 3.1-8B (inference). In that setting MS beats the per-rate model at (16,2) and (16,5) (1.5 vs 1.6, 1.6 vs 2.1). The LRS2 failure in Table I uses Whisper Small and Llama 3.2-3B. Juxtaposing them suggests the costed model is the failing one.
- Fix: delete "used for the cost analysis," (about −28 characters).

### 10. Moderate: the headline claim is not quoted, and the authors' caveats on it are not credited
- Location: "Where the claims outrun the evidence".
- Evidence: Sec. I, contributions: "Llama-MTSK achieves state-of-the-art results on LRS2 and LRS3 … consistently exceeding the performance of models independently trained at specific compression levels. This trend is observed for the ASR, VSR, and AVSR tasks, across both the evaluated compression techniques and granularities." Against it: MS 7/16 and MSS 8/16 (finding 3), and LRS2 Table II 2.1–2.4% against 1.4–1.9% for three systems. The authors concede the exceptions themselves: "with the exception of rate = 20" for ASR (Sec. III-C) and, in the Appendix, that SS "performs slightly worse than Llama-AVSR for the first compression rates", which they explain as overfitting.
- Fix: replace the Table III bullet (finding 12) with one bullet that quotes the contribution claim, gives the 13/8/7 of 16 counts and credits the two concessions. About +20 characters net.

### 11. Moderate: the training-compute confound states a baseline setting the paper does not give, and skips the authors' own attribution
- Location: "Where the claims outrun the evidence", bullet 2.
- Evidence: the paper says only "We train our model for 10 epochs" (Sec. III-A). The number of baseline epochs is not stated, and the review's own Questions ask for it. The authors make the opposing claim themselves: "We attribute this improvement at higher compression rates to the joint training of multi-scale tokens" (Sec. III-C).
- Fix: "The authors attribute the high-rate gains to joint training (Sec. III-C), but each example passes through every scale while each baseline sees one, and baseline epochs are not stated (Sec. III-A) (inference)." About the same length.

### 12. Moderate: the Table III bullet answers a claim the authors do not make
- Location: "Where the claims outrun the evidence", bullet 1.
- Evidence: for Table III the authors claim only that MS "is much more robust" than inference-time pooling and "can be effectively used with diverse computational resources" (Sec. III-C). They do not use Table III to argue that joint training beats per-rate training.
- Fix: delete the bullet (about −230 characters), which pays for findings 1, 3 and 10.

### 13. Moderate: the M03 verdict rests on results, and its absence claim misses the 2020 multi-rate training
- Location: M03 "Usual approach" ("No prior study averages a loss over token scales … (0 and 0, Appendix)"), M03 verdict line, slot table M03 note.
- Evidence: "standard" is justified by "no layout wins everywhere". That is a result, and the rule is to judge the protocol. The multi-rate objective is the training side of the M06 design, and the 2020 MultiRate Ensemble (finding 1) already trains one VSR model over randomly sampled rates per batch, a sampled form of the same objective.
- Fix: base "standard" on LoRA over a frozen-encoder LLM, as in VSP-LLM and Llama-AVSR. Present the scale-averaged loss as part of M06 with the 2020 precedent, and keep the authors' concession (Sec. III-C) as credit, not as the reason for the verdict.

### 14. Moderate: the M12 state of the art omits its condition
- Location: M12 "State of the art"; slot table M12 sota; the appended M12 table entry (metric "LRS3 AVSR WER reported as mean and standard deviation over three random seeds").
- Evidence: in USR 2.0 the spread appears only in an appendix training-duration ablation: "Mean and standard deviation over three random seeds are reported for the 50-epoch runs" (App. C, Table 13), on LRS3 in the low-resource setting, for V, A and AV.
- Fix: "USR 2.0 [9] [later] (2026) gives mean and standard deviation over three seeds in a low-resource LRS3 ablation (App. Table 13)". Apply the same condition to the M12 table entry.

### 15. Minor: the M12 count is mislabelled
- Location: slot table M12 ("No spread reported (pattern match 153)").
- Evidence: 153 is 195 minus 42 studies with a run-variability match, a lower bound found by subtraction, not a pattern-match count.
- Fix: label it "at least 153 of 195 (195 minus 42 pattern-match hits)".

### 16. Minor: banned scope wording in the body, also false after finding 1
- Location: M06 third paragraph, first sentence; propagated to the claim table and the compact text.
- Evidence: the sentence opens with a search-scope phrase from the banned list and states that Matryoshka or elastic inference appears "only in the target, Llama-SMoP … and work from 2025-10 on".
- Fix: "Matryoshka or elastic-inference wording appears only in the target, Llama-SMoP [8] [concurrent], which cites it, and later work (pattern match, Appendix)". After finding 1, add that the 2020 MultiRate Ensemble has the design under other words. Regenerate the claim table and the compact text.

### 17. Minor: banned reading-method wording in the plan and the new M06 topic table
- Location: the plan's M06 inclusion rule and the M06 topic table's inclusion rule, which will be published.
- Evidence: both describe how prior and [concurrent] hits are read with a phrase from the banned list (snippet-only reading).
- Fix: "prior and [concurrent] matches count as designs only after their full-text passage is read".

### 18. Minor: the appended M03 table entry gives a different state-of-the-art value from the review text
- Location: the appended M03 state-of-the-art entry (MoME, LRS3, 2.9% at (16,5)) against the M03 "State of the art" line (LRS2, 4.3% against 6.4% at (16,5)).
- Evidence: one slot, two values.
- Fix: align the two on one value. LRS2 4.3% vs 6.4% matches the review text.

### 19. Minor: 147 studies with no resolved date are left out of every absence claim
- Location: Appendix M06 and M03 ("date unresolved 147"); M06 and M03 absence sentences.
- Evidence: the dating rule leaves only 2024 and 2025 papers without a month unresolved, yet the 2020 Interspeech paper in finding 1 carries no ledger year. Venue folders such as ISCA ones carry their year.
- Fix: resolve years from the venue, or state absences over 427 + 147 studies.

### 20. Minor: one design is reported with two values
- Location: Appendix M06 and M03 lines.
- Evidence: the M06 topic counts scale-specific LoRA (multi_lora) as prior 1 (arXiv 2403.04245, a modality-specific LoRA) and [concurrent] 2 (Llama-AVSR, Llama-SMoP). The M03 line gives scale-specific LoRA as prior 0, and the M06 Appendix line omits the count, although its inclusion rule names it.
- Fix: report the M06 count with its outcome (modality-specific, excluded) or drop that regex from M06.

### 21. Minor: VSP-LLM is described too strongly
- Location: M03 "Usual approach" ("the frozen-encoder LoRA recipe of VSP-LLM"); M06 ("Prior LLM decoders use one rate: deduplication in VSP-LLM").
- Evidence: the published M03 table's read entry for VSP-LLM says "For VSP-LLM (FT), the visual encoder is frozen for the first 18K steps", so the encoder is later unfrozen. Its deduplication shortens sequences by "approximately 50%" depending on content, so it has no fixed rate.
- Fix: say "QLoRA on an LLM, visual encoder frozen for 18K steps (FT)" and "content-dependent deduplication (about 50%)".

### 22. Minor: the MoME noise comparison omits its condition
- Location: M06 third paragraph ("MoME finds it worse at every SNR (Table 2)").
- Evidence: MoME Table 2 is LRS2 with babble noise at inference against Llama-AVSR. Its rate pair is not given.
- Fix: "worse than Llama-AVSR at every babble SNR on LRS2 (MoME Table 2; rate pair not given)".

### 23. Minor: M13 could draw the implication of the 8.6× figure
- Location: M13 third paragraph.
- Evidence: 8.6 is exactly 757/88, and in Fig. 5 the TFLOPs fall by roughly the same factor on the log axis (inference). The plotted TFLOPs therefore scale with LLM tokens alone and are unlikely to include the fixed encoder cost. MoME's measured time falls to 0.53 for a 9.1-fold token cut, which the review gives correctly.
- Fix (optional): "TFLOPs fall with the token count, so the frozen encoders, which are not shortened, are probably excluded (inference)." Leave the question for the authors in place.

### 24. Minor: an internal inconsistency in LRS2 hours is not noted
- Location: M12 third paragraph.
- Evidence: LRS2 has "225 hours" in Sec. III-A, but Table II and Sec. III-B give 223 h.
- Fix (optional, only if space allows): add "(223 h in Table II, 225 h in Sec. III-A)".

## Items confirmed

- 16-cell comparison: SS 13/16, computed from Tables I and IV.
- Table I LRS2 (4,5): SS 4.7% against the per-rate model's 4.5%. The quote "SS outperforms all other approaches across all rates" (Sec. III-B) is exact.
- MoME at (16,5) on LRS3: 2.9% against SS 3.6% is a like-for-like comparison. MoME Table 1 uses Whisper-small with Llama 3.2-1B for LRS3, the same rate pairs and average pooling, and reproduces the target's SS row (2.3/2.2/3.3/3.6). The gap is 0.7 point and 19% relative.
- MoME timing: Table 5 gives 12.75 s at 1,673 tokens and 6.74 s at 184 tokens. The time ratio is 0.53 and the token cut 9.1-fold.
- M03 counts: 209/427 end-to-end or full fine-tuning and 4 LoRA hits match the dated counts.
- M12 counts: 153/195 is 195 − 42.
- Fig. 5 token arithmetic: 757 = 500 + 250 + 7, (16,5) gives 88 tokens, and 757/88 = 8.6.
- Llama-AVSR's 0.77% at 1756 h matches its Table I.
- DOIs: all six resolve to the stated titles (ASRU target; MoME, NeurIPS 38; VSP-LLM; MMS-LLaMA; Llama-SMoP; Llama-AVSR).
- Published tables: the M03 and M12 tables are append-only on top of the published main branch. Their tally and ledger_tally are unchanged; only the read entries and used_by grow, plus new target-keyed fields.
- Language and names: no Japanese, Chinese or Korean characters and no tooling model names appear in the published files.

## Length

The body is 6,988 of 7,000 characters. Deleting the Table III bullet (−230), the 1982 sentence (−200 net after the "surpassing" replacement) and "used for the cost analysis" (−28) pays for findings 1, 3, 7, 8 and 10 (about +450). Trim the M12 0.77% sentence if more space is needed.
