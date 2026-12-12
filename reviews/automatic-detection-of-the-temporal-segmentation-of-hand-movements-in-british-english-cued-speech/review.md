# Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech

Li Liu, Jianze Li, Gang Feng, Xiao-Ping Zhang. Interspeech 2019, pp. 2285-2289, September 2019. [DOI 10.21437/Interspeech.2019-2353](https://doi.org/10.21437/Interspeech.2019-2353)

## Verdict

For one hearing British English cuer, the paper [[1]](#ref-1) reaches 60.68% (multi-Gaussian) and 65.38% (LSTM) accuracy on four hand positions, with no earlier figure for this language; the closest prior, the same group's French model, gave 61.91% on five positions [[2]](#ref-2), and later work on this corpus reports 33.0% phoneme error rate instead of hand-position accuracy [[3]](#ref-3). The one changed component, a second hand-lead model for the second half of each diphthong slide, is ahead by design: none of the eight earlier hand-cue systems, all French, times diphthongs separately (Appendix), because French cueing has no diphthongs [[2]](#ref-2). Its own gain over the monophthong model is about 2 points (58.74% to 60.68%; 63.14% to 65.38%); most of the 13-point headline gain over audio timing comes from that earlier model <!--calc-->. The strongest overreach is the significance of that 2-point margin: every lag constant is fitted on all 97 sentences, test sentences included (Sec. 3), and the stated spread of about 0.2% is far below the sampling spread of a 20% test split <!--calc-->. Unsupported: any benefit for a full recogniser, since test segments come from forced alignment of the known transcript (Algorithm 1) and the group's continuous recogniser found no significant gain from lag-based segmentation [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: timing the hand segments of diphthongs

**Usual approach:** of the seven earlier automatic cued speech systems whose hand timing is known, all French, three take hand segments straight from the phoneme timing [[5]](#ref-5); the others compensate the hand lead from hand kinematics [[6]](#ref-6), an isolated-vowel lag [[7]](#ref-7), a one-phoneme extension of training labels [[4]](#ref-4), or a monophthong lag model [[8]](#ref-8) (Appendix). The paper keeps the monophthong model (Eq. 2) and adds a second model that shifts the second part of each diphthong by a further 0.1 s plus a sentence-final linear term (Eq. 4).

**State of the art:** no later hand-position result exists on this corpus; later systems on the same 97 sentences learn the alignment end to end (33.0% phoneme error rate, 2024) [[3]](#ref-3), and on five Mandarin cuers a learned lag model adds 0.3 points of vowel accuracy over a constant mean shift (96.06% vs 95.76%; 90.01% with audio timing) [[9]](#ref-9) <!--calc-->.

The novelty claim holds as the authors scope it (Abstract; Appendix): the thesis behind the monophthong model notes that "French language does not have diphthongs" [[2]](#ref-2), and a keyword check across 171 cued speech papers finds hand timing for diphthongs in this paper alone (Appendix). The comparison behind the gain is label-matched: both lag models are fitted on the same data and both classifiers use the same labels, features and 100 random splits (Sec. 4), so the 1.94 and 2.24-point gains isolate the diphthong term <!--calc-->. The offset between the two halves of a slide (about 0.1 s, standard deviation 0.077 s over 138 diphthongs, Sec. 3.2) comes from one hearing interpreter, and the authors defer other cuers to future work (Sec. 5); a [later] study calls this line of models "cuer-dependent piecewise linear" and normalises the lag across cuers [[9]](#ref-9). Verdict: ahead by design, demonstrated on one cuer.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One hearing professional cuer, 97 British English sentences | One cuer, read sentences | – | standard |
| M02 Training-only supervision | Hand-position labels from audio forced alignment, shifted by the lag model | Labels from audio alignment | – | standard |
| M03 Training and adaptation | Multi-Gaussian and two-layer LSTM trained from scratch on 80% of sentences | Trained on the cuer's own data | – | standard |
| M04 Use-time action | Cueing while speaking aloud, British English | Cueing while speaking, French | – | standard |
| M05 Sensors | RGB video, 25 fps, no markers | RGB video | – | standard |
| M06 Processing and decoding | Audio vowel segments shifted by a monophthong lag model, with a second lag model for the second part of each diphthong | Hand segments from audio or phoneme timing, among 7 classified French priors (3) | – | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Hand position per vowel segment (four classes) | Phoneme or syllable sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio forced alignment with manual check; manual hand segments as reference | Audio alignment | – | standard |
| M12 Evaluation | Not reported: lag constants fitted on held-out sentences only | Fixed split, model fitted on training data | – | not reported |
| M13 Device and cost | Offline, GPU training | Offline | – | standard |

## Where the claims outrun the evidence

- Selection on test data: the mean lead (0.172 s), slope, diphthong offset and linear terms are fitted on all vowels and all 138 diphthongs (Sec. 3.1-3.2), then scored on 80/20 splits of the same sentences (Sec. 4); the diphthong model adds four constants fitted on 138 items, so it profits more from this overlap.
- The spread: with about 20 test sentences (about 210 vowels) per split, binomial sampling alone moves accuracy by about 3 points between splits <!--calc-->, so the reported "std is about 0.2%" (Sec. 4) is most likely a standard error over overlapping splits; no paired test of the 2-point gain is given.
- Credit for the headline: of the "around 13%" gain over audio timing (Sec. 1), the earlier monophthong model accounts for 10.76 of 12.70 points (multi-Gaussian) and 12.37 of 14.61 points (LSTM) <!--calc-->.
- Cross-language attributions: the larger lead spread than in French (0.150 s vs 0.077 s) is put down to diphthongs, though the authors note the different speakers and languages (Sec. 3.1), and the ceiling gap (77.49% vs 62.26%) "probably" to four rather than five positions (Sec. 4); with one cuer per language, neither cause is separated from the cuer.

## What the field needs next

- M06: fit the lag constants on training sentences only, report accuracy on second-half diphthong segments alone, and test on cuers not used for fitting.
- M06: feed diphthong-aware hand targets to a recogniser that learns lip-hand alignment on the same 97 sentences [[3]](#ref-3), to see whether explicit timing still helps.
- M01: record deaf British English cuers to test whether the 0.1 s offset between the two halves of a slide holds beyond one hearing interpreter.

## Questions for the authors

- Were the constants of Eq. 2 and Eq. 4 fitted on all 97 sentences, including the test sentences of each split?
- Is "std is about 0.2%" the spread across the 100 splits or the standard error of their mean?
- What is the accuracy on second-half diphthong segments alone under each segmentation?

## Appendix: literature search

**M06 / cued-speech-lip-hand-asynchrony** (topic table appended with this review's own population). Inclusion rule: automatic cued speech systems that classify or segment hand cues from recordings (hand position, vowel or syllable, alone or fused with lips), classified by how the hand segments are timed: from the audio or phoneme timing; hand lead compensated by a rule or a lag model; hand kinematics; learned alignment. Lip-only recognisers, cue synthesis, perception, neuroimaging and system definitions are excluded; versions count once; 2019-03 to 2020-03 is concurrent. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text); 165 candidates, each given an include or exclude decision. Prior systems: 8 unique (confirmed), 5 of them outside the collection; phoneme timing 3 [[5]](#ref-5) (two more by Heracleous et al., 2010 and 2012, characterised in [[10]](#ref-10)); one-phoneme rule 1 [[4]](#ref-4); monophthong lag model 1 [[8]](#ref-8), content read in [[2]](#ref-2); isolated-vowel lag 1 [[7]](#ref-7); hand kinematics 1 [[6]](#ref-6); unclassified 1 (Burger et al., 2005). Diphthong-specific timing 0 of 8; French 8 of 8. Excluded lip-only priors include [[11]](#ref-11). Concurrent: 1 [[10]](#ref-10). Later: 13 unique, among them [[12]](#ref-12), [[9]](#ref-9) and [[3]](#ref-3). Works cited by the target and decided: Attina et al. 2004 and 2005 (timing analysis and synthesis rules, excluded); lip-feature papers (excluded); the 2018 thesis (merged with its papers). Keyword check: "diphthong" in the main text of 171 cued speech papers, 14 hits, hand timing for diphthongs in the target alone. Known-item recall 1.0 (1 of 1). Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2) (Ch. 1 and 7), [[7]](#ref-7), [[9]](#ref-9), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, L., Li, J., Feng, G., Zhang, X. “Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech.” *Interspeech 2019*, 2019, 2285-2289. doi:[10.21437/Interspeech.2019-2353](https://doi.org/10.21437/Interspeech.2019-2353). [wiki: isca-liu19e_cshandseg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19e_cshandseg/article.md)
2. <a id="ref-2"></a>Liu, L. “Modeling for Continuous Cued Speech Recognition in French using Advanced Machine Learning Methods.” *PhD thesis, Université Grenoble Alpes*, 2018. <https://theses.hal.science/tel-01960233>
3. <a id="ref-3"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
4. <a id="ref-4"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
5. <a id="ref-5"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
6. <a id="ref-6"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Hand and Lip Desynchronization Analysis in French Cued Speech: Automatic Temporal Segmentation of Hand Flow.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2006)*, 2006, I-633-I-636. doi:[10.1109/ICASSP.2006.1660100](https://doi.org/10.1109/ICASSP.2006.1660100).
7. <a id="ref-7"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Automatic Identification of Vowels in the Cued Speech Context.” *6th International Conference on Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://hal.science/hal-00266694>
8. <a id="ref-8"></a>Liu, L., Feng, G., Beautemps, D. “Automatic Temporal Segmentation of Hand Movements for Hand Positions Recognition in French Cued Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 3061-3065. doi:[10.1109/ICASSP.2018.8462090](https://doi.org/10.1109/ICASSP.2018.8462090).
9. <a id="ref-9"></a>Gao, L., Huang, S., Liu, L. “A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus.” *Interspeech 2023*, 2023, 3407-3411. doi:[10.21437/Interspeech.2023-663](https://doi.org/10.21437/Interspeech.2023-663). arXiv:[2306.02596](https://arxiv.org/abs/2306.02596). [later] [wiki: arxiv-2306.02596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.02596/article.md) [wiki: isca-gao23c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao23c_interspeech/article.md)
10. <a id="ref-10"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). First version: EUSIPCO 2019, doi:10.23919/EUSIPCO.2019.8903053. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/re-synchronization-using-the-hand-preceding-model-for-multi-modal-fusion-in-automatic-continuous-cue) [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
11. <a id="ref-11"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-309](https://doi.org/10.21437/Interspeech.2006-309). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)
12. <a id="ref-12"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
