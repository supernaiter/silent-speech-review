Evaluator: a language model separate from the writer

# Evaluation: DECAF (arxiv-2602.19395)

Sources checked: the target's text (arXiv v1, 2026-02-23, the wiki source), notes.json, both audits, VLAAI (pmc-9842721-vlaai), ADT (pmc-11489951-adt-envelope), Bollens 2025 (scirep-13646-eegcontrast), SDN-Net (arxiv-2501.08693-sdnnet), the Puffay et al. 2023 review in the collection (doi-10.1088-1741-2552-ace73f), and the public code at github.com/carankt/DECAF (main branch: configs/happyquoka_config.py, configs/baseline_config.py, configs/two_branch_recursive_config.py, src/models/two_branch_model_recursive.py, src/models/happyquoka.py, src/train/trainer.py, paper_figures/decaf_reproducibility_notes.md). DOIs checked against Crossref: all four reference DOIs, plus the two preprint DOIs, match their titles, authors, venues and years. check_review.py: 0 FAIL, 0 WARN, body 6,859 characters.

What holds: the standing anchor (ADT 0.168 vs DECAF 0.170, same corpus and per-recording split, mean of per-subject r, retrained HappyQuokka 0.159 vs 0.162) is a fair like-for-like choice, and no stronger matched earlier or later value turned up. The number checks pass: 0.170/0.162/0.153/0.106/0.200, d = 0.38, p, 0.117, 0.016, 3 s windows, λ1 = 1 and λ2 = 0.2, and the "median ≈0.20" wording all match the paper. The 4.9% figure is correct (0.008/0.162). The code findings on teacher forcing (trainer.py:221-225), the test-time context from the EEG branch (two_branch_model_recursive.py:391-394), the 7 s/3.5 s test file lists, the unmasked self-attention (happyquoka.py:196) and the reversed loss weights in the notes file all check out.

## Findings

1. **Major: VLAAI's within-window output context is treated as the same thing as DECAF's state carried across windows.**
   Text: Verdict, "VLAAI already fed earlier predictions into the current output [[4]], a baseline the paper uses while calling the field stateless". The same claim appears in M06 ("its own VLAAI baseline does") and in linkedin.txt ("VLAAI, one of the paper's own baselines, already does it").
   Evidence: VLAAI's output context layer is a causal convolution over predictions *inside the same segment*. VLAAI Methods: "for the first sample of a segment, the effective receptive field will be (0, 140) samples as no prior samples/information is present". So VLAAI does process each window in isolation, which is exactly the paper's "stateless" description of its baselines (Fig. 1 caption). The paper also hedges with "as a rule" (§2). What VLAAI does show is that using earlier outputs to refine the current output already helped (10% in median score). VLAAI itself credits de Taillez et al. 2017 for this. Feeding a prior forward from the previous window through a separate forecaster and gate is the part that is new.
   Fix: Rewrite the sentence along these lines: "using earlier outputs to refine the current one is not new (VLAAI's output context layer, +10% median [[4]], after de Taillez et al.), but carrying an envelope prior across windows through a separate forecaster is, and the gain from it is not isolated." Drop "a baseline the paper uses while calling the field stateless" and "its own VLAAI baseline does". Fix the LinkedIn bullet the same way. M06 can stay `standard` on the tie and the missing isolation, without resting on this rebuttal.

2. **Major: the missing subject conditioner is offered as a confound of the 0.008 lead, but both models lack it.**
   Text: Verdict, "the 0.008 lead ... is not traced to the temporal prior: in the released code DECAF also receives 3.5 s of earlier EEG, and the baseline lacks its subject conditioner". The same point is in verdict.json `short`/`position` and linkedin.txt ("the baseline runs without its subject conditioner").
   Evidence: notes c4 (`g_con=False`) is in two_branch_model_recursive.py:116, which is DECAF's own EEG branch. The standalone baseline config (configs/happyquoka_config.py:17) also defaults to `g_con: bool = False`. So neither model has the conditioner, and it does not bias DECAF against HappyQuokka. It does weaken both against the challenge-winning HappyQuokka, and so it bears on the state-of-the-art claim (§1, §3.1 "previous state-of-the-art"), not on the lead.
   Fix: In the Verdict and the JSON, keep only the extra-EEG-context confound for the lead. Move the conditioner to the M12 / state-of-the-art argument: "both DECAF's branch and the baseline drop HappyQuokka's subject conditioner, so the 'previous state of the art' it beats is not the challenge system". Fix the LinkedIn bullet the same way.

3. **Major: "Each model was trained once (§3.1)" has no source.**
   Text: M12, "Each model was trained once (§3.1)". The table cell for M12 says "Training subjects only, one run per model", and slots.json M12 `choice` says the same.
   Evidence: §3.1 states the epochs, optimiser, early stopping and that models were "trained from scratch". It says nothing about the number of runs. notes t26 records "number of training runs or seeds per model and the spread across runs are not reported". The review's own first Question ("How many training runs lie behind each Table 1 value?") contradicts the assertion.
   Fix: Write "Table 1 reports no repeated training runs and no spread across runs (§3.1, Table 1)". Change the table and slots choice to "Training subjects only; no repeated runs reported".

