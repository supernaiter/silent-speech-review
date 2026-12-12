# Automatic Speech Recognition Experiments with Articulatory Data

Esmeralda Uraga, Thomas Hain. Interspeech 2006 - ICSLP, Pittsburgh, 353-356, 2006. [doi:10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120)

## Verdict

On MOCHA speaker fsew0, the paper's recognizer without spectral acoustic input (EMA, palate contact and laryngograph energy) reached 29.9% phone error [[1]](#ref-1), against about 45% error (55% accuracy) for the best earlier articulatory-only system on the same speaker and five-way split [[2]](#ref-2)<!--calc-->; later work on the same speaker reports 35.20% from five EMA coils alone and 19.7% once MFCCs are added [[3]](#ref-3) [later]. The gain sits in the articulatory front-end, ahead by result: sensors and HMM recognizer match the earlier MOCHA system, but the streams are filtered and summarised instead of compressed by PCA. The headline that articulation outperforms acoustics does not hold as stated: without the microphone's energy track the best articulatory system is level with MFCCs, 29.9% against 30.0% (Table 3), and every system that beats the baseline carries that track (Sec. 4.2). With one speaker, five folds and no spread or test, a 1.6-point lead does not support "significantly better" (Abstract)<!--calc-->. What the paper does establish is that measured articulation alone is no longer far behind acoustics on this speaker once it is not squeezed through PCA.

## Against the field, component by component

### M06 Processing: articulatory front-end

