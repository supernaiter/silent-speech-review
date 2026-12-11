# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Korbar et al. 2024 (arXiv 2401.12039v1, Sec. 2.2) assign character names "regardless of whether a speaker is visible or not"; Huh and Zisserman 2024 (arXiv 2410.11068v1, Sec. 4) use "audio-only embeddings to assign identities when the face is not visible". Both are cascades that transcribe one talker per segment, so they fall outside the overlapped-speech population; M08 stays ahead within it, but the unqualified first-claim wording was too broad. | short, standing task and basis, Verdict sentences 1-2, M08 State of the art, Appendix exclusions and Read list, refs (2 added), audit slug keys |
| 2 | accept | Table 1, one utterance with off-screen talkers: VWER equals WER for both systems (18.2/18.2, 18.4/18.4), so the 0.2-point gap is recognition, not attribution; "level" contradicted the claims section. | Verdict sentences 3-4 |
| 3 | accept | Target Sec. 1 credits ASD and diarization with off-screen speakers but not as the origin of the token and does not cite AVR-Net or AFL-Net; AVR-Net comes from AVA-AVD (target ref [16]); DOI 10.1145/3503161.3548027 checked. | M08 paragraph; AVA-AVD added to refs |
| 4 | accept | Filled cell beside not_reported; the 2025 review rated the same practice standard. | slots M12 standard, note keeps test-set size |
| 5 | accept | Sec. 4.3: three-face assignment applies to "both multi-talker AVSR and the proposed method"; the conventional model was trained with visible speaking and non-speaking participants; Sec. 4.1 cites only the constraints of [26]. | claims-section bullet on the 2025 model's drift |
| 6 | accept | Same condition, both metrics now given. | slots M08 sota |
| 7 | accept | Two utterances 25.4->27.9 and 25.8->30.4; three utterances 33.4->37.9 and 33.7->42.6 (gaps 4.5 and 8.9). | M08 paragraph |
| 8 | accept in part | Label kept as [concurrent] (month rule); day-level dates stated. | Appendix |

Totals: 6 accepted, 2 accepted in part, 0 rejected.
