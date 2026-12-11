# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table I: Whisper Large Zero-Shot non-English average 21.3% (notes t42), 0.9 points behind 20.4%; Fast Conformer with extra videos 9.7% vs 10.1% on the high-resource average (t6, t2). | Verdict sentence 1; verdict.json short and standing.basis |
| 2 | accept | The review's own label-mismatch evidence (t41, p5); clean ablation differences minor (t44, Sec. III-D). The "ahead" now rests on the initialisation: first multilingual audio-visual recognizer initialised from Whisper, and by result over earlier audio-visual systems. | Verdict sentence 2; M03 paragraph; slots M03 choice cell |
| 3 | accept in part | AV-HuBERT is in the published population for its multilingual pre-training experiment (arxiv-2201.02184, matching passage on monolingual versus multilingual videos), so it is not dropped. The Appendix now states this exception to the English-only exclusion. | Appendix setting |
| 4 | accept | The audit label reads "AV or visual self-supervised encoder, English lip-reading transfer, or from scratch". | M03 Usual approach; slots M03 field |
| 5 | accept | Table II: medium Arabic 96.4 to 95.3 (t47); Table A2 French medium reversals at 10 dB babble (LRS3 and MuAViC), 5 dB speech and 10 dB music+natural (t45, t46). | Verdict last sentence; claims "All languages" item |
| 6 | accept | XLAVS-R gives 0 dB for training only (p4); the test SNR comes from MoHAVE's caption (c3); the scorers differ (p14, t43). The causal remark no longer carries a calc marker. | Verdict sentence 1; noise item in the claims section |
| 7 | accept in part | Fast Conformer's Whisper Large run gives Fr 9.4 vs 14.5 here (p15, t42); scorers differ (p14, t43). Added as a claims item and a question. The MoHAVE dissertation figure was not used: that study is outside the cited set. | New "Copied numbers, different scorers" item; Questions |
| 8 | accept | "with source text" removed before the Appendix. | M03 Usual approach |
| 9 | accept | The Prajwal et al. abstract maps lips into a frozen pretrained ASR model and identifies the spoken language (c4); concurrent (2024-09). | M03 Usual approach; Appendix read list; refs.json |
| 10 | accept | Crossref gives pages 2420-2424 for doi:10.21437/Interspeech.2024-322. | refs.json, .bib, References |

Counts: 8 accepted, 2 accepted in part, 0 rejected.
