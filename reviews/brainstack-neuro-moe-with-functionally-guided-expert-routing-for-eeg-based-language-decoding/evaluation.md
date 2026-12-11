Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arXiv 2601.21148v1 (first public 2026-01-29), checked against the source PDF text layer (10 pages, no appendix or supplement). Files evaluated: the review .md, verdict.json, slots.json, the review .json, extra.json, both audits, claims.md, notes.json, linkedin.txt. Citations checked against Crossref and the arXiv API.

What holds: the 7-of-10 subject count (S05, S06, S08 lost in Table 2), the 0.19 / 6.18 / 7.90 point differences, the 4-help/6-hurt per-subject split, the 1.82-15.58 point range over the global expert, the 25-hour imagery estimate (60,000 x 1.5 s), the S04 Table 2/3 mismatch, the r = 0.56 occipital correlation, the absent cross-subject and Thinking Out Loud results (the arXiv PDF has no appendix), CTNet being uncited (not in the 55-item reference list), Zoumpourlis and Patras being ref. 55. All seven DOIs and arXiv ids match their titles, venues and years. FAST (arXiv v1 2025-04-02) is correctly prior. A search of the included prior population's main text for region-, hemisphere- or branch-wise encoders gave no second region-partitioned decoder, so the M06 "1 of 62" count stands.

## Findings

1. **Major. Standing names the wrong best earlier architecture.**
   Text: "on the same held-out sessions it leads TCNet, the best earlier architecture the authors re-ran, at 29.50%, and its own uncited CTNet global expert [[2]] alone at 35.50%" (Verdict); same in `standing.basis` and linkedin.txt ("The best earlier architecture they re-ran on the same sessions, TCNet, scores 29.50%").
   Evidence: CTNet (Sci. Rep. 2024, [2]) is an earlier published architecture, and the authors re-ran it alone on the same held-out sessions: Table 3, "Global only-CTNet 1.01M ... 35.50%". By the review's own identification of the global expert as CTNet, the best earlier architecture on these sessions is CTNet at 35.50%, not TCNet at 29.50% (TCNet is only the strongest *baseline* in the authors' framing, §3.3).
   Fix: "on the same held-out sessions its best earlier comparator is CTNet [2], re-run alone as the global expert, at 35.50% (Table 3), a lead of 6.37 points <!--calc-->; the strongest baseline the authors name, TCNet, scores 29.50%." Update `standing.basis` and linkedin.txt to match.

2. **Major. "Most" of the gain over TCNet is not CTNet.**
   Text: "**Baselines.** Most of the +12.37 points over TCNet (§3.3) is the uncited CTNet, not itself a baseline."
   Evidence: CTNet alone 35.50% minus TCNet 29.50% = 6.00 points, i.e. 49% of 12.37; the remaining 6.37 points come from the rest of the system (Table 2, Table 3).
   Fix: "About half of the +12.37 points over TCNet (§3.3), 6.00 points, is the uncited CTNet run alone (Table 3), which is not itself a baseline <!--calc-->."

3. **Major. The attribution "the gain belongs to the training objective, not to functional modularity" goes beyond Table 3.**
   Text: Verdict: "The paper's own ablation undoes its title claim: without distillation the seven regional experts and the gate add 0.19 points over the global expert alone (Table 3), so the gain belongs to the training objective, not to functional modularity."; claims section "**Modularity.** The conclusion credits anatomical modularity (§4); Table 3 credits distillation."; `short` "its ablation credits distillation, not the brain-region experts"; linkedin.txt "The gain comes from training, not from the modular design."
   Evidence: The distillation term (Eq. 11) is defined from the global expert *to the regional experts*; it does not exist without them, so the ablation shows an interaction, not that modularity contributes nothing. With distillation in place, the partition still matters: the 5-region variant scores 37.19% against 41.87% for seven regions (Table 2, §3.3), a 4.68-point difference the review cites only as support for FAST. No row applies the same distillation to non-anatomical channel groups or to the global expert alone (the review itself asks for this under "What the field needs next"), and no row carries a spread, while Fig. 5 reports "large seed-dependent fluctuations" for weak subjects. The supported statement is narrower.
   Fix (Verdict): "The paper's own ablation weakens its title claim: without distillation the seven regional experts and the gate add 0.19 points over the global expert alone (Table 3) <!--calc-->, so the regions help only when the global expert distils into them, and no ablation separates that distillation from the anatomical partition." Adjust the claims bullet ("Table 3 shows modularity helps only together with distillation"), `short` ("its ablation shows the brain-region experts help only with distillation") and linkedin.txt accordingly.

