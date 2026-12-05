# Triage of the evaluation

17 findings: 17 accepted, 0 rejected.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Afouras et al. Table 2 gives TM-seq2seq audio-visual 58.0% to 35.9% and TM-CTC 64.7% to 33.5% at 0 dB; the target's Table 8 pairs the models | Claims outrun the evidence: both reductions (38.1% and 48.2%) with a note that the comparison crosses models; both rows added to the notes |
| 2 | accepted | Table 6 ablation shows most of the AVSR gain comes with wav2vec 2.0 plus the hybrid CTC/attention decoder | Verdict and short verdict now credit the audio pipeline, not the audio front end alone |
| 3 | accepted | LiRA reports 39.1% for its supervised baseline; the contrastive pre-training work reports 45.0% without an LM | M03 State of the art: LM conditions stated for every comparator, no-LM comparator added |
| 4 | accepted | Weng and Kitani (2019) inflate ImageNet weights into a lip-reading front end | M03 paragraph cites it; ImageNet count is now 27 hits, 5 of which initialise the front end; added to the read list and the appended M03 table entry |
| 5 | accepted | Target uses 224 h LRS2 plus 157 h LRW labelled; both comparators use about 380 labelled hours | M03 State of the art names the target's 224 h of LRS2 plus 157 h of LRW; the M12 comparison notes that target and main comparator both use about 380 labelled hours |
| 6 | accepted | The 1.3% system reports no spread; seeds appear only for its LRS3 low-resource models | M12 State of the art cell and the appended M12 table entry |
| 7 | accepted | Process wording in the Appendix, the appended table entries and the notes | Removed from the review, the appended M03 and M12 entries, the notes and the extra fields; inclusion rule now says entries were read in the matching passage |
| 8 | accepted | AV-HuBERT is first public 2022-01, inside the [concurrent] window | Notes role set to concurrent; the appended M03 entry no longer lists it among priors and records it as a concurrent comparator; replaced in the prior read list by Weng and Kitani |
| 9 | accepted | Source sentences use lower case at the quoted points | Quotes restored to the source capitalisation |
| 10 | accepted | Sec. 4.4 repeats the training-time point without figures | Training-time bullet cites Sec. 1 and notes the Sec. 4.4 repetition |
| 11 | accepted | The paper does not state whether the LRW stage was kept for the 28-hour models | Statement removed; added as a question for the authors |
| 12 | accepted | AV Taris reports character error rate and word count in an auxiliary experiment | M12 count is now 12 of 13 with one WER spread and one CER spread; quote replaced in the notes and the appended entry |
| 13 | accepted | Most of the 99 prior AVSR studies predate the pre-trained encoders | M03 Usual approach adds 0 of the 13 prior LRS2 studies; table count relabelled as 0 of 99, pattern match then read |
| 14 | accepted | The deciding works appeared as bare identifiers | Cited as references: Shi et al. 2022 and Zhang et al. 2022 [concurrent], Sterpu and Harte 2020 prior |
| 15 | accepted | The 1.3% system uses in-domain audio-visual unlabelled data and self- plus semi-supervised training | M03 State of the art and Verdict wording changed |
| 16 | accepted | Crossref gives volume 44, pages 8717-8727 for the journal version | Afouras reference completed, with an early-access note |
| 17 | accepted | Sec. 4.5 states the smaller visual gain and the missing temporal pre-training | M03 paragraph now credits the authors' own caveat instead of presenting it as the review's finding |

Earlier entries by other reviews in the reused published tables were left unchanged, since those tables are append-only.
