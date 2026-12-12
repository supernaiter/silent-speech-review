Evaluator: a language model separate from the writer

# Evaluation: Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and LRCN (acisc-6479124-inlip)

Sources checked: the paper text in the wiki (papers/acisc-6479124-inlip/source/text.txt; it is the published 2024 article, received 2023-11-29, published 2024-04-18, so it is the right version), Parekh et al. 2018 (arxiv-1805.12371), SignKeyNet 2025 (pmc-12749688-multistream), SyncVSR (arxiv-2406.12233), Kanamaru et al. 2023 (pmc-9874941-eventcam), Lu and Li 2019 (doi-10.3390-app9081599), the three audit files, the public MIRACL-VC1 notebook in the authors' repository (read once, not kept), Crossref and arXiv for every DOI and arXiv id. check_review.py: 0 FAIL, 1 WARN (read budget only), body 6,896 characters. No linkedin.txt exists in the work dir or the aux dir.

## What holds

- Standing "below the best" is supported. Parekh et al. report 98% on MIRACL-VC1 words with "8 random occurrences of all words for each speaker in the training set. The remaining 2 occurrences are distributed across val and test set" (Sec. 3.1), so about 150 test clips with every speaker seen. The paper's MIRACL-VC1 run reuses "the same approach as applied in IndoLR" (Sec. 4), whose division is 80:10:10 with every person in every part (Sec. 3.2), so about 150 test clips, also speaker-dependent. Same corpus, same ten words, same metric, comparable division: the 7.33-point gap is a like-for-like comparison. The 63.22% leave-one-speaker-out figure is correctly kept apart.
- SignKeyNet (Sci. Rep. 2025, 15:44675) is correctly labelled [later]; it reports 0.85 accuracy, but it uses 133 body keypoints and describes MIRACL-VC1 as 10 speakers and 1,000 clips, so it is not a matched comparison. It does not displace 98%.
- M05 "6 of 11" matches the audit (6 MediaPipe crops, 2 landmark-coordinate inputs, 2 dlib, 1 named only); the denominator is labelled as decoders naming MediaPipe. M06 "5 of 9" matches the audit (7 from their own text, 2 from a description, disclosed). Both "standard" verdicts are sound: a landmark mouth crop and a CNN with an LSTM back-end are each shown before 2023-10.
- M12 numbers check out: test set kept apart in 0 of 7 (2 training/validation or train/test only, 5 not stated; spot-checked doi-10.3390-s22207738, 7:3 training/validation); "every speaker in every portion" is Sec. 3.2 verbatim in substance; Table 6 indeed lists only refs. 47-52 and omits Parekh's 98% and the 93.4% Parekh attributes to Rekik et al.; margins of 1 of 160 phrase clips (95.63 vs 95.00) and 6 of 240 word clips (95.42 vs 92.92) are correct; 12 of 240 over Conv-LSTM (95.42 vs 90.42) is correct.
- Inconsistencies list checks out: Sec. 4 gives 87% against Table 6's 90.67%; Sec. 4 and Sec. 5 give F1 averages 90/93/95 and 91/95/96 for LRCN-3Conv/LRCN-2Conv/Conv-LSTM while Tables 4 and 5 give these values to Conv-LSTM/LRCN-2Conv/LRCN-3Conv; Sec. 3.3 states 16 LSTM cells and "three units in the output layer" for words against LSTM (64) in Table 2 and ten classes; "40 landmark points from the 68 facial landmarks" is in Sec. 3.2. The notebook contains `SEQUENCE_LENGTH = 15` against 12 frames in Sec. 4.
- Citations: all DOIs and arXiv ids resolve to the stated titles, authors, venues and years (Kanamaru et al. is Frontiers in AI vol. 5, published 2023-01-11; SyncVSR arXiv v1 2024-06-18 is within six months of 2024-04, so [concurrent] is right).
- Format: English only, no banned wording in the body or JSON, M12 section names two conclusions it undoes, `short` has no slot codes.

## Findings

1. **Major. The MIRACL-VC1 population leaves out the earlier word classifiers the target itself cites, and one prior above the target.**
   Text at fault (Appendix, M12): "MIRACL-VC1 word classifiers: 3 (prior [[2]], the target, [later] [[9]]); excluded 21". The M06 audit says of "refs. 7, 31, 47-52": "decided in the M12 topic", but the M12 audit decides only the 24 collection entries and none of these.
   Evidence: Table 6 of the target lists six earlier MIRACL-VC1 word classifiers (Gutierrez and Robert 2017, 59%; Sindhura et al. 2018, 86.6%; Hashmi et al. 2018, 52.9%; Kumar and William 2022, 94% and 96% on a modified MIRACL-VC1; Nemani et al. 2023, 70.2%; Shashidhar et al. 2023, 66% and 85%), and the target cites Rekik et al. 2014 (ref. 7) and 2016 (ref. 31). SignKeyNet's related work also cites Srilakshmi and K 2022 (J. Sci. Ind. Res. 81(6)) at 91.13% on MIRACL-VC1 with an attention LSTM over EfficientNet-B0, an earlier figure above the target's 90.67%. The standing does not change (98% remains the best earlier figure found), but the rule requires a decision for every work the target cites and naming priors missing from the collection.
   Fix: add these works to the M12 MIRACL-VC1 population, labelled as described through the target's Table 6 (or through SignKeyNet for Srilakshmi and K), each with its division where stated (Nemani et al. is speaker-independent by title; Kumar and William use a modified corpus and are excluded from the matched comparison), and change the count to "N earlier MIRACL-VC1 word classifiers, M with source text". In the body, the "highest MIRACL-VC1 word result compared" sentence can then rest on the full set.

