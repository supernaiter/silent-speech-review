# Triage of the evaluation

Review: Weng & Kitani, BMVC 2019 (arXiv:1905.02540). Accepted 17 of 19 findings, plus both caller decisions; rejected 2; none left unverified. No verdict changed: M03, M06 and M12 remain standard. The reasons for M06 and M03 are restated.

| # | Status | Evidence | Where applied |
|---|---|---|---|
| D1 Stafylakis 2018 [concurrent] | applied | Crossref 2018-11-01 and arXiv 2018-11-03, against the target's 2019-05 and a month-level window. 84.07 is below 84.33. | Appendix dating sentence. M12 verdict clause: "in the [concurrent] window [6] already reached 84.33% (inference)". It is not phrased as a missed citation. |
| D2 Weng 1903.09616 separate study | applied | 1903.09616 is a separate study. It has RGB input (l. 114, l. 394), a Bi-GRU back end (Table 1), Kinetics as the second round (l. 105), and 82.07%. Notes c10 and c11 were added. | M06 sentence: "the first author's earlier study ran the same two-stream I3D and two-round recipe with RGB input and a Bi-GRU, at 82.07%". Appendix: "a separate same-group study, not a version". refs.json note. |
| 1 | applied | §1 l. 123 states the conjunction (note t40). Contribution (1) (t38) is refuted by EF-3. §1 l. 120 (t1) is refuted by [7]-[9]. No prior pairs flow with deep 3D: of the 6 flow users, none is deep 3D. | Verdict: "pairing deep 3D with flow was new, but the separate ... claims fail". M06 now refutes contribution (1) and the §1 flow sentence, and says "Pairing the two ... (§1, §8) had no prior (Appendix)". Claims bullet 1. Appendix flow topic. verdict.json short and position. slots M06 note. |
| 2 | applied | Tian 1701.04224 l. 226: "pre-trained VGG-16" (p15). It is prior in the population, and the regex missed it. Burton 1810.10597 runs classifiers. It was added to tools/rescue.json under the same rule as LRW-1000, so the population is now 610, with prior 174. Kinetics: 0 of 174. | M03 usual approach is "no Kinetics named, 174 of 174", plus "ImageNet-trained 2 of 174 on reading [Tian, Burton]". All 173/609 counts became 174/610 in the body, the Appendix, the audits (build_audits.py), extra.json, slots.json and plan.json. The tian2017auxiliary ref was added. Its DOI 10.48550/arXiv.1701.04224 was checked on DataCite, because arXiv DOIs are not in Crossref and the Crossref query returned 429. |
| 3 | applied | As in D2. The second pre-training effect, 57.45 against 77.52 (1903.09616 Table 1), was recorded as note c11 and in the M03 audit. It is not in the body because of the character budget. | M06 sentence, Appendix, refs note. The earlier M03 sentence on "the only earlier Kinetics use" was cut for budget; the M03 verdict refers to the Appendix. |
| 4 | applied | As in D1. | Appendix. M12. The second open item was dropped from extra.json. |
| 5 | applied | 2406.12233 uses vq-wav2vec tokens (s3) and a three-seed mean (s2). | M06 SOTA: "visual input at test but audio-token supervision in training". M03 SOTA: "targets from a pre-trained audio quantiser (vq-wav2vec) and no external image or video pre-training". Verdict last sentence: single run count against three-seed mean, audio tokens. verdict.json. |
| 6 | applied | Contribution (2) (t39), §1 over-fitting (t41) and §7.2 (t24). | M03: "As the authors state (§1, §7.2), pre-training is what makes depth work"; the confound stays as the review's point. Verdict: "As the authors state, M03 carries the result". |
| 7 | applied (bullet dropped) | Table 2 (g) against (b) is -1.54; (h) against (f) is +1.41. "Comparable" is fair. | The flow-versus-grayscale bullet was removed. |
| 8 | applied | 84.07 - 82.93 = 1.14 and 84.07 - 81.52 = 2.55. | M06: "the 1.14 to 2.55-point gain over single streams (inference)". verdict.json. |
| 9 | applied | The complement of the flow mentions is not a pixel-frame count. | M06 usual approach: "163 of 174 prior lip-reading decoders name no optical flow (complement of 11 mentions; 6 used flow on reading)". Audit usual_approach design and note. extra.json. |
| 10 | applied | The process sentence was in paper_facts. | extra.json verification_status.paper_facts now holds paper facts only. |
| 11 | applied | Uses the published yardstick wording. | M03 verdict line, slots M03 note, verdict.json short. |
| 12 | applied | The LRW paper Sec. 3.1: MT-3 has 2D conv1 towers. | M06: "3D VGG-M variants (EF-3 fully 3D)". refs note. plan.json reading note. |
| 13 | applied | cvf-zhang19-stfcsl: "The model is pre- trained on ImageNet" (c8). w2944749979-turkishcnn: "AlexNet and GoogleNet pre-trained CNNs" (c9). Both are concurrent in the population. | Appendix: "[Concurrent] 29: ... ImageNet-trained front end 4 on reading (pattern hits 2)". M03 audit. LRW subset concurrent count is 2 on reading. |
| 14 | applied | intech2011_avsr: "We defined the set of features based on OFA and analyzed the performance of the lip reading system trained on our data corpus" (p16). This is the authors' own use. | Flow topic: used 6, mention 5. Body "6 of the 174". Audit lists. Appendix. |
| 15 | applied | The population uses doi-10.1007-978-3-319-54184-6_6. | refs.json chung2016lrw pid is now a list of both ids. |
| 16 | applied | §3.1.4 concatenates features before the Bi-LSTM (t21). | "Feature-level fusion helps". |
| 17 | applied | The paper states no run count (t30). | slots M12 choice: "LRW top-1, no run count". |
| 18 | rejected | Optional. [15] is the only [later] read value between the target and the state of the art. It also backs open item 2 (the backbone mislabelled as 3D ResNet34). The read-budget WARN comes mainly from reused published tables. | none |
| 19 | rejected | audit_tally.py fixes ROLES = ('target', 'sota', 'prior'). A "concurrent" role fails the tally. The entries already carry timing "concurrent", which records the label. | none (the M03 and flow audits gained concurrent reads c8-c11 with timing "concurrent") |

Gates after triage:
- check_review: 0 FAIL, 1 WARN (read budget). Body is 6,979 characters.
- verify_quotes: 68 found, 0 missing.
- audit_tally --write: run on all 4 audits.
- claims.md was refilled from claim_table.py, and compact.md was regenerated.
