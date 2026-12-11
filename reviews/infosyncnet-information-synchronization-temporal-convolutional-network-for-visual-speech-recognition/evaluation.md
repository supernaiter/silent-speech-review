Evaluator: a language model separate from the writer

# Evaluation: InfoSyncNet (arxiv-2508.02460)

Scope: review .md, verdict.json, slots.json, .json, M06 audit, claims.md, notes.json, plan.json. Source: wiki text of arXiv 2508.02460v1 (the only version; arXiv API, first public 2025-08-04). check_review.py on the current files: 0 FAIL, 0 WARN, body 6,921 characters.

Checks that passed: every number in the body matches the target (Tables 1-5, Sec. IV-A/B/C, Eq. 17) and the cited tables of Li 2022 (Table 8, 58.17% with word boundaries), Ma 2022 (Table 3: 90.4 / 91.6 no WB; 92.1 / 93.4 WB; Table 2: 92.8 Student 2), SyncVSR (Table 1: 95.0 ± 0.0 LRW WB; 58.2 ± 0.0 CAS-VSR-W1K), SwinLip (Table 10: 59.41 WB, Bi-GRU), TD3Net (Table 1: 59.20 ± 0.11 WB; same value in v1 of 2025-06-19). All <!--calc--> arithmetic is right (2.55, 1.37, 1.18, 0.85, 0.73, 1.84, 0.71, 2.5, 23x, ~0.05 target under ε = 0.95, N = 500). [concurrent] labels are right: SwinLip arXiv v1 2025-05-07 (also Neurocomputing 639, July 2025), TD3Net v1 2025-06-19, both within 6 months of 2025-08-04. All four DOIs resolve to the stated titles and pages; the five arXiv ids match their titles. LRW-1000 standing "today" holds within the collection (no later result above 60.72 found; MVIB-Lip 2025 reports 42.1). Excluding SyncVSR from the LRW-1000 anchor does not change the standing (60.72 vs 58.2 leaves 2.5 points); M13 "not reported" is right (no parameter or FLOP count anywhere in the paper).

## Findings

1. **major — missed and misclassified read prior with the target's design (M06 "design is not new" rests on a closed-access paper only).**
   Text: "Self-attention before a TCN on the visual stream appeared once before: Koumparoulis and Potamianos combined a Transformer encoder with a TCN [[7]], [[4]]" and Appendix "self-attention before a TCN on the visual stream 1 of 126 [[7]]".
   Evidence: LiRA (arXiv 2106.09171, Interspeech 2021, in the collection and in the audit population) uses a 3D-conv + ResNet-18 front end, then "a set of conformer blocks ... (6 blocks for LRW ...)", "nhead = 4" multi-head self-attention, and for word-level lip reading "we add a MS-TCN followed by a linear classifier ... on top of the encoder" (Sec. 2.1, 3.4, 3.5; LiRA-Supervised 87.4%, LiRA-FineTuned 88.1% on LRW, Table 1). That is six self-attention blocks between the visual front end and a TCN, the target's layout. The audit labels it "no self-attention combined with a TCN back end (keyword passage: mention, comparison table or other design)". Koumparoulis 2022 is closed access (OpenAlex: closed); its abstract says only that the back end "includ[es] a Transformer encoder", and TD3Net Sec. 2.2 says "combines a transformer encoder with TCN" without order; "before" is taken from the target's table label "TransformerTCN". The deciding design precedent should be a read paper.
   Fix: relabel LiRA as "self-attention before a TCN on the visual stream" (prior count 2 of the population, not 1); cite LiRA as the read deciding prior for "the design is not new"; describe Koumparoulis as "a Transformer encoder combined with a TCN in the back end (target Table 1; TD3Net Sec. 2.2)" without asserting order; replace "appeared once before" with "appeared at least twice before"; update audit design_counts, slots.json matched, Appendix and the Usual-approach count.

2. **major — the `ahead` is placed on a component the review itself says does not carry the gain.**
   Text: "Most of the lead is not the attention layers: without them the pipeline scores 59.54%, 1.37 points above the earlier best, and the layers add 1.18 (Table 3). The gain is carried by the DC-TCN recipe with word boundaries [[5]] ... applied to LRW-1000, plus the layers. ... Verdict: ahead, by result on LRW-1000, not by design", while M03 (the recipe) is `standard`.
   Evidence: SKILL step 4: "If the paper's headline result was the best of its time, at least one component is `ahead` under (b) or (c): find which one carries the gain"; rule (b) covers "a component that existed elsewhere but is first made to work for this task at this scale". InfoSyncNet* (no attention layers) at 59.54% already beats the best prior 58.17% by 1.37 points, more than ten times the 0.11-point spread the review uses; the recipe of [5] was evaluated on LRW only. The 1.18-point layer increment is one run with no spread of its own.
   Fix: mark M03 `ahead` (b) on LRW-1000 (DC-TCN + word boundaries + mixup + label smoothing, time masking off: 59.54 vs 58.17 [2], 1.37 points) and state M06 as `ahead` only as the increment that lifts the system to 60.72, or keep M06 `ahead` but say in the Verdict and the M06 section that the result credit is shared with the recipe and that the layer increment itself is unrepeated. Either way the table and slots.json must agree with the prose.

