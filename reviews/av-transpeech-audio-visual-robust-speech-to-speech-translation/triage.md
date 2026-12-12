# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | CVSS abstract: pairs "from 21 languages into English"; paper Sec. 4.1.2 names wav2vec 2.0 LARGE (Libri-light) and unit mBART (VoxPopuli) in the transferred model | Verdict sentence 3; M03 evidence; new bullet under claims; new author question; LinkedIn; CVSS reference added |
| 2 | accepted | Target Sec. 2.3 cites Afouras et al. 2020 (ASR teacher distillation, Abstract read); Pan et al. 2022 initialize the audio front-end from wav2vec 2.0 (Sec. 1 read); the M03 comparison now uses the audio-visual recognition topic table dated to 2023-05 (3 of 126 earlier studies reuse an audio-only model); TaLNet audit and citation removed; verdict stays standard | M03 section, slots M03, Appendix, audit replaced, extra.json |
| 3 | accepted | AV2AV Sec. 4.1: m-AVHuBERT trained on 7,011 h of multilingual audio-visual data | Verdict sentence 1; standing.today; LinkedIn |
| 4 | accepted | Target Sec. 1 contributions claim the first textless audio-visual speech-to-speech translation | Verdict sentence 1 |
| 5 | accepted | The 464-study population covers lip and face video only | Verdict sentence 2 bounded to lip or face video |
| 6 | accepted | Body trimmed; the sentence repeating the Appendix removed | Body now 6,902 characters by check_review |
| 7 | accepted | AV2AV Table 1 repeats this paper's numbers; it does not state a rerun | M08 section worded as an inference |
| 8 | rejected (no change needed) | The review already uses the registry DOIs; the collection's manifests for cvf24-choi_av2av and cvf23-cheng_mixspeech carry wrong DOIs | Flagged in the hand-off |
| 9 | accepted in part | 174.0 h not confirmed from a source here; the paper's Table 1 value (170 h) is now attributed to Table 1 | Claims bullet on Table 1 |
