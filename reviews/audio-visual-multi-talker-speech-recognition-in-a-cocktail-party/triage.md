# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Li and Qian 2020 (isca-li20q-cocktail, Sec. 2, Eq. 3: "MA, MB = Net(\|Y\|, VA, VB)", "with both visual streams in the mixed speech") and Ephrat et al. 2018 (arxiv-1804.03619, Sec. 4: one mask per detected face) already fused all faces in one network with face-ordered outputs, for separation only. | Verdict sentence 2; M06 section (origin named, boundary justified, ahead restated as first demonstration in recognition); slots M06 note; refs (li2020listen, ephrat2018looking); audit same_group_priors and target_references [29] pid; Appendix papers read. |
| 2 | accept | Barker and Shao 2007 (isca-barker07_avsp, Abstract and Sec. 2) recognize a target talker against one masker with the target's video; Yu et al. arXiv 2011.07755 (first public 2020-11-16; TASLP 29:2067-2082, DOI 10.1109/TASLP.2021.3078883) is a journal extension with new experiments, one target face. Both are prior. Direction unchanged. | Counts 3 -> 5 in the Verdict, M06 section, slots (n, matched), extra.json, audit slug-suffixed design counts, candidates_added and Appendix; widened recognizer terms recorded in the audit and Appendix. |
| 3 | accept | Rose et al. 2021 Sec. 1 sentence quoted in full; Barker 2007, Chao 2016 and Yu 2020 predate it. | M06 section. |
| 4 | accept | Table 1: with Concat, Dual Attention 16.30 beats Dual Decoder 16.84 (min permutation). | Claims section, third bullet. |
| 5 | accept | Manifest, registration and article page of isca-wu21e-cocktail list Wu, Nishimura, Ogawa, Tawara, Yoshioka; first page and DOI record give Wu, Li, Yang, Wu, Qian; isca-wu21e_interspeech is correct. | extra.json verification_status reworded; isca-wu21e_interspeech listed first in the target pid. |
| 6 | accept | Rose et al. 2021 [concurrent] also transcribe from all mouth tracks. | verdict short ("With a same-conference rival, first ..."). |
| 7 | accept | DOI record: TPAMI 44(12), 8717-8727, 2022; arXiv 2018-09. | refs.json afouras2018deep (year 2022, volume, number, pages; first public 2018-09 kept). |
| 8 | accept | Yu et al. 2020 Table 1: 5.93% audio-visual WER on clean single-talker LRS2; the target gives no clean result. | standing basis in verdict.json; new question for the authors; notes p7, t29. |

Counts: 8 findings, 8 accepted, 0 in part, 0 rejected. Standing unchanged: no shared measure.
