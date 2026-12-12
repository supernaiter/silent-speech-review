# Triage: Style Modeling for Multi-Speaker Articulation-to-Speech

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | Oneata et al. 2021 abstract: "we feed either a discrete identity or a speaker embedding" (arxiv-2105.09652-spkdisent). | M03 usual approach cites Oneata; "none used a bare speaker label" removed; Appendix label count 1 (second tested variant); M03 audit speaker_label_prior, decision note and read entry; slots note; extra.json. Verdict stays standard. |
| 2 (major) | accepted | The 18.5% MNGU0 value is not a matched condition; Liu et al. 2024 (arXiv 2409.02451) reports "word error rate (WER) of 6.67%" on MNGU0 with F0 and loudness. | M06 table cell set to "–"; State of the art line rewritten with Liu 2024 [later]; M06 audit state_of_the_art for this review; extra.json. |
| 3 (minor) | accepted in part | Cao 2022 Table 3 mean row "6.59 ... 6.56 6.52": best 6.52 dB, one model per target speaker. The 54-dimension EMA detail was not used. | Verdict first sentence; standing.prior_best. |
| 4 (minor) | accepted | Katsurada: four speakers form the open-speaker set, so 28 of 32 train; different corpus. | M03 State of the art line (28 of 32; ratio indicative only). |
| 5 (minor) | accepted | Sec. 3: integration block (CNN and GRU) precedes the conformer; baseline speaker input not stated. | "new generator (integration block plus conformer)"; "label-matched" removed; Verdict wording "new generator". |
| 6 (minor) | accepted | Sec. 4.2: HiFi-GAN pre-trained on LJSpeech and fine-tuned on Haskins. | M06 usual approach. |
| 7 (minor) | accepted | The paper gives no run count; Table 2 has no spread. | Verdict and claims-outrun bullet reworded to "without repeated runs or spread". |

Counts: 6 accepted, 1 accepted in part, 0 rejected.
