# Alternative Visual Units for an Optimized Phoneme-Based Lipreading System

Helen L. Bear, Richard Harvey. Applied Sciences 9(18), 3870, 2019. [doi:10.3390/app9183870](https://doi.org/10.3390/app9183870) · [arXiv:1909.07147](https://arxiv.org/abs/1909.07147)

## Verdict

At publication the paper's headline [[1]](#ref-1), a mean word correctness of 0.09-0.10 for phoneme models initialised from visual-unit models against 0.059 for flat-started phoneme models (12 RMAV speakers, speaker-dependent, word bigram network), was level with the best matched result only because it is the same result: the authors' ICASSP 2016 paper reports 0.0905-0.0995 for this system on the same speakers [[2]](#ref-2), and no later study reports this protocol (Appendix); on the same 12-talker, 1000-word corpus a deep-network recogniser was already listed at about 53% word accuracy under a different protocol and metric [[3]](#ref-3). Both changed components are standard: the size sweep of confusion-derived units (M08) is the 2015 experiment [[4]](#ref-4), and copying trained viseme models into phoneme models (M03) is the 2016 method, also in the thesis and a 2017 summary [[5]](#ref-5) [[6]](#ref-6). The abstract still calls the scheme novel, though Sec. 1 says the article extends this work. The strongest overreach is the phoneme-network gain of 0.17-0.18 (Sec. 10): the network unit sets the scoring unit (Fig. 9 caption), so the gain subtracts a word-correctness baseline from a phoneme-correctness score. The word-network gain of 0.031-0.040 holds as measured, but no control separates it from the doubled number of re-estimation passes (Sec. 8).

## Against the field, component by component

### M03 Training: viseme-initialised phoneme models

**Usual approach:** models trained from a flat start in their own unit; 3 of 244 earlier lip-reading decoders copy trained viseme models into phoneme models, all by these authors (Appendix). HMM recipes already clone trained monophone models into context-dependent models [[7]](#ref-7); the paper makes the same copy from visemes to phonemes.

**State of the art:** the best result with this design is the 2016 one, 0.0905-0.0995 mean word correctness [[2]](#ref-2), which this article repeats; none of the 549 [later] decoders uses the design (Appendix).

Every step in Sec. 8 matches the 2016 method [[2]](#ref-2). Table 9 is the 2016 Table 2 rounded, with one row misprinted: 0.26 (min) and 0.24 (max) for 0.2253 and 0.2367. Verdict: standard. With a word network the gain is +0.031 to +0.040 over 0.059 (Sec. 10), about 53-68% relative<!--calc-->, which Sec. 10 overstates as "almost double". The hierarchical models get 22 re-estimation passes against 11 for the baseline<!--calc-->; with no matched-budget control, the gain is not shown to come from the visual units, and Sec. 10 itself finds "little difference" between the maps used for initialisation.

### M08 Output units: size sweep of confusion-derived units

**Usual approach:** one viseme map or phoneme set fixed in advance; 5 of 244 earlier decoders sweep a data-driven unit inventory over its size, two distinct designs: this group's 2015 sweep, reported four times [[4]](#ref-4), and Spanish vocabularies of 28, 23, 20, 16 and 14 classes [[8]](#ref-8) (Appendix).

**State of the art:** no later matched number exists on RMAV (Appendix); by 2017 unit comparisons had moved to deep-network recognisers, where phoneme units beat viseme units in word accuracy [[9]](#ref-9).

Sections 3-6 restate the 2015 experiment, down to the ten-unit map of Speaker 1 (Table 4) [[4]](#ref-4); the 11-to-36 sweet spot is already in the 2016 paper [[2]](#ref-2). Verdict: standard. The claimed optimum "not related to any of the conventional viseme definitions" (Sec. 6) rests on word correctness of 0.05-0.07 at the phoneme end (Table 6), and the authors concede that phoneme superiority "has not been shown in our results with significance" (Sec. 6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | RM sentences read by 12 RMAV speakers | Read sentences, small speaker sets | – | standard |
| M02 Training-only supervision | Phoneme transcripts from the BEEP dictionary, flat start | Dictionary-derived labels | – | standard |
| M03 Training and adaptation | Viseme HMMs copied into phoneme HMMs and retrained | Flat start in own unit; viseme-to-phoneme copy among 244 prior (3) | 0.0905-0.0995 word correctness, same system [[2]](#ref-2) | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Lip AAM features | Camera mouth region | – | standard |
| M06 Processing and decoding | HTK HMMs, three states, five mixtures | HMM recognisers | – | standard |
| M07 Lexicon and LM | Bigram viseme, phoneme or word networks | Word bigram or n-gram | – | standard |
| M08 Output | Per-speaker confusion-derived units, 2 to 45 per set | Fixed map or phoneme set; data-driven size sweep among 244 prior (5) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | RM transcripts via BEEP pronunciations | Corpus transcripts | – | standard |
| M12 Evaluation | Ten folds with replacement, HTK correctness | Folds or fixed splits, accuracy or error rate | – | standard |
| M13 Device and cost | Offline laboratory recordings | Offline | – | not applicable |

## Where the claims outrun the evidence

- Phoneme-network scores are phoneme correctness (Fig. 9 caption; the 2016 unit table says the same [[2]](#ref-2)). The 0.17-0.18 gain in Sec. 10 is 0.2253-0.2367 phoneme correctness minus the 0.059 word-correctness baseline<!--calc-->.
- Table 8 labels all six classifier-network pairs as word correctness Cw, but its phoneme-classifier, word-network cell (0.20) is the 2016 value 0.1980, measured in phoneme units [[2]](#ref-2), while Sec. 10 gives 0.059 for that pairing. The conclusion that phoneme and word networks differ "without significantly different accuracy" (Sec. 11) compares unlike units; the table had appeared with the same label in 2018 [[10]](#ref-10).
- The units come from test outputs: step-one confusions are HVite output on the test samples (Sec. 4.1), the ten folds are summed before clustering (Sec. 4.2), and step three reuses the same folds (Sec. 4.3). Each fold's test sentences shape the units it is scored with<!--calc-->, biasing the size curve and the 11-35 range taken from it (Sec. 7).
- "More than random chance" for three of 12 speakers with an optimum at 11-20 units (Sec. 6) has no test.

## What the field needs next

- M03: phoneme models trained for the same 22 passes<!--calc--> and phoneme models initialised from one pooled model, scored in word correctness.
- M08: units derived from confusions on an inner split of the training folds, then a size sweep on untouched test folds with a paired test across speakers.
- M07/M12: words as the scoring unit for every classifier-network pair.

## Questions for the authors

- Are the Table 8 word-network values word correctness or classifier-unit correctness, given 0.059 in Sec. 10?
- Should the Table 9 row "Phonemes + phoneme net 0.26 0.24" read 0.23 and 0.24<!--calc-->?
- Which folds' confusions built the map used to test each fold?

## Appendix: literature search

Population for both topics: one filtered lip-reading decoder population (optical-camera input with lip reading, VSR or AVSR in the record or a lip-reading title; non-decoders removed by a checked list and a recognizer-term filter; versions merged by key, real title and a checked pair list; target excluded), dated against 2019-09: 238 prior with source text, 40 [concurrent], 549 [later], 21 date unresolved; six decoders the target cites that the collection lacks are added as prior with no source text, giving 244 prior. Known-item recall over the 20 lip-reading decoders the target cites: 14 of 20 (0.7). Keyword counts cover the main text only. Later decoders reporting results on RMAV or LiLiR: 0 of 549.

**M03, viseme-initialised phoneme model training.** Inclusion rule: the decoder's own experiment trains coarse visual-unit models and copies them as the start of finer phoneme models that are retrained; monophone-to-context-dependent cloning is recorded as a related design. Slot-filled 1,526 unique studies; keyword matches 91 unique studies. Keyword matches among 238 prior decoders: viseme initialisation 6, hierarchical or two-pass training 5, model cloning 1, context-dependent units 31; [concurrent] 0, 0, 0, 5. All 9 prior matches read at the matching passage: the design in 3 of 244 (arxiv-1710.01169, arxiv-1710.01288, arxiv-1710.01351; one group, one experiment), related monophone cloning in 1 [[7]](#ref-7), future-work mention 1 [[9]](#ref-9), 4 unrelated. Later: 0 of 549 with the design; 14 hierarchical or two-pass keyword matches checked, none copies viseme models. Read in full: [[2]](#ref-2) [[5]](#ref-5) [[6]](#ref-6) [[7]](#ref-7).

**M08, viseme-map recognition units (topic table).** Inclusion rule: the decoder's own experiment derives a data-driven unit inventory between visemes and phonemes and recognises speech with it at several sizes; fixed-map comparisons and reuse of a size range are related designs. Keyword matches among 238 prior decoders: viseme units 43, phoneme units 41, data-driven visemes 27, inventory size 14; [concurrent] 0 for all four. All 14 size matches read at the matching passage: 5 with the design (2 distinct designs: arxiv-1710.01142 with arxiv-1710.01169, arxiv-1710.01288, arxiv-1710.01351; arxiv-1704.08035), 3 fixed-map comparisons, 1 reuse of the range [[11]](#ref-11), 5 passing mentions. Read in full: [[4]](#ref-4) [[8]](#ref-8) [[3]](#ref-3) [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system.bib](alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system.bib).

1. <a id="ref-1"></a>Bear, H. L., Harvey, R. “Alternative Visual Units for an Optimized Phoneme-Based Lipreading System.” *Applied Sciences*, 2019, 9(18), 3870. doi:[10.3390/app9183870](https://doi.org/10.3390/app9183870). arXiv:[1909.07147](https://arxiv.org/abs/1909.07147). Target. [wiki: arxiv-1909.07147](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1909.07147/article.md)
2. <a id="ref-2"></a>Bear, H. L., Harvey, R. “Decoding Visemes: Improving Machine Lip-Reading.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2009-2013. doi:[10.1109/ICASSP.2016.7472029](https://doi.org/10.1109/ICASSP.2016.7472029). arXiv:[1710.01169](https://arxiv.org/abs/1710.01169). Prior; same authors; same two-pass training and same Table 2 values. [wiki: arxiv-1710.01169](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01169/article.md)
3. <a id="ref-3"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior; lists about 53% best word accuracy for LiLiR (12 talkers, 1000 words). [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
4. <a id="ref-4"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Prior; same group; the 2-to-45 unit sweep. [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
5. <a id="ref-5"></a>Bear, H. L. “Decoding visemes: improving machine lip-reading.” *PhD thesis, University of East Anglia*, 2016. arXiv:[1710.01288](https://arxiv.org/abs/1710.01288). Prior; same author; hierarchical training chapter. [wiki: arxiv-1710.01288](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01288/article.md)
6. <a id="ref-6"></a>Bear, H. L. “Understanding the visual speech signal.” *arXiv preprint*, 2017. arXiv:[1710.01351](https://arxiv.org/abs/1710.01351). Prior; same author; summarises viseme-initialised phoneme training. [wiki: arxiv-1710.01351](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01351/article.md)
7. <a id="ref-7"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-visual speech recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; cited by the target; monophone models cloned into context-dependent models. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
8. <a id="ref-8"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proceedings of the 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISIGRAPP 2017), Volume 5: VISAPP*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Prior; data-driven viseme vocabularies of five sizes, Spanish. [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)
9. <a id="ref-9"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing Phonemes and Visemes with DNN-based Lipreading.” *British Machine Vision Conference (BMVC) 2017, Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Prior; cited by the target; phoneme units beat viseme units with DNN-HMMs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
10. <a id="ref-10"></a>Bear, H. L. “Visual speech language models.” *arXiv preprint*, 2018. arXiv:[1809.06800](https://arxiv.org/abs/1809.06800). Prior; same author; the classifier and language-model unit table. [wiki: arxiv-1809.06800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.06800/article.md)
11. <a id="ref-11"></a>Bear, H. L., Harvey, R. “Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals.” *Computer Speech & Language*, 2018, 52, 165-190. doi:[10.1016/j.csl.2018.05.001](https://doi.org/10.1016/j.csl.2018.05.001). arXiv:[1805.02948](https://arxiv.org/abs/1805.02948). Prior; same authors; keeps speaker-dependent unit sets within the 11-35 range. [wiki: arxiv-1805.02948](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02948/article.md)
