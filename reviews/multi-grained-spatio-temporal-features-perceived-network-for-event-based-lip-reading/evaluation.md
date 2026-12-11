Evaluator: a language model separate from the writer

# Evaluation: Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading (cvf-tan22-dvs-lip-mstp)

Work dir: /home/user/lw/multi-grained-spatio-temporal-features-perceived-network-for-event-based-lip-reading/

## What was checked and holds

- Version: the source text is the CVPR 2022 open-access paper (pages 20062-20071 match Crossref for doi:10.1109/CVPR52688.2022.01946).
- Every target number checks out against Tables 1-3, Fig. 5 and Sec. 4.1: 72.10, 69.57, 69.49, 71.11, 68.84, 65.51, 63.40, 19,871, 14,896/4,975 samples, 30/10 speakers, 80 epochs, 25 fps intensity frames. Fig. 5 values: high-rate branch 70.41/70.65/70.19/70.05/69.93/69.49/69.37 and MSTP 70.85/71.86/71.88/71.90/71.82/72.10/71.68 at 60-240 bins.
- Arithmetic checks out: 3.26, 6.59, 7.75, 0.73, 1.45 (72.10-70.65), 2.53 (72.10-69.57), 0.99, 0.20, 6.17, 1.48, 0.48. The binomial SE at 72% on 4,975 samples is 0.64 points.
- Li et al. 2019 (ISCAS, doi:10.1109/ISCAS.2019.8702565, title matches) is not in the target's reference list. The notes support the review's details: 20 cm from a monitor, DAVIS 240C, 25 fps GRID, 40 ms bins, 51 words, 38.26% and 61.64%. The target's "first work to study event-based automatic lip-reading" (Sec. 1 contributions) is wrong against that study, as the review says.
- First-demonstration standing for M05: I found no earlier event-camera recognition of live speakers' lips. A neuromorphic face-analysis survey (arXiv 2402.11631) lists Savran et al. 2018, which does voice activity detection rather than word recognition, then Li et al. 2019 as the only pre-2022 event lip reader, and after that Bulzomi 2023, Kanamaru 2023, LIPSFUS 2023 and Yu et al. 2022 (see finding 9).
- Today's figure: EventLip (ACM MM 2025, pp. 8263-8272, authors and DOI confirmed with Crossref) reports 79.85% in its abstract. I found no higher overall DVS-Lip accuracy. The later results I found are all lower:
  - TVTA (2026): 77.49%
  - HFR-Lip: 77.06%
  - STCNet: 76.62%
  - SGRU: 75.3%
  - MTGA: 75.08%
  - MSTP++: 75.06%

  B-STCNet (PMLR 278, 2025) claims a state-of-the-art result on DVS-Lip without giving a number in its abstract. Audio-visual DVS-Lip-Audio results (86.41%, arXiv 2408.16564) are a different task and were rightly left out.
- DOIs and arXiv ids for SlowFast, Feng et al., Martinez et al., MTGA, SGRU and TVTA match their titles.
- Format: English only, and no pipeline words before the Appendix. The body passes the length gate. The `short` field has no slot codes.

## Findings

1. **Major.** The standing label contradicts the review's own central finding.
   - Text at fault: `verdict.json` / `<slug>.verdict.json` → `"standing": {"at_publication": "first of its kind", ... "prior_best": null}`.
   - Evidence: the review argues that Li et al. 2019 was an earlier event-camera lip reader (Verdict; "Where the claims outrun the evidence", first bullet). The standing field repeats the paper's own overclaim. What holds is narrower: this was the first result on DVS-Lip, a new benchmark, and the first event lip reading on live speakers. An earlier event lip-reading result does exist: 38.26% DVS-only and 61.64% after joint audio training, on 51 GRID words replayed from a monitor. It is not comparable.
   - Fix: set `at_publication` to "first result on its new benchmark (DVS-Lip); first event-camera lip reading of live speakers". Fill `prior_best` with "not comparable: Li et al. 2019, 38.26% DVS-only on re-recorded GRID (51 words, bag-of-words sentence score)" instead of null. Adjust `basis` to match.

2. **Minor.** The state-of-the-art conditions are unstated, and the value rests on an abstract.
   - Text at fault: "the best DVS-Lip accuracy today, 79.85% [[2]]" (Verdict), the two **State of the art:** lines, and "EventLip [[2]] at its abstract" (Appendix).
   - Evidence: the figure is correct and is the highest DVS-Lip value found. However, the protocol is not confirmed: official 30/10 split, event-only input, no extra pretraining data. TVTA (2026, read in full) does not list EventLip and calls 77.49% the state of the art. Reference [2] also lacks its pages (8263-8272).
   - Fix: write "79.85% overall accuracy on the DVS-Lip test split, as reported in the EventLip abstract (2025); the highest value reported, against 77.49% for TVTA (2026)" and add the pages. If the paper can be reached, read its results table and name the split and input.

3. **Minor.** The M06 gain compares each model at its own best setting. The matched-bin gap is smaller.
   - Text at fault: "its gain over the best single branch is 1.45 points, not the 2.53 of Table 3, once the high-rate branch runs at its own best bin" (Verdict, M06).
   - Evidence: 1.45 compares MSTP at 210 bins (72.10) with the high-rate branch at 90 bins (70.65). At the same 90-bin high rate, Fig. 5 gives MSTP 71.86 against 70.65, a gap of 1.21<!--calc-->. That is below two binomial SEs (1.27), while 1.45 is just above.
   - Fix: add one clause: "1.21 points at the same 90-bin setting (Fig. 5)<!--calc-->".

