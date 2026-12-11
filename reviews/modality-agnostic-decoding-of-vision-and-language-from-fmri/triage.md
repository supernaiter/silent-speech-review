# Triage: modality-agnostic-decoding-of-vision-and-language-from-fmri

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Akama 2012 (abstract: auditory-to-written cross-session prediction), Man 2012 and Jung 2018 (cited by the target, crossmodal decoding) added as priors; Liuzzi 2017 and Handjaras 2016 are similarity or correlation analyses, not decoders, so excluded. Population 9 priors. | Audit candidates, population, design_counts; M03 Usual approach; table count 6 of 9; Appendix |
| 2 | accept | Oota 2022 v1 Introduction: "a universal decoder trained across all views provides comparable inference accuracy for each of the views"; Sec. 3: test input "can belong to any of the three views". All three Pereira views show the written word. | Capability narrowed to word-free modality plus text, scored per item; Oota named as closest prior in Verdict, M03 and standing.basis; authors' "not aware" statement shown contradicted |
| 3 | accept in part | Simanova full text unreachable (403 from all copies). Training scheme of Simanova, Fairhall, Man and Jung now counted as unclassified (4 of 9); all are category or object level, so the item-level qualifier carries the verdict. Shinkareva and Akama abstracts state the one-modality training explicitly. | design_counts; Appendix; verification_status |
| 4 | accept in part | Pereira wording limited to experiments 2 and 3 (notes r1). A read_fulltext entry for Pereira cannot carry a wiki id (outside the collection) without failing the reference gate; the reading is recorded in the audit candidate reason with its quote and location. | M03 text; audit candidate |
| 5 | accept | v1 Abstract: "perform as well as (and sometimes even better than) modality-specific". | M03 paragraph |
| 6 | accept | Appendix 2 table 2: vilt fused_mean 0.839; v1 ViLT 0.88 ± 0.03. | Claims-outrun item and question rewritten ViLT against ViLT |
| 7 | accept | No arithmetic in the sentence. | calc marker removed |
| 8 | accept | Paper states repeated-measures ANOVAs grouped by subject over all features and subjects. | Claims-outrun item reworded |
| 9 | accept | M01 usual-approach cell changed to viewing or reading with a matching or one-back task; M12 note states the selection gap does not overturn the main comparison. | slots.json |
| 10 | reject | Ye et al. text reports per-dataset baselines ("For the NSD dataset, we compare models trained solely on single-subject data") and describes three modality-specific datasets; no passage states one model trained across them. Existing wording kept. | none |
| 11 | accept | "Read in full" and "read at the deciding passage" separated; abstract-labelling sentences removed from Appendix and verification_status, replaced by an unclassified count. | Appendix; extra.json |
