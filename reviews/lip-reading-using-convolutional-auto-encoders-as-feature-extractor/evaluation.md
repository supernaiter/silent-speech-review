Evaluator: a language model separate from the writer
Date: 2026-12-12. Target: arxiv-1805.12371 (arXiv v1, 31 May 2018; IEEE I2CT 2019). Sources checked: the target's text in the wiki; the wiki texts of doi-10.1109-icassp.2016.7472088, isca-wand17_lipread, arxiv-1701.05847, arxiv-1709.00443, arxiv-1709.04343, arxiv-2406.12233, acisc-6479124-inlip, pmc-12749688-multistream, arxiv-2306.08314; the topic audit in the work dir; Crossref for every DOI; the dataset authors' page and a web search for Rekik et al.

## Findings

1. **major — the closest prior design is in the population but recorded as having no source text.**
   Text at fault: Appendix "3 without source text and not labelled"; M06 "unsupervised pre-training of the frame encoder appears in 5 of 12 labelled earlier deep isolated-word recognizers"; audit decision for doi-10.1109-icassp.2016.7472088 "not labelled (no source text)".
   Evidence: the wiki holds the full text (`papers/doi-10.1109-icassp.2016.7472088/source/sc_text.txt`). It is Petridis and Pantic, "Deep Complementary Bottleneck Features for Visual Speech Recognition", ICASSP 2016: "We first train a deep autoencoder with a bottleneck layer in order to reduce the dimensionality of the image. Then the autoencoder's decoding layers are replaced by classification layers ... Long-Short Term Memory (LSTM) networks are used to model the temporal dynamics" (Abstract). That is an autoencoder frame encoder on mouth pixels feeding an LSTM for isolated phrases and letters (OuluVS, AVLetters), two years before the target. It is the deciding prior for M06, and the review neither names nor reads it.
   Fix: label it "unsupervised (RBM-pretrained deep autoencoder) pre-training, then trained with labels; bottleneck features fed to an LSTM". Cite it in M06 as the closest prior. The difference from the target then shrinks to "convolutional instead of fully connected autoencoder, and no label fine-tuning". Update the counts (see 2). The M06 verdict stays standard and gets stronger support.

2. **major — the M06 and M12 design counts are wrong.**
   Text at fault: "8 of 12 labelled earlier deep isolated-word recognizers train the frame encoder with the utterance labels ... 4 of 12 keep it fixed"; "5 of 12"; "6 of 15 earlier recognizers test on a fixed benchmark split or a published held-out-speaker protocol (LRW, OuluVS2)"; slots M06 n=12, matched=8; M12 n=15, matched=6.
   Evidence:
   (a) isca-wand17_lipread is also marked "no source text", but its text is in the wiki (`source/sc_text.txt`). Its lipreader is "a stack of fully connected feedforward layers ... and one LSTM recurrent layer", trained end to end from random weights. Count it in that group.
   (b) With finding 1, the labelled population becomes 14 of 15. Encoder trained with the labels: 10 (random weights 6; unsupervised pre-training then labels 4). Unsupervised pre-training of any kind: 6 of 14. Kept fixed: 4 of 14 (5 if the 2016 bottleneck model counts as fixed once its LSTM trains; settle this from its Sec. 3).
   (c) For M12, three prior Petridis papers use the published OuluVS2 protocol. arxiv-1701.05847 Table 1: "The end-to-end models are evaluated using the protocol suggested in [22] where 40 subjects are used for training and validation and 12 subjects are used for testing." arxiv-1709.00443: "All works follow the established evaluation protocol where 40 subjects are used for training and validation and 12 for testing." arxiv-1709.04343 uses the same protocol. The count is therefore at least 9 of 15, not 6, before deciding Petridis 2016 (OuluVS) and Wand 2017 (held-out GRID speakers).
   Fix: recount in the audit's slug keys and update the Verdict, M06, M12, the Appendix, the table and slots.json. A count of 9 of 15 makes the shared-split design the field's majority, which the "Usual approach" label needs. At 6 of 15 the label named a minority practice.

