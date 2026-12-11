# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Sec. 2 calls masked modelling and contrastive learning "standard building blocks for multimodal pretraining" and cites MARLIN for facial-video MAE. arxiv-2202.07428 Sec. 1 recovers masked audio-visual embeddings at frame level with a contrastive loss. No lip-reading ablation exists (Table 8). Option (a) taken: M03 changed from ahead to standard. | Verdict; M03 section (usual approach, verdict line, [zhang2022contextfused] read and cited); slots M03; extra.json verdicts; M03 audit read_fulltext; linkedin.txt |
| 2 | accept | arxiv-2203.07996: MoCo v2 image checkpoint fine-tuned through LRW, so excluded. arxiv-2205.14295 re-pretrains AV-HuBERT on full faces and tests on LRS3, so included as unit prediction. Lip2Vec (arxiv-2308.06112 / cvf23-djilali_lip2vec) maps video latents to wav2vec 2.0 latents without labels and tests on LRS3, so included as regression. Recount: 20 prior studies; unit prediction 8, regression 9, contrastive 3; usual approach 17 of 20; M11 20 of 20. | Verdict; M03 and M11 sections; Appendix; slots; both audits; plan; extra.json |
| 3 | accept | SynthVSR Sec. 4: "a pre-trained transformer-based language model is used in the VSR decoding stage" (notes s4). | Verdict; M03 and M11 state-of-the-art lines; verdict.json standing; linkedin.txt |
| 4 | accept | arXiv v1 2023-02, ICASSP 2024 proceedings. | M11 state-of-the-art line ("2023 preprint") |
| 5 | accept | Crossref lists 12 authors. | refs.json, so the reference list and .bib |
| 6 | accept | Auto-AVSR is excluded from the 19/20 population (no self-supervised objective). | M11 verdict line now names AV-HuBERT as the best of the 20; Auto-AVSR cited separately |
| 7 | accept | Nothing is computed in that sentence. | M11 section: calc marker removed, inference worded as probable and unaddressed by the paper |
| 8 | accept | The cause of the deficit is an inference. | Claims bullet 2: "most likely reflects domain shift rather than representation quality" |
| 9 | accept | Appendix C: "For VSR, neither our model nor the baselines are trained on CelebV-HQ or CelebV-Text"; Table 7 lists both and RAVDESS in pretraining. | Claims bullet 3, which now quotes the sentence and adds the corpus- and speaker-level overlap |
| 10 | accept in part | The OpenReview record (ICLR 2026 Rejected Submission) was retrieved through the OpenReview API, but the forum page itself cannot serve as a stable quote. The rejection clause is dropped; the bullet keeps the v1 header and states that v2 no longer carries it. The OpenReview status is kept in extra.json verification_status and the notes t24 location. | Claims bullet 4; notes t24; extra.json |
| 11 | accept | arxiv-2602.19316 first public 2026-02 falls in the concurrent window. | M03 and M11 audit candidate reason "[concurrent]; semi-supervised pseudo-labelling" |
