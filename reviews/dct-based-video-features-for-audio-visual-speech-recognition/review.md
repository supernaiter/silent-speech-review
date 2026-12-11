# DCT-based video features for audio-visual speech recognition

Martin Heckmann, Kristian Kroschel, Christophe Savariaux, Frédéric Berthommier. ICSLP 2002, Denver. [doi:10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434)

## Verdict

At publication the headline, 28% video-only word error rate (WER) on one speaker's continuous numbers with 30 highest-energy DCT coefficients [[1]](#ref-1), was below the group's earlier 22.1% with chroma-key geometric lip features on another speaker of the same 30-number task [[2]](#ref-2); today it stands near the 28.9% of the [later] enlarged corpus of the same speaker [[3]](#ref-3). The changed component, the rule that picks the DCT coefficients (M06), is standard: the energy rule the paper keeps is the one 4 of the 5 earlier DCT recognizers with a stated rule used (Appendix) [[4]](#ref-4), [[5]](#ref-5), and its two new rules tie with it or lose. Its comparison with geometric features (M12) is behind: it pits DCT on a female speaker against geometry on a male speaker with more training data, while 4 of the 33 classified earlier recognizers compared the two on the same recordings (Appendix) [[6]](#ref-6). The conclusion that DCT features are "clearly superior to geometric features" (Sec. 5) therefore rests on argument, and the paper's own numbers point the other way, 28.1% against 22.1% WER. Its 1-point lead of energy over variance selection is smaller than the sampling error of a test set of about 680 words<!--calc-->, and fusion weights tuned for minimal WER in each noise condition make every audio-visual curve an upper bound.

## Against the field, component by component

### M06 Processing: choosing which DCT coefficients feed the recognizer

**Usual approach:** Of the 33 classified earlier recognizers (Appendix), 6 use a DCT front end. Of the 5 whose rule is stated, 4 keep the highest-energy coefficients over the training data, all from one IBM group [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), and 1 reduces all 256 coefficients by PCA [[9]](#ref-9); none selects by variance or relative variance, and none compares rules (Appendix).

**State of the art:** On the same speaker, the [later] enlarged corpus (2003; 851 training, 692 test utterances) gives 28.9% WER with 20 highest-energy coefficients [[3]](#ref-3); later DCT lipreaders kept the energy rule [[10]](#ref-10). The IBM front ends added LDA and MLLT projections after energy selection [[5]](#ref-5), a step this paper leaves out.

In Table 1, energy averages 31.6%, variance 32.6% and relative variance 41.2% WER, about 30% worse in relative terms<!--calc-->; energy and variance trade places from one coefficient count to the next. The authors themselves leave open how the two behave when lighting changes between training and test (Sec. 5), a case their lamp, helmet and face markers rule out (Sec. 2). Verdict: standard: comparing rules is new in this population, but the kept rule is the field's and the new rules bring no gain.

### M12 Evaluation: DCT against geometric features across two corpora

**Usual approach:** 4 of the 33 classified earlier recognizers compare appearance and shape features, all on the same speakers and recordings [[11]](#ref-11), [[6]](#ref-6), [[12]](#ref-12), [[13]](#ref-13); the last is the comparison the target cites (Sec. 5).

**State of the art:** On matched recordings, Matthews et al. (1998) report 41.9% letter accuracy for combined shape and grey-level features against at most 26.9% for lip shape alone, ten AVletters talkers [[6]](#ref-6).

Here DCT on AVNB-Laurie (516 training utterances) meets chroma-key geometry on AVNB-John (half of 1712 sentences for training [[2]](#ref-2)), and geometry wins, 22.1% against 28.1%. The authors name the confounds themselves: Laurie's smaller training set, and constant lighting and 1-pixel tracking that favour the DCT (Sec. 5). Verdict: behind, against the best comparable work: at least 3 earlier recognizers make the same-recording comparison, the best of them Matthews et al. [[6]](#ref-6), and the missing control undoes the paper's main stated conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech of one female speaker, Numbers95 prompts | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Phoneme labels for the network targets, labelled half of the corpus | Frame or phoneme labels | – | standard |
| M03 Training and adaptation | One MLP per stream; fusion parameter set per noise condition for minimal WER | Stream weights set per condition, manually or automatically | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | Microphone; 78 x 64 mouth region, 50 frames/s, helmet and markers | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | 30 highest-energy DCT coefficients with deltas; MLP/HMM hybrid; geometric posterior fusion | Highest-energy DCT coefficients (4 of 5 earlier DCT recognizers with a stated rule) (4) | 28.9% video-only WER, same speaker, enlarged set, 20 highest-energy coefficients (2003) [[3]](#ref-3) | standard |
| M07 Lexicon and LM | 30-number dictionary, continuous number strings | Closed vocabulary | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | AVNB-Laurie, one speaker, 516 training and 192 test utterances | Small one-speaker or few-speaker corpora | – | standard |
| M12 Evaluation | DCT on one speaker against geometric features on another speaker and corpus | Appearance and shape compared on the same recordings (4 of 33) (4) | 41.9% AAM against 26.9% ASM shape, AVletters, same ten talkers (1998) [[6]](#ref-6) | behind |
| M13 Device and cost | Cost not given; computation time cited for choosing 30 coefficients | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "Slightly better performance of the energy features" (Sec. 4.1): the gap is 1 point (31.6% against 32.6%) with no repeated trainings; at about 3.5 words per test utterance, the binomial standard error near 30% WER is about 1.8 points<!--calc-->.
- The headline 28% is the best of five energy cells, chosen on the test results (Table 1, Sec. 4.1); no development set is described.
- The fusion parameter "was adapted to each noise scenario as to give minimal WER" (Sec. 4.2), although the group's earlier automatic weight came within 0.5 points of the hand-set one at -6 dB babble noise<!--calc--> [[2]](#ref-2).

## What the field needs next

- M12: DCT and geometric features from the same recordings and training set, for example DCT on the AVNB-John video next to its chroma-key parameters.
- M06: energy against variance selection under a lighting change between training and test, with LDA over energy-selected coefficients as the baseline [[5]](#ref-5).
- M03: a fusion weight set without the test scores [[2]](#ref-2).

## Questions for the authors

- On which data were the 30 coefficients and the hidden-layer size chosen?
- How many words do the 192 test utterances hold, and how much do WERs move between repeated trainings?
- What are the audio-visual WERs per noise type and SNR in numbers?

## Appendix: literature search

- M06, visual-dct-coefficient-selection. Inclusion rule: visual-only or audio-visual speech recognizers of one filtered lip-reading decoder population (optical-camera input and a lip-reading, VSR or AVSR term in the study record or title; versions merged by real title; non-decoders removed; population and labels of the topic table M06/appearance-feature-mean-removal-and-roi-shift, re-dated against 2002-09), plus the decoders the target cites and one decoder of a cited lineage (Rogozan et al. 1997); each prior labelled by visual feature family and, for DCT front ends, by coefficient selection rule. Dated against 2002-09: prior before 2002-03, [concurrent] 2002-03 to 2003-03. Counts: keyword population 975 unique studies (pattern match), 7,345 with the processing slot filled (slot-filled); 1,391 candidate rows, each given an include or exclude decision. Prior population 35: 31 in the collection and 4 cited by the target from outside it (Potamianos et al. 1998 [[13]](#ref-13) and Adjoudani and Benoît 1996, labelled from the target's description; Rogozan and Deléglise 1998 and Heckmann et al. 2001 (ICASSP), unclassified). Classified 33: appearance 19, shape or contour only 14. DCT front ends 6; selection rule stated 5: highest energy 4, PCA over all coefficients 1, variance 0, relative variance 0, rules compared 0 (confirmed, per-study labels). [Concurrent] included 3 (ICSLP 2002), none with a DCT front end. Keyword check over all main texts for DCT or discrete cosine: 269 files; the earlier matches are exactly the 5 labelled DCT recognizers in the collection; DCT together with highest, largest or maximum variance: 6 files, none an earlier variance-based coefficient selection. Read: [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); state of the art [[3]](#ref-3); [later] example [[10]](#ref-10). Known-item recall 1.0 (4 of 4).
- M12, appearance-vs-shape-feature-comparison-protocol. Inclusion rule: the same population and prior set, each classified decoder labelled by whether it compares appearance (pixel-based) and shape or contour features on the same speakers and recordings; comparisons only cited, appearance-against-appearance comparisons and cross-corpus comparisons do not count. Counts: same keyword population and slot counts as above. Of the 33 classified priors: same-recording comparison 4 (Luettin 1996, Matthews 1998, Wojdeł 2001, Potamianos 1998 as stated by the target), cross-corpus comparison 0 (confirmed, per-study labels). Read: [[6]](#ref-6), [[11]](#ref-11), [[12]](#ref-12), [[2]](#ref-2). Known-item recall 1.0 (2 of 2).
- Standing: same-group video-only WERs on the 30-number task, AVNB-John 22.1% with chroma-key geometry [[2]](#ref-2), AVNB-Laurie 28% (this paper) and, [later], 28.9% on the enlarged Laurie set [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-based video features for audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1925–1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Target. [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
2. <a id="ref-2"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Prior; same group, AVNB-John with chroma-key geometric lip features, 22.1% video-only WER. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
3. <a id="ref-3"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of image distortions on audio-visual speech recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Later; same group, enlarged AVNB-Laurie, 20 highest-energy DCT coefficients. [later] [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; highest-energy DCT coefficients. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition.” *Workshop 2000 Final Report, Center for Language and Speech Processing, Johns Hopkins University*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; DCT rows chosen for maximal training-data energy, then LDA and MLLT. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
6. <a id="ref-6"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading using shape, shading and scale.” *Auditory-Visual Speech Processing (AVSP 98)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; ASM shape, AAM and multiscale features compared on AVletters. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-vocabulary audio-visual speech recognition by machines and humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; 24 highest-energy DCT coefficients. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
8. <a id="ref-8"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Prior; 24 highest-energy DCT coefficients. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
9. <a id="ref-9"></a>Lee, J., Kim, J. “An efficient lipreading method using the symmetry of lip.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; all 256 DCT coefficients reduced by PCA. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)
10. <a id="ref-10"></a>Scanlon, P., Reilly, R., de Chazal, P. “Visual feature analysis for automatic speechreading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/scanlon03_avsp.html> Later; highest-energy transform coefficients. [later] [wiki: isca-scanlon03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon03_avsp/article.md)
11. <a id="ref-11"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; shape and intensity features compared on the same recordings. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
12. <a id="ref-12"></a>Wojdeł, J. C., Rothkrantz, L. J. M. “Using aerial and geometric features in automatic lip-reading.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581). Prior; geometric features with and without area features on the same recordings. [wiki: isca-wojdel01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wojdel01_eurospeech/article.md)
13. <a id="ref-13"></a>Potamianos, G., Graf, H. P., Cosatto, E. “An image transform approach for HMM based automatic lipreading.” *Proceedings of the 1998 International Conference on Image Processing (ICIP 98)*, 1998, 173–177. doi:[10.1109/ICIP.1998.999008](https://doi.org/10.1109/ICIP.1998.999008). Prior; DCT compared with geometric features on video alone, cited by the target.
