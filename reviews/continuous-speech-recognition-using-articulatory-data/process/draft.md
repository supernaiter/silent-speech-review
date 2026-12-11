# Continuous Speech Recognition Using Articulatory Data

Alan A. Wrench, Korin Richmond. ICSLP 2000 (6th International Conference on Spoken Language Processing), vol. 4, 145-148, 2000. [doi:10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772)

## Verdict

When it appeared, this was the first continuous-sentence phone recognizer to gain from directly measured articulation over an acoustic baseline on the same recordings, by about 2% in accuracy and about 6% in error [[1]](#ref-1); the two earlier gains, 85.8% to 94.8% [[2]](#ref-2) and 44.6% to 83% [[3]](#ref-3), were on isolated words, and today the same corpus shows a 25% relative cut, 30.0% to 22.5% phone error for speaker msak0 [[4]](#ref-4) [later]. The sensing component, EMA, electropalatography and laryngograph added to cepstra, is ahead as a first demonstration on continuous speech; the PCA fusion that carries it is standard and, as later work shows, the weak link. The main claim holds for two speakers, speaker-dependent. The size of the gain does not tell the field how much the articulators carry: on the evidence of later work without PCA, the articulatory-only system stalls at 55% because of the parameterisation, not the signal [[5]](#ref-5) [later]. The "state-of-the-art" label for the baseline is not supported, since its two decoding weights were tuned on the first test fold and its phone bigram saw every test sentence (Sec. 2.2).

## Against the field, component by component

### M05 Sensors: measured articulation added to acoustic input

**Usual approach:** Both earlier studies with measured articulation and an acoustic baseline append articulatory channels to cepstra and score isolated words: EMA coil positions on German VCV items [[2]](#ref-2) and EPG, lip, jaw and oral-pressure signals on 1536 CVCV words from one speaker [[3]](#ref-3). None of the 2 scores continuous sentences (Appendix). The paper moves to 460 read TIMIT sentences per speaker with phone-level scoring and adds the velum coil, full-palate EPG and laryngograph voicing to the channel set (Sec. 2.1, 3).

**State of the art:** Canevari et al. [[4]](#ref-4) [later] (2015) report 22.5% phone error with acoustic features plus measured EMA against 30.0% without, five folds on MOCHA msak0, a 25% relative cut; Canevari et al. [[6]](#ref-6) [later] (2013) give 32.2% to 23.7% on the same speaker, 26.4% relative. The paper's own reduction is about a quarter of that<!--calc-->.

Against prior work the step is the task, not the sensors: Zlokarnik and Soquet et al. both showed that measured articulation helps on small vocabularies of nonsense items, and the paper is the first to show a gain on coarticulated sentences against a recognizer tuned for acoustics alone (Appendix). Frankel et al. [[7]](#ref-7) [concurrent], from the same lab and corpus, show the same direction in phone classification with given segments, 65% for cepstra and 68% with real EMA added, so the result replicated within months. The gain repeats in both speakers (Sec. 4, Figs. 3-4). The verdict is ahead, by first demonstration; the closest prior capability is isolated-word recognition [[3]](#ref-3).

The gain is small because of how the channels are combined, not because the signal is weak. The paper merges 42 EMA dimensions, 4 EPG components and voicing energy by two rounds of PCA (Sec. 3.4, 4), which the authors themselves call "convenient but fairly crude" (Sec. 6.2). Uraga and Hain [[5]](#ref-5) [later] found that PCA on the same EMA data degraded recognition, and without it their articulatory-only triphone system on fsew0 reached 29.9% phone error against 30.0% for MFCCs (Table 3), where the paper's articulatory-only system reaches 55% accuracy. Molina et al. [[8]](#ref-8) [later] gained 53.1% to 61% on MOCHA from a weaker baseline, and Canevari et al. append raw trajectories, not PCA components. The fusion step (M06) is therefore standard for its time and well short of what later work drew from the same corpus.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MOCHA: 2 speakers, 460 TIMIT sentences each | Small single-speaker articulatory corpora | – | standard |
| M02 Training-only supervision | Phone labels from an automatic keyword dictionary | Phone or word labels | – | standard |
| M03 Training and adaptation | Speaker-dependent, five-fold sentence jackknife | Speaker-dependent training | – | standard |
| M04 Use-time action | Read speech, overt; MLP estimate from acoustics | Overt read speech | – | standard |
| M05 Sensors | EMA, EPG and laryngograph appended to MFCCs | Articulators appended to cepstra, isolated words (2) | 22.5% PER, msak0, acoustics + measured EMA [[4]](#ref-4) | ahead |
| M06 Processing and decoding | Two-stage PCA fusion; triphone HMM | Concatenation with HMM | – | standard |
| M07 Lexicon and LM | Phone bigram on all 460 sentences | Phone bigram | – | standard |
| M08 Output | Phone sequence | Phone or word text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic phonemic transcriptions | Dictionary-derived labels | – | standard |
| M12 Evaluation | Accuracy over all 460 sentences, 95% limits | One score per system | – | standard |
| M13 Device and cost | None | None | – | not applicable |

## Where the claims outrun the evidence

- "a state-of-the-art speaker-dependent continuous-speech ASR system" (Sec. 7): insertion penalty and bigram weight were optimised on the first jackknife test set (Sec. 2.2) and the phone bigram was trained on all 460 sentences, test sentences included (Sec. 2.2). Both arms share these settings, so the gain stands, but the absolute accuracies are optimistic and cannot be compared with later five-fold results [[5]](#ref-5).
- "about 2%" (Sec. 7; abstract) is not said to be absolute; read with "an error reduction of about 6%", it implies a baseline error near 33%<!--calc-->. The authors themselves place the gain at the size of moving from 2 to 6 Gaussian mixtures (Sec. 6).
- "shown to be significant" (Sec. 6) rests on 95% limits whose computation is not described, and for msak0 the limits are drawn only for the six-mixture case (Fig. 4 caption).

## What the field needs next

- M05: the same comparison speaker-independently, which the authors name as untested (Sec. 1) and which MOCHA was built to allow.
- M06: discriminant or learned fusion of the articulatory streams on the paper's jackknife folds, against PCA, to show how much of the later 25% relative cut [[4]](#ref-4) is fusion and how much is the recognizer.
- M04: estimated articulation that keeps the gain; the paper's MLP estimate gave none (Sec. 5), with no account of whether the estimator saw the test folds.

## Questions for the authors

- Is the 2% gain absolute or relative, and what are the exact baseline and combined accuracies per speaker?
- How were the 95% confidence limits in Figs. 3 and 4 computed?
- Was each PCA (articulatory, and acoustic plus articulatory) fitted on training folds only?
- Which data trained the MLP articulatory estimator, and was it kept apart from each recognition test fold?

## Appendix: literature search

Target first public 2000-10 (ICSLP 2000, Beijing). Prior: first public before 2000-04; [concurrent]: 2000-04 to 2001-04; [later]: after 2001-04. One population serves the topic.

- M05, topic measured-articulation-added-to-acoustic-recognition (new topic). Inclusion rule: recognizers of phones or words that take directly measured articulator signals at test (EMA, EPG, laryngograph or other flesh-point tracking), alone or appended to acoustic features, and report a score against an acoustic-only baseline on the same recordings; versions merged by real title; every work the target cites decided. Excluded: articulatory features estimated from acoustics (inversion, pseudo-articulatory features), articulation used only in training, silent-speech recognizers without an acoustic baseline, synthesis, phonetics, corpora and surveys.
- Counts: slot-filled 7,329 unique studies in the collection; keyword matches (MOCHA, articulograph, electropalatograph or laryngograph in the main text, 708 records; 221 of them with recognition-score wording), all 1997-2000 records on articulation, palatography or recognition, and the target reference list: 207 unique candidates after merging, every one decided. Included: 2 prior ([[2]](#ref-2), known through the target description; [[3]](#ref-3), read at the proceedings copy), 1 [concurrent] [[7]](#ref-7), 4 [later] ([[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[4]](#ref-4)), and the target; 199 excluded (among them Kirchhoff 1998, pseudo-articulatory features; Neiberg and colleagues 2009, articulation in training only)<!--calc-->.
- Usual design before the target (confirmed, unique studies): measured channels appended to acoustic features with an HMM recognizer, scored on isolated words, 2 of 2; continuous sentences 0 of 2. No record from 1997 to early 2000 in the collection is a recognizer with measured articulation.
- State of the art: 22.5% phone error, MOCHA msak0, acoustic features plus measured EMA, five folds [[4]](#ref-4); next 23.7% [[6]](#ref-6).
- Read: [[3]](#ref-3), [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[4]](#ref-4). Known-item recall: 1 of 1 recognizer with measured articulation that the target cites and that has a record in the collection (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [continuous-speech-recognition-using-articulatory-data.bib](continuous-speech-recognition-using-articulatory-data.bib).

1. <a id="ref-1"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Target. [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
2. <a id="ref-2"></a>Zlokarnik, I. “Adding articulatory features to acoustic features for automatic speech recognition.” *Journal of the Acoustical Society of America (129th ASA Meeting abstract 1aSC38)*, 1995, 97(5 Suppl.), 3246. doi:[10.1121/1.411699](https://doi.org/10.1121/1.411699). Prior; measured EMA appended to cepstra, isolated words, values as described by the target (Sec. 1).
3. <a id="ref-3"></a>Soquet, A., Saerens, M., Lecuit, V. “Complementary cues for speech recognition.” *Proceedings of the 14th International Congress of Phonetic Sciences (ICPhS 1999)*, 1999, 1645-1648. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS1999/papers/p14_1645.pdf> Prior; EPG, lip and jaw movement and oral pressure with cepstra, CVCV words, values as described by the target (Sec. 1).
4. <a id="ref-4"></a>Canevari, C., Badino, L., Fadiga, L. “A new Italian dataset of parallel acoustic and articulatory data.” *Interspeech 2015*, 2015, 2152-2156. doi:[10.21437/Interspeech.2015-485](https://doi.org/10.21437/Interspeech.2015-485). Later; best msak0 phone error rate with measured EMA added to acoustic features. [later] [wiki: isca-canevari15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-canevari15_interspeech/article.md)
5. <a id="ref-5"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Interspeech 2006 - ICSLP*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Later; MOCHA fsew0 phone recognition from EMA, EPG and EGG against MFCC. [later] [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
6. <a id="ref-6"></a>Canevari, C., Badino, L., Fadiga, L., Metta, G. “Relevance-weighted-reconstruction of articulatory features in deep-neural-network-based acoustic-to-articulatory mapping.” *Interspeech 2013*, 2013, 1297-1301. doi:[10.21437/Interspeech.2013-346](https://doi.org/10.21437/Interspeech.2013-346). Later; MOCHA msak0 DNN-HMM phone recognition with MFCC plus measured EMA. [later] [wiki: isca-canevari13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-canevari13_interspeech/article.md)
7. <a id="ref-7"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). Concurrent; same corpus, phone classification with real EMA and cepstra. [concurrent] [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
8. <a id="ref-8"></a>Molina, C., Lee, S., Narayanan, S., Becerra Yoma, N. “A study of the effectiveness of articulatory strokes for phonemic recognition.” *Interspeech 2011*, 2011, 2513-2516. doi:[10.21437/Interspeech.2011-643](https://doi.org/10.21437/Interspeech.2011-643). Later; MOCHA phoneme recognition with EMA-derived features appended to MFCC. [later] [wiki: isca-molina11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-molina11_interspeech/article.md)
