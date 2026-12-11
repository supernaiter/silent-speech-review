Evaluator: a language model separate from the writer

# Evaluation: The Capacity of Thought (arXiv 2607.12079)

Target text checked: wiki `papers/arxiv-2607.12079/source/sc_text.txt` (arXiv v1, 13 Jul 2026; matches the manifest's v1). Comparators checked at source: BrainLLM v6 text (`arxiv-2311.09889`), Tang et al. 2023 (`doi-10.1038-s41593-023-01304-9`), MapGuide (`arxiv-2403.17516`), Tang & Huth 2025 (`pmc-11903136-crosssemdec`), Antonello et al. 2024 (`arxiv-2405.14055`), Jalouzot et al. 2025 (`arxiv-2505.21304`), Ye et al. 2025 (`arxiv-2505.10356`), PredFT (`acl2026-pred-fmri`), plus arXiv API and Crossref for dates and DOIs.

What holds: every target number checked (0.134/0.140/0.144/0.149, quietfire 0.159→0.145, 42.86%, ~43%, WER "∼−0.92", "WER = 0.960", 22/214) matches Tables 1-2 and §4. The <!--calc--> values (0.004, 0.014, ≈7.5%, ≈0.08) are correct. The Tang et al. values (S3 0.9243/0.2470/0.1703; null 0.9637/0.1908/0.1323) and BrainLLM values (0.2180; 0.1899 vs 0.1668) match the sources. "No shared measure" is the right standing: the target says "Our train/test splits differ than the original experiment" (§3.1), scores buck/quietfire/cautioneating, and does not give its scoring window. M06 `behind` meets the ≥3 rule (Tang, BrainLLM and MapGuide each beat a brain-free or permuted reference on these recordings; best one, BrainLLM, read). M12 names the conclusion it undoes ("a stronger linear decoding floor", §6). The body is 6,968 characters including the table, English only, and has no banned words before the Appendix.

## Findings

1. **Major. M07 state of the art credits the wrong backbone.**
   Text: "**State of the art:** BrainLLM (2023) with Llama-2 7B, METEOR 0.2180 for S3 on the standard test story" (M07), and slots.json M07 `sota`: "METEOR 0.2180 with Llama-2 7B".
   Evidence: BrainLLM Table 2 legend: "we use a publicly available language model GPT2-xl"; Table 15 row "BrainLLM GPT-2 (public, xl) … 0.2180". The full-story result uses GPT-2-xl (1.5B), not Llama-2 7B. Llama-2 7B is used only for the per-frame task (Table 1, Table 14).
   Fix: "BrainLLM with GPT-2-xl (1.5B), METEOR 0.2180 for S3 on the standard test story". Change the slots cell the same way. This also helps the M07 point: the best full-story result already comes from a GPT-2-family model larger than GPT-2 medium.

2. **Major. BrainLLM's value is dated 2023 and cited as a 2023 preprint, but it first appeared in a 2025 version.**
   Text: "BrainLLM (2023) [[3]]" in the M06/M07/M12 State-of-the-art lines. Reference 3: "*arXiv preprint*, 2023 … values from v6 (2025-11)".
   Evidence: arXiv v1 (2023-11-16) was titled "Language Generation from Human Brain Activities". Its abstract has no full-story reconstruction. Table 15, which holds the 0.2180/0.1703 comparison, discusses BP-GPT, first public 2024-05, so it cannot be in v1. The paper is published as Ye et al., "Generative language reconstruction from brain recordings", *Communications Biology* 8:346 (2025), doi:10.1038/s42003-025-07731-7. arXiv gives that journal_ref and DOI, and Crossref confirms them. The value is still prior to the target (2026-07), so the standing holds, but the date and venue are wrong.
   Fix: label the lines "BrainLLM (Communications Biology 2025)". Make Reference 3 the journal article with that DOI, and add "arXiv 2311.09889, v1 2023-11; full-story values first in later versions". Change the bib key/year and verdict.json `standing` to match.

3. **Major. The M12 count of same-dataset decoders is wrong, and a prior the target itself cites is missing.**
   Text: "3 of the 4 earlier decoders of these recordings cited here report every subject against a brain-free or permuted-input reference" and the table cell "All subjects, brain-free reference, of 4 earlier decoders of this dataset (3)". Appendix: "The 4 prior decoders of the same listening data".
   Evidence: the review's own 13-study population holds at least four more prior decoders of the LeBel/Huth listening data:
   - Tang & Huth 2025, *Current Biology* (pmc-11903136). The target cites it in §2 as "Tang et al., 2025". It scores against a language-model null and an alternative null from permuted voxel responses, per participant.
   - Antonello et al. 2024 (arXiv 2405.14055). Scores are "standard deviations above chance level … generating word sequences using the language model without using any brain data".
   - Jalouzot et al. 2025 (arXiv 2505.21304). Uses the "LeBel et al. (2023)'s dataset" and reports chance level.
   - Ye et al. 2025 (arXiv 2505.10356). Huth dataset rows with a "mismatched" control (Table 2).

   PredFT is also a prior on these data (finding 4). "Cited here" picks the denominator from the review's citations instead of from the population. The Appendix says works the target cites were screened but names only Sato and Kobayashi.
   Fix: recount the prior decoders of these recordings (about 8-9) and how many report a brain-free, permuted or mismatched reference for every subject. Most of them do, so `behind` stands and gets stronger. Name Tang & Huth 2025 as a cited prior. Update slots.json `matched`/`n`, the table, the Appendix and the audit's tier_detail. Consider Tang & Huth 2025's per-participant LM null plus permuted-voxel null as the M12 reference instead of the design-only cell "Permuted-input control [3]".

4. **Major. PredFT is labelled [concurrent] but is prior.**
   Evidence: the population lists `acl2026-pred-fmri` ("Language Reconstruction with Brain Predictive Coding from fMRI Data") as concurrent ("first public 2026"). It is arXiv 2405.11597, first public 2024-05-19 per the arXiv API. The ACL 2026 paper is a later version. It decodes the LeBel dataset (S1-S3) with a language model conditioned on brain features (side network), with BrainLLM and MapGuide as baselines (Table 1).
   Fix: move it to prior. Recount M06/M07 (it becomes 14 prior studies; LM in the loop or LM conditioned on brain features 11 of 14) and the M12 same-dataset count. Its BLEU-1 (S3 0.3322) uses 10-frame (20-s) windows and reports no METEOR, so the standing cell does not change. If any sentence mentions it, say that the protocol differs.

5. **Major. M12 says it "undoes" the conclusion, but that rests on a cross-story comparison the review rejects elsewhere.**
   Text: "on their own test story Tang et al.'s null already scores METEOR 0.1323 and BLEU-1 0.1908 [[2]], near the replication's 0.134 and 0.195 on other stories. Verdict: behind against the best comparable work, Tang et al.; it undoes 'a stronger linear decoding floor' (§6)."
   Evidence:
   - The Verdict says the target's three stories have "no shared measure" with "Where There's Smoke". Setting a null from that story against the target's stories is the same unmatched comparison.
   - The fixed-configuration gain (0.134→0.144, Table 1) is not shown to be within noise, so "stronger" is weakened, not refuted. The test-story selection undoes only the 11% figure.
   - The named-conclusion requirement is met.

   Fix: limit the undo to what the evidence supports. For example: "the 11% figure comes from configurations picked on the test stories, and without a null on these stories or a second subject, 'a stronger linear decoding floor' (§6) is unsupported". Either drop the Tang-null comparison or mark it as an inference across different stories.

6. **Minor. The M06 `behind` yardstick mixes designs and judges an outcome; the review should say so.**
   Text: "whereas three earlier decoders of the same recordings beat a brain-free or permuted-input reference [2], [3], [4] … Verdict: behind against the best comparable work, BrainLLM."
   Evidence: Tang and MapGuide score language-model candidates with an encoding model. They are not LLM-conditioned designs. The rules ask to judge protocol, and the target does run the control (§4.2). What it lacks is a decoder that beats the control. Among LLM-conditioned decoders of the same data, BrainLLM (permuted) and Ye et al. 2025 (mismatched) beat a control.
   Fix: state the condition as "decoded output beats a brain-free reference on the same recordings". Say that this is an outcome condition, and name BrainLLM and Ye et al. 2025 as the same-design cases.

7. **Minor. Ambiguous referent in the Verdict.**
   Text: "The proposal-model swap (M07) is standard … Its blind control is a useful warning".
   Evidence: "Its" grammatically refers to the M07 swap, but the blind control belongs to fMRIFlamingo (M06, §4.2).
   Fix: "The direct route's zero-fMRI control is a useful warning, stated by the authors (§5) …".

8. **Minor. The absence claim about the test stories is unbounded.**
   Text: "on three stories no other study scored" (Verdict, verdict.json `basis`); LinkedIn: "Nobody else scored those stories."
   Evidence: this is checked only against the review's population. The target also does not state its scoring window, which is a second reason no shared measure exists.
   Fix: "on three stories that no earlier decoder of these recordings reports, scored with an unstated window". Add the window to the Questions ("Is METEOR computed over 20-s windows as in Tang et al.?").

9. **Minor. The MapGuide and BP-GPT references omit their published venues.**
   Text: Reference 4 "*arXiv preprint*, 2024"; Reference 6 "*arXiv preprint*, 2024".
   Evidence: Crossref lists MapGuide in NAACL 2024 (Long Papers), doi:10.18653/v1/2024.naacl-long.211. BP-GPT appears as "BP-GPT: Auditory Neural Decoding Using fMRI-prompted LLM", ICASSP 2025, doi:10.1109/ICASSP49660.2025.10890142. The arXiv ids match their titles. The Tang (10.1038/s41593-023-01304-9) and Jo (10.1038/s41598-025-29587-x) DOIs match.
   Fix: add the venues and DOIs, keeping the arXiv ids and first-public dates.

10. **Minor. Process wording in JSON.**
    Text: verification_status `open_items`: "BrainLLM values on the standard test story come from its 2025 arXiv version (v6) … The first-public month of Jo et al. is taken from arXiv 2405.06459."
    Evidence: these are notes about how the review was made, which the rules keep out of JSON.
    Fix: move the dating into the reference notes (finding 2) and empty `open_items`.

11. **Minor. LinkedIn text.**
    Evidence: it is consistent with the review and has no slot codes or pipeline words. It inherits the unbounded "Nobody else scored those stories" (finding 8) and the "10 of 13" count, which changes with finding 4.
    Fix: change "Nobody else scored those stories" to "no earlier decoder of these recordings reports those stories". After recounting, change "10 of 13" to "11 of 14" (or the recounted figure).

Count: 11 findings (5 major, 6 minor).