3. **minor — wrong protocol for Petridis et al. 2017.**
   Text at fault: "reaching 84.5% on ten OuluVS2 phrases with each subject held out [7]" (also notes entry p5, condition "leave-one-subject-out").
   Evidence: in arxiv-1701.05847 Table 1, leave-one-subject-out (†) applies only to the DCT+HMM and latent-variable baselines. The 84.5% end-to-end model uses the 40/12 split: "we use much fewer subje[cts]" for training.
   Fix: "84.5% on ten OuluVS2 phrases under the published 40/12 speaker split".

4. **major — the Verdict's refutation rests on a cross-task comparison.**
   Text at fault: "The claim of a better approach than CNN + LSTM fails, since a CNN + LSTM trained end to end had reached 83.0% on all 500 LRW words in 2017 [5]." A related sentence in M12: "its 79.45% on nine words sits at the level a frozen word-trained CNN reached on all 500 words (79.6%) [5]".
   Evidence: the review itself says the nine- and 27-word subsets "share no measure" with 500-word LRW (M06 State of the art; Appendix "Standing"). 83.0% on 500 classes cannot refute or confirm a claim made on 9 classes. What the evidence supports is that the paper's comparison does not test the claim: its baseline is a frozen lips-versus-non-lips CNN (Sec. 4.1), not a word-trained or end-to-end CNN + LSTM.
   Fix: "The claim that CNN + LSTM is beaten (Sec. 6) is untested: the only CNN + LSTM arm uses a frozen CNN trained on lips versus non-lips (Sec. 4.1), whereas the family it stands for trains the CNN on words and, end to end, reached 83.0% on all 500 LRW words [5]." For the 79.45% sentence, keep the <!--calc--> marker and say this is an inference: a 9-way task should score well above a 500-way one, so equal accuracy points to a weak baseline. Do not say "at the level".

5. **minor — the reference result used colour and depth input, and its seen-speaker split is assumed.**
   Text at fault: "the 93.4% and 62.1% they claim to beat, which HOG and MBH features with an HMM reached under another split [2]"; standing.prior_best "HOG and MBH features with an HMM under another split".
   Evidence: the target's Tables 4 and 5 label the reference row "HOGc + HOGd + MBH [6]", that is HOG on colour and on depth images. MIRACL-VC1 is an RGB-D corpus, and the Rekik group's work is RGB-D lip reading. The target uses greyscale video only. For the seen-speaker 93.4%, the target gives no split for the reference (Secs. 2 and 5.3.2 state a split difference only for the speaker-independent case). The review's own Question 2 asks for it.
   Fix: "HOG features from colour and depth images plus MBH (as quoted by the target)". For 93.4%, say "a split the paper does not give" rather than "another split". The "no shared measure" standing holds either way, and the depth input strengthens it.

