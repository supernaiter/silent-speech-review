# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | RAVEn Table 9: RAVEn-Large 23.2% with 223 h labelled and 1,759 h unlabelled video; target Sec. 2.2.1 uses a pre-trained HuBERT model. | Verdict sentences 1-2; verdict.json standing (task, basis); RAVEn added to references and the M12 audit reads; extra.json verification_status. |
| 2 | accepted in part | Kim et al. 2021 Sec. 3.4 settles the design (rule a fails). For rule (b), the only ablation that isolates the loss is S2 against S3 on a 69 h subset, one run each (Table 1). No full-data row without the loss separates it from HuBERT units, curriculum and the unstated language model behind the 3.4-point lead over Ma et al. The ahead gate also needs every deciding prior in the topic table to be cited. M02 stays standard; the reason is now in the text, and the standing stays "new best" under the narrowed condition. | M02 verdict sentence; Verdict sentence 4; slots M02 note. |
| 3 | accepted | GUA-Speech Sec. 1 trains on CN-CVS (about 252 h) plus CNVSRC-Single.Dev; CNVSRC 2023 Table 4 gives the 2023 fixed-track best as 34.76%; the target gives 83 h of training and a 10 h test set (Sec. 3.1). | 7.97-point sentence removed from the Verdict and linkedin.txt; claims bullet rewritten as having no outside reference point. |
| 4 | accepted | MVM Eqs. 7-10: task, reconstruction and contrastive losses. | M02 usual approach. |
| 5 | accepted | Ma et al. spread ±0.5 against a 3.4-point lead; the SyncVSR gap is 0.5. | verdict.json short (both copies). |
| 6 | accepted | 195 + 29 = 224, about the 223 h of Table 2; LRS2 pre-train and train splits. | M12 paragraph; question reduced to α, β, γ. |
| 7 | accepted | M12 is about evaluation practice. | M12 State of the art now cites Ma et al.'s ten runs and SyncVSR's three seeds; table cell set to Ma et al.; M12 audit state of the art updated; USR 2.0 dropped. |
| 8 | accepted | Writer lessons wording rule. | Appendix: "keyword matches". |
| 9 | accepted | Body was at the cap. | Trimmed; body now 6,846 characters. |
