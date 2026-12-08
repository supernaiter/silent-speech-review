# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | §4 Datasets: "LSR3-TED tend to have high variance"; §4.2 smaller eval set (notes t92, t55). Gain now rests on both test sets (Table 1). | Verdict sentence 3; claims bullet 3 |
| 2 | applied | Run-spread matches: 5, one a perception study (audit note); 4 AVSR systems, 2 large-vocabulary, below the three the "behind" rule needs. Population labelled as including perception studies (upper bound). | M12 usual approach and verdict paragraph; Appendix M12; audit note |
| 3 | applied | Xu et al. 2020 (CVPR, P3D front end, target ref. 32) was dated "unresolved" by a year-only rule; the rule now counts a year as prior when the whole year lies more than six months before the target. Recount: 581 prior, 3D convolution 84, (2+1)D 3 (one mouth front end); M12 prior 105, SNR 54, babble 40. | Appendix M06/M12; M06 and M12 counts in text; slots.json; audits; extra.json |
| 4 | applied | Target §1 "extended to video inputs in [12, 13]" and §2 [12, 20, 21]; TimeSformer and VTN 2021-02 are prior, ViViT concurrent (notes t93, t86). | M06 section; Appendix M06 |
| 5 | applied | "First" replaced with "no prior match (M06, Appendix)". | verdict.json short |
| 6 | applied | SynthVSR 16.9% with LM, 18.2% without (Sec. 4.6, notes s2); Ma et al. decode with a transformer LM (notes p9). | M06 state of the art; claims bullet 2 |
| 7 | applied | Extended version's 17.0% is [concurrent]; Appendix supports "beat every prior figure" only. | Claims bullet 1 |
| 8 | applied | "At matched data scale" dropped; slots cell now says "LRS3 fine-tuned". Batch-size comparison not added (length). | M06 state of the art; slots.json M06 sota |
| 9 | applied | Chang 2022 App. F: LRS3 models trained 35k steps after initialisation from YouTube weights (notes c5). | M12 state of the art |
| 10 | applied | §4.3 presents the extra parameters as a benefit; "concedes" changed to "notes". | M06 section |
| 11 | applied | Range −0.3 to +0.7 on YTDEV18 (Table 2). | Verdict sentence 4 |
| 12 | applied | Tier set to "pattern match (unique studies, prior)" as in the published review. | slots.json M06, M12 |
| 13 | applied | 492 of the 581 prior studies match no counted design (audit note). | Appendix M06; audit note |
| 14 | partly applied | Braga et al. 2020 and Braga and Siohan 2021 (target refs. 33, 34) named. Rose et al. 2021 left out: it is [concurrent] and adds a reference the body would not cite. | Appendix M06; audit note |
| 15 | applied | Process wording removed from verification_status (gates "passed", claim table "complete"). | extra.json, row JSON |
