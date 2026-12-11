Evaluator: a language model separate from the writer

# Evaluation: subject-invariant-cross-modal-decoding-of-perceived-speech-from-brain-recordings (arxiv-2609-30832-xmodal)

Version check: the wiki source for both folders (arxiv-2609-30832-xmodal, arxiv-2609.30832) is the arXiv v1 PDF of the target (sha256 65b54ab8...5d0e, footer "arXiv:2609.30832v1 [cs.SD] 25 Sep 2026"). First public 2026-09-25 (arXiv API). All Table 1-3 numbers, the 3.0/3.7/13.8 arithmetic, the 70/10/20 split, 128 test sample size, p < 0.001 and the 5,595.5/1,593.4/629.3 training steps match the text. Body before the Appendix is about 5,300 characters without the components table (within 2,500-7,000). No pipeline words before the Appendix.

## Findings

1. **Major. M03 "ahead by result" is not a matched-condition result and the review's own evidence undercuts it.**
   Text at fault: "Verdict: ahead by result, on the same data, pool and metric, reported significant at p < 0.001 (§3.3.1)" and Verdict "the training component is ahead on result".
   Evidence: (a) The prior best (fMMF 72.6%) is trained on the target listener only; SICMD trains on all 12 listeners. Training data is the condition that differs, so rule (b) "matched task and condition" is not met. (b) The cross-listener component alone does not beat the prior best: the CPSD row (cross-listener MEG) is 71.9% against fMMF 72.6% (Table 1). The gain exists only in the combination. (c) Run spread is not established: the review itself says the ± values and t-test pairing are undefined and uses that to dismiss the 1.7-point Rankacc gain, yet relies on the same p < 0.001 for the 10.1-point Top-10 gain. (d) The same group's CPSD paper (arXiv 2608.22420, Table V, §7 "Comparison with Multi-Subject Settings") shows that plain pooling of all subjects raises Brainmagic Top-10 by 35.3, 18.3 and 21.5 points on Armeni 2022, PKUEEG 2025 and Broderick 2018 (17.4→52.7, 20.8→39.1, 17.7→39.2), and that pooled CPSD-MD beats leave-one-out CPSD by 1.7-6.1 points. A 10.1-point gain over a within-listener model is smaller than what pooling alone gave in every CPSD dataset, so the result cannot be credited to the M03 recipe (PESA + CorrCA init + fine-tuning). (e) SICMD itself trained a multi-subject model (5,595.5 steps, §3.3.1, "MS" in Fig. 1) and reports no accuracy for it. The review misses this fact, which is stronger than "no pooled baseline is reported".
   Fix: either move M03 to `ahead` under (c), first demonstration of adapting a two-modality brain decoder to a held-out listener with that listener's data (supported by the M05 absence count, see finding 2), saying plainly that the 10.1-point gain is not separated from the extra listeners' data, or set M03 to `standard` (5 earlier fine-tune precedents). In both cases, cite CPSD Table V for how large pooling gains are and cite §3.3.1's unreported multi-subject model. Also update `short` and the standing `basis` to say that SICMD and fMMF are trained on different amounts of data.

