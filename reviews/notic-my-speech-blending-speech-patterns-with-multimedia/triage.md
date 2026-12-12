# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Table 3 of arXiv:2105.02802 lists "VGG-M + Attentive Bi-LSTM [26]" (this paper) at 87.0% in the three-view column of the ten-phrase, speaker-independent comparison; no source for the figure is stated (Sec. 4). "No shared measure" holds at publication only. | Verdict first sentence; verdict.json short, standing.today and basis, position; M06 state of the art; linkedin.txt |
| 2 | applied | arXiv:1710.07161, Multiple-View Experiments: "the feature vectors obtained from the LSTM are concatenated" and fed to a tandem GMM-HMM on OuluVS2. Population 10 prior, concatenation 4. | M06 audit (include, label), slots M06 (of 10, 4), M06 usual approach, Verdict, Appendix, notes m0, refs |
| 3 | applied in part | arXiv abstract of 1811.04903 (published 2018-11-12; ICASSP 2019, doi 10.1109/ICASSP.2019.8682650, checked): separate encoders per microphone array, joint CTC/attention decoding, stream attention steering the decoder. Not in the collection, so cited only for what its abstract states. | Verdict, M06 evidence paragraph, Appendix (cross-signal precedents), notes w1, refs, audit note |
| 4 | applied | Five-view 95.1% (mean of ten runs, 12 test subjects) in Table A6 of arXiv:1709.00443 matches the target's five-view condition. | slots M12 sota; M12 state of the art; M12 audit slug keys |
| 5 | applied | (a) arXiv:1802.06399 records the ten phrases on its own corpus, not OuluVS2 data: excluded, 9 prior, 7 with stated test speakers, 2 with repeated runs. (b) Sec. 5.1 does say "unseen speakers"; wording changed to no count or identity. (c) Link from missing metric to the undone claim made explicit. | Verdict, M12 section, slots M12 (of 9, 7), Appendix, M12 audit slug keys |
| 6 | applied | As finding 1: figure appears only for three views and with no stated source. | M06 state of the art line |
