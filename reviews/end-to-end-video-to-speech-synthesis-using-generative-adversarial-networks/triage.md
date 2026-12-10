# Triage of the evaluation, 2026-12-10

Target: Mira et al., "End-to-End Video-To-Speech Synthesis using Generative Adversarial Networks" (arXiv 2104.13332; IEEE TCYB 2023). 20 findings: 17 accepted, 3 partly accepted, 0 rejected.

| # | Severity | Decision | Reason and change |
|---|---|---|---|
| 1 | high | accepted | [4] Sec. VI copies Lip2Wav from its paper; "more than halves" is dropped. Each split now names its recognizer (4.07 vs 9.29 and 16.05 vs 32.76 re-scored; 23.13 vs 37.10 on the paper's recognizer, Table VII), and Lip2Wav is noted as not re-scored. `ahead` is kept on the matched comparisons only. |
| 2 | high | accepted | standing.basis and the Appendix now say: same speakers, split ratio and recognizer; each system scored on its own authors' test samples. |
| 3 | medium | partly | The verified conditions are added to the Verdict, the M06 state-of-the-art line, standing.today, the M06 cell and the audit: about 3,500 h of audio pre-training, ground-truth audio in training, best of 16 variants. The lead is stated as "0.40 points behind the best", not "level with the best", because 3.67 is lower on the same recognizer. at_publication stays "new best". |
| 4 | medium | accepted | Checked against the source, the M06 `ahead` holds: the labels match [2] (paired audio, no text). Its heading is now the encoder and generator. Attribution by elimination cites the 9.71% and 9.01% rows (about 2.7 of the 14.08 points tested, about 11.4 left to the encoder). |
| 5 | medium | accepted | "An order a later recognizer keeps" is removed. A Baselines bullet states that Vid2Voc goes from 22.14% to 9.29%, passing the 2019 GAN at 19.94%. |
| 6 | medium | accepted | The Lipper user study (10 annotators, Table 12) was confirmed in the source. Listener tests are now 7 of 12 (objective metrics only: 5) in the body, Appendix, slots, audit and extra. |
| 7 | medium | accepted | The unseen-speaker WER caveat is credited to the authors (§VII-A), with their note that PESQ, STOI and MCD still improve. The Verdict is restricted to WER. |
| 8 | medium | accepted | The Michelsanti values come from the lip-reading branch, and their ESTOI favours the mouth on both splits. The mouth-crop bullet is dropped. |
| 9 | medium | accepted | The LRW bullet now calls 42.51% a word-classifier error, not comparable to Lip2Wav's recognizer WER. |
| 10 | medium | accepted | The M12 state of the art is now Kim et al. 2023/AAAI 2024: GRID naturalness MOS 4.46 ± 0.07 from 30 raters (Table 1), read and added to the references, the audit (role sota) and notes. |
| 11 | low | accepted | "rule (b)" and "the rule's 3" are removed before the Appendix. |
| 12 | low | accepted | "Halves" is gone. The gap is now written as the "14.08-point Table III gap to [2] (15.87 re-scored)", with calc marks on the reviewer's arithmetic. |
| 13 | low | accepted | 17.08% (V2A with basic fine-tuning) is named as the next-best unseen result. |
| 14 | low | accepted | plan.json: "entries" and "title match", 189 candidates, `not_audited` with factual reasons; the process note is removed. |
| 15 | low | accepted | notes.json key renamed to `cited_comparators`. |
| 16 | low | accepted | "(topic table, appended)" is now "(topic table)". |
| 17 | low | partly | The M06 usual-approach line now reads "11 of 12 classified (13 prior, MyLipper unclassified)". The other counts refer back to the same 12 through the Appendix rather than repeat it. |
| 18 | low | accepted | Row `en` is filled from the paper: task, vocabulary, speakers (seen and unseen splits), mode, key result and limitations. Session stays "Not stated" because the paper does not report sessions. |
| 19 | low | accepted | Added from Crossref: LipSound2 TNNLS 35(2):2772-2782; Facetron EUSIPCO 2023, pp. 281-285. |
| 20 | low | partly | The t105 quote is extended to the GRU replacement sentence, and the "e.g." split is removed so the sentence is one row. claims.md was rebuilt and refilled; the row numbers have changed since the evaluation. |
