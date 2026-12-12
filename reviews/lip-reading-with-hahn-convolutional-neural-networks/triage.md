# Triage: lip-reading-with-hahn-convolutional-neural-networks

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Body trimmed; the length gate now counts 6,941 characters (limit 7,000). | M06 section, Verdict, claims-outrun and next-steps lists |
| 2 | accepted | All 5 prior LRW decoders learn the front end and model time with 3D convolution or recurrent/attention layers (M12 audit decisions); HCNN tiles frames (Sec. 4.2.2). | M06 Usual approach and Verdict sentence state the design basis; the AVLetters/AVLetters2/CUAVE population is labelled as serving the novelty bound only |
| 3 | accepted in part | Petridis et al. 2017 (arXiv 1709.00443, Sec. 4) hold out 5 of the 40 training subjects for OuluVS2 validation; added. The MKPLS 65.13% is the maximum of its own test table (Table 4); noted in the M06 state-of-the-art line. Standing stays "below the best": HCNN's 59.23% is also below the concurrent 66.3% ten-run mean. | M12 Usual approach; M06 State of the art; M12 audit read entry; notes p18 |
| 4 | accepted | am-LSTM 88.83% cross-modality (arXiv 1701.04224, Table 3); the results table gives no split. | M06 State of the art; notes p19 |
| 5 | accepted | Out of Time Sec. 4.3: the ConvNet comes from synchronisation training on BBC video and is frozen; tested on the 12 subjects' recordings. | M12 section sentence on SyncNet |
| 6 | accepted | The ablation has no equal-size control. | Verdict: "cannot separate Hahn polynomials from input size" |
| 7 | accepted | [Petridis and Pantic 2016] does not support "two decades". | M06 paragraph reworded without the time span |
| 8 | accepted in part | Clause reworded as plain data: "0.75 on the topic's broader seed list". Kept because the gate requires the stored recall value of the topic to appear in the Appendix. | Appendix, M12 topic |
| 9 | accepted | Provenance narration removed from verification_status. | extra.json, <slug>.json |
| 10 | accepted | Count removed from the slots.json field strings; the renderer adds n. | slots.json M06, M12 |
| 11 | accepted | CVPR 2013 original noted in the reference note (doi:10.1109/CVPR.2013.94). | refs.json, reference 4 |

Counts: 9 accepted, 2 accepted in part, 0 rejected. Standing unchanged.
