# Triage: SynthVSR review

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The Abstract reads "trained with 29 times more non-public machine-transcribed video data (90,000 hours)"; the review's wording did not occur in the paper. | Claims bullet now quotes the Abstract exactly; ratio point kept as (inference): about 13 with synthetic hours counted. |
| 2 | applied | The M03 base of 460 included perception and human-training studies, surveys and dataset papers. Recount: 110 removed (4 perception or human training, 8 surveys, 19 dataset or observational only, 79 with no decoding task), 350 decoders remain. | Usual approach, Verdict, table row and Appendix now give 345 of 350 prior decoders; topic tally updated under this review's own keys. |
| 3 | applied | A design used by 5 of 350 is rare, not field practice; the verdict label stays because precedents exist. | Verdict, verdict short line and row summary now say "rare but not new". |
| 4 | applied | Su et al. 2018 and Liu et al. 2020 train AVSR on generated features; Cheng et al. re-render recorded LRW clips; DualLip and Sen et al. train lip readers on video generated from text or speech. | Verdict and claims bullet lead with DualLip and Sen et al.; Usual approach separates 2 generated-video lip readers, 1 re-rendering study and 2 AVSR feature studies. |
| 5 | applied | Sec. 4.1 and Sec. 4.6 disclose the generator's training data and its overlap with VSR training data; Sec. 4.5 calls the margin "slight". Table 1 leaves the unlabelled-data cell empty for SynthVSR against 1,759 h for AV-HuBERT, and compares only with AV-HuBERT-BASE while Sec. 4.5 uses LARGE. | Claims bullet now credits the disclosures first, then places the overreach in the "only 30 hours" wording and the empty Table 1 cell. |
| 6 | applied | USR 2.0's 23.7% is the Large model pre-trained on 1,759 unlabelled hours (its Table 2); its 17.6% is the Huge model with LRS2 and LRS3 labels. | State-of-the-art lines name model size, labelled corpora and unlabelled or synthetic hours on both sides. |
| 7 | applied | The 33 LRS3 studies are counted by mention; Fenghour et al. report spread over five cross-validation folds of re-split sentences in a viseme-to-word converter. | M12 count labelled as mention count; training-run spread now 1 (Ma et al.), fold spread 1 listed separately; table, Appendix and topic tally updated. |
| 8 | applied | Serdyuk et al.'s 17.0% uses 90,000 non-public hours; only the LM condition matches. | M12 paragraph now says "with LM use matched" and names the 90,000 hours. |
| 9 | applied | The 36.7% baseline of Tables 3, 5 and 6 equals the no-LM row of Table 2. | Claims bullet states the no-LM decoding as (inference); the LM question now asks only about the LM rows. |
| 10 | applied | Table 5 gives 30.9% for 465 TED-LIUM 3 hours and 30.8% for 944 LibriSpeech hours; domain match and talk overlap cannot be separated. | Bullet marked (inference) and names both explanations; overlap stays a question. |
| 11 | applied | Sec. 1 says the idea "has never been studied in the literature" and claims "the first successful attempt" with "only 30 hours of real video data". | Quotes now exact and in lower case, with Sec. 1 locations added. |
| 12 | applied | None of the 3 later synthetic-input studies reports LRS3 VSR (LRW word accuracy; Catalan and Spanish AVSR). | M03 state of the art now names SynthVSR as the best synthetic-input LRS3 result, with USR 2.0 as the task comparison. |
| 13 | applied | The slot-filled and pattern-match counts cover all signals; the 9 prior matches come from the VSR/AVSR population. Other earlier matches across signals (speech-to-EMG 2020, synthesised MRI video 2018) train no decoder. | Appendix labels both bases and justifies the visual boundary. |
| 14 | applied | LP Conformer states "No external LM was used." | M12 state of the art and table row give the LM condition. |
| 15 | applied | Sentence quotes are available for AV-HuBERT, LP Conformer and USR 2.0. | This review's appended reading entries in both topic tables now carry sentence quotes; earlier entries untouched. |
| 16 | applied | The plan's reuse and design fields described handling rather than the topic. | Plan fields reduced to the table name, inclusion rule and design definition. |
| 17 | rejected | Concerns another published review, not this one. | No change. |

Accepted 16, rejected 1.
