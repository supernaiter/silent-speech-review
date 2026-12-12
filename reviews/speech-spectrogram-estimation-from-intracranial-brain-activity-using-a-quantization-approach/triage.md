# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Target is an ISCA proceedings paper with no arXiv id. | linkedin.txt deleted |
| 2 | applied | §3.1 remark concerns one utterance at 9 intervals with perfect labels (Fig. 3 caption, "for one utterance"); STOI in §3.2 is decoded output averaged over interval counts; the paper states no sigmoid preference for decoding. | Verdict sentence reworded as an undiscussed tension; claims bullet "is described as keeping ... in one example" |
| 3 | applied | DOI records: 10.21437/Interspeech.2014-164 is Nolden et al.; 10.21437/Interspeech.2014-300 is Zahner et al. | refs.json, .md, .bib, .json |
| 4 | applied | Chen 2024 differs in corpus, unit and participant count. | slots.json M06 sota set to "–"; comparison kept in prose |
| 5 | applied | BrainTalker reports a single-participant PCC of 0.9. | "strongest multi-participant result" |
| 6 | applied | The 8 prior designs are in the topic file population. | Appendix names all 8 with years; Herff 2016 marked as the target's ref. 6 and mentioned in the usual-approach line |
| 7 | applied in part | Diener 2019 (Sec. 1) credits quantize-to-recognize to audio generation; the cross-domain precedent is stated through that read source rather than a new WaveNet reference. | M06 section: "it credits the idea to audio generation ... new for neural-to-spectral mapping, not as a modelling idea" |
| 8 | applied | Concurrent re-use is not repetition of this paper's evidence. | Repetition sentence ends at (§3) |
| 9 | applied | Process wording before the Appendix. | Sentence rewritten without "keyword check" |
| 10 | applied | 56 + 4 + 4 = 64. | Question now asks whether one contact per depth electrode was used |
| 11 | applied | 0.58 comes from the ESANN 2018 version. | verdict.json standing prior_best names the ESANN 2018 version |
| 12 | applied | Registered title: "...Electrocorticography during Imagined Speech Using a Transformer-Based Decoder and a Pretrained Vocoder". | refs.json |

Additional change: the Appendix list of earlier topic-table reads was removed; each of those works is now cited where it carries a point (bounded output by unit selection in EMG, ECoG and intracortical recordings; later return to continuous regression), with notes entries u1-u4 and l1-l5.
Counts: 11 applied, 1 applied in part, 0 rejected.