2. **Major. A missed prior two-modality decoder on the same dataset: UniDecoder (Guo, Dong, Ng, Wang, "A Pre-trained Framework for Multilingual Brain Decoding Using Non-invasive Recordings", arXiv 2506.03214, v1 3 Jun 2025).**
   Text at fault: M05 "8 earlier speech decoders combine two brain-recording modalities (Appendix): 5 ... 2 pool all participants ... 1 scores held-out participants zero-shot"; §1 rebuttal resting only on Qin et al.
   Evidence: UniDecoder maps fMRI and MEG of SMN4Lang (Wang et al. 2022, the target's dataset [18], all 12 subjects) into one semantic space and fuses them by weighted averaging (Eq. 1, Fig. 6a). It uses a multi-subject model with per-subject transforms, test narratives excluded from training, and generative text metrics (WER, BLEU-1, BGEScore). It is prior (more than 15 months before the target), is absent from the collection and the M05 audit, and was not found through the target's references. It is not a standing comparator because the task and metric differ. It is a pooled fMRI and MEG decoder on the very same listeners, though: a direct example of the "pooled multi-listener" design the review says is missing, and a closer counterexample to §1 than Qin's non-simultaneous EEG and fMRI inner-speech classifier. Related: arxiv-2505.10356 (Ye et al., also using this dataset) was excluded from M05 as "no speech decoder that takes two brain-recording modalities as joint input". That decision looks right but should be checked against its MEG and fMRI routing.
   Fix: add UniDecoder to the M05 population (9 studies, pooled 3) as a labelled prior and cite it in M05 and in "claims outrun". The M05 absence ("none adapts ... to a held-out participant with that participant's data") still holds, because UniDecoder does not adapt to a held-out listener. State that explicitly.

3. **Minor. The test-trial leakage concern is stated as a likely bias without the evidence that argues against it. It does not undermine the result-based standing.**
   Text at fault: "if not, the test segments' speech targets were seen in pretraining, favouring the cross-listener rows."
   Evidence: SICMD copies CPSD's implementation verbatim (70/10/20 by trial, batch 128, Adam 3 × 10−4, patience 10, RTX 3090). CPSD states: "Data from both source and target subjects are partitioned using the same method. To avoid data leakage [62], [63], the dataset is divided into 70%, 10%, and 20% splits based on the order of trials. The stimuli for trials in the training, validation, and test sets do not overlap." (arXiv 2608.22420, §IV-D). SICMD §3.2 says the split is "based on trial indices, ensuring no overlap between data from different trials". Leakage is therefore a reporting gap in SICMD, not a probable confound. The real threat to the M03 "ahead" is finding 1, not leakage.
   Fix: keep the question for the authors, but add that the group's CPSD protocol applies the same trial split to source and target subjects. Remove "favouring the cross-listener rows" or make it explicitly conditional on that protocol not being carried over. Do the same in linkedin.txt.

4. **Minor. The "near two-by-two design" and "interaction" are not supported.**
   Text at fault: "Table 1 holds a near two-by-two design ... Each change alone adds 3.0 and 3.7 points, both together 13.8, more than the sum, an interaction the paper does not discuss".
   Evidence: CPSD's own encoder is the best of ATM-S, iTransformer, VLAAI and Brainmagic (CPSD §IV, Table II), not ConvConcatNet. The CPSD row in SICMD's Table 1 is a rerun with unstated encoder and settings, which the review concedes in the next sentence. The four cells do not share an encoder, so super-additivity cannot be read from them.
   Fix: drop the interaction claim, or reduce it to "the four rows differ in encoder as well as in training regime, so the table does not separate the two changes".

5. **Minor. Candidate-pool wording is inconsistent.**
   Text at fault: Verdict and standing "segment retrieval among 128 candidates" against claims-section "the candidate pool and Rankacc are never defined (§3.2)".
   Evidence: §3.2 gives only "test sample size ... 128". The 128 negatives come from the fMMF abstract and the CPSD Table I definition.
   Fix: write "with a 128-segment test set (§3.2)" in the Verdict, or attribute the pool size to fMMF and CPSD, and keep the undefined-pool criticism aimed at the Top-1 chance inconsistency.

6. **Minor. The standing is new best on the benchmark, which is acceptable, but the condition line should name the training-data asymmetry and the source of fMMF's number.**
   Text at fault: verdict.json `standing.task` and Verdict sentence 1.
   Evidence: fMMF 72.6% (ICASSP 2025, abstract confirmed: "72.6% in top-10 accuracy with a negative sample size of 128") is within-listener. Table 1 reproduces exactly that value, so it is the published number, not a rerun on SICMD's split. verification_status records that the fMMF split was not compared. No later result on this task was found (a web search returned none). The target's own reference [7], ConvConcatNet (Wang et al., IEEE TNSRE 34, 2026, same group), is the remaining same-group prior that may report a result on this dataset. It is not in the collection, and the review does not address it.
   Fix: add "fMMF trained within listener; SICMD on all 12" to `standing.task`/`basis` and to Verdict sentence 1. Check ConvConcatNet's own paper for an SMN4Lang Top-10 value before keeping "best when it appeared".

7. **Minor. Truncated author lists without "et al."/"and others".**
   Text at fault: ref [5] "Spalding, Z., Duraivel, S., Rahimpour, S., Wang, C." and ref [9] "Wilson, H., Wellington, S., Simistira Liwicki, F., Gupta, V."; same in the .bib.
   Evidence: Spalding et al. has 11 authors (PMC12393509: ... Barth, Schmitz, Lad, Friedman, Southwell, Viventi, Cogan). arXiv 2306.10854 lists 16 authors.
   Fix: add "et al." in the md and "and others" in the bib. All DOIs and arXiv ids match their titles: fMMF 10.1109/ICASSP49660.2025.10889637, Qin 10.3390/app14177720, Spalding 10.1101/2025.08.21.671516, Boccato 10.64898/2026.02.27.708564, Hons 10.3389/fnrgo.2026.1696865, plus arXiv 2306.10854, 2608.22420 and 2609.30832. Labels are right: CPSD (2026-08-23) is concurrent, Boccato (posted 2026-02-27/03-02) and Hons (2026-02-10) are prior.

8. **Minor. Banned or process wording in JSON.**
   Text at fault: slots.json M02 note "Inherited [@zhang2025novel]."; <slug>.json and extra.json `verification_status.reading` "Target read in full from its source text ... fMMF at its published abstract."
   Evidence: rules.txt bans "inherited". writer lessons treat reading descriptions in verification_status as process notes.
   Fix: change the note to "From fMMF [@zhang2025novel]." Delete the `reading` entry or reduce it to a neutral field.

9. **Minor. Qin et al. is used without its internal inconsistency.**
   Text at fault: "their fused model scored 47.2% against 47.3% for the best baseline on social words [4]".
   Evidence: Qin §5.3 text says the model is "outperforming the best baseline by 4.6 and 4.5 percentage points", while Table 6 gives 47.2 vs 47.3 and 36.5 vs 36.6.
   Fix: add "(Table 6; the text claims a 4.6-point lead)" so readers see the review relies on the table.

10. **Minor. linkedin.txt against the review.**
   Text at fault: "What holds up: adding cross-listener training to the fusion model helps more than either change alone (3.0 and 3.7 points separately, 13.8 together)." and "the best result on this benchmark".
   Evidence: the "holds up" claim rests on the unclean two-by-two (finding 4), and it contradicts the post's own next paragraph saying the gain is not separated from the extra listeners' data. "Best result" omits that the prior used one listener's data. The leakage sentence lacks the CPSD protocol context (finding 3). The other numbers (82.7, 72.6, 10.1, Top-1 0.1% with 128) match the review and paper.
   Fix: replace the "holds up" item with something the evidence supports, for example "the first fMRI and MEG decoder adapted to a new listener with that listener's data". Add "trained on all 12 listeners vs one" to the standing sentence. Phrase the leakage point as an unreported detail.

Count: 10 findings (2 major, 8 minor).
