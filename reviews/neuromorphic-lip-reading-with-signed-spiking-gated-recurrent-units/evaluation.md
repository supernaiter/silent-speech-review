Evaluator: a language model separate from the writer

# Evaluation: neuromorphic-lip-reading-with-signed-spiking-gated-recurrent-units

Target: cea-4613773-sgrulip (CVF open-access CVPRW 2024 version, HAL deposit 17 June 2024, pp. 2141-2151). The source is the target article itself, so the version check passes. The paper is not on arXiv, and there is no linkedin.txt in the paper folder or the work dir (checked with `find -iname '*linkedin*'`). check_review.py gives 0 FAIL and 1 WARN (the read budget), with 6,743 body characters.

## What holds

- Standing, "new best at publication", holds. DVS-Lip uses the official split: 30 training speakers, 10 unseen test speakers, 100 words, top-1 accuracy. The target's 75.3% (SNN after spike-loss fine-tuning, Table 1/2) beats the best prior result, MSTP at 72.1% (CVPR 2022). The target first appeared on 17 June 2024 (Crossref issued date and HAL deposit). MTGA arXiv v1 is dated 18 Apr 2024, two months earlier, so it is [concurrent], not prior. I checked v1 directly: it already reports 75.08%, the same as v2. The target's 75.3% is still above it. TVTA's 2026 table (arXiv 2607.08236, Table 1) lists no result before June 2024 above 72.10. E-Mamba (73.23), SSE-Net (73.73), HFR-Lip (77.06) and STCNet (76.62) are all 2025, so they are [later]. TVTA's 77.49% (student) is the highest DVS-Lip result in that table, and SpikingGRU2+ at 75.30 is the only spiking entry above Spiking MSTP at 60.20. The "today" clause is correct.
- These numbers match the source: 3.2 and 15.1 points; 25% and 4% relative (75.3/60.2 = 1.25, 75.3/72.1 = 1.044); 68.1 to 75.1 = 7.0; 70.1 to 75.1 (Table 3); Table 4 (73.2 / 75.1 / 74.4 for 4/6/8 masks at 18 frames); Table 5 (68.1, 68.7, 70.6, 74.2, 75.1, 73.2); Table 6 (72.3); the "+11%" in Sec. 4.3 against 68.1/60.2 = 13% relative, 7.9 points. Sec. 3.5 does give the SNN 100 + 100 epochs and the ANN 100 epochs.
- Ma et al. 2022 [11] does use several time masks per sequence ("one mask per second ... up to 40% of frames", Sec. 3.6). Bulzomi et al. do use T = 30 and name no augmentation. MSTP crops and flips.
- On question (2), Satterlee 2025 [13]: it supports neither `ahead`. It appears only in the Appendix, as an example of an excluded keyword match (an "SNN" that is a Siamese network; confirmed in its text, with no "spiking" occurrence). It is correctly labelled [later]. Both `ahead` verdicts cite only prior works ([2], [3], [5], [6], [9], [10], [11]) plus [concurrent] context ([7], [8], [12]). See finding 9 for whether [13] should be cited at all.
- DOIs and arXiv ids match their titles. I checked all of them: CVPRW63382.2024.00219, CVPR52688.2022.01946, CVPRW59228.2023.00431, fnins.2023.1132269, s41598-021-81805-4, 2755-2721/42/20230786, frai.2022.1070964, s42256-022-00550-z, s25196168, and arXiv 2304.01080, 2408.16564, 2607.08236, 2202.13084, 2404.11979.

## Findings

