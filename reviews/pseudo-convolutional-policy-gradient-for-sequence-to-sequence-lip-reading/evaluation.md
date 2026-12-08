# Evaluator: a language model separate from the writer

Review: Luo, Yang, Shan, Chen, "Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading" (FG 2020; arXiv 2003.03983v1, first public 2020-03).
Files checked: review .md, .json, .bib, slots, verdict, extra.json, refs, claims.md, the three topic audits, the source text of the target and of every read prior, the published M12 tables (lrw-word-accuracy, grid-sentence-lipreading-protocol) and the published DC-TCN review.

Confirmed correct (no finding): version (arXiv has v1 only, comment "Accepted in FG 2020"; sha256 matches manifest); target DOI 10.1109/FG47880.2020.00010 and pp. 273-280 (Crossref); all other given DOIs resolve to the named works; window (prior before 2019-09, concurrent 2019-09 to 2020-09); Thangthai 2018 Table 2 46.69 -> 53.83 (SI); WAS Table 5 61.1 -> 58.1 (lips only, WAS+CL -> WAS+CL+SS); window gains 16.6->12.3, 24.8->22.7, 67.7->66.9 (Table I); 26.5 vs 24.8; 1.3 points to 68.2; Eq. 10 has no baseline term; [11] Eq. 5 subtracts the beam mean reward; LipNet 11.4% unseen with 5-gram LM and beam 200, Baseline-NoLM "with the language model used in beam search disabled" 13.6%, overlapped 4.8%; 11.9% = best of four rows in Table II(b); Stafylakis 2018 Table 6 V16 "Not used 15.67" -> 84.33% (consistent with the DC-TCN review, which used Table 6 V15 88.08% with boundaries and noted the DC-TCN paper's own Table 3 listing of the no-boundary 84.3%); Table V 78.5% vs best Table I WER 22.7%; 38.70 - 38.19 = 0.51; quotes "usually unstable", "above-optimized value 3", "state-of-the-art performance in the decoding tasks", "outperforms or equals to the state-of-the-art" present in the source. Published tables are append-only: every published key of both M12 tables (incl. `tally`, `state_of_the_art`, `usual_approach`) is byte-identical; only `read_fulltext` and `used_by` grew with unchanged prefixes, plus five new suffixed keys. No banned wording, process notes, tool or model names or Japanese in the .md, row/verdict/slots/extra/refs JSON, bib or the appended table values. check_review.py: 0 FAIL, 1 WARN (read budget, from reused tables), body 6,704 chars.

## Findings

### 1. Major — expected-error prior count is wrong (M03 body, Appendix M03 entry, M03 audit `classified`)
- Location: M03 section "Of 193 prior decoders, 2 use expected-error criteria [7], [2]"; Appendix "(b) used 2 ... MMI or sMBR named 12 (2 above, 10 not classified) ... unclassified hits 0 for (a)-(c)"; all-signal line "expected-error prior 3, all used".
- Evidence: three of the "10 not classified" prior studies in the shared population use criterion (b) as defined by the review's own inclusion rule (sMBR, MPE): isca-abdelaziz17-turboav (2017, Turbo AVSR): "The DNN weights have been tuned ... so that the sequential minimum bias risk (sMBR) objective function [27] is minimized. Visual DNN/HMM hybrid models have been trained similarly"; isca-huang09b-cdt (2009): "We do this in a discriminative training framework using the MPE criterion ... combined audio-visual MPE/fMPE training indeed improves AVSR performance"; isca-huang05d_interspeech (Huang and Povey 2005, "Discriminatively Trained Features Using fMPE for Multi-Stream Audio-Visual Speech Recognition"). isca-abdelaziz17b-ntcdtimit (NTCD-TIMIT baseline, visual DNN "re-tuned to minimize the ... sMBR objective", table rows "DNN, Tri (CE)" vs "DNN, Tri (sMBR)") is a further use if the decoder-with-dataset-title rule keeps it. Cause: the executed `mwer` regex contains no `sMBR`, `MPE` or "minimum phone error" (sMBR sits only in the `mmi` bucket, MPE in none), although the Appendix "Terms:" list and `fulltext_pattern` claim sMBR and minimum phone error are covered. So "unclassified 0" for (b) is not true, and the all-signal "expected-error prior 3" undercounts for the same reason.
- Fix: classify the 10 MMI/sMBR hits; report (b) as at least 5 of 193 used (Thangthai 2017, Thangthai 2018, Abdelaziz 2017, Huang 2009, Huang and Povey 2005; plus NTCD-TIMIT if kept); add sMBR, MPE and "minimum phone error" to the (b) regex, rerun the all-signal step and update those counts; correct the body sentence. The M03 verdict (standard) stands and is strengthened.

### 2. Medium — the "behind" rule for M12 rests on an unlabelled, inflated mention count with only two named priors (Verdict, M12 verdict sentence, table)
- Location: Verdict "while 26 of 34 prior GRID decoders name their split (Appendix)"; M12 "Verdict: behind ...: at least 3 earlier GRID decoders (26 of 34) state their split, including the read [4] and [3]".
- Evidence: 26 of 34 is a term-search mention count (the audit tier is "term search (mention count)"), but in the Verdict and the M12 verdict sentence it is stated as a fact without the label. The GRID subset (regex `\bgrid\b` on slot text or title) includes LRW-only papers whose split hits are background phrases: arxiv-1811.01194 (Stafylakis 2018, LRW; hit "is speaker dependent") and arxiv-1703.04105 (Stafylakis 2017, LRW), and arxiv-1903.09616 (Weng, LRW; hit is a reference title "Speaker Independent Lip Reading"). Only two priors that meet the condition are named. A third read prior exists in the published GRID table: Wand et al. 2016 (arxiv-1601.08188, the target's [26], Table V row 20.4%): "speakers 1-9 form the development set ...; speakers 10-19 form the evaluation set ... All experiments are speaker-dependent".
- Fix: label "(mention count)" wherever 26 of 34 appears in the Verdict and verdict sentence, name Wand 2016 as the third confirmed prior (it is cited by the target), and state which of the named priors is the best one (LipNet, the comparator Table V uses). Optionally classify the 34 to replace the upper bound.

### 3. Medium — WAS 3.0% on GRID used without its extra-data condition (M12 section)
- Location: "On the per-speaker split LipNet reports 4.8% and the cited [3] 3.0%, so 11.2% leads only on the unseen-speaker split."
- Evidence: WAS 3.0% comes from the LRS-trained network "fine-tuned for one epoch on the GRID dataset training set" (arxiv-1611.05358 §5.4). The target excludes "the methods using large-scale extra data" (§IV-G). The rules require the deciding conditions on any comparison. Also "per-speaker split" differs from the "overlapped-speaker split" term used in the Usual approach line for the same protocol (255 test utterances per speaker).
- Fix: "On the overlapped-speaker split (255 test sentences per speaker) LipNet reports 4.8%, and [3] 3.0% after LRS pre-training, so 11.2% leads only on the unseen-speaker split."

### 4. Medium — window gains misattributed to tuned settings (Verdict sentence 3, M03)
- Location: Verdict "The window adds 4.3, 2.1 and 0.8 WER points ... with kernel size and weights chosen on GRID results (§IV-D, §IV-E)."
- Evidence: the Table I gains use the default k=5, s=1, w=[1/5,...] (§IV-B: "k and s is set to 5 by default"; "the kernel's weight w is set to [1/5, ...] by default"). The selection on GRID results (§IV-D k=3, §IV-E w=[1/4,1/2,1/4]) concerns Table II and the Table V rows 11.9%/11.2%, not the Table I gains. Read as written, the sentence suggests the 4.3/2.1/0.8 are tuned numbers.
- Fix: split it: the Table I gains (default k=5) are single values with no spread; separately, k and w for the GRID Table V rows were picked on GRID results with no validation split named (this point is already in "Where the claims outrun the evidence").

### 5. Low — conditions of the two expected-error / sampling numbers missing (M03)
- Location: "sMBR raised speaker-independent word accuracy from 46.69% to 53.83% [2]; scheduled sampling cut lips-only LRS WER from 61.1% to 58.1% [3]."
- Evidence: Thangthai 2018: TCD-TIMIT, DNN-HMM hybrid, bigram LM, mean of three-fold cross-validation, unseen speakers, 10 sMBR iterations (Table 2, §5). WAS: greedy decoding (beam search is the next row, 50.2%), sampling probability raised only to 0.25; the authors write "We were not able to achieve stable learning at sampling probabilities of greater than 0.25" (§3.2). sMBR in a hybrid system addresses the loss-metric mismatch, not seq2seq exposure bias, so "already addressed both problems" holds only for the two together.
- Fix: add "(TCD-TIMIT, DNN-HMM with a bigram LM)" and "(greedy decoding, sampling up to 0.25)"; say "together addressed".

### 6. Low — reward-baseline comparison uses a later work although the target's own cited priors have baselines (M03)
- Location: "while [11] [later] subtracts the beam's mean reward to cut variance".
- Evidence: the target cites Rennie et al. [10] (self-critical training, 2017) and Ranzato et al. [9] (2015), both earlier sequence-level REINFORCE methods. The point would rest on prior evidence if one of them, read, were cited. The review lists both as "outside the collection" and not read.
- Fix: keep [11] but label it as later evidence, or read [10] and cite its baseline (no wiki text needed for a target-cited prior; describe it through the target's citation, labelled).

### 7. Low — a target-cited prior with sequence-level training is not named (Appendix M03)
- Location: Appendix "Cited by the target, outside the collection: [9], [10]."
- Evidence: the target's reference [28] (Wiseman and Rush, "Sequence-to-sequence learning as beam-search optimization", EMNLP 2016) is cited in §II-A. It is a sequence-level training method aimed at exposure bias and loss-metric mismatch, i.e. the M03 design class. The rules require naming such reference-list priors missing from the collection.
- Fix: add it to that list, labelled as described through the target's citation.

### 8. Low — same-group prior missing (Appendix shared-population entry)
- Location: "Same-group priors: [15] and a 2000 HMM lipreader".
- Evidence: Chenhao Wang, "Multi-grained spatio-temporal modeling for lip-reading" (arxiv-1908.11618, 2019-08, prior), Institute of Computing Technology, CAS, co-author of LRW-1000 [15]; cited by the target as [27] and compared in Table IV (83.34%, 36.91%). It is a cross-entropy word classifier (no M03 design), so the verdict is unaffected.
- Fix: add it to the same-group priors with "no M03 design".

### 9. Low — one scheduled-sampling prior misclassified as "tried" and its date as unresolved (Appendix, M03 audit)
- Location: "(c) used 2, tried 1"; recall sample entry for doi-10.1609-aaai.v33i01.33019211 "date unresolved".
- Evidence: the LCSR paper (AAAI 2019, "Understanding Pictograph with Facial Features: End-to-End Sentence-Level Lip Reading of Chinese") states "we apply Scheduled sampling approach proposed by (Bengio et al. 2015). At training time, the sampling rate from the previous output is selected from 0 to 0.20". It is used, not only tried, and AAAI 2019 dates it before 2019-09.
- Fix: "(c) used 3"; date it prior; update the body ("2 scheduled sampling") accordingly.

### 10. Low — "concede" misstates the authors' stability statement (M03)
- Location: "The authors concede RL training is 'usually unstable' (§III-C)".
- Evidence: §III-C: "it is well-known that it is usually unstable for the models to train with RL [6], [18], [15]" is the motivation the authors give for PCPG, not a concession about their own method.
- Fix: "The authors motivate the window by RL instability (§III-C) but show it only with loss curves (Fig. 6)".

### 11. Low — the 82.9% listing of [5] has an identifiable source (M12 section, Question 5)
- Location: "Table IV lists [5] at 82.9%, though it reports 84.33% ..."; Question 5.
- Evidence: Stafylakis 2018 Table 3 V6 (3D front end, ResNet-18, FC, BiLSTM, end-to-end) gives 17.01% MCR, i.e. 82.99%, which is the target's 82.9%. V16 (Table 6, 84.33%) retrains the back-end on V6 features without word boundaries. Both are no-boundary values from the same paper; the target picked the lower one.
- Fix: say Table IV takes the end-to-end V6 value (Table 3) instead of the 84.33% V16 value (Table 6) of the same paper; reword Question 5 accordingly.

### 12. Low — missing DOIs and venues (References, .bib, refs JSON)
- Evidence: [13] SyncVSR has doi:10.21437/Interspeech.2024-432 (Crossref; used in 15 published bibs); [17] Luo et al. BMVC 2020 has doi:10.5244/C.34.172 (Crossref; used in a published bib); [12] Wu et al. appeared at LREC-COLING 2024 (Crossref record) but is cited as an arXiv preprint.
- Fix: add the two DOIs and the LREC-COLING 2024 venue.

### 13. Low — state-of-the-art lines omit deciding conditions (M12 and M03)
- Evidence: SyncVSR 93.2% uses audio-token training targets (recorded in the audit `state_of_the_art.metric`, absent from the body). USR 2.0's mixed sampling targets "a different type of exposure bias" (arxiv-2602.19316, "similar to scheduled sampling ... but for a different type of exposure bias"), between CTC pseudo-labels and autoregressive decoding.
- Fix: add "audio-token training targets" to the SyncVSR line; qualify the USR 2.0 sentence with the authors' wording.

### 14. Low — ambiguous same-group parenthetical (Appendix)
- Location: "Same-group [concurrent]: [16], [17] (same first author, teacher forcing)".
- Evidence: [16] (Zhao et al.) does not share the first author; only [17] (Luo et al.) does.
- Fix: "[16]; [17] (same first author, teacher forcing)".

### 15. Low — WAS counted as seq2seq word decoding on LRW (Appendix M12 lrw entry)
- Location: "seq2seq word decoding evaluated on LRW 1 [3]".
- Evidence: the reading recorded for this claim says "The network is fine-tuned for one epoch to classify only the 500 word classes of this dataset's lexicon" (arxiv-1611.05358 §5.3), which describes a classification fine-tune.
- Fix: either drop the count or say "a seq2seq network fine-tuned as a 500-word classifier".

### 16. Low — the M03 verdict wording reads as a contradiction (Verdict sentence 2)
- Location: "That change is standard: no prior lip-reading decoder trains with a metric reward (0 of 193, Appendix), but ...".
- Evidence: under the verdict rule "standard" here means "difference not supported well enough to call", but the colon reads as if the absence makes it standard.
- Fix: "The change is new to lip reading (0 of 193 prior decoders, Appendix) but rated standard: ...".

## Count

Major 1, Medium 3, Low 12 (16 findings).
