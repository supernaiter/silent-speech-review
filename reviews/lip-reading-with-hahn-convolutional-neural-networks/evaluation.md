Evaluator: a language model separate from the writer

# Evaluation: lip-reading-with-hahn-convolutional-neural-networks (wiki pid w3082193865-hahncnn)

Source checked: HAL hal-02109397v1 text (preprint submitted to Image and Vision Computing, dated 24 April 2019), the article itself. The wiki registration DOI (10.1007/978-3-030-19749-2_7) does not resolve; the review correctly uses 10.1016/j.imavis.2019.04.010, which Crossref returns as "Lip reading with Hahn Convolutional Neural Networks", Image and Vision Computing 88, 76-83, 2019.

## Points checked and confirmed

- Standing "below the best": LRW 58.02% (Table 6) vs 88.08% with word boundaries (Stafylakis and Tzimiropoulos 2018, Table 3, 11.92% error; arXiv Oct 2017, prior). HCNN cuts LRW clips to the word with the metadata (Sec. 4.2.2), so the boundary-matched comparison is right. 30.06 and 36.98 points are correct. SyncVSR 95.0 ± 0.0 / 93.2 ± 0.1, mean of three seeds, confirmed.
- AVLetters: 59.23% vs MKPLS 65.13% (arXiv 1601.05861 Table 4, speaker semi-dependent, one repetition tested). Petridis et al. 2019 Table 3 confirms MKPLS (65.3% in its CVPR 2013 version) as the best video-only prior on the standard split; Pei et al. 2013 (69.6%) uses a non-standard 60/40 split and is rightly not used.
- OuluVS2: SyncNet + LSTM 92.8% on fixed digits, frontal, 12 specified test subjects (Out of Time, Table 4 and Sec. 4.3 of that paper), confirmed from the authors' PDF. Order 60 gives 92.66% (Table 3), so the claim that the win depends on the test-selected order (56: 93.72%) is right.
- Test-set order selection: the quote "The choice of moments order is based on the performance obtained on the test set." (Sec. 4.3) is exact.
- Rotated test copies: Sec. 4.3 states the split happens "After the preprocessing discussed in data augmentation and preprocessing section above"; 7650 = 5 x 1530 and 1800 = 5 x 360 (original + 4 rotation angles). The inference is sound and worded as an inference ("indicates"), and is also posed as a question to the authors.
- "one test clip in 260": (59.23 - 58.85) x 260 / 100 = 0.99; 47.13-point gap to GoogLeNet 89.4%; 2.16-point LRW gap; 5.9-point MKPLS gap: all correct.
- M06 behind: 5 prior LRW decoders (Chung and Zisserman 2016, Chung et al. 2017, Stafylakis 2017, Stafylakis 2018, Petridis 2018), all above 58.02%, best (88.08%) read. Rule of 3 comparable earlier works met. No earlier LRW decoder at or below 58.02% was found (lowest is 61.1%).
- All 13 DOIs resolve to the stated titles, venues and years (Crossref); arXiv ids match titles. Concurrent labels (1810.06178, 1810.06990, 1904.01954) fall within 2018-10 to 2019-10.

## Findings

1. (minor) Body length. Text at fault: everything before "## Appendix". Evidence: 7,488 characters raw (comments removed); about 7,245 with link markup collapsed; the limit is 7,000. Fix: trim, e.g. shorten the M06 "Usual approach" paragraph (the 24-recognizer breakdown is repeated in the Appendix) and drop the second sentence of "The authors concede the LRW gap...".

2. (minor) M06 verdict rests on results, and its stated population differs from the slot field. Text at fault: "Verdict: behind, against the best comparable work: 5 of 5 earlier LRW decoders exceed 58.02%" and the M06 "Usual approach" paragraph built on "24 earlier recognizers on AVLetters, AVLetters2 or CUAVE", while slots.json M06 field is "Earlier LRW decoders (5): learned convolutional front end (5)". Evidence: rules ask to judge the protocol, not results, and to apply one setting definition per slot. Fix: state the design basis in the verdict sentence (all 5 earlier LRW decoders learn the front end and model time with 3D convolution or recurrent layers; HCNN fixes the front end and has no temporal model beyond tiling), with the 30-point matched gap as support; say explicitly that the AVLetters/CUAVE population serves only the novelty bound.

