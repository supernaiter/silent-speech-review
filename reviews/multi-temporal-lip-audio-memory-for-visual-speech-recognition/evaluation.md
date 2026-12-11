Evaluator: a language model separate from the writer

# Evaluation: Multi-Temporal Lip-Audio Memory for Visual Speech Recognition (arxiv-2305.04542)

Sources checked: target arXiv v1 text (wiki papers/arxiv-2305.04542/source/text.txt, Tables 1-2, Sec. 3.1-3.2); Ma et al. 2022 (arxiv-2209.01383 v3, Tables 1-3); MVM (arxiv-2204.01725, Tables 1-2, implementation details); Feng et al. (arxiv-2011.07557, Table 5); SyncVSR (arxiv-2406.12233, Table 1); SwinLip (arxiv-2505.04394); InfoSyncNet (arxiv-2508.02460, Tables 1-5); LipGen (arxiv-2501.04204, Table I); a scan of every wiki source text mentioning LRW for values of 90-94%; web search for later LRW results; Crossref for all DOIs. check_review.py: 0 FAIL, 1 WARN (read budget), body 6,763 characters.

## Standing check (requested focus)

- LRW, single model, no boundaries, LRW video only: no earlier result above Ma et al.'s 90.4% was found (Koumparoulis 89.5, NetVLAD 89.4, MVM 88.5, Born-Again 87.9). No concurrent (2022-11 to 2023-11) LRW result under this condition was found; the concurrent speaker-adaptive works (Luo et al. BMVC 2023, prompt tuning 2302.08102) use LRW-ID, a different split. The "new best at publication" call holds on numbers, subject to finding 1.
- Today: SyncVSR 93.2 ± 0.1% is the highest later non-boundary LRW result found. Higher-looking later figures use word boundaries (InfoSyncNet 92.0% with WB, 89.74% without; cro-TSM 92.4% and LipGen 92.8% build on Ma et al.'s boundary recipe, LipGen also adds synthetic video). The "today" figure is correct.
- M02 `ahead`: no audio-transfer prior under the matched condition exceeds 89.5% (MVM 88.5, Ren et al. 88.5 class, LiRA 88.1 uses LRS3 video). The call against MVM and other audio-memory priors holds on result; see findings 3 and 4 for wording and the missing matched comparison.

## Findings

1. **Major. Standing condition asserted that the paper does not state.**
   Text: "On LRW with one model, no word-boundary input and LRW as the only training video, the paper's 91.7% ... was a new best at publication" (Verdict, `verdict.json` standing.task "no word-boundary input", `short` "without word boundaries").
   Evidence: the review itself says (claims section) "the paper does not state whether its models use boundaries", and its own `verification_status.open` records the same. The target's Sec. 3.1-3.2 never mention boundaries. The no-boundary classification comes from SyncVSR's Table 1, which lists MTLAM in the LRW (not LRW(WB)) column. If boundaries were used, 91.7% sits below Ma et al.'s 92.1% single teacher and 92.8% self-distilled single model with boundaries, so the "new best" standing depends entirely on this classification.
   Fix: word it as an inference with its source, e.g. "Taken as a model without word boundaries, as SyncVSR lists it [3] (the paper does not say), its 91.7% was a new best ...; with boundaries it would sit below Ma et al.'s 92.8%." Apply the same qualifier in `standing.basis` and `short`.

2. **Minor. Ma et al.'s best single model with boundaries is misquoted.**
   Text: "Table 2 omits Ma et al.'s word-boundary results, 92.1% single and 93.4% ensemble [[2]]".
   Evidence: in Ma et al. Table 2, 92.1% is the teacher; self-distilled students reach 92.5, 92.8, 92.5% from scratch. Table 3's 92.1% row is labelled "w/o S.D.". The best single boundary model from LRW only is 92.8%.
   Fix: "92.1% without and 92.8% with self-distillation for one model, 93.4% for the ensemble".

3. **Minor. The baseline gap is posed as unexplained although the paper's preprocessing differs from its source.**
   Text: "The re-run baseline, 89.6% (Table 1), is 0.8 points under the published 90.4% [[2]], so the in-paper gain of 2.1 points overstates the lead over the published recipe" and the question "why does the baseline reach 89.6% rather than 90.4%?"; M02 calls the comparison "matched task, condition and data".
   Evidence: the target crops 136x136 around the lip "without aligning the face" (Sec. 3.1, same as MVM), while Ma et al. register faces to a mean face with RetinaFace and FAN before a 96x96 crop (Sec. 3). The 90.4% vs 91.7% comparison therefore also differs in preprocessing, not only in the memory.
   Fix: state the difference in the claims bullet and in the M02 section ("same data and labels, different face preprocessing"), and narrow the question to whether the 0.8-point drop comes from skipping alignment.

4. **Minor. The paper's own MS-TCN result, the closest match to MVM, is not used.**
   Text: M02 "Other earlier models under that condition stay lower (... MVM 88.5% [[3]])"; M06 "no experiment separates the new audio context from that"; claims bullet "the 0.5-point lead over MVM mixes the memory change with the DC-TCN back end and recipe".
   Evidence: Sec. 3.2: "Our proposed method achieves accuracy of 91.7% and 90.1% on LRW by using temporal models of DC-TCN and MS-TCN, respectively". 90.1% vs MVM's 88.5% on the same MS-TCN back end and the same crop is the closest matched comparison against the audio-memory prior (1.6 points<!--calc-->), though the training recipe still differs.
   Fix: add one sentence in M02 or M06 using 90.1% vs 88.5%, noting that the recipe (Ma et al. augmentation) still differs, and keep the LRW-1000 caveat since no MS-TCN LRW-1000 value is reported.

5. **Minor. MVM's memory placement is misdescribed.**
   Text: "MVM [[4]] already applies memories 'in multi-temporal levels', four in the MS-TCN back end".
   Evidence: MVM implementation details: "applied in 4 different levels, before the back-end and after every MS-TCN layer except the last layer", so one sits between front end and back end and three inside it.
   Fix: "four, one before and three inside the MS-TCN back end".

6. **Minor. The LRW-1000 "today" picture omits the higher later result with boundaries.**
   Text: "On LRW-1000 its 54.3% ... trails Feng et al.'s 55.7% with word boundaries [[5]] and SyncVSR's 58.2% [[3]]".
   Evidence: InfoSyncNet (arXiv 2508.02460, Aug 2025, later) reports 60.72% on LRW-1000 with word boundaries (Table 5) and lists MTLAM's 54.3% in its Table 2. SyncVSR's CAS-VSR-W1K column does not distinguish boundaries, so "SyncVSR's 58.2%" should not be read as a no-boundary figure without saying so.
   Fix: either add "InfoSyncNet 60.7% with boundaries [later]" to the Appendix standing paragraph, or state that the LRW-1000 comparison is without a boundary split. Not required in the Verdict.

7. **Minor. Run spread borrowed from another model.**
   Text: "about thirteen times SyncVSR's LRW run spread, so it survives the missing repeats<!--calc-->".
   Evidence: the ± 0.1 is the standard deviation of three SyncVSR runs on a different architecture; the target and Ma et al. report none. The arithmetic is right (1.3 / 0.1)<!--calc-->, but the conclusion is an inference.
   Fix: "assuming a run spread like SyncVSR's ± 0.1 over three runs, the lead is about thirteen times that".

8. **Minor. Process notes and a tool name in JSON.**
   Text: `verification_status.quotes` "verify_quotes: all target and comparator quotes found in the source text"; `verification_status.open[0]` "compared only through the target's description".
   Evidence: writer lessons ban tool or script names and process notes in JSON values.
   Fix: "quotes": "All quotes match the source text"; drop or rephrase the CroMM-VSR entry (e.g. "CroMM-VSR is not used for the M06 design comparison").

9. **Minor. Reference year for LipSound2.**
   Text: ref. 18 "*IEEE Transactions on Neural Networks and Learning Systems*, 2022. doi:10.1109/TNNLS.2022.3191677".
   Evidence: Crossref gives the issue date 2024-02 (published online 2022). All other DOIs match their titles (Crossref checked for all 19 DOIs).
   Fix: "2024, 35(2) (online 2022)", or keep 2022 with "early access". The prior label is unaffected.

## Checks that passed

- Numbers: 91.7, 90.1, 89.6, 90.9/91.1/90.8, 91.3/91.4, 54.3, 53.8, 91.6 ensemble (target Tables 1-2); 90.4, 91.6, 93.4 (Ma et al.); 88.5 and +1.3 for the multi-level step (MVM Table 1, 87.2 to 88.5); 48.0 and 55.7 (Feng Table 5); 93.2 ± 0.1 and 58.2 (SyncVSR Table 1); 90.67 (SwinLip). The calc sentences are correct: 20% less error, 1.5, 3.9, 0.3, 0.6, 0.8, 2.1, 0.5.
- Chronology: first public 2023-05-08 (arXiv v1); ReVISE (2022-12), Choi et al. (2023-05) and Kim et al. ICCV (2023-08) are correctly [concurrent]; SyncVSR, SwinLip, AlignVSR and ES3 are correctly [later]; Ma et al. (ICASSP 2022) is prior.
- Format: English only; no pipeline words before the Appendix; `short` has no slot codes; no M12 section; state-of-the-art cells only on M02/M12 with same-task values; body 6,763 characters.
- M06 `standard` is well supported: MVM Table 2 shows the same multi-level gain (87.22% to 88.51% from one to four levels).

Count: 9 findings (1 major, 8 minor).