2. **Minor. The authors' own concession is not credited.**
   Text at fault (Verdict): "The claim to outperform previous MIRACL-VC1 studies does not hold, since the comparison omits the 98% and 93.4% speaker-dependent figures".
   Evidence: Sec. 4 says "The MobileNet+LSTM and VGG-16+LSTM architectures [50] have an accuracy of more than 90%, which exceeds this study in the modified MIRACL-VC1 dataset", and limits the superiority claim to "the original dataset". Table 6 also mixes divisions (Nemani et al. 2023 is speaker-independent).
   Fix: "The authors concede that two models on a modified MIRACL-VC1 score higher (Sec. 4) and limit the claim to the original corpus; even there it does not hold, since Table 6 omits the 98% and 93.4% speaker-dependent figures and mixes speaker-independent with speaker-dependent rows."

3. **Minor. The 93.4% figure needs its condition.**
   Text at fault (M12): "the 93.4% they cite for Rekik and colleagues, both speaker-dependent".
   Evidence: Parekh et al. attribute 93.4% to Rekik et al. [6], an HMM; that is Rekik et al. 2016, "An adaptive approach for lip-reading using image and depth data", which the target cites itself as ref. 31. The figure may use depth as well as colour, so it is not a visual-only match.
   Fix: "the 93.4% of Rekik and colleagues (2016, image and depth data), a paper the target cites as ref. 31".

4. **Minor. "never states its own division" overstates.**
   Text at fault (Verdict and M12): "never states its own division"; "with its division unstated".
   Evidence: Sec. 4: "The preprocessing stage and the LRCN use the same approach as applied in IndoLR", and the 80:10:10 division is described within the preprocessing passage of Sec. 3.2. The division is implied rather than unstated, and if so it is speaker-dependent, the same kind as Parekh's.
   Fix: "does not state the MIRACL-VC1 division separately; if the IndoLR division was reused, it is speaker-dependent, as in the 98% result".

5. **Minor. The held-out test portion is not "a step beyond earlier studies" field-wide.**
   Text at fault (M12): "the held-out portion is a step beyond earlier studies, but within-speaker and unrepeated".
   Evidence: Parekh et al. 2018, in the review's own M12 population, already kept training, validation and test portions apart under a speaker-dependent division on MIRACL-VC1.
   Fix: "the held-out portion goes beyond the earlier self-recorded word classifiers, but Parekh and colleagues already used the same within-speaker three-way division on MIRACL-VC1".

6. **Minor. The standard-error comparison is not worded as an estimate with its basis.**
   Text at fault (M12): "6 word clips of 240, the latter about 1.8 binomial standard errors<!--calc-->".
   Evidence: 2.5 points divided by the single-proportion SE at 95% (about 1.41 points) gives 1.8; the SE of the difference of two independent proportions (95.42% and 92.92% of 240) is about 2.1 points, giving about 1.2; the paired SE cannot be computed without per-clip results.
   Fix: "about 1.2 to 1.8 standard errors depending on how the two runs are treated<!--calc-->", or give only the clip counts.

7. **Minor. "one seed" comes from the notebook, not the paper.**
   Text at fault (M12 section and table): "rests on one seed"; "one seed".
   Evidence: the paper reports no seeds or repeats; the single seed is from `seed_constant = 27` in the public notebook.
   Fix: "no repeated runs are reported, and the public notebook fixes one seed".

8. **Minor. The M05 state-of-the-art cell is from a different task, and the detector counter-evidence is from another camera type.**
   Text at fault (table, M05): "SyncVSR [[6]] [concurrent]: 93.2% LRW with a MediaPipe crop"; (M05 body) "An earlier direct comparison of dlib, MediaPipe Face Detection and RetinaFace kept dlib as the most accurate [[7]]".
   Evidence: LRW 500-word classification is not the target's ten-word self-recorded task, so the cell rule calls for "–". Kanamaru et al. ran that comparison on event-camera images ("applied to the event image ... dlib had the highest accuracy").
   Fix: put "–" in the M05 table cell and keep SyncVSR in the body as an illustration of the same crop at scale; write "on event-camera images" after the dlib comparison.

9. **Minor. The notebook dropout statement is simplified.**
   Text at fault: "uses 15 frames and dropout 0.3, where Sec. 4 and Sec. 3.3 state 12 frames and 0.25".
   Evidence: the MIRACL-VC1 notebook has `Dropout(0.3)` four times, `Dropout(0.25)` once and `Dropout(0.4)` once.
   Fix: "uses 15 frames and mostly dropout 0.3 after the convolution blocks".

10. **Minor. The M06 state-of-the-art line sets numbers on different corpora side by side.**
    Text at fault (M06): "scored 84.9% with a CNN-LSTM and 88.2% with attention on ten English digits, below the paper's 95.42% on ten words with every speaker in training."
    Evidence: different corpora, speakers and vocabularies; the numbers are not a ranking.
    Fix: end the sentence after "on ten English digits (six speakers, random 80/20 division)" and drop "below the paper's 95.42%".

Count: 10 findings (1 major, 9 minor).
