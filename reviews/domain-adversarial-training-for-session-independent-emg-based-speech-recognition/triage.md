# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Wand and Schultz 2014 Sec. 6: "With the 15-session background system, the WER is reduced from 27.0% to 23.3%" on the same speakers, blocks, test sentences, vocabulary and LM; the 22.05% mean includes the development sessions used for tuning (Sec. 3). | Verdict sentence 1 now gives the held-out 28.5% against 30.2% (7 sessions) and names 23.3% (15 sessions); mean dropped; M03 State of the art adds 23.3% and 17.5%; verdict.json short, standing (task, paper, prior_best, basis); M03 sota cell. Standing stays "new best" at a matched training size. |
| 2 | accept | Rule (b) needs a prior value: unadapted DNN mean 24.35% vs unadapted 2014 GMM 34.9% (7 sessions) and 27.0% (15 sessions), Wand 2014 Sec. 6; the paper's own GMM (36.0% mean) is close to 34.9%. | M06 verdict restated as (b) against Wand 2014, design claim kept as a second ground with 11 of 47 unresolved; Verdict sentence 2; M06 slot note. |
| 3 | accept | Wand 2014 Sec. 4 describes 32 and 16 sessions in eight-session blocks; speaker labels differ. | Verdict sentence 1: "the same two speakers' 32 and 16 sessions in the same eight-session blocks"; notes p19. |
| 4 | accept | Sec. 5.3: "we frequently see no improvement at all" on speaker 2's sessions. | Verdict last sentence credits the authors, then gives the review's inferred net loss; claims bullet 1 shortened. |
| 5 | accept | Audit dated_recount: 3 of the 4 prior studies have no identity adversary. | M03 evidence: "the 1 of 4 earlier non-acoustic decoders addressing speaker identity that uses a gradient-reversal adversary". |
| 6 | accept | Sec. 5.2: "We take a session combination (from block 3 of speaker 2) for which adversarial training has a strong effect". | M03 evidence sentence; notes t46. |
| 7 | accept in part | Kapur et al. 2018 (AlterEgo, IUI, March 2018) has no source text in the collection; its session handling cannot be classified, and as [concurrent] work it does not bear on the prior-only verdicts. | Added to the M03 and M06 audit concurrent lists as unresolved; Appendix concurrent count 3 to 4. |

Counts: 6 accepted, 1 accepted in part, 0 rejected.