1. **Major. The M06 usual approach misdescribes a cited prior.**
   - Text: "the spoken-digit SNN of Jia et al. is feed-forward [[5]]". The same claim sits behind the table cell "Feed-forward or stateful spiking, unsigned (2)" and extra.json's "feed-forward or stateful-synapse spiking layers".
   - Evidence: Jia et al. 2023 apply motif masks "into the recurrent connection at the hidden layer". Their Eq. (6) updates the membrane potential "by both feed-forward potential and recurrent potential". It is a recurrent spiking network with unsigned spikes.
   - The population also leaves out the same group's own earlier spiking GRU. SpikGRU (target ref [11], Dampfhoffer et al. 2022) is a recurrent spiking speech decoder for audio speech recognition. The text names it ("the group's own 2022 SpikGRU") but neither cites nor counts it. The rules say same-group earlier designs count as priors, and that the target's cited priors missing from the population must be named. The Appendix says only "Five prior spiking speech works cited by the target lie outside the collection and are unclassified".
   - Fix: describe the usual design as "unsigned spikes, with recurrent or stateful temporal units". Count Jia as recurrent. Add SpikGRU 2022 as a same-group prior (cited through the target's ref [11], labelled) and name the other target-cited priors ([28] spiking LSTM, [46]). Restate the denominator, e.g. "signed spikes 0 of 3+".
   - The `ahead` by design (a signed output in a spiking recurrent unit for speech) survives, because none of these signs its spikes. The usual-approach line and count must change.

2. **Major. A cited work is described as doing the opposite of what it does.**
   - Text (M06): "finds only a non-speech EEG decoder that splits spike polarities into separate inputs [[6]]". Ref 6 annotation: "non-speech spiking EEG decoder that separates spike polarities".
   - Evidence: Kumarasinghe et al. 2021 (Methods, spike encoding) write "the polarity of the spike train is not considered in the current analysis. Any temporal difference that reach either the positive or negative threshold value is encoded as a positive spike event." The paper is also missing from `papers_read_in_full` in extra.json, even though the Appendix lists it under "Read".
   - Fix: write "a non-speech EEG decoder that considers signed encoding thresholds but maps both polarities to positive spikes [[6]]", or drop [6]. Make the Read list match what was actually read.

3. **Major. LIPSFUS is miscounted as naming no augmentation.**
   - Text (M03): "Bulzomi et al. [[3]], Kanamaru et al. [[9]] and LIPSFUS [[10]] name no augmentation". Appendix: "crop and flip 1, no augmentation named 3".
   - Evidence: LIPSFUS (arXiv 2304.01080, Sec. "Data conversion and augmentation") says "a data augmentation process has been carried out". It shifts and enlarges the temporal window around the spoken word, 10 times per sample, and "A similar data augmentation process has been repeated" for the DVS data. That is a temporal augmentation of event lip data, published before the target.
   - "No time masking, 4 of 4" still holds. The breakdown is wrong, and the paper's "temporal data augmentation techniques have been less explored" deserves this counterexample.
   - Fix: "crop and flip 1; temporal window shift 1 (LIPSFUS); none named 2". In M03, say that the only earlier temporal augmentation on event lip data was a window shift, not masking.

4. **Major. M03 `ahead` does not meet the repetition rule, and the review does not say how it is met.**
   - Text: "Verdict: ahead by result: a technique from RGB lip reading [[11]] made to work on event data with a gain on the same split".
   - Evidence: the 70.1 to 75.1 gain (Table 3) is one run on one dataset, measured on the ANN only. The mask setting was chosen on test accuracy (Table 4; Sec. 3.4, "yielded the best accuracy"). The design itself, several time masks per sequence, is prior in RGB VSR [11]. So the component is a transfer, not a first demonstration of the technique. The rules require repetition across seeds, subjects or datasets for `ahead`, and the text must say which repetition is met. A transferred component shown once falls to `standard`.
   - Even so, the temporal-only gain is 70.1 to 73.1 (Table 3, baseline + temporal). Every 18-frame setting in Table 4 stays at or above 73.2. That is a consistent gain across settings, but on the same test set.
   - Fix: either downgrade M03 to `standard` ("transfer of RGB time masking [11]; a 3.0-point temporal-only gain on the ANN, one run, setting chosen on the test speakers"), or keep `ahead` and say explicitly which repetition qualifies (e.g. consistent gains across the Table 4 settings, and pooled over 10 unseen speakers), accepting that this is weak. Update verdict.json's position sentence ("both ahead") to match.

5. **Major. The SNN 200 vs ANN 100 epoch point is overstated and leaves out the authors' rationale.**
   - Text (Verdict): "The strongest overreach is the claim that the spiking network is as accurate as its ANN equivalent: the SNN trained for twice as many epochs (Sec. 3.5)". Claims section: "Parity with the ANN (Abstract) rests on unequal training".
   - Evidence: Sec. 3.5 gives the reason, "The enhanced data augmentation increases the convergence time, and SNNs also converge slower than ANNs." The schedule difference is real. But no result shows that the ANN would gain from 200 epochs, so "rests on" asserts a counterfactual as fact.
   - The review also cites the 73.2% mixed ANN-GRU (Table 5) as support. That model is a hybrid on a spiking frontend, and its training schedule is not stated. The authors give two explanations, "higher overfitting of the ANN, or the non-optimality of the mixed ANN-SNN training" (Sec. 4.3). The review credits only the second.
   - Fix: "Parity is shown only at unequal schedules (SNN 200 epochs, ANN 100; Sec. 3.5). The authors attribute this to slower SNN convergence, but no ANN on the 200-epoch schedule is reported, so parity at matched training is untested." Quote both of the authors' explanations for the 73.2%. In the Verdict, consider making test-set selection the lead overreach: it bears on every leaderboard claim, and the epoch gap bears only on the parity wording.

6. **Minor. "Trained identically" is an inference.**
   - Text: "adds 7.0 points over a stateful feed-forward backend trained identically (68.1% to 75.1%, Table 5)".
   - Evidence: Table 5 states only a shared frontend (Spiking ResNet-18). The paper gives no per-variant schedule.
   - Fix: "with the same frontend and setting (Table 5)".

7. **Minor. The Table 5 steps read as cumulative.**
   - Text: "SpikGRU 68.7%, reset gate added 70.6%, signed output added 74.2%".
   - Evidence: 74.2% is SpikGRU+, which adds the signed output to the one-gate cell without the reset gate. Both changes together give 75.1%.
   - Fix: "signed output alone 74.2%, reset gate alone 70.6%, both 75.1%".

8. **Minor. A concurrent DVS-Lip result is missing.**
   - MSTP++ (Tan et al., IEEE TNNLS, DOI 10.1109/TNNLS.2024.3440495, online 2024) reports 75.06% on the same split, per the TVTA 2026 comparison. It falls in the ±6-month window and, like MTGA, sits below 75.3%.
   - Fix: add it next to MTGA in the M03 state-of-the-art line and in `standing.basis`, labelled [concurrent]. The standing does not change.

9. **Minor. Satterlee 2025 [13] is cited only to illustrate an exclusion.**
   - Text (Appendix): "'SNN' meaning a Siamese network 2, e.g. [[13]]".
   - Evidence: it supports no claim. It is a 2025 work cited in a population whose prior cutoff is 2023-12, and it adds a 13th reference with three wiki links.
   - Fix: give the exclusion count without the citation, or keep it but make sure no reader takes it as evidence. It does no harm to the verdicts.

10. **Minor. Wrong location for the energy range.**
    - Text: "The 1.3x to 31x energy gain is modelled, not measured, as the authors state (Table 2, Sec. 5)".
    - Evidence: Sec. 4.2 gives "1.3x to 31x". Sec. 5 gives "1.2x to 31x". Table 2 spans 1.2-11x without fine-tuning and 1.3-31x with it.
    - Fix: cite Sec. 4.2 for 1.3x to 31x, or write "1.2x to 31x (Table 2, Sec. 5)". This is a small internal inconsistency in the paper and can be noted as such.

11. **Minor. Process wording appears before the Appendix.**
    - Text: "a keyword search over all source texts finds only ..." (M06) and "in the collection" (M03 and M06 usual approach).
    - Evidence: review-format rule 8 keeps pipeline vocabulary (keyword match/search, ledger, wiki) out of the body.
    - Fix: "no earlier speech decoder signs its spikes (Appendix)", leaving the search description in the Appendix.

12. **Minor. M06 `ahead` does not state its repetition.**
    - Text: "Verdict: ahead, by matched result and as the first spiking model above the best earlier ANN on event lip reading".
    - Evidence: the 7.0-point gain is one run on one dataset, with variants compared on the test speakers. The "first spiking model above the best earlier ANN" route is a valid first-demonstration basis, and the signed recurrent unit is new by design. Neither states the repetition the rules ask for.
    - Fix: base `ahead` on design plus first demonstration, and say that the 7.0-point margin is not ranked against seed spread. No counterexample found: no prior spiking speech decoder with signed spikes. Ternary-spike direct training (Guo et al., arXiv Dec 2023) is concurrent and non-speech; it can be named as [concurrent] context.

Count: 12 findings (5 major, 7 minor).
