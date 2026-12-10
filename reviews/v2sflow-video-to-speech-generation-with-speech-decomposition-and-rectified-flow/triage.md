# Triage of the evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| F1 | applied | doi:10.1109/ICCV51070.2023.00718 resolves to DiffV2S, pp. 7778-7787; 10.1109/ICCV51070.2023.00618 resolves to a 3D detection paper | refs.json, rebuilt References, .bib, .refs.json, slug .json |
| F2 | applied | SLD-L2S: "official pre-defined splits for training, validation, and testing"; its V2SFlow row is starred (reference speaker embedding, SECS 0.851 = V2SFlow-A) | Verdict sentence 1 (today now From Faces to Voices), sentence 4 (0.18 gap removed), claims bullet 2, M06 and M02 State of the art, standing.today and standing.basis, short, position |
| F3 | applied | State-of-the-art cells must match task and condition | M06 cell now From Faces to Voices 4.031 with split, speaker source and steps; M02 cell "–"; M02 line names a later decomposed-target system instead of the target; audits updated |
| F4 | applied | ReVISE: "ReVISE does not aim to infer the speaker"; different listener test | M06 section names ReVISE and why it is not the matched prior; bullet 3 merged into M06 and bullet 2 |
| F5 | applied | Let There Be Sound: "linguistic predictor is optimised by cross-entropy (CE) loss", "speaker embedding is obtained from an embedding table"; VCVTS: speaker "from a reference utterance" | Verdict sentence 3, M02 Usual approach |
| F6 | applied | LipVoicer and ReSound use a lip reader on the same video | condition stated as "without a lip reader trained on transcripts", "lowest in that table" |
| F7 | applied | Rows also differ in targets and speaker conditioning | "share the front end, training data and split" |
| F8 | applied | Table III: w/o Decomp. 3.534 / 30.4; w/o cp UTMOS 3.796 | M02 section |
| F9 | applied | Whole-collection search, flow matching or rectified flow with video-to-speech terms: 11 unique studies, earliest the target; recall sample 1 (EMG, excluded) | M06 audit fulltext_search; Appendix M06 |
| F10 | applied | GlowLTS cited, no source text | Appendix: 39 prior, 38 classified; all denominators 38 |
| F11 | applied | Flask paper "Conference Paper · November 2024" ([concurrent]); IJISAE 2024, 12(2) (prior) | population recount: 38 prior, 7 [concurrent]; counts updated (adversarial 23, normalizing flow 6) |
| F12 | applied | Quotes named by the evaluator found in source | claims.md rows rebuilt with LipVoicer guidance, DiffV2S split, seeds (t27, t32) and lip-reader entries |
| F13 | partly applied | The shared reference formatter abbreviates given names to one initial, so "J.-H." cannot be produced; consistency kept as "Kim, J." | title line (repeated year dropped), SLD-L2S venue "arXiv preprint" |
| F14 | applied | Body was 6,681 by the gate | body now 6,327 |
| F15 | applied | Unparseable clause | verdict.json position, row expert_take_long |
| F16 | applied | ± meaning not stated | bullet 1 now says the 0.18 margin lies within ± ranges of unstated meaning |
