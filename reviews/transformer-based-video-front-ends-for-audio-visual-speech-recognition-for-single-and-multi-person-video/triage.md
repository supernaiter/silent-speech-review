# Triage of the evaluation (19 findings)

| # | Decision | Evidence (own check) | Where applied |
|---|---|---|---|
| F1 | accepted | arxiv-2109.09536 v1 is 2021-09, inside the 2021-07 to 2022-07 window and labelled [concurrent]. The M06 verdict now rests only on the confound: front-end type is never separated from size. | Verdict sentence 1; M06 section; slots M06 note; verdict.short |
| F2 | accepted (verdict change M12 behind -> standard) | The four prior AVSR matches are: Makino 2019, with test-set 95% CIs after Vilar (its ref. [31]); Sterpu 2020, which repeats each experiment 5 times; Talle 1999, a monosyllabic word recognizer; and Makkook 2007, a thesis with word recognition rates. Only two are large-vocabulary, below the rule of 3. | Verdict sentence 4; M12 section; slots M12; extra.json verdicts; dropped-interval point added to "Where the claims outrun the evidence" |
| F3 | accepted | arxiv-2312.10088 Appendix F, Table 28: "Conformer CAT clean 0.92 ± 0.26" and "Conformer CAT 0db 1.9 ± 0.36"; VGG front end on 32x32 crops; 100,000 h. Whisper-Flamingo's "LP Conformer [28]" row points to this TMLR paper. | M12 state of the art; slots M12 sota; new reference chang2022robustness; audit state_of_the_art and read_fulltext; notes c1 to c5 |
| F4 | accepted | notes t72: the paper gives no seeds or run count. | M12 usual approach ("no interval or run count"); slots M12 choice |
| F5 | accepted | arxiv-2302.10915 §5.1 attributes the gain to "training efficiency"; its "not necessary" covers 3D CNNs and ViTs alike. ViT and VGG share the 90k h data, so data cannot explain the gap between them. | Verdict sentence 2 (parameter ratio replaces "capacity and data result"); M06 state of the art ("best in this lineage"); M06 last sentence; notes l9 |
| F6 | accepted | Two candidate snippets in the audit copy of M12/lrs3-visual-only-wer contained Japanese text. | Japanese snippet text emptied in all audit copies; no other entry or decision changed |
| F7 | accepted | Proceedings abstract: 34.9/19.3 and "10% and 9%"; arXiv v3: 31.4/17.0 and "10% and 15%". §4.1 still gives 9% (notes t9). | Abstract clause removed from the Verdict; claims bullet credits the authors' v3 correction and names the §4.1 residue |
| F8 | accepted | Table 3 marks AV-HuBERT with †; §4.4 says "for supervised models"; the abstract claim is unqualified. | Verdict last sentence |
| F9 | partly accepted | The text says "video distractors" while the Fig. 3 axis reads "Number of speakers". The legend point was left out: it is not checkable from the text layer. | Claims bullet on Fig. 3 |
| F10 | accepted | Workshop §4.2: "we additionally ensure that the TED videos are excluded from our train set". | Claims bullet on the training set |
| F11 | accepted | Workshop Table 4 gives 37.2 M; arxiv-2302.10915 §3.1 gives 37.3 M. Each value is now attributed to its own source. | M06 (37.2 M, workshop) and M13 ("the 37.3 M ViT" in [3]) |
| F12 | accepted | There is no field count for M13. | M13 usual approach now opens "No field count" and labels the workshop paper [concurrent]; slots M13 field set to "–" |
| F13 | accepted | Prior (2+1)D hits: arxiv-2104.11532, arxiv-2106.04552 and cvf-xu20-aemsr are mouth or ultrasound front ends; arxiv-2012.07657, arxiv-2104.05418 and arxiv-2011.07557 are not. 501 of the 600 match no pattern. | M06 usual approach ("3 a (2+1)D mouth or ultrasound front end", counts described as mentions); Appendix; audit note |
| F14 | accepted | The fifth run-spread match (doi-10.31234-osf.io-gcxwp) is a perception study. | M12 usual approach (4 of 106); Appendix |
| F15 | accepted | The usual design of that table is the key=value value supervision_kind=text_prompt. | Appendix bullet 3 ("used for the state of the art only") |
| F16 | partly accepted | audit_tally.py accepts only the roles target, sota and prior, so role "concurrent" would fail the gate. | Entry moved out of read_fulltext into read_concurrent_<slug> with role "concurrent"; Appendix labels it [concurrent] |
| F17 | accepted | Wording check. | extra.json and review JSON open_items reworded; plan.json key renamed to "lineage" and "inherited" wording replaced |
| F18 | accepted | Crossref confirms all seven DOIs, venues and pages. | refs.json and rebuilt References and .bib; [3] notes the published title |
| F19 | accepted | The variance caveat now appears once. | Claims bullet on §5 only; removed from the M12 section |