4. **Major: the population of 11 omits known earlier neural envelope regressors, so the M12 `behind` count and the M06 design counts are not the field's.**
   Text: Appendix, "merged to 11 prior ... studies"; M12, "8 of the 11 earlier network regressors test unseen subjects"; M06, "earlier predictions fed back 1 of 11 (VLAAI)".
   Evidence: the collection's own review, Puffay et al. 2023 (doi-10.1088-1741-2552-ace73f, §2.4-2.5 and Table), catalogues neural networks that reconstruct the envelope from listening EEG and are not in the population: Shree 2016, de Taillez 2017/2020, Tian & Ma 2020, Lu 2021, Hosseini 2021, Zakeri 2021, Su 2021, Xu 2022a/b and Thornton et al. 2022a/b (J. Neural Eng. 19:046007, which VLAAI also uses as its baseline). The review notes that several of these split each trial into train and test parts with no held-out subjects ("Zakeri and Geravanchizadeh, 2021; Lu et al., 2021; Xu et al., 2022b,a; Su et al., 2021; Shree et al., 2016; Ciccarelli et al., 2019; de Taillez et al., 2020"). The Appendix itself names four target-cited decoders (Zhang 2022, Xu 2022, HappyQuokka, Thakkar 2024) but leaves them out of the denominators, which the rules forbid: a known study without source text is counted as such, not dropped. HappyQuokka was scored on the official held-out-subject test set. de Taillez et al. used previous predictions (VLAAI Discussion), so the output-feedback count is at least 2. With these studies added, an unseen-subject test is no longer clearly the majority design, and the `behind` verdict rests on that count.
   Fix: Add these studies, marked "no source text" where there is none, and recompute both tallies with denominators. Alternatively, narrow the M12 setting explicitly to regressors evaluated on SparrKULee / the ICASSP challenge data, whose benchmark includes a held-out-subject test, and justify that boundary in the Appendix; the verdict may then stand on that narrower count. Name the dropped studies either way.

5. **Minor: Bollens et al. is called "later work".**
   Text: M12, "later work on this benchmark averages 16 trained models because initialisation moves results [[3]]".
   Evidence: [3] first appeared as a Research Square preprint on 2024-10-04 (Crossref 10.21203/rs.3.rs-5013011/v1). That is more than 6 months before the target's first public date (2026-02-23), so it is prior. The reference list already labels it "Prior".
   Fix: Change "later work" to "earlier work".

6. **Minor: an extrapolation is presented as arithmetic.**
   Text: M12, "applied to 0.162 that gives 0.183, above DECAF's 0.170<!--calc-->".
   Evidence: the 13% gain was measured in the original HappyQuokka setup, on the official within-subject set [[3]]. Carrying it over to the authors' retrain and split is an assumption. The same conditioner could also be added to DECAF's EEG branch (see 2).
   Fix: Word it as an inference: "if that gain carried over, the baseline would reach about 0.183<!--calc-->, above DECAF's 0.170; the same conditioner is equally absent from DECAF's branch."

7. **Minor: the oracle is called "not an upper bound".**
   Text: "DECAF-Oracle (0.200, Table 1) is thus the training condition, not an upper bound."
   Evidence: the oracle gives perfect context, so it is still an upper bound on context quality. The review's real point, which the code supports (trainer.py:221-225, 369), is that the 0.030 gap partly measures a train/test mismatch in the context.
   Fix: "DECAF-Oracle (0.200) matches the training and validation condition, so its 0.030 margin<!--calc--> measures the train/test context mismatch as much as headroom."

8. **Minor: the causality critique mixes causality with latency.**
   Text: "the EEG branch's self-attention has no mask (code), so early samples of each window use EEG up to 3 s later".
   Evidence: a decoder that emits each 3 s window after it ends uses only past EEG at the window level, which is the sense of the paper's claim (§1, §5). The unmasked attention instead makes the latency of each sample up to one window. That is the online-use objection.
   Fix: "Within each 3 s window the attention is unmasked (code), so each sample waits for up to 3 s of later EEG: block-causal with up to one window of latency, not sample-causal as 'online' use needs."

9. **Minor: the code version is not named, and the cited repository differs from the paper's.**
   Text: the "(code)" citations throughout.
   Evidence: the paper names github.com/JHU-LCAP/DECAF (footnote 1). notes.json read github.com/carankt/DECAF at commit f4c5dbe dated 2026-05-16, which is after the first public date. Also, configs/baseline_config.py defaults to 5 s test windows (`test_no_overlap_5s.csv`) against the 3 s stated in §3.1. This supports the review's segment question more strongly than the 3.5 s point alone.
   Fix: In the Appendix or References, name the repository and commit read, with its date. Optionally add the 5 s baseline default to the Question on segments.

10. **Minor: the retrained baselines may be undertrained, and the review does not raise it.**
    Text: none. This is a missing point in "Where the claims outrun the evidence".
    Evidence: every model gets 10 epochs with patience 3 (§3.1). The authors' VLAAI retrain scores 0.153 mean on seen subjects. VLAAI's own paper reports a median of 0.19 for the subject-independent model on 26 held-out subjects of the same lab's corpus (Results, fine-tuning), a harder condition. This is not like-for-like (median against mean, an earlier version of the corpus), so it is a caution, not a standing anchor.
    Fix: Add one bullet saying that the baselines' training budget is short and that VLAAI's published score under a harder condition exceeds the retrain, citing [[4]].

linkedin.txt: it carries findings 1, 2 and 4 ("VLAAI ... already does it"; "the baseline runs without its subject conditioner"; "8 of 11"). Fix it together with the review. The rest of it matches the review and has no banned wording.

Count: 10 findings (4 major, 6 minor).
