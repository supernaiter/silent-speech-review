# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | §2.1.3 defines the energy proxy as "the root mean square (RMS) of the neural signal" (arXiv v1 text line 207) and §1 speaks of prosody "from speech-related neural activity"; the code computes energy on the audio segment (src/neural_signal_encoder.py:131, 228). This is a contradiction between paper and code, not an omission. The optional citation of the 2026 chapter was not added, to stay within the length limit. | M06 evidence paragraph; claims-outrun bullet; notes t28 |
| 2 | accept | MiSTR uses tenfold CV with audio-derived inputs; NeuroIncept uses an 80-20 split with neural-only input (Sec. II-D); Buragohain Table 2 lists NeuroIncept at 0.9050 under their protocol. No prior matches MiSTR's split and input. | Standing set to "no shared measure"; Verdict sentence 1; short; extra.json; notes b4; linkedin.txt |
| 3 | accept | The authors do not say which code produced Table 1; the README offers the released source for reproduction (README.md:50). | Verdict sentence 2 ("as released"); notes c17; linkedin.txt |
| 4 | accept | Verwoert et al. state this about their linear-regression reconstructions (Technical Validation). | Verdict last sentence; M06 evidence |
| 5 | accept | The state-of-the-art cells use a different split than MiSTR. | M06 and M08 table cells set to "–"; M08 state-of-the-art line now states that 3.92 is lower but under another split, with audio-derived inputs, and that MCD precedes the phase step |
| 6 | accept | src/spectrogram_mapper_transformer.py:142 writes audio through the toolbox Griffin-Lim (notes c15). | M08 evidence; new question for the authors |
| 7 | accept | The review describes the released code, not the paper's method. | linkedin.txt |
| 8 | accept | The DOI record gives pp. 2930-2934. | refs.json; reference 1; .bib |

Counts: 8 accepted, 0 accepted in part, 0 rejected.
