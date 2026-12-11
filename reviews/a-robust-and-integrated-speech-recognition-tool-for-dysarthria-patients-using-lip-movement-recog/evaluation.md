Evaluator: a language model separate from the writer

# Evaluation: A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition (etasr-17799-dyslip)

Version check: the wiki source text is the ETASR article itself (Vol. 16, No. 3, 35660-35669; DOI 10.48084/etasr.17799; Crossref issued 2026-06-06). The review's first-public date of 2026-06 is correct.

Checked and found correct (no finding): Jeon et al. 5.059% WER unseen and 1.011% overlapped on LipNet's speakers 1, 2, 20 and 22 and 255 sentences per speaker (pmc-8747278-multicnn, Sec. 4.1 and Table 2). SIFLip "0.79" and "6.23" in GRID columns headed "CER", while Sec. 4.1.1 names WER as the metric (arxiv-2506.07572, Table 1). SIFLip (2025-06) is prior to the target. No concurrent GRID result in the collection beats 0.79 seen or 5.059% unseen: MA-LipNet 1.09%, LinProVSR 0.99%, LipCoordNet 1.7% and NAVIR 3.3% overlapped are all higher. The M12 tally is 30 + 3 kept labels plus 3 + 1 added = 33 of 37, with 4 not stated, and agrees with the audit decisions. The M07 tally is 9 included priors, all labelled "with and without". LipType Table 7 gives 40.9 to 20.5 (PP + LipType, then the full repair chain). Innocente gives 92.92% to 96.4% after Levenshtein correction (Table 5). Liu 2019 used 8 UASpeech dysarthric speakers with video. The target's numbers check out: 6152/81/26/64 sum to 6,323; Table III has 95.2/97.2/98.8/98.2; Table IV has 74% no-change recall; BLEU is 0.57; T5 accuracy is 78%. Every DOI and arXiv id in the references matches its title (Crossref). The M07 `behind` verdict meets the rule: 9 earlier works that measure correction on their own output, and LipType, the best of them, was read. The M12 section undoes a named conclusion ("outperformed other models", §V), so it is allowed.

## Findings

1. **major. The "first of its kind" claim is quoted only in part, and the counterexamples given do not meet its qualifier.**
   Text at fault (Verdict and verdict.json `position`): "This undoes the claim to be \"the first of its kind to integrate speech recognition with grammar correction\" (§VI): its own references 24 and 26 already correct a lip reader's output".
   Evidence: the full sentence in §VI is "The research is the first of its kind to integrate speech recognition with grammar correction to be effectively used by dysarthria patients in a professional environment." The rules require claims to be quoted in full, and the dropped clause is the part the counterexamples must meet.
   - Reference 24 (VALLR) has no patient population. Its LLM also reconstructs words from a phoneme sequence ("fine-tuning for phoneme-to-word reconstruction"); it does not correct recognized text.
   - Reference 26 (Innocente) targets impaired patients, but it records five subjects whose impairment the excerpt does not state, and its stage is Levenshtein vocabulary matching, not grammar correction.
   - A direct prior on the qualified claim exists: La Quatra, Koudounas, Salerno and Siniscalchi, "Exploring Generative Error Correction for Dysarthric Speech Recognition", arXiv:2505.20163, first public 2025-05-26 (Interspeech 2025). It pairs speech recognizers with LLM-based error correction on dysarthric speech (Speech Accessibility Project Challenge). This is more than 6 months before the target, so it is prior.

   Fix: quote the full sentence. Name La Quatra et al. 2025 [arXiv:2505.20163] as the prior that already integrates recognition with LLM text correction for dysarthric speakers. Keep reference 26 as the lip-reading prior for impaired patients, with its correction described as vocabulary matching. Describe VALLR as "an LLM that turns the lip reader's phoneme output into words", not as correction. Apply the same change to verdict.json `position`.

2. **minor. The 0.79 label is accurate but leaves the metric open, although the source settles it.**
   Text at fault: "0.79 on seen speakers in a column labelled CER [[2]]" (Verdict, M12 section, M12 table cell, standing).
   Evidence: SIFLip's GRID column lists LipNet 4.8, WAS 3.0 and LipFormer 1.45. These are those papers' word error rates; LipNet's overlapped CER is 1.9 and its WER is 4.8. SIFLip's text also calls LipNet's 4.8 a "CER". So the column holds WERs under a CER header, and Sec. 4.1.1 states that WER is the metric. Meanwhile standing `task` says "word error rate by speaker split", and the review offers no comparator for seen speakers whose metric is clear.
   Fix: write "0.79% WER (the table header says CER, but the column's baseline rows are those papers' WERs)". Alternatively, add Jeon et al.'s 1.011% WER on overlapped speakers as the comparator whose metric is not in doubt.