3. **major — LRW standing uses a self-distilled model as "single model" and misses a stronger matched prior.**
   Text (Verdict): "on LRW its 92.0% sat below the earlier 92.8% single model of the recipe it builds on [[5]]"; Appendix: "self-distillation or ensembles [[5]] reported separately"; M06: "On LRW the system is level with that recipe, 91.98% against 92.1%".
   Evidence: 92.8% is "Student 2" after two self-distillation rounds (Ma 2022 Table 2), which the review's own Appendix puts in a separate condition; the matched single-model value from [5] is 92.1%. A stronger matched prior exists: Xiang, Mamut, Yadikar, Ibrahim, Ubul, "The Collaboration of 3D Convolutions and CRO-TSM in Lipreading", ICASSP 2024, doi:10.1109/ICASSP48485.2024.10446453, listed in SwinLip's LRW comparison table, word-boundary group, as "ResNet18 + DC-TCN + WB + CRO-TSM [59] 92.4" and in LipGen (arXiv 2501.04204) Table "ResNet-18+DC-TCN+cro-TSM [31] 92.4%". [concurrent] SwinLip itself reports 92.43% (DC-TCN + WB), also above 92.0. "Below" and "level" in the same review describe the same comparison two ways.
   Fix: Verdict: "on LRW its 92.0% sat below the best earlier single model with word boundaries, 92.4% (CRO-TSM, ICASSP 2024, as reported in SwinLip and LipGen), and the recipe's own 92.1% (92.8% self-distilled) [5]; SyncVSR reaches 95.0% with audio-token training targets [6]". Add the CRO-TSM reference with the note "result as reported in SwinLip and LipGen" and make the M06 sentence consistent ("0.1 below the recipe's 92.1%, 0.4 below 92.4%"). Update verdict.json prior_best.

4. **minor — SyncVSR handling is inconsistent and the "video-only" label is wrong.**
   Text: "2.55 points above the earlier video-only 58.17% [[2]]"; short: "beat the best earlier 58.17%"; verdict.json basis: "... Table 1 of SyncVSR ... all with word boundaries".
   Evidence: SyncVSR is also video-only at test; it differs by audio-token targets in training. Its 58.2% is higher than 58.17%. SyncVSR Table 1 does not state whether its CAS-VSR-W1K column uses word boundaries (only LRW has separate WB columns), so "all with word boundaries" is not supported for it. The review uses SyncVSR as the LRW state of the art while dropping it from the LRW-1000 anchor; the separation is defensible but must be named.
   Fix: "2.55 points above the best earlier result trained on word labels alone, 58.17% [2], and 2.5 above SyncVSR's 58.2% with audio-token training targets [6]"; short: "beat the best earlier 58.2%"; remove SyncVSR from "all with word boundaries" in verdict.json basis or add "(word-boundary use not stated)".

5. **minor — "not discussed in Sec. II" is wrong.**
   Text: "at 89.5% on LRW in the paper's Table 1 and not discussed in Sec. II".
   Evidence: Sec. II: "Koumparoulis et al. [14] adopted the EfficientNetV2 network [29] to further reduce the front-end's complexity."
   Fix: "discussed in Sec. II only for its front end, not for its Transformer-plus-TCN back end".

6. **minor — population and denominator are mislabelled.**
   Text: "123 of 126 earlier word-level LRW / LRW-1000 decoders" (body); Appendix "word-level lip-reading decoders whose main text names LRW ...".
   Evidence: the included prior population contains sentence-level and audio-visual systems that are not word-level LRW / LRW-1000 decoders, e.g. "Lip Reading Sentences in the Wild", "End-to-End Audio-Visual Speech Recognition with Conformers", "Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer", "DCIM-AVSR", "Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits", "Visual Speech Recognition for Kannada Language Using VGG16". The denominator counts studies that name LRW, not word-level decoders.
   Fix: either restrict to studies reporting a word-level LRW / LRW-1000 result and recount, or relabel the body count as "of 126 earlier lip-reading studies that name LRW or LRW-1000" and give the word-level subset in the Appendix.

7. **minor — weak-baseline confound needs the spread and a likely cause.**
   Text: "This 0.85-point shortfall exceeds the 0.73 points credited to the layers<!--calc-->, and no parameter-matched DC-TCN is run."
   Evidence: the point stands (0.85 is about eight times the ~0.1-point LRW spreads in SyncVSR Table 1 and TD3Net Table 1), but the review does not say so, and Ma 2022 also uses "variable-length augmentation [3] for all experiments" (Sec. 3), which the target does not list (Sec. IV-A).
   Fix: add "about eight times the 0.1-point three-run spreads reported on LRW [4], [6]<!--calc-->" and "the target does not list the variable-length augmentation the recipe uses" as the specific difference.

8. **minor — an unsupported cost claim is not flagged under M13.**
   Text: M13 row "No parameter or FLOP count | Not stated".
   Evidence: Sec. IV-C: "These strategies address challenges ... while maintaining computational efficiency." No cost figure anywhere. Field norm: TD3Net, SwinLip and Koumparoulis report parameters/FLOPs.
   Fix: add the quote to the "outrun" bullet on robustness, and in the M13 row write "Parameters and FLOPs reported by comparable back-end papers [3], [4]" instead of "Not stated".

9. **minor — venues out of date.**
   Text: ref 3 "*arXiv preprint*, 2025" (SwinLip); ref 8 "*arXiv preprint*, 2020" (Chen et al.).
   Evidence: arXiv journal_ref for 2505.04394: "Neurocomputing, Volume 639, 28 July 2025, 130289"; Chen et al. appeared at Interspeech 2021 (the collection holds isca-chen21k_interspeech).
   Fix: cite Neurocomputing 639, 130289 (2025) and Interspeech 2021, keeping the arXiv ids.

Count: 9 findings (3 major, 6 minor).