6. **minor — stronger MIRACL-VC1 results bracket the standing anchors and are not mentioned.**
   Text at fault: standing.prior_best (93.4%) and standing.today (90.67%).
   Evidence: (a) Rekik, Ben-Hamadou and Mahdi, "An adaptive approach for lip-reading using image and depth data", Multimedia Tools and Applications 75(14):8609-8636, 2016 (listed on the dataset authors' page). Its abstract, as indexed by library catalogues, reports "up to 96% for MIRACL-VC1" with image plus depth data. This prior is stronger than the 93.4% the target cites, and the target omits it. The protocol needs checking before it is used as an anchor. (b) pmc-12749688-multistream cites an attention + LSTM model with an EfficientNet-B0 backbone at 91.13% on MIRACL-VC1, slightly above Aripin and Setiawan's 90.67%. (c) Aripin and Setiawan's own Table 6 lists MobileNet/VGG-16 + LSTM above 90% and 96% on a "modified" MIRACL-VC1.
   No visual-only seen-speaker result above 98% and no speaker-independent result above 63.22% turned up. Garg 2016 has 56%, Sindhura 2018 37.1%, Gupta 2018 52.9% and Abrar 2019 60% (arxiv-2306.08314). So the label "no shared measure" stands.
   Fix: in standing.basis or the Verdict, add that the target also omits the group's 2016 RGB-D result (up to 96%), and that later MIRACL-VC1 word results (90.67% [3]; others to about 91%) use their own seen-speaker splits. Keep 90.67% only as "a later value under its own split", not as "today's best".

7. **minor — the state-of-the-art cells are on another task.**
   Text at fault: M06 cell "93.2% top-1, 500 LRW words, end-to-end encoder, three seeds"; M12 cell "LRW official test split, mean of three seeds".
   Evidence: the rule for these cells allows only a result on the same task and condition. The target's LRW results are 9- and 27-word subsets, and the review says they share no measure with 500-word LRW. Also, SyncVSR's 93.2% is the no-word-boundary column, and its training uses audio tokens. Table 1 of arxiv-2406.12233 gives 95.0% with word boundaries.
   Fix: put "–" in the M06 cell (and in M12, or a MIRACL-VC1 protocol entry). In the M06 State of the art line, name the conditions: "93.2% without word boundaries (95.0% with), audio-token synchronisation loss in training, mean of three seeds".

8. **minor — the Appendix boundary text attributes an HMM to Rekik 2014.**
   Text at fault: Appendix "Rekik et al. 2014 and 2015 use hand-crafted features with an HMM".
   Evidence: the target attributes the HMM only to [6] (2015, Sec. 2). Indexed descriptions of the ICIAR 2014 paper describe HOG/MBH descriptors with an SVM classifier. This is unconfirmed: the full text was not available legally here.
   Fix: "hand-crafted HOG/MBH features with a non-deep classifier". The exclusion is unaffected.

9. **minor — internal process word before the Appendix.**
   Text at fault: "5 of 12 labelled earlier deep isolated-word recognizers", "8 of 12 labelled", and the table cell "(labelled)".
   Evidence: "labelled" here means "classified by the review". A reader will take it as "trained on labelled data", which is the very distinction M06 is about.
   Fix: "5 of the 14 earlier ... recognizers whose method is described".

10. **minor — the body is near the cap.**
    The body is 6,906 characters (citations counted as [n]); the cap is 7,000. The fixes above add text, so trim elsewhere. The "Where the claims outrun the evidence" bullet on LRW arms repeats M12.

Checked and correct:
- All quoted target numbers: 98%, 93.4%, 63.22%, 62.1%, 85.61/79.45, 97.91, 92.29, 77.421, 84.80; the 14-1 versus 13-1-1 concession (Sec. 5.3.2); the 8/2 repetitions split (Sec. 3.1); the lips/non-lips baseline (Sec. 4.1); the frozen CAE (Sec. 6); "Only the approaches with the best results are mentioned" (Sec. 5.3); the [3]/Garg mis-citation (Sec. 2).
- The calculations: 6.16; 1.12 points ≈ 16.8 of 1,500; 300 held-back utterances; 1/150 = 0.67.
- Stafylakis 79.6 / 83.0 / +1.9.
- Labels: Ngiam 2011 prior; Rekik 2015 prior; Petridis 2016/2017 and Zimmermann 2016 prior (±6-month window 2017-11 to 2018-11 is correct); SyncVSR and Aripin later.
- DOIs, all matching on Crossref: I2CT 10.1109/I2CT45611.2019.9033664 (I2CT 2019, March 2019, pp. 1-6, authors match); 10.1007/978-3-319-25903-1_49 (ACIVS 2015, pp. 566-574); 10.1155/2024/6479124; 10.1109/ICASSP.2017.7952625; 10.5244/C.31.161; 10.1007/978-3-319-54427-4_20; 10.21437/Interspeech.2017-85; 10.21437/Interspeech.2024-432; 10.1007/978-3-319-54184-6_6.
- `short` has no slot codes. The M12 section names the conclusion it undoes (Sec. 6). No Japanese, and no banned wording before the Appendix apart from finding 9.

Count: 10 findings (3 major: 1, 2, 4; 7 minor).
