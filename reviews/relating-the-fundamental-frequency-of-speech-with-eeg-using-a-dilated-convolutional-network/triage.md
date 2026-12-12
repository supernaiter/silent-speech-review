# Triage of the independent evaluation (2026-12-12)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Thornton, Mandic, Reichenbach, IEEE OJSP 5:700-716 (2024), arXiv 2312.09768 (Crossref confirmed doi:10.1109/OJSP.2024.3378593): Table 1, SparrKULee heldout unseen, envelope 78.41% vs composite 80.89%, 3 s segments, 70-220 Hz FFR band, adopts the target's 1 s mismatch spacing, decoders averaged over 100 instances; the paper calls the target's decoder "very similar". today stays null (other corpus and segment length). | Verdict sentence 1, M06 State of the art and evidence paragraph, verdict.json standing.basis, refs (thornton2024), notes l4-l8, M06 audit state_of_the_art and read_fulltext (slug keys), Appendix. |
| 2 | accept in part | The 7 decoders cited by the target lack stated training regimes except Accou 2020 and Monesi 2020 (pooled, target §1) and Etard 2019 (abstract). Per-listener count kept on the 31 with the reason stated; the 9 networks counted separately: pooled 5, per listener 3, unlabelled 1. Verdict standard unchanged. | M03 Usual approach, Appendix M03 entry, M03 audit design_counts and inclusion rule (slug keys), slots M03 note. |
| 3 | accept | The paper does not state how many listeners or which regime lie behind Fig. 5. | M06 paragraph: "a network on the group's 60-listener corpus". |
| 4 | accept | Greenlaw et al. 2020 use music streams. Kept in the population, rule widened. | Appendix M06 inclusion rule. |
| 5 | accept | Etard 2019 is prior; Thornton 2024 trains f0-band decoders across listeners, tests unseen listeners and reports 83.79% after per-listener fine-tuning (seen listeners). | M03 State of the art; claims bullet on §5. |
| 6 | accept | Two stories, Wilcoxon across listeners per story (p < 0.001, §3.2), no repeated training runs. | M06 verdict sentence. |
| 7 | accept | Monesi 2021 §1: "In [14] we presented an LSTM-based model ... We showed that the proposed model ... generalizes well to unseen subjects" refers to the 2020 model. | M03 Usual approach wording; notes p5 text, p14. |
| 8 | accept in part | The harmonics point is in the Van Canneyt 2021 abstract ("response strength greatly improves for voices with strong higher harmonics"); location stated as the abstract instead of reading further; the review no longer uses [3] for the female-voice attribution. | What the field needs next (M06 bullet), notes p13, M06 paragraph. |

Counts: 6 accepted, 2 accepted in part, 0 rejected.
