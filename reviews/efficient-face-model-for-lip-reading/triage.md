# Triage: efficient-face-model-for-lip-reading

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Papandreou 2009 Sec. VI-A: same CUAVE Normal part, 36 speakers, 50 isolated digits each, six rotations on independent test sets; 83% WACC (Sec. VI-B). A harder split matching 82.4% means the paper did not lead. | Verdict sentence 1 rewritten; standing at_publication "level with the best", prior_best and basis; short; contradiction about the later protocol removed. |
| 2 | accept | Zhang 2022 Table 3: eye masking 42.5% to 42.7% (30 h); Sec. 4.2: "the neck and two side areas of the face image contribute the most for lipreading except the lip ROI". | Verdict sentence 3; M05 State of the art; claims bullet reworded; next-step item 3 now tests jaw and outline against nose. |
| 3 | accept | Cox 2008 Sec. 3 compares one complete-face and one mouth-only AAM, no single parts. | Verdict sentence 3 and M05 verdict line: whole-face result repeats Cox; isolating eyes and eyebrows is new. |
| 4 | accept | Fig. 3 bars: M5 HMM about 76% equal to M2; M6 about 65%; combinations 81-82%. | "highest of the 20 DP bars"; HMM clause added; Verdict sentence 4. |
| 5 | accept | Lucey 2008 Sec. 4: "containing the lips and jaw is the most useful for lipreading". | M05 paragraph: evidence against the nose half and for the outline half. |
| 6 | accept | Sentence is an inference, no arithmetic. | Marker removed. |
| 7 | accept | arXiv 1704.03152 is the CVPR 2017 main-conference paper. | refs.json venue; md, bib, json rebuilt. |
| 8 | accept | Hilder 2009 labelled from the target's Table 1 like Saitoh 2010; lower-face rule applied to Kalantari 2013 too. | Audit labels and counts (whole face 3, not stated 0; concurrent: mouth 2, lower face 1); Appendix; Usual approach line; extra.json. |
| 9 | accept | Absence claim dropped by finding 1. | Verdict and standing now lead with the comparison to the harder-condition prior. |