3. **minor. Jeon et al. is dated 2022, but it was first public in 2021-12.**
   Text at fault: "5.059% WER on unseen speakers (2022)" (M12 section).
   Evidence: Crossref and PMC give an online date of 2021-12-23. The issue is 22(1), 2022.
   Fix: "(2021)". The reference entry can keep the 2022 issue year.

4. **minor. VALLR's own text contradicts the 33.9% baseline the review states.**
   Text at fault: "VALLR reaches 18.7% WER on LRS3 with fine-tuned Llama 3.2-3B against 33.9% with untuned GPT-2" (M07 state of the art; table cell "VALLR 33.9% to 18.7%").
   Evidence: VALLR's text says the untuned GPT-2 baseline "achieves a WER of 23.9%", while its Table 5 lists 33.9.
   Fix: write "33.9% in Table 5 (23.9% in its text)", or give only the comparison between the two fine-tuned models (22.8% to 18.7%).

5. **minor. The MONA LISA figure uses validation WER and sets a single model against an ensemble.**
   Text at fault: "an LLM merging several recognizers' outputs cuts validation WER from 20.6% to 7.3% [[8]]".
   Evidence: 20.6% is the best single MONA model on validation. The 7.3% comes from a fine-tuned LLM over a 10-model ensemble on validation, and the same row gives 12.2% on test (Table 4 of arxiv-2403.05583).
   Fix: "from 20.6% for the best single model to 7.3% on validation (12.2% on test)".

6. **minor. The M07 state-of-the-art cell mixes conditions that do not match the target.**
   Text at fault: M07 table cell "LipType 40.9% to 20.5% WER (2021); VALLR 33.9% to 18.7% WER, LRS3 (2025)".
   Evidence: the target has no result for correction on its own output, so no cell can be on the same task and condition. LipType's figures are seen data from its own lighting sessions, with pre-processing applied to both numbers. VALLR's are on LRS3.
   Fix: write "–", or add the conditions: "LipType, own lighting-session data, seen: 40.9% to 20.5%; VALLR, LRS3: 33.9% to 18.7%".

7. **minor. The review says §VI repeats the claim that dysarthric patients were tested, but §VI only says they could be.**
   Text at fault: "§II says the model is \"tested on videos of specific dysarthria patients\" and §VI repeats it".
   Evidence: §VI says "With transfer learning, the model can be pretrained and tested on lip movement videos of dysarthria patients". That states a possibility, not a result. Only §II asserts that testing took place.
   Fix: "§II says ...; §VI says only that it 'can be ... tested' on such videos". Make the same change in the M04 note ("claimed in Sec. II and Sec. VI").

8. **minor. The review says the 98.29% "comes from" the confusion counts, but those counts give a different accuracy.**
   Text at fault: "The 98.29% comes from 6152 TP, 81 FN, 26 FP and 64 TN (§V, Fig. 7)".
   Evidence: (6152+64)/6323 = 98.31%. Precision (99.58%) and recall (98.70%) do match the counts.
   Fix: "The counts give 98.31%, not the stated 98.29%<!--calc-->", or simply "is reported with".

9. **minor. The wording of the M07 population is loose, and one prior with the same design is missing.**
   Text at fault: "all 9 earlier lip- or face-video recognizers with a separate correction stage measure it on their own recognition output (Appendix), from LipType in 2021 [[4]] to VALLR [[5]]".
   Evidence:
   - Three of the 9 are audio-visual generative error correction systems (isca-ghosh24b-lipger, arxiv-2501.04038, arxiv-2510.13281). They correct an audio recognizer's hypotheses, with video as conditioning, rather than a lip reader's output.
   - VALLR (2025-03) is not the latest of the 9; arxiv-2510.13281 (2025-10) is.
   - The collection also holds arxiv-2406.00901 (Kadkhodaei Elyaderani and Shirani, 2024-06). It is a GRID audio-visual sequence-to-sequence model with a "corrective enhancement" spell-correction step, and it reports WER with and without that step (+CE). It meets the inclusion rule and is absent from the decisions. It would make the count 10 of 10.

   The verdict is unchanged. Fix: "from LipType (2021) to 2025, three of them correcting an audio recognizer's hypotheses with lip video". Add arxiv-2406.00901 to the audit and update the count to 10 of 10 in all places.

10. **minor. Script names appear in published JSON.**
    Text at fault: `verification_status.gates`: "check_review, verify_quotes, audit_tally" (<slug>.json, extra.json).
    Evidence: the lessons ban tool or script names in any published JSON value.
    Fix: drop the `gates` field, or replace it with a neutral statement without names.

Count: 10 findings (1 major, 9 minor).
