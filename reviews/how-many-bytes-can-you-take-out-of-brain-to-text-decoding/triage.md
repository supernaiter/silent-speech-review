# Triage: how-many-bytes-can-you-take-out-of-brain-to-text-decoding

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sec. 2.2 takes the measure from Tang et al.; MapGuide Table 1 gives 13.81 / 12.36 / 16.57 against its own Tang re-run 9.53 / 7.79 / 15.21 (about 31%), this paper 44% | Verdict sentence 1; M06 state of the art (all three subjects); verdict.json short, standing.today (null) and basis; linkedin.txt |
| 2 | accept in part | Pereira, Sun and UniCoRN are outside the collection, so the text count stays 3 of 3 with text; their one-model designs are named in the Appendix and audit as described in their methods | Appendix M06; audit prior_time_tally.outside_collection_designs; extra.json verification_status |
| 3 | accept in part | Moses 2021 ("model ensembling and data augmentation (Section S9)") and LISA ("By passing the predictions from an ensemble of 10 different MONA models through an LLM") confirmed in their texts; the 5-of-19 count belongs to a table built for a 2025-12 window and is not used | M06 section; refs; audit read_fulltext and counterexamples; Appendix |
| 4 | accept | Tang et al. Methods: null "as similar as possible to the actual decoder without using any brain data"; calc marker removed | M12 section |
| 5 | accept | 2.1 = 19.6 - 17.5 is not stated by the paper | Claims-outrun bullet 1, worded as inference |
| 6 | accept | Sec. 3.1 states the cost and calls it impractical | Bullet removed; credited to the authors in the M06 section |
| 7 | reject | The review uses the month-level window (YYYY-MM) applied across all reviews; BrainLLM 2023-11 is six months before 2024-05 and labelled [concurrent], as in the published BP-GPT review; the cited values come from its 2025 version anyway | none |
| 8 | accept in part | The paper states its cost, so not reported does not apply; usual approach cell changed to "Not counted", verdict kept standard | slots.json M13 |
| 9 | accept | M06 candidate reasons carried the 2026 window; the M12 window is already under slug-suffixed keys | M06 audit candidate reasons |
| 10 | accept | Body was 6,831; now 6,782 after trims and additions; short reworded | short; Verdict; Questions |