**Usual approach:** Of the 6 earlier recognizers scored on measured internal articulation against an acoustic baseline (Appendix), 3 feed coil positions with derivatives directly [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), 2 compress the streams by PCA [[7]](#ref-7), [[2]](#ref-2) and 1 uses hand-designed palate-contact indices [[8]](#ref-8); the articulatory-only score is below the acoustic one in 4 of the 6 and reaches it in none. The paper keeps positions with derivatives, low-pass filtered at 45 Hz, reduces EPG to 4 contact moments and band-passes the laryngograph at 60-105 Hz (Sec. 4.1-4.2).

**State of the art:** Wang et al. [[3]](#ref-3) [later] (2015), same speaker, five folds: 35.20% phone error from five EMA coils alone and 19.7% with MFCCs added, both with a DNN-HMM. The paper's EMA-only triphone system (36.2%) is 1.0 point behind the first, and its best system with the energy track (28.4%) is 8.7 points behind the second<!--calc-->.

Against Wrench and Richmond on the same speaker, sensor set and five-way split, error falls from about 45% to 29.9%, a cut of about a third<!--calc-->. Their vector was PCA of EPG, voicing and EMA components, and their phone bigram saw all 460 sentences, test sentences included, which favours the earlier number [[2]](#ref-2). The paper reports, without figures, that PCA degraded its own systems (Sec. 4.4). The laryngograph stream does most of the work: it moves EMA-only error from 36.2% to 30.3% (Table 2), the recognition counterpart of the voicing cue that lifted EMA-only phone classification from 49% to 59% in Frankel et al. [[6]](#ref-6). The verdict is ahead, by result on a matched speaker and split, with repetition limited to five folds of one speaker.

Two limits follow. The "new articulatory representation" of the conclusions (Sec. 6) is that of the paper's reference 7 plus acoustic energy and a lip-rounding term (Sec. 4.4), and at 28.9% it does not beat the 48-dimensional system (29.1%). And parity does not carry across speakers: with seven speakers and speaker-independent training, the best transformed articulatory features reach 33.9% against 22.8% for MFCCs [[9]](#ref-9) [later], an 11.1-point gap<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MOCHA: one speaker, 460 read TIMIT sentences | Small single-speaker articulatory corpora | – | standard |
| M02 Training-only supervision | MOCHA automatic phone labels; boundaries only for initialisation | Phone labels | – | standard |
| M03 Training and adaptation | Speaker-dependent, five-fold cross-validation | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt read speech | Overt read speech | – | standard |
| M05 Sensors | MOCHA EMA, EPG and laryngograph, plus microphone energy | EMA, EPG and laryngograph as in earlier MOCHA work | – | standard |
| M06 Processing and decoding | Filtered EMA, EPG moments, band-passed laryngograph energy; no PCA | Positions with derivatives used directly (3 of 6) (3) | 19.7% PER, fsew0, MFCC + EMA, DNN-HMM [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | MOCHA phone bigram; word loop, 1817 words | Phone bigram | – | standard |
| M08 Output | Phone and word sequences | Phone or word text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic phone transcriptions | Dictionary-derived labels | – | standard |
| M12 Evaluation | PER averaged over five folds, no spread or test | One score per system | – | standard |
| M13 Device and cost | None | None | – | not applicable |

## Where the claims outrun the evidence

- "the recognition system based on articulatory information alone outperforms the results using acoustic features" (Sec. 4.3). The acoustic energy stream is the microphone's raw energy, "identical to that used in the acoustic system" (Sec. 4.2); Art48 (29.1%), Art60 (28.4%), Art27 (28.9%) and the word-level Art60 result (26.0% against 28.0% WER, Table 7) all include it. Without it, Art57 gives 29.9% against 30.0% (Table 3): level, not better.
- "significantly better performance" (Abstract) rests on 30.0% against 28.4% for one speaker of about 30 minutes, averaged over five folds with no per-fold errors and no test (Sec. 2-3).
- "another 1.5% absolute PER reduction" from EPG (Sec. 4.3) is not in Table 2: adding EPG changes triphone error by 0.4 points (Art45a to Art57) and 0.7 points (Art48 to Art60), monophone error by 0.7 and 0.2 points<!--calc-->.
- "EMA, EPG, EGG and acoustic energy hold independent information" (Sec. 6) contradicts the authors' own reading that the EGG and energy gains "are not additive, implying redundancy" (Sec. 4.3). The authors also concede that the acoustic system discriminates voicing better, 13.3% against 14.5% voicing error for Art60 (Sec. 4.5, Table 3).

## What the field needs next

- M06: the paper's front-end against PCA on identical folds, with numbers, for both MOCHA speakers; Sec. 4.4 states the direction only.
- M05: word-level results without the microphone's energy, with per-fold errors and a matched-pairs test.
- M03: the same front-end trained speaker-independently, where a later study finds an 11-point gap [[9]](#ref-9) [later].

## Questions for the authors

- Which system does "articulatory information alone" in Sec. 4.3 refer to, and does it include the acoustic energy stream?
- Which pair of systems gives the 1.5% absolute gain attributed to EPG?
- Was the MOCHA phone bigram trained on the training folds only?
- What were the per-fold phone error rates of MFCC39, Art57 and Art60?

## Appendix: literature search

Target first public 2006-09 (Interspeech 2006, Pittsburgh). Prior: first public before 2006-03; [concurrent]: 2006-03 to 2007-03; [later]: after 2007-03.

- M06, topic measured-articulation-recognizer-front-end. Inclusion rule: recognizers of phones or words that take directly measured internal-articulator signals at test (EMA, EPG, laryngograph or other flesh-point tracking; lip images excluded), alone or appended to acoustic features, and report a score against an acoustic-only baseline on the same recordings; versions merged by real title; every work the target cites decided. Classified by articulatory front-end (positions used directly, PCA-reduced, hand-designed summary coefficients) and by whether the articulatory-only score reaches the acoustic baseline. Excluded: estimated articulation (inversion, pseudo-articulatory features, hidden articulators, the target's references 1 and 7), training-only use, phonetic-feature frame prediction without a recognizer (Toth and Black 2005), synthesis, phonetics, corpora (the target's reference 5) and surveys.
- Counts: slot-filled 7,329 unique studies in the collection; keyword matches (MOCHA, articulograph, electropalatograph or laryngograph in the main text, then recognition-score wording; plus all 2001-2007 and undated records with an articulography, palatography, laryngography or MOCHA keyword, and the target reference list): 343 unique candidates after merging, every one decided. Included: 6 prior, 0 [concurrent], 5 [later], and the target; 331 excluded<!--calc-->.
- Usual design before the target (confirmed, unique studies): coil positions with derivatives used directly, 3 of 6; PCA-reduced, 2 of 6; hand-designed summary coefficients, 1 of 6. Articulatory-only score below the acoustic baseline in 4 of 6, no articulatory-only against acoustic pair in the text of 2, at or above the baseline in 0 of 6.
- State of the art: 19.7% phone error, MOCHA fsew0, MFCC plus all EMA coils, DNN-HMM [[3]](#ref-3); EMA alone, five coils, 35.20%.
- Read: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[9]](#ref-9); [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8) and [[7]](#ref-7) as recorded in the measured-articulation topic table (M05). Known-item recall: 1 of 1 recognizer on measured articulation that the target cites (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [automatic-speech-recognition-experiments-with-articulatory-data.bib](automatic-speech-recognition-experiments-with-articulatory-data.bib).

1. <a id="ref-1"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Interspeech 2006 - ICSLP*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Target. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
2. <a id="ref-2"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; same corpus and speaker, PCA-reduced EMA, EPG and laryngograph, articulatory-only 55% phone accuracy (Sec. 3.5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
3. <a id="ref-3"></a>Wang, J., Hahm, S., Mau, T. “Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition.” *Proceedings of SLPAT 2015: 6th Workshop on Speech and Language Processing for Assistive Technologies*, 2015, 79-85. doi:[10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114). Later; MOCHA fsew0 and msak0, EMA alone and with MFCC, GMM-HMM and DNN-HMM (Table 2, Sec. 3.2). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r) [wiki: doi-10.18653-v1-w15-5114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w15-5114/article.md)
4. <a id="ref-4"></a>Zlokarnik, I. “Experiments with an articulatory speech recognizer.” *3rd European Conference on Speech Communication and Technology (Eurospeech 1993)*, 1993, 2215-2218. doi:[10.21437/Eurospeech.1993-497](https://doi.org/10.21437/Eurospeech.1993-497). Prior; EMA coil positions with derivatives added to acoustics, isolated nonsense words.
5. <a id="ref-5"></a>Zlokarnik, I. “Adding articulatory features to acoustic features for automatic speech recognition.” *Journal of the Acoustical Society of America (129th ASA Meeting abstract 1aSC38)*, 1995, 97(5 Suppl.), 3246. doi:[10.1121/1.411699](https://doi.org/10.1121/1.411699). Prior; articulatory-only 56.7% against 85.8% acoustic, as reported by Wrench and Richmond (Sec. 1).
6. <a id="ref-6"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). Prior; same corpus, phone classification with given segments from normalised EMA (Sec. 4). [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
7. <a id="ref-7"></a>Wrench, A. A., Hardcastle, W. J. “A multichannel articulatory speech database and its application for automatic speech recognition.” *5th Seminar on Speech Production: Models and Data*, 2000, 305-308. <https://www.phonetik.uni-muenchen.de/institut/veranstaltungen/SPS5/abstracts/03_abs.html> Prior; PCA-reduced articulatory vector, poorer than the acoustic vector.
8. <a id="ref-8"></a>Soquet, A., Saerens, M., Lecuit, V. “Complementary cues for speech recognition.” *Proceedings of the 14th International Congress of Phonetic Sciences (ICPhS 1999)*, 1999, 1645-1648. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS1999/papers/p14_1645.pdf> Prior; EPG contact indices, lip and jaw tracks and oral pressure, isolated CVCV words.
9. <a id="ref-9"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Multiview Representation Learning via Deep CCA for Silent Speech Recognition.” *Interspeech 2017*, 2017, 2769-2773. doi:[10.21437/Interspeech.2017-952](https://doi.org/10.21437/Interspeech.2017-952). Later; speaker-independent EMA recognition on seven speakers against MFCC on the same recordings (Table 2). [later] [wiki: isca-kim17g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_interspeech/article.md)
