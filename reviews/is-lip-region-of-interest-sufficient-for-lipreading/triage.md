# Triage: Is Lip Region-of-Interest Sufficient for Lipreading?

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | SyncVSR (arXiv 2406.12233) Table 3, base-size rows: "SyncVSR (Ours) 223/438 ✗ 30.7 33.3" and "✓ 28.9 31.2" on LRS3 with LRS3 video only; 33.3% is below the target's 33.8%. | Verdict sentence 2; M05 State of the art; table cell; verdict.json standing.today and basis; short; audit state_of_the_art key for this review; linkedin.txt |
| 2 | accept | Zhang 2025 distils from WavLM and iFLYTEK-speech teachers (Sec. 4.2.2). | Verdict now says "distilled from external speech models"; standing.today |
| 3 | accept | Ma 2022 (arXiv 2202.13084) Table 2: "Ours - LRS3 438 38.6±0.4 37.9", Feb 2022, concurrent. | Verdict sentence 1; standing.prior_best |
| 4 | accept | Serdyuk 2022 (arXiv 2201.10439) Table 1: ViT 3D 17.0% on LRS3 with about 90k h, Jan 2022, concurrent. | Verdict sentence 1 |
| 5 | accept in part | The target says only that the released 4th-iteration checkpoint was used (Sec. 4.1) and does not name it; the checkpoint options were not checked against the release page here. The question and the wording "pretraining on LRS3 (§4.1)" were adopted, and no claim of contamination is made. | Verdict sentence 1; standing.task; Questions; verification_status |
| 6 | accept in part | Zhang 2020 Table I: unaligned nose-centred face 83.46% against mouth 83.30%; Table II aligned face 41.71% against 38.64%. The unaligned row is used. Cutout rows are left out because Cutout is applied only to faces. | M05 section |
| 7 | accept | The count of 6 was a keyword count. It is now 5 after a date correction: doi-10.54105-ijdm.a1632.04010524 is a 2024 paper that had been dated 2016. A synonym set matches 30 prior decoders; the 10 that also name face images or regions were read at the matching passage, and none feeds the face to a front end pretrained without labels. The concurrent LipSound2 (arXiv 2112.04748) does crop faces for self-supervised pretraining and is now counted. | M05 section; Appendix; audit classification and usual-approach keys |
| 8 | accept | §4.2 states the neck-and-sides conclusion. | Claims section: credited to the authors, ranking called unsupported; the "level with lip RoI" inference was removed |
| 9 | accept | The Abstract says only "slightly lower". | Claims section |
| 10 | accept | Wording. | Appendix ("topic table extended", "absent from the collection", "of which 4 feed the whole face"); extra.json reused flag removed; verification_status rephrased |
| 11 | accept | Ma 2022 Table 2 gives ±0.4 over ten LRS3 runs (LRS3-only row). | M05 section: shared pretraining run, spread comparison, AV2vec repetition |

Counts: 11 findings. 9 accepted, 2 accepted in part, 0 rejected. Standing at publication is unchanged (new best for LRS3-only data). Standing today now names a later Base model at 33.3%.
