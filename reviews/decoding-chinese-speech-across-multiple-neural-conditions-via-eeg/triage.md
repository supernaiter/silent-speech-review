# Triage: decoding-chinese-speech-across-multiple-neural-conditions-via-eeg

Date: 2026-12-11. Evaluation: decoding-chinese-speech-across-multiple-neural-conditions-via-eeg.eval.md (9 findings, 2 major and 7 minor).

| # | Severity | Decision | Reason and change |
|---|---|---|---|
| 1 | Major | Accept | Liu 2026's text confirms that it uses eight electrodes (F5, FT7, FC5, FC3, TP7, CP5, CP3, P5), single-character verbs and subject-specific models. The target uses two-character words, 128 channels and one participant. Two figures 0.1 point apart on different items and montages do not make a "level" standing. Changes: the standing is now "no matched result" in the Verdict, `today`, `basis`, `short` and linkedin.txt, and T-MSPD's chance level (10%) is now stated. |
| 2 | Major | Accept | Alba Diaz (MEG, 203 sensors, intended and spontaneous speech) and Rekrut (64-channel English imagined speech) are not on the target's task. The M05 and M12 `sota` cells are set to "–", and the comparisons stay in the prose with their conditions stated. The topic-table SOTA entries for M05 and M12 in extra.json are set to null. |
| 3 | Minor | Accept | The paper does not state the recording order (notes t39). The support is indirect: two sets were re-acquired whole (Sec. 2.4). The confound is now worded as "likely confounded with recording block". The review now credits ICA and the 0.1–30 Hz band (Sec. 3.2.1). The 3M-CPSEED contrast now gives chance 50%, one participant, and the fixed order inside each trial. |
| 4 | Minor | Accept | The logo sEEG study (doi-10.1101-2023.11.05.562313; four participants, overt sentences) is a recording separate from the two-participant sEEG tone study. It is added as overt-only, so the counts go from 18 to 19 earlier studies, single-condition from 13 to 14 and overt-only from 7 to 8. The MEG arXiv version 2506.12817 is merged with its journal version. The direction of the result is unchanged. Xiong et al. 2025 (overt and imagined Mandarin EEG, 13 participants; checked in its text) is now cited against the "first" claim, which is quoted in full with its hedge. The review now credits masked feedback as new for Mandarin (0 of 19), citing Sec. 1. |
| 5 | Minor | Accept | Rekrut keeps 32 of 64 channels; the target keeps 43–51 of 128. The sentence now says "a smaller share but more electrodes, from a montage twice as dense". |
| 6 | Minor | Accept | Rekrut scores its reduction curves on the test set (notes c7c). CAT-Net does not say on which trials its attention weights were computed; this was checked in its Channel Selection and K-Fold sections (notes c4d). The M12 usual-approach line now gives the count, 5 of 9. |
| 7 | Minor | Accept | Tables 7 and 8 confirm the pairing: 69.83% is Vocabulary-Overt with EEG-Conformer, and 31.67% is Vocabulary-Overt-noisy with STFT-SVM. The bullet now names both. |
| 8 | Minor | Accept | The M04 section now says why it is standard: the design departs from the single-condition norm, but each element has an earlier precedent. |
| 9 | Minor | Accept | The Appendix now reads "topic-table rule" and "excluded from the Mandarin keyword set". The `reading` field is removed from verification_status. |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
