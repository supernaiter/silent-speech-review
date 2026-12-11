# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | EMG-VCTK is introduced in this paper (§3.1); the SU-E2S values are the authors' own run (Tables 2, 3, row C). | `standing.at_publication` = first of its kind, `prior_best` null; first Verdict sentence now says "the authors' own re-run"; added sentence placing CER against the Gaddy benchmark (GETS 11.89% WER, [later]); `short` rewritten |
| 2 | accepted | The dissertation's MyoVoicer chapter is on MyoSound, not EMG-VCTK. | MyoVoicer statement removed from Verdict, M06 and `standing.today`; its sota read entry and notes entry p4 dropped; `today` = no later EMG-VCTK result, Gaddy benchmark noted as another corpus |
| 3 | accepted (fix a) | D differs from C in diffusion models, mel framing and vocoder conditioning (§2.2, §3.2, §3.3); p-values are across test items and raters from one trained model each (§3.4). | M06 heading and slot choice renamed to the decoder stack; verdict text says ahead for the stack as a whole, significance across items and raters, gain not attributable to diffusion; Verdict sentence revised |
| 4 | accepted | Table 2: Direct-ETS 50.3 to 46.5; SU-E2S 46.1 to 46.4; D 46.0 to 45.8. Table 3: D nMOS 2.5 to 3.0. §4.2 explains the SBS and CS-S drops. | Bullet rewritten as holding for Direct-ETS and D's naturalness MOS, not for SU-E2S or D's CER; authors' §4.2 explanation credited (notes t76) |
| 5 | accepted in part | The Li et al. 2023 text is not in the collection; the closed-vocabulary description comes from the dissertation. | M02 now says "described as closed-vocabulary [dissertation]"; recorded in `verification_status` |
| 6 | accepted | Abstract claim (notes t2). | Quoted in M02 with "the population supports it (Appendix)" |
| 7 | accepted | Target §1: "the EMG model was only trained with speech of the same speaker" (notes t75). | M02 now quotes the target; Appendix marks the dissertation as the reprint of SU-E2S |
| 8 | accepted | Same-speaker targets: D 46.0 against C 46.1 (Table 2). | Range changed to 0.1 to 0.6 |
| 9 | accepted | Wording rules. | Slot notes rewritten without the banned word; `reused_published_table` replaced by `topic_table` in extra.json |
| 10 | accepted | M07 is the lexicon and language-model slot; the target uses none. | M07 row: open vocabulary, no lexicon or LM |
| 11 | accepted (second option) | arXiv v1 2025-02; the window is applied by month. | Appendix states the month-level window rule; label unchanged |
| 12 | accepted in part | The population is a dated, classified set; the count stands. | Body says "15 of the 16 earlier ... systems in the population"; no new studies added |
| 13 | accepted in part | Authors added to [4] and [8], so "et al." is rendered. Merging [10] rejected: the procedure requires all version ids in `pid`. | refs.json |
| 14 | accepted | Body 6,925 characters after the changes. | M08, M02 and Verdict trimmed |

Counts: 11 accepted, 3 accepted in part, 0 rejected.
