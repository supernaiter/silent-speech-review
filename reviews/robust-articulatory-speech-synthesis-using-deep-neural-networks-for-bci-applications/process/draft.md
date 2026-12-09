# Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications

Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. · Proc. Interspeech 2014, pp. 2288–2292 · 2014 · [doi:10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449)

## Verdict

On clean input the network of this paper [[1]](#ref-1) was level with the best prior method at publication, 71.13% phone accuracy and 69.77% listener identification against 75.68% and 66.59% for the trajectory GMM of Toda, Black and Tokuda [[2]](#ref-2) on the same folds of one French speaker's EMA (Sec. 3.1.2); today's best, 18.5% listener WER from EMA of one English speaker [[3]](#ref-3), uses another corpus and measure. It changes two components, and both are ahead. The mapping (M06) is the first network with more than one hidden layer among 15 earlier decoders that synthesize speech from measured articulatory signals (Appendix), and at SNR 10 it kept 58.59% phone accuracy and 59.32% listener identification where the GMM fell to 44.54% and 32.27% (Sec. 3.3). The degraded-input test (M12) has no precedent in the same 15 studies (Appendix), as the authors themselves state (Sec. 1). Robustness rests on one speaker and synthetic noise added only at test, so the step to a cortical decoder's structured errors is untested. Real-time use is asserted without timing (Sec. 4).

## Against the field, component by component

### M06 Processing: articulatory-to-acoustic mapping

**Usual approach:** Of 15 decoders that synthesized speech from measured EMA, PMA, ultrasound or surface EMG before 2014-03, 11 learn a mapping from parallel recordings: lookup or unit selection 4, GMM or HMM regression 4, linear 1, a network with one hidden layer 2 [[4]](#ref-4), [[5]](#ref-5); 4 drive a model-based synthesizer (Appendix). The GMM [[2]](#ref-2), also applied to surface EMG [[6]](#ref-6) and ultrasound [[7]](#ref-7), is the standard for the authors and for their [concurrent] Aryal and Gutierrez-Osuna [[8]](#ref-8). The paper uses 3 hidden layers of 100 sigmoid units (Sec. 3.1.1).

**State of the art:** In 2022, 18.5% listener WER on MNGU0, one English speaker, offline [[3]](#ref-3) [later]. The target's French phone accuracy and closed-set identification share no unit with it.

Engwall's per-LSP estimator has one hidden layer and a linear output (Sec. 4.2 of [[4]](#ref-4)); Hueber et al. used a network only for voicing [[7]](#ref-7). The authors grew layers one at a time because plain back-propagation did not converge beyond 2 (Sec. 2.3). On clean input the GMM wins on phones (P < 10^-3) and listeners see no difference (P > 0.3), with 25,920 network parameters against 274,560 (Sec. 3.1.2). Under noise the order reverses: the GMM needs SNR above 20 to stay above 60% phone accuracy, the network only above 10 (Fig. 4), and at SNR 10 its lead of 14.05 points is about five times its fold spread of 2.75 points<!--calc-->. Repetition: 5 folds, 11 listeners, both tests agreeing; one speaker. Verdict: ahead, by design and by result on the matched noisy condition.

### M12 Evaluation: degraded articulatory input

**Usual approach:** All 15 earlier decoders in the setting were scored on clean input only; three drove an articulatory model through six EMA-derived parameters [[9]](#ref-9) without testing quality against parameter count (Appendix). The paper adds low-pass white noise to test input and feeds PCA- or DAE-reduced-then-recovered input of 12 down to 1 dimension (Sec. 2.4).

**State of the art:** In 2019 Anumanchipalli et al. trained the articulation-to-acoustics stage on kinematics decoded from ECoG, and dropping the articulatory stage cost 0.54 dB MCD [[10]](#ref-10) [later]. No later study in the setting repeats the noise sweep (Appendix).

With DAE reduction 7 dimensions keep both mappings above 60% phone accuracy, PCA needs 9 (Sec. 3.2). Noisy 7-dimensional input still gives 53.86% listener identification, above the full noisy GMM (P = 0.01) and level with clean 7-dimensional input (P > 0.2; Sec. 3.3). The mapping still receives 12 recovered coordinates (Sec. 2.4.2), so the test shows what a 7-unit bottleneck preserves, not that 7 controllable degrees of freedom suffice. Verdict: ahead, a first demonstration repeated over both mappings, 5 folds and full sweeps.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read corpus, one speaker | Overt speech, parallel audio | – | standard |
| M02 Training-only supervision | 20 mel-cepstra as regression targets | Paired-audio regression | – | standard |
| M03 Training and adaptation | Speaker-dependent, 4 of 5 random folds | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech | Overt articulation | – | standard |
| M05 Sensors | 2D EMA, 6 coils, 12 coordinates | Point tracking or imaging | – | standard |
| M06 Processing and decoding | Deep network, 3 hidden layers | Parallel-data mapping (11 of 15) (11) | 18.5% listener WER, EMA, one speaker [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | MLSA, constant or null pitch | Vocoder output | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Intended phone or item | Intended item | – | standard |
| M12 Evaluation | Noise and reduced-input sweeps | Clean input only (15 of 15) (15) | Acoustic stage trained on ECoG-decoded kinematics [[10]](#ref-10) | ahead |
| M13 Device and cost | Offline; no timing | Offline | – | not reported |

## Where the claims outrun the evidence

- "More robust to noise" (Sec. 4) holds for independent white noise added only at test to mappings trained on clean data. The GMM commits to one Viterbi mixture sequence (Sec. 2.2); model family is not separated from this decoding choice or from noise-aware training.
- Folds are a random shuffle of a corpus with two repetitions of each item (Sec. 2.1, 2.5.1); unless items were kept whole, each test item's twin sits in training, raising both systems' absolute scores.
- Both model sizes were chosen on the reported cross-validation results, with no separate validation set (Sec. 3.1.1, 3.1.2).
- Listener scores are closed choices among 10 vowels or 10 consonants, chance 10%<!--calc--> (Sec. 2.5.3), not open transcription.
- "Compatible with real time applications" (Sec. 4) has no runtime figure; the group's later closed loop used live EMA of healthy speakers [[11]](#ref-11) [later], not decoded input.

## What the field needs next

- M12: input noise correlated in time and across channels like real decoding errors, or neurally decoded input.
- M06: noise-augmented training for both GMM and network, to separate model family from training regime.
- M06: synthesis driven directly by the 7-dimensional code, under a user's closed-loop control.

## Questions for the authors

- Was the fold shuffle by frame, utterance or item, and did both repetitions of an item stay in one fold?
- Were z-score statistics computed on training folds only?
- What articulatory context window feeds the mapping?
- What is the per-frame inference time?

## Appendix: literature search

Setting for both topics: decoders that synthesize speech audio or acoustic synthesis parameters from measured articulatory signals (EMA, PMA, ultrasound with or without lip video, surface EMG); inversion, talking heads, recognisers, body-conducted acoustic input, synthesizers driven by targets, corpora and reviews excluded; versions merged by title. Prior = first public before 2014-03; [concurrent] 2014-03 to 2015-03.

- **M06 / articulatory-to-acoustic-mapping-family.** Inclusion rule: decoders in the setting, classified by mapping family; the decoders the target cites are included. Counts: 7,345 slot-filled unique studies; 140 unique studies by keyword match, all years. Dated population: 15 prior unique studies, 13 in the collection and 2 cited by the target (Toda, Black and Tokuda 2008; Kello and Plaut 2004); every candidate carries an include or exclude decision. Mapping families: lookup or unit selection 4, GMM or HMM regression 4, linear 1, network with one hidden layer 2, network with more than one hidden layer 0, model-based synthesizer 4; data-driven mapping from parallel recordings 11 of 15 (confirmed). Priors with a co-author of the target (Hueber): 4. [Concurrent]: Berry et al. 2014, Tobing et al. 2014, Zahner et al. 2014, Aryal and Gutierrez-Osuna (online 2015-03). Cited but outside the setting: Guenther et al. 2009, Wee et al. 2010, Lo and Ching 1996, Silva 1998. Read: [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 1.0.
- **M12 / degraded-articulatory-input-test.** Inclusion rule: studies in the setting that test synthesis when the articulatory input is degraded at test time (added noise, fewer sensors or parameters, reduced control space); audio noise, PCA used only for features and models with a parameter count fixed by construction excluded. Counts: 6,960 slot-filled unique studies; 77 unique studies by keyword match, all years. Degraded-input test 0 of 15 prior (confirmed); fixed six-parameter model control from EMA 3 of 15. A main-text keyword search over all studies with text for noise or perturbation added to articulatory, EMA, EMG, sensor or ultrasound input matches only the target and its second record; the recall sample holds 1 later study. Read: [[9]](#ref-9), [[7]](#ref-7), [[6]](#ref-6), [[10]](#ref-10). Known-item recall 0.5 (the ECoG seed lies outside the setting).

## References

Numbered by first citation. BibTeX in the same order and keys: [robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications.bib](robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications.bib).

1. <a id="ref-1"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288–2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). Target. [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md) [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md)
2. <a id="ref-2"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215–227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
3. <a id="ref-3"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
4. <a id="ref-4"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
5. <a id="ref-5"></a>Kello, C. T., Plaut, D. C. “A neural network model of the articulatory-acoustic forward mapping trained on recordings of articulatory parameters.” *Journal of the Acoustical Society of America*, 2004, 116(4), 2354–2364. doi:[10.1121/1.1715112](https://doi.org/10.1121/1.1715112).
6. <a id="ref-6"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593–596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md)
8. <a id="ref-8"></a>Aryal, S., Gutierrez-Osuna, R. “Data driven articulatory synthesis with deep neural networks.” *Computer Speech and Language*, 2016, 36, 260–273. doi:[10.1016/j.csl.2015.02.003](https://doi.org/10.1016/j.csl.2015.02.003). Available online 5 March 2015. [concurrent] [wiki: doi-10.1016-j.csl.2015.02.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.02.003/article.md)
9. <a id="ref-9"></a>Toutios, A., Narayanan, S. S. “Articulatory Synthesis of French Connected Speech from EMA Data.” *Proc. Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-628](https://doi.org/10.21437/Interspeech.2013-628). [wiki: isca-toutios13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios13_interspeech/article.md)
10. <a id="ref-10"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)
11. <a id="ref-11"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces) [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)