4. **Minor.** An inference is stated as fact.
   - Text at fault: "all bins being chosen on the test speakers" (Verdict) and "the 210-bin headline, picked on the test speakers" (M06).
   - Evidence: the paper describes only a training and a test split (Sec. 4.1), and Fig. 5 reports test accuracy for each bin. It never says how the bin was selected.
   - Fix: "no validation split is described (Sec. 4.1), and Fig. 5 reports test accuracy for every bin, so the 210-bin setting was in effect selected on the test speakers."

5. **Minor.** The M06 `standard` verdict needs its rule stated.
   - Text at fault: "Verdict: standard; a transferred design shown once, with a modest gain."
   - Evidence: SKILL step 4 says that a component which existed elsewhere and is first made to work for this task is `ahead` under (b) or (c), not `standard`. Rule (a) could also apply, because no earlier event lip reader (0 in the collection, and Li et al. outside it) uses two rates. `standard` is defensible, but the review should give the reason. Rule (a) rests on one earlier study, and the dual-rate design is SlowFast's. Rule (b) fails because there is no prior result on DVS-Lip, and the in-paper gain (1.21-1.45) has no run spread and was selected on test data.
   - Fix: replace the clause with that reasoning in one sentence.

6. **Minor.** The dataset-first contradiction is overstated, and it conflicts with the Verdict.
   - Text at fault: "The claims of the first event-based lip-reading work (Sec. 1) and dataset (Sec. 4.1) are contradicted by Li et al. [[3]]".
   - Evidence: the Verdict itself grants that "the first live-speaker corpus is the defensible claim". Li et al. re-recorded GRID from a monitor and presented no new public benchmark of live speech.
   - Fix: "The claim of the first event-based lip-reading work (Sec. 1) is contradicted by Li et al. [[3]], uncited, who trained a DVS lip reader on an event re-recording of GRID in 2019; the dataset claim (Sec. 4.1) holds only as the first live-speaker event corpus."

7. **Minor.** The wrong rate is named as the cap.
   - Text at fault: "replayed video caps temporal detail at the display rate, and their 40 ms bins match it (Sec. II.C)".
   - Evidence: Li et al. quote "The original 25fps frame rate is preserved". The cap is the 25 fps source frame rate. The monitor's refresh rate adds events of its own but no lip detail.
   - Fix: "replayed video caps lip motion at the source's 25 fps, and their 40 ms bins match it".

8. **Minor.** The M05 denominators are inconsistent.
   - Text at fault: "Of the 8 event-camera lip-reading decoders in the collection, 0 predate the paper (Appendix)" (M05), against the M05 Appendix entry "6 [later] decoders included". The same mismatch appears in `extra.json` M05 `design_counts` ("8 event-camera lip-reading decoders").
   - Evidence: Kanamaru et al. and LIPSFUS enter only the M06 decisions. The M05 Appendix says they "enter through the paper-text keyword records".
   - Fix: either add both to the M05 decisions, giving 8 later decoders, or write "6 of 6" in M05 and note in the Appendix that M06 uses 8.

9. **Minor.** A near-window candidate is missing from the decisions.
   - Text at fault: "Earlier: 0; [concurrent]: 0." (M05 Appendix).
   - Evidence: Yu, Wang, Chen, Tie, Guo, "Multimodal Learning of Audio-Visual Speech Recognition with Liquid State Machine" (ICONIP 2022, held Nov 2022; doi:10.1007/978-981-99-1645-0_46) frames its task as "multimodal lipreading based on Dynamic Vision Sensors". It is cited as an event-based audio-visual speech recognition network by the neuromorphic face survey and by arXiv 2408.16564. It falls inside or just after the ±6-month window and has no include/exclude decision. It cannot remove M05 `ahead`, which is judged against prior work.
   - Fix: add a decision for it, labelled [concurrent] or [later] by its first-public date, and update the concurrent count.

10. **Minor.** The slots violate the count rule.
    - Text at fault: `<slug>.slots.json` M05 and M06: `"matched": null, "n": 8`.
    - Evidence: the brief and the rules say "int n only when matched is set".
    - Fix: set `matched` to the design count, for example 0 earlier two-rate designs, or set `n` to null.

11. **Minor.** The usual-approach count describes later work, not the field at the target's time.
    - Text at fault: the table cell "One event-frame rate per network (0 of 8 earlier in the collection; outside it, 40 ms bins)" (M06).
    - Evidence: the denominator 8 counts later studies. At the target's time, the usual design is shown by 1 of 1 earlier event lip reader (Li et al., one 40 ms rate), plus the single-input event baselines.
    - Fix: "One event-frame rate per network (1 of 1 earlier event lip reader, Li et al.)".

12. **Minor.** M12 has a state-of-the-art cell that does not fit its slot.
    - Text at fault: the M12 row "79.85% DVS-Lip accuracy [[2]]".
    - Evidence: M12 is the evaluation protocol slot, and an accuracy is not a protocol result. The checklist allows a state-of-the-art cell only for the same task and condition.
    - Fix: set the M12 `sota` cell to "–".

13. **Minor.** JSON fields contain process notes and script names.
    - Text at fault: `extra.json` → `verification_status.gates`: "verify_quotes, audit_tally, check_review", and the open item "EventLip's 79.85% DVS-Lip accuracy is taken from its abstract ...".
    - Evidence: writer lessons ban tool or script names and process notes in JSON values.
    - Fix: drop the script names. Rephrase the open item as a plain citation fact ("EventLip 79.85%, ACM MM 2025, abstract").

13 findings (1 major, 12 minor).
