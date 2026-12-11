# Triage: towards-inclusive-communication-a-unified-framework-for-generating-spoken-language-from-sign-lip-and-audio

10 findings: 10 accepted, 0 accepted in part, 0 rejected.

1. **Accept.** OpenASL (Shi et al., EMNLP 2022, arXiv 2205.12870v1) was checked. Sec. 4.3 says "we rely on an external English lip-reading model (Shi et al., 2022b) and extract mouthing feature". Sec. 4.4 gives each stream its own encoder: "three independent transformer ... encoders". Table 6 shows global 7.69, + m 7.97, + m + h 8.39. SignMusketeers (arXiv 2406.06907, Findings ACL 2025, doi 10.18653/v1/2025.findings-acl.1157) has a separate face stream (DINOv2-F). Both are added as prior. OpenASL now leads the Verdict and the "claims outrun" rebuttal. M05 translation recounted.
2. **Accept.** The STMC AAAI version (arXiv 2002.03187) has separate full-frame, hand, face and pose cues (Sec. 3.1, Table 2). The target cites the TMM 2021 version as [8], titled "recognition and translation". The TMM full text was not obtained, so its translation results were not read. All twelve cited translation systems were re-classified from their own papers. Uni-Sign (ref. [74]) gives its face-keypoint group an unshared encoder (App. A.1), so it moves to the minority. YouTube-ASL and SSLT concatenate face landmarks into one pose input and stay one-stream. The "claims outrun" bullet now names STMC. The open item is removed.
3. **Accept.** STMC Table 6 rows are Koller et al.'s CNN-LSTM-HMM. They are now attributed to Koller, Camgoz, Ney and Bowden, IEEE TPAMI 42:2306-2320 (doi 10.1109/TPAMI.2019.2911077, Crossref-checked, online 2019-04). The paper is labelled prior and its numbers are marked "as tabulated in" STMC.
4. **Accept.** Dey et al. Table 4 compares the two inputs as alternatives. Dey is now counted as mouth-only. Translation: one visual stream 11 of 17, a mouth or face stream 5 (OpenASL, Camgoz, STMC, SignMusketeers, Uni-Sign), mouth alone 1 (Dey).
5. **Accept.** Camgoz Sec. 5: "trained on 61 and 40 hand shapes and mouthing classes respectively". The Verdict now says "mouthing features". The 17.76 ± 0.49 multi-channel result was not added because of body length.
6. **Accept.** Target Table II note: "labels generated from the VoxCeleb2 [70] dataset (1,326 hours) during fine-tuning". The pseudo-labelling is added to the Verdict, the standing basis and the M03 state of the art, with u-HuBERT 29.1% as the best single model without pseudo-labels.
7. **Accept.** Table I lists SSVP-SLT† at 15.5. The first sentence now says "0.3 below SSVP-SLT's 15.5 with YouTube-ASL", marked as own arithmetic. SSVP-SLT is added (ACL 2024, doi 10.18653/v1/2024.acl-long.467).
8. **Accept.** The gates string and the second open item are removed from extra.json, and so from the row JSON.
9. **Accept.** The counts now name the usual design. M03 is 544 of 549 with no shared model across speech inputs; the 5 exceptions are kept as a minority. M05 is 11 of 17 with one visual stream. The tiers are confirmed design labels in the slots, both audits and the JSON.
10. **Accept.** The run-spread sentence is reworded as an inference: "smaller than the 0.82–0.88 BLEU-4 spread Camgoz et al. measured over 10 runs on PHOENIX14T, so a repeat could erase them". The Verdict no longer states it.

Not adopted: UniModal-LSR (a 2026 journal model, [later]). It was a suggestion rather than a finding and does not change any verdict.

Standing unchanged: new best at release on How2Sign without YouTube-ASL (15.2 vs VAP 12.9). Verdicts unchanged: M03 ahead, M05 standard.