3. (minor) M12 usual-approach population does not cover the datasets where the flaw occurs. Text at fault: "5 of 5 earlier LRW decoders name a validation set ... HCNN has none". Evidence: the test-set order choice concerns AVLetters and OuluVS2 (Sec. 4.3; LRW order is fixed at 22). On AVLetters, picking the best setting from a test table was common practice (MKPLS Table 4 reports accuracy for every m and 65.13% is the maximum; Petridis et al. 2019 also report "Max"); on OuluVS2, Petridis et al. 2017 hold out 5 of 40 training subjects for validation. Fix: add the OuluVS2 counterpart (validation subjects named) and note that the MKPLS 65.13% used as the AVLetters prior is itself the best of its test table, so the AVLetters standing compares two test-selected numbers (the concurrent 66.3% mean over ten runs is the cleaner anchor).

4. (minor) AVLetters "with audio in training" state of the art omits a higher figure the target itself cites. Text at fault: "81.85% with audio in training (2017) [[10]]". Evidence: target Sec. 1 cites am-LSTM (Tian and Ji, arXiv 1701.04224, in the collection) at 88.83% cross-modality on AVLetters (its Table 3), with ImageNet-pretrained VGG-16 features; its split is not stated. Fix: either name it with its conditions and say the split is unstated, or state why it is excluded.

5. (minor) Conditions missing on the OuluVS2 comparator. Text at fault: "passed SyncNet's 92.8% [[5]]" and "on the same 12 test speakers [[5]]". Evidence: SyncNet's ConvNet was trained on BBC video (self-supervised synchronisation) and frozen; its 92.8% is over unrotated test recordings, whereas HCNN trains from scratch and (by the review's own inference) scores 1800 images including rotations. Fix: add "with ConvNet features learned on external BBC video" and note the test-item mismatch beside the 0.92-point margin.

6. (minor) Inference stated as fact. Text at fault: "so it shows that this network needs a small input, not that Hahn polynomials matter". Evidence: the ablation does not test an equal-size resized input; the conclusion is a reasonable reading, not a shown result. Fix: "so it cannot separate the effect of Hahn polynomials from that of input size".

7. (minor) Unsupported historical claim. Text at fault: "low-order coefficients of an orthogonal basis are what DCT front ends supplied for two decades [[6]]". Evidence: [6] is a 2016 paper; it does not support "two decades". Fix: cite an early DCT lipreading front end from the AVLetters/CUAVE population (e.g. the earliest hand-engineered DCT entry) or drop "for two decades".

8. (minor) Process note in the Appendix. Text at fault: "the table's earlier seed set gave 0.75". Evidence: refers to the pipeline's previous known-item set, a process detail. Fix: delete the clause.

9. (minor) Process note in JSON. Text at fault (<slug>.json, verification_status.open_items): "Out of Time (Chung and Zisserman 2016) is outside the collection; its Table 4 values were taken from the authors' public PDF." Evidence: process narration in a published JSON value. Fix: remove the entry or reword to a content limitation without provenance narration.

10. (minor) Duplicated count in the component table. Text at fault: "Earlier LRW decoders (5): learned convolutional front end (5) (5)" and "Earlier LRW decoders (5): validation set named (5) (5)". Evidence: the field string already carries the count and the renderer appends n again. Fix: drop the trailing count from the slots.json "field" strings (e.g. "Earlier LRW decoders: learned convolutional front end").

11. (minor) MKPLS version. Text at fault: reference 4, "arXiv preprint, 2016". Evidence: the method and its AVLetters result were first published as Bakry and Elgammal, CVPR 2013 (doi 10.1109/CVPR.2013.94, 65.3%); the target cites the 2016 arXiv comparison paper, so keeping it is defensible. Fix: add one clause noting the CVPR 2013 original, or leave as is.

No major findings: the standing, the test-set order claim, the rotated-copy inference, the M06 behind basis and the DOI all hold.

Count: 11 findings (0 major, 11 minor).
