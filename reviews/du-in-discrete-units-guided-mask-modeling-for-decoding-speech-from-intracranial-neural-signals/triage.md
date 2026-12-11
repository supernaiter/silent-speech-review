# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Table 2: Du-IN from scratch 56.29 vs EEG-Conformer 45.82, so 10.5 of the 16.9-point lead is the encoder; Sec. 4.4 explains it by EEG-Conformer's shared kernel, but there is no ablation swapping the tokenizer, so M06 stays standard with that reason stated | Verdict sentence 2; claims section "Encoder credit"; M06 table note |
| 2 | accepted | Sec. 4.4 and the published Table 2: Neuro-BERT, a prior masked-modelling design (arXiv 2204.12440, 2022-04), reaches 49.51 on the same splits; Table 3: 60.02 without task recordings | Verdict sentence 3; M03 evidence paragraph rewritten around Neuro-BERT, BrainBERT and Brant; Neuro-BERT cited; M03 table note |
| 3 | accepted in part | BrainBERT read in full (arXiv v1 PDF: movie-watching pretraining, listening tasks only), recorded in the M03 audit; the brain2vec full text could not be retrieved, so the 53% detail was dropped and brain2vec stays a cited prior design known from its abstract | M03 section; Appendix M03; audit read entries; verification_status |
| 4 | accepted | Sec. 4.5: the authors run the ablation themselves "to eliminate the influence of the pre-training data on downstream tasks" | Verdict last sentence credits the authors' ablation and states that amount and overlap are confounded |
| 5 | accepted | The phrase "selected according to train-set" is in Sec. 4.3; the code choices apply equally to all Du-IN variants | Claims section "Code choices": location fixed, unquantified sentence replaced |
| 6 | accepted | Sec. 4.3: "approximately 10 channels, 80% of which originate from the same electrode"; Crossref: J. Neural Eng. 19(6):066016, doi:10.1088/1741-2552/aca1e1 | Petrosyan moved from the State of the art line into the M05 evidence; journal version cited, bioRxiv kept as first public date; M05 table note |
| 7 | accepted | NeuroSketch Sec. 3: "pagoda approach attains 70.1% accuracy"; App. B.2: original 10 channels, 2.5-s inputs, its own split | M03 State of the art line; verdict.json standing "today"; cited as [later] |
| 8 | accepted | Sec. 4.2 and Table 3: the headline model pretrains on 15 h including the 3 h of task recordings | M01 table cell |
| 9 | accepted | Sec. 4.3: Table 1 "retain[s] electrodes implanted in relevant brain regions", not the contribution ranking | M05 evidence sentence reworded as an open alternative with the test that would separate them |

Counts: 9 findings; 8 accepted, 1 accepted in part, 0 rejected. Standing unchanged (new best at publication; passed by BrainStratify at 66.35%).
