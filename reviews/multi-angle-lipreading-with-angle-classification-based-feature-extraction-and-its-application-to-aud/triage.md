# Triage: multi-angle-lipreading-with-angle-classification-based-feature-extraction-and-its-application-to-aud

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Jeon and Kim 2022 Table 2 gives 98.31/97.89/97.21/96.78 (mean 97.55) on OuluVS2 phrases (Sec. 4.3, "correspond to the OuluVS2 dataset phrases"). The exclusion as a sentence task was wrong. The protocol differs: the metric is "Top 10 Accuracy" with no definition, decoding is CTC, and the printed training and test speaker lists overlap (Sec. 3.1). | Verdict sentence 1, State of the art line, M06 table cell, standing.today, audit (both records included as [later]; new state_of_the_art and read entry), Appendix ([later] 1; 8 included records, 5 studies), extra.json |
| 2 | accepted | Journal article with no arXiv id. | linkedin.txt deleted |
| 3 | accepted | Jeon Table 3 has two Han rows (88.55 and 92.60). Han gives one value per angle; the target gives a three-run mean. At 0 degrees the stronger prior is Petridis et al. 2020, with a 10-run mean of 93.6 (Table 1). | State of the art line, standing.prior_best |
| 4 | accepted | Same phrase labels on both sides; the mismatch is in the training data (Sec. 3.1.2 and 4.3). | Verdict: "not matched for training data" |
| 5 | accepted | Petridis 2017 Table 3 caption: all views first, then "fine-tuned with data from the corresponding view". | Usual approach line, Appendix design labels, audit counts (pretraining plus fine-tuning 1, single all-angle model 1) |
| 6 | accepted | Petridis AV Sec. 5: "the audiovisual system is trained with clean audio"; the target's Table 2 includes car noise in audio training. | Verdict last sentence |
| 7 | accepted | Title page of arXiv 1709.00443 lists Petridis, Wang, Li and Pantic. | refs.json, bib |
| 8 | accepted | Crossref: AAAI 33(01):2588-2595, doi 10.1609/aaai.v33i01.33012588. | refs.json, bib |
| 9 | accepted | The label came from citing the conference version before the target. The conference version is now named in the text through Jeon and Kim's table and listed in extra.json, not as a separate reference. | Verdict sentence 1, references |
| 10 | accepted | Both quotes are lower case and mid-sentence in the source (Sec. 5, Sec. 1). | Claims section, with leading ellipses |
| 11 | accepted | arxiv-2006.08599 reports viseme error rate only. | Audit cited-absent list, Appendix sentence |
