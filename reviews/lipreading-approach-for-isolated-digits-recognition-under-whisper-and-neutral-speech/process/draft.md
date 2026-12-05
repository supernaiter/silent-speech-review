# Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech

Tao, F., Busso, C. · Interspeech 2014 · 2014 · [doi:10.21437/Interspeech.2014-294](https://doi.org/10.21437/Interspeech.2014-294)

## Verdict

The paper [[1]](#ref-1) changes three components: whispered test speech for a neutral-trained lipreader (M04), MLLR plus MAP adaptation of visual HMMs (M03), and lip distances plus DCT (M06). All three are standard: visual mode-mismatch tests date from 2010 [[2]](#ref-2), [[3]](#ref-3), visual HMM adaptation from 2001 [[4]](#ref-4), and HMM lip features are the period default (Appendix). What is new is scale, 40 speakers of whispered digits scored separately, which no prior lipreading study in the Appendix has. The headline 8.9-point whisper drop mixes test sets; on one whisper test set the training mode costs 10.79 points speaker-dependent but 1.47 points speaker-independent (inference, Table 1): speaker variability, not mode, limits lipreading. No result carries spread or a significance test (Table 1), although Sec. 4 calls a gain significant.

## Against the field, component by component

### M04 Use-time action: whispered test speech, neutral-trained model

**Usual approach:** a recognizer trained on normal speech and tested on whisper, murmur or silent speech, reported as a drop: 7 of 99 prior unvoiced-recognition studies (pattern match, Appendix), on acoustic [[5]](#ref-5) or ultrasound-plus-lip signals [[3]](#ref-3).

**State of the art:** in 2018 a [later] speaker-independent lipreader on 53 speakers falls from 68.0% (normal test) to 64.7% (whispered test), run SDs 2.1 and 1.3 [[6]](#ref-6).

Clean-trained visual HMMs lost 9% relative on Lombard speech, two speakers [[2]](#ref-2); vocalized-trained lip templates scored 36% vocalized and 26.8% silent, four speakers [[3]](#ref-3); acoustic whisper digits fall from 95.45% to 32.95% [[5]](#ref-5). The target's speaker-independent drop, 52.93% to 50.87%, is 3.9% relative (inference), close to the [later] 4.9% (inference) [[6]](#ref-6). Earlier, whispered sessions were pooled unscored in a Dutch lipreader [[7]](#ref-7) and faces aided murmur recognition [[8]](#ref-8). The first-multi-speaker claim (Sec. 1) holds as worded (Appendix: 0 prior), but this is the established mismatch test on a new signal and mode, without the whisper-to-neutral cell. Verdict: standard.

### M03 Training and adaptation: MLLR plus MAP to the test speaker

**Usual approach:** feature or speaker mean normalisation, named in 34 of 125 prior lip-reading decoders; MLLR or MAP in 10 (pattern match, Appendix). The paper uses both.

**State of the art:** in 2023, [later] speaker-adaptive lip reading reaches 90.45% on 500-word LRW-ID for 20 unseen speakers with 5 minutes of adaptation data, from 87.91%, adaptation and test sets disjoint [[9]](#ref-9).

MLLR plus MAP adaptation of speaker-independent visual HMMs to an unseen subject, with separate adaptation and test sets, appears in 2001 [[4]](#ref-4); per-speaker visual MLLR in 2005 [[10]](#ref-10). Adapted models stay below speaker-dependent ones in every row (77.31 against 80.78 for neutral, Table 1), and no speaker-dependent model on three samples per digit is reported, so the 39-speaker prior's value is unmeasured. Verdict: standard.

### M06 Processing and decoding: lip distances plus DCT, word HMMs

**Usual approach:** HMMs over hand-crafted lip features, 115 of 125 prior lip-reading decoders; geometric or shape features 73, DCT 58, both combined 7 (pattern match, Appendix). Five normalised distances plus a 25-dimensional DCT sit inside this default.

**State of the art:** in 2026, [later] landmark graphs with appearance patches reach 92.3% on 500-word LRW [[11]](#ref-11).

Appearance-only features are called about 40% worse (Sec. 4) without a table; dropped alternatives were judged on the test corpus with no validation split (Sec. 3.2). Verdict: standard.

### M12 Evaluation: speaker-dependent and speaker-independent folds

**Usual approach:** a speaker-independent test, named in 54 of 125 prior lip-reading decoders; speaker-dependent 32; variability or significance 30 (pattern match, Appendix). Both partitions are standard.

**State of the art:** in 2018, 68.0% speaker-independent on 10 digits, 53 speakers, mean and SD over 10 runs [[6]](#ref-6) [later].

The 2010 lip-only mismatch study gave 95% intervals over speakers [[3]](#ref-3); the target gives fold means only. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Neutral or whispered training set | Read voiced speech | – | standard |
| M02 Training-only supervision | Digit class labels | Class labels | – | standard |
| M03 Training and adaptation | MLLR plus MAP, 1-4 samples per digit | Mean normalisation, of 125 (pattern match 34) | [[9]](#ref-9) (2023): LRW-ID 90.45% | standard |
| M04 Use-time action | Whispered test, neutral-trained models | Normal-trained model tested on unvoiced mode, of 99 (pattern match 7) | [[6]](#ref-6) (2018): 68.0% to 64.7% | standard |
| M05 Sensors | Frontal HD camera, lip ROI | Optical camera, mouth ROI | – | standard |
| M06 Processing and decoding | Lip distances plus DCT, word HMMs | HMM over hand-crafted features, of 125 (pattern match 115) | [[11]](#ref-11) (2026): LRW 92.3% | standard |
| M07 Lexicon and LM | Closed 11-digit set, no LM | No LM for closed sets | – | not applicable |
| M08 Output | One of 11 digit labels | Word or digit class | – | standard |
| M09 Confirmation | Offline | Absent | – | not applicable |
| M10 Correction | Offline | Absent | – | not applicable |
| M11 Reference construction | AVW corpus, 40 speakers | Prompted labels with alignment | – | standard |
| M12 Evaluation | SD and leave-one-speaker-out folds, means only | Speaker-independent test, of 125 (pattern match 54) | [[6]](#ref-6) (2018): 68.0%, SD over 10 runs | standard |
| M13 Device and cost | Laboratory, offline | Laboratory, offline | – | not applicable |

## Where the claims outrun the evidence

- Speaker-dependent whisper-on-whisper beats neutral-on-neutral (82.64 against 80.78, Table 1): whisper is not visually harder; the loss comes from training mode.
- "Different whisper strategies" (Sec. 4) rests on a speaker-dependent-to-independent loss of 30.30 points for whisper against 27.85 for neutral (inference), a 2.45-point gap (inference), no spread.
- The adaptation gain is "over 24%" in Sec. 1 and "over 18%" in Sec. 5; Table 1 gives 24.38, 23.90 and 17.27 points (inference), so the second fits no row.
- One cited acoustic loss is 71% in Sec. 4, 63% in Sec. 5.
- Quality control discards 838 neutral and 809 whisper clips (Sec. 3.2), about 19% of each mode's 4,400 (inference).
- "Very competitive" with CUAVE (Sec. 4) crosses corpora; chance here is 9.1% (inference).

## What the field needs next

- M04: the full train-mode by test-mode grid on fixed test sets.
- M03: adaptation against speaker-dependent models on the same few samples.
- M12: per-speaker spread and paired tests for every mode comparison.

## Questions for the authors

- Are adaptation samples excluded from the same speaker's test samples?
- Are the feature means computed on training folds only?
- How are discarded clips spread over speakers?
- What HMM topology was used, chosen how?
- How do whisper-trained models score on neutral speech?

## Appendix: literature search

Dating against 2014-09: prior before 2014-03, [concurrent] 2014-03 to 2015-03, [later] after; months from arXiv ids, ISCA venues (September) or checked overrides, else year. Counts are full-text mention counts with reference lists removed (upper bounds).

**M04, unvoiced-speech-recognition** (published table, appended). Inclusion rule: recognizers of speech without vocal-fold vibration (whisper, murmur, mimed or silent), any signal; imagined speech, mode classifiers, conversion without a recognizer and reviews excluded; versions once. Ledger: slot-filled M04 5595 unique studies; pattern match 506 unique studies. Population with source text and a recognizer term: 99 prior, 8 [concurrent], 24 date unresolved. Prior: murmur 59, silent 51, video or lip terms 38, whisper 36, normal-trained model tested on the unvoiced mode 7 (checked: 4 report such a result, 3 are conversion, a thesis chapter and a false hit). Prior lipreading of whispered speech scored separately with several speakers: 0; the authors' own single-speaker audio-visual digit study (the target's reference 2) is named by citation. Usual design: normal-trained recognizer tested on the unvoiced mode, 7 (pattern match). Read: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8); state of the art [[6]](#ref-6). Known-item recall 1.0.

One lip-reading population for M03, M06 and M12: camera-input decoders naming lip reading, VSR or AVSR in ledger or title, plus 22 decoders from a full-text check of older folders; versions merged; non-decoders removed by a checked list and a recognizer-term filter; target excluded: 125 prior, 10 [concurrent], 620 [later], 1 date unresolved.

**M03, visual-speech-speaker-adaptation** (published table, appended). Inclusion rule: the population classified by the speaker adaptation or normalisation named; acoustic-only adaptation excluded. Ledger: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (125): mean normalisation 34, speaker adaptation named 12, MLLR or MAP 10, amount of adaptation data varied 1, fine-tuning 0. Usual design: mean normalisation, 34 (pattern match). Read: [[4]](#ref-4), [[10]](#ref-10); state of the art [[9]](#ref-9). Known-item recall 1.0.

**M06, lip-landmark-geometric-stream** (published table, appended). Inclusion rule: the population classified by decoder and visual feature family. Ledger: slot-filled M06 7345 unique studies; pattern match 1116 unique studies. Prior (125): HMM 115, geometric or shape 73, PCA or eigenlips 60, DCT 58, neural network 37, geometric with appearance 7. Usual design: HMM, 115 (pattern match). State of the art [[11]](#ref-11). Known-item recall 1.0.

**M12, lipreading-speaker-dependence-protocol** (published table, appended). Inclusion rule: the population classified by evaluation partition, spread reporting and speaking-mode conditions. Ledger: slot-filled M12 6960 unique studies; pattern match 975 unique studies. Prior (125): speaker-independent 54, speaker-dependent 32, both in one passage 3, variability or significance 30, speaking-mode condition 9. Usual design: speaker-independent test, 54 (pattern match). Read: [[3]](#ref-3); state of the art [[6]](#ref-6). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech.bib](lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech.bib).

1. <a id="ref-1"></a>Tao, F., Busso, C. “Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech.” *Proc. Interspeech 2014*, 2014, 1154-1158. doi:[10.21437/Interspeech.2014-294](https://doi.org/10.21437/Interspeech.2014-294). Target. [wiki: isca-tao14-digitlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao14-digitlip/article.md) [wiki: isca-tao14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao14_interspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Sato, M., Ishi, C. T., Hagita, N. “Investigating the Role of the Lombard Reflex in Visual and Audiovisual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html> Prior; deciding prior for M04 (visual-only mode mismatch, Lombard). [wiki: isca-heracleous10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_avsp/article.md)
3. <a id="ref-3"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; deciding prior for M04 and M12 (lip-only vocalized-to-silent mismatch with confidence intervals). [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Automatic Speechreading of Impaired Speech.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Prior; MLLR and MAP adaptation of visual HMMs (M03). [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md) [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md)
5. <a id="ref-5"></a>Ru, T., Xie, X., Yin, H., Kuang, J. “Mandarin Connected Digits Recognition for Whispered Speech.” *Proc. Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-347](https://doi.org/10.21437/Interspeech.2008-347). Prior; acoustic whisper digit mismatch (M04). [wiki: isca-ru08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ru08_interspeech/article.md)
6. <a id="ref-6"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Later; state of the art for M04 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
7. <a id="ref-7"></a>Wojdeł, J. C. “Automatic Lipreading in the Dutch Language.” *PhD thesis, Delft University of Technology*, 2003. <https://repository.tudelft.nl/file/File_7ee19127-e116-4686-a26f-bc561010524d> Prior; whispered sessions pooled in lipreading training and test (M04). [wiki: oa-W1607796654](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W1607796654/article.md)
8. <a id="ref-8"></a>Heracleous, P., Beautemps, D., Tran, V., Loevenbruck, H., Bailly, G. “Exploiting visual information for NAM recognition.” *IEICE Electronics Express*, 2009, 6(2), 77-83. doi:[10.1587/elex.6.77](https://doi.org/10.1587/elex.6.77). Prior; audio-visual murmur recognition (M04). [wiki: doi-10.1587-elex.6.77](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1587-elex.6.77/article.md)
9. <a id="ref-9"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Later; state of the art for M03. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
10. <a id="ref-10"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Prior; per-speaker MLLR of visual HMMs (M03). [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
11. <a id="ref-11"></a>Hoang, V. T., Dinh, N., Phuong, L. Q., Tran-Trung, K., Hong, H. D. T., Van, B. N., et al. “NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition.” *Computers, Materials & Continua*, 2026, 88(1). doi:[10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089). Later; state of the art for M06. [later] [wiki: cmc-nestlipgnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmc-nestlipgnn/article.md)
