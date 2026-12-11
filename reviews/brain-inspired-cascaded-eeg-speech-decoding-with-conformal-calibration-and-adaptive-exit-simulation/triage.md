# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Rastogi et al. 2025 (Abstract: "resulting into a 48.92% accuracy") and Valle et al. 2024 (J. Neural Eng. 21(5), abstract: classification of perceived sentences) use the same recordings, with a different task and metric. | Verdict sentence 1; standing.basis; Appendix line on earlier decoders of these recordings; refs added. |
| 2 | accepted | Sec. 3.3 (flat lag scan), Sec. 4.2 and Sec. 3.7.1 (F10a: the raw-pipeline sub-009 value vanishes after a 2 Hz high-pass); VLAAI Abstract: "from 0.18 to 0.25 median Pearson correlation". | Verdict sentence 1 reframed; the ADT 0.167 contrast dropped; M06 state of the art is now subject-specific VLAAI, labelled as other recordings; ERD-versus-drift conflict added under claims; short and key_result rewritten. |
| 3 | accepted | Many earlier linear decoders use 1-2 Hz lower edges; the author justifies the 2 Hz high-pass (Sec. 3.7.2); F2 is a repaired defect. | The 0.5-2 Hz argument removed; M06 set to standard; the band-power point now rests on the author's own flat lag scan and F12; the cascade loss kept. |
| 4 | accepted in part | Envelope decoders first public 2022-03 to 2026-03 carry no design labels in the topic table (181 undecided records); labelling them was not done in this pass. | The 2022-based count removed from the M06 text; the Appendix states the 2022 base and that no target-time count is given; slots matched stays null. |
| 5 | accepted, option (a) | Tally: conformal calibration 0 of 5 and online recalibration 0 of 5 earlier gated neural decoders; no other decoder in the collection uses adaptive conformal inference; Zhang 2020 is static inductive conformal classification (abstract). | M08 set to ahead by design; Zhang 2020 kept as a static EMG precedent, not resting the verdict; label-feedback and over-coverage stated as limits in the same section. |
| 6 | accepted | Eq. 3 needs y_t, as in any ACI; the envelope is available in listening tasks. | M08 section and Verdict qualified. |
| 7 | accepted | The 99%-coverage-implies-fewer-exits statement is an inference from the exit rule (Sec. 2.2). | Reworded as an inference from the rule, calc marker removed. |
| 8 | accepted | Sec. 3.4 and Table 3: after block repair static coverage 13.8%, 98.3% and 0.1%. | Verdict now gives 7-29% before and 0.1-98.3% after block repair. |
| 9 | accepted | Table 4: temporal CCA t = 5.240, p = 0.0004, 0/11 individuals with r < 0.03. | M06 state of the art line. |
| 10 | accepted | Stored rule excludes perception tasks; pmc-8846581-aphasiabci has dynamic stopping of an auditory-ERP word decoder. The 158 excluded records were screened again under the widened boundary: 1 added (Musso 2022), 1 concurrent mention, 0 unclassified. | M08 usual approach now "5 earlier decoders in the screened population"; Appendix gives the rescreen; audit key at_target_time updated. Mainsah 2015 has no record in the collection and is not counted. |
| 11 | accepted | Reading-depth wording in the Appendix. | Replaced by the plain list of the two EMG conformal classifiers. |
| 12 | accepted | Abstract, Conclusions: "is validated both in simulation and real-EEG scenarios". | Verdict quotes the exact clause. |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
