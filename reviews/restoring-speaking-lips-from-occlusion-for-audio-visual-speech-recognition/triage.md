# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | DPC-Net (arXiv 2605.01673), Table VI occlusion block: 9.1% at -5 dB, AV-RelScore rerun 10.8%. The five-run spread in its Table VII is for clean-video -5 dB, not the occlusion condition, so no spread claim is made. | Verdict, M06 state of the art, M06 table cell, standing.today, extra.json, audit state_of_the_art and read entries, References |
| 2 | accept | Yu et al. arXiv 2011.07755 Sec. VI-F: "The multi-style occluded data fine-tuning method outperforms the in-painting method"; the in-painting network uses only the current occluded frame. | Verdict, M06 section, claims section, slot note, audit label, Appendix read list; verification_status line removed |
| 3 | accept | Hong et al. Sec. 3.1 and 5.1: Table 1 corrupts random audio chunks with babble; external LM (Sec. 4.2); Conformer with occlusion at -5 dB 17.30% vs 48.7% in the target's Table 1. Schedule difference dropped. | M06 state of the art, standing.basis |
| 4 | accept | AD-AVSR Sec. 4.2 follows Hong et al. only for the visual corruption; noise type and decoder not stated. | State-of-the-art wording, reference note |
| 5 | accept in part | The cell keeps the value but names its condition (Hong et al. occlusion, recogniser trained on corrupted data, not the target's condition). | slots.json M06 sota |
| 6 | accept | Table 3: Wav2Lip 35.26, TalkLip 32.39. | M06 section |
| 7 | accept | Table 2 has three recognisers; LRS3 sentence now names AV-HuBERT. | Verdict, M06 section |
| 8 | accept | Implementation Details describes one occluder set and placement rule without a train/test split. | Verdict, claims section |
| 9 | accept | M06 count: 3 of 160 train on or weight against corrupted video. | slots.json M03 usual approach |
| 10 | accept | Visual Hallucination (AAAI-24, [concurrent]) Sec. 2 describes Hegde et al. generating lip movements from noisy audio; neither restores occluded frames of a real video. Visual Hallucination redated from 2025-02 to 2024-03 in the population ([concurrent] 27, [later] 91). | M06 section, Appendix, References, audit |
| 11 | accept | Process wording removed from the Appendix ("on reading", "not in the collection", "as the target describes") and from verification_status. | Appendix, extra.json |
