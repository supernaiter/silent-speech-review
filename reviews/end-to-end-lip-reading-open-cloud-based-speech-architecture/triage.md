# Triage: end-to-end-lip-reading-open-cloud-based-speech-architecture

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. 5.6: cafeteria gain 15.23 > living room 14.42; Sec. 5.6 states the 7.19% average (t23) | Verdict last sentence: 14.42% is the living-room environment, second largest of eight; 7.19% credited to Sec. 5.6, calc marker removed |
| 2 | accepted | Target fuses word2vec vectors with lip features (Sec. 3, 4.2, t3-t5), not logits | Verdict sentence 2 reworded: two-step fusion of Wand and Schmidhuber with the recogniser swapped for a service and logits for word embeddings |
| 3 | accepted | Sec. 1: per-time-step softmax and CTC loss (t42); Sec. 3.4 beam search with LM | "20-way classifier" replaced by a CTC network trained only on the 20 commands; open-vocabulary point worded from Sec. 4.2 (no phrase list); M08 cell changed |
| 4 | accepted | Cafeteria A 74.53% vs V 74.54% (t16, t13) | M12 sentence: below the audio row in seven environments, 0.01 point above in the cafeteria; SNR question added |
| 5 | accepted | Rule met by three read studies; sentence lacked denominator | Usual approach names "the three ... studies read (Appendix)"; yardstick tag replaced by "closest in vocabulary size and fusion design" |
| 6 | accepted in part | Sibling review is a separate artifact; 53 classes matches [7] (p13); M12 behind and M06 slot kept here | No change in this review; consistency of the sibling left to its own triage |
| 7 | accepted | Sec. 6 (t40): 74.53%-95.01% with 19.15 gap, 95.01% is AV car; Sec. 5.6 prints "5.251.93%" (t41) | New bullet under "Where the claims outrun the evidence" |