4. **Minor. The M03 `standard` verdict rests on a prior read only at its abstract, and its design differs.**
   Text: "Intra-ensemble distillation between EEG networks dates from 2022 [[4]]" and Appendix "Read: [[4]] at the abstract"; extra.json lists "arXiv 2211.11460 (abstract)" under `papers_read_in_full`.
   Evidence: rules.txt: "Do not rest a verdict on a paper you have not read." Within the declared population distillation is 0 of 62 (Appendix), so the verdict depends entirely on [4]. The abstract quote describes "collaborative exchange of knowledge between the models of the ensemble", i.e. peer distillation among homogeneous ensemble members, not top-down distillation from a global network to region-restricted networks. The target also cites general ensemble distillation (ref. 12, Du et al. 2020).
   Fix: Read the method section of arXiv 2211.11460 (loss definition), record the passage in notes and `read_fulltext`; then state in the M03 section that `standard` rests on the any-signal precedent (motor-imagery EEG) because 0 of 62 in-population studies use distillation, and name the difference (peer vs. global-to-regional). Move the abstract-only entry out of `papers_read_in_full` or read the paper.

5. **Minor. Missed internal inconsistency in the routing analysis.**
   Text: none; the review discusses Fig. 4 only through the occipital r = 0.56.
   Evidence: §3.3: "Fig. 4(b) further shows that high-performing subjects (e.g., S05, S09) assign greater weight to Temporal and Occipital experts", while the same section lists S05 among "low-performing subjects (e.g., S05, S06, S08)" with "S05: 10.13%", the lowest BrainStack score in Table 2.
   Fix: add to "Where the claims outrun the evidence" (What is decoded bullet): "§3.3 calls S05 both low-performing (10.13%) and high-performing when reading the Fig. 4(b) routing weights."

6. **Minor. "wet-electrode" is not in the paper.**
   Text: M13 cell "128-channel wet-electrode laboratory system; 1.06M parameters".
   Evidence: §3.1 says only "128-channel Neuroscan system at a 1000 Hz sampling rate"; no notes entry mentions electrode type.
   Fix: "128-channel Neuroscan laboratory system; 1.06M parameters".

7. **Minor. Own arithmetic without `<!--calc-->`.**
   Text: Verdict "add 0.19 points over the global expert alone (Table 3)"; slots notes "0.19 points", "Removing distillation costs 6.18 points".
   Evidence: 35.69 - 35.50 and 41.87 - 35.69 are the reviewer's subtractions; the paper states neither.
   Fix: add `<!--calc-->` before the full stop of the Verdict sentence (as in fix 3).

8. **Minor. The homogeneous-row mismatch is understated.**
   Text: "The homogeneous row differs between Tables 2 and 3 on S04 (23.37% against 26.75%)."
   Evidence: the averages also differ, 32.78% (Table 2, "BrainStack Homo") against 33.12% (Table 3, "Homogeneous-CTNet"); each average is consistent with its own S04 value, so two different runs are reported as one variant.
   Fix: "... on S04 (23.37% against 26.75%) and in the mean (32.78% against 33.12%)."

9. **Minor. The decoding-window concern can cite the paper's own figure.**
   Text: "The word is shown for 1 s before 1.5 s of silent repetition and the decoding window is not stated (§3.1)."
   Evidence: Fig. 3 caption describes attribution "in response to the input stimulus ... from 100ms to 900ms", which suggests stimulus-locked epochs that may overlap the 1-s display; this strengthens the visual-trace alternative to the occipital result.
   Fix: append "; Fig. 3 shows attributions 100-900 ms after "the input stimulus", inside the 1-s display if the stimulus is the shown word."

10. **Minor. linkedin.txt wording and link.**
    Text: 'a "brain-region mixture of experts"'; link `.../reviews/brainstack-neuro-moe-...`.
    Evidence: the quoted phrase is not the paper's wording (the paper says "functionally guided neuro-mixture-of-experts (Neuro-MoE)"); the review path is not on origin/main yet. The post also carries the errors of findings 1 and 3; its other claims (7 of 10 subjects, 0.19 points, FAST ten months earlier, EEG2TEXT 2024, missing appendix results, display before repetition) match the review and the paper.
    Fix: drop the quotation marks or quote the paper's phrase; post only after publication; apply fixes 1 and 3.

Format checks passed: English only; no banned or pipeline vocabulary before the Appendix or in the JSON values; body (Verdict to before Appendix, table included) about 6,900 characters; `short` has no slot codes; no M12 section; all State of the art cells "–" (no same-task result exists); prior/[concurrent]/[later] labels correct.

Count: 10 findings (3 major, 7 minor).
