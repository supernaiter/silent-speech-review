# Development of Novel Lip-Reading Recognition Algorithm

Bor-Shing Lin, Yu-Hsien Yao, Ching-Feng Liu, Ching-Feng Lien, Bor-Shyh Lin. IEEE Access 5, 794-801, 2017. [doi:10.1109/ACCESS.2017.2649838](https://doi.org/10.1109/ACCESS.2017.2649838)

## Verdict

The paper has no shared measure: on its own recordings of ten participants it reports 80.70% frame accuracy over five vowels plus silence across three backgrounds and 67.78% across four appearance and pose conditions [[1]](#ref-1), against earlier per-utterance results of 94% and 80% for two speaker-dependent Japanese speakers [[2]](#ref-2) and 75% for five Korean vowels [[3]](#ref-3); a [later] system now reaches 91.2% frame accuracy on five Japanese vowels plus closed lip with per-participant training [[4]](#ref-4). The one changed component, the vowel classifier (M06), is standard: 7 of the 10 earlier machine vowel classifiers used geometric lip measurements (Appendix), and the closest prior already took one frame at maximum opening relative to the closed-mouth state [[3]](#ref-3), uncited by the paper. The claim to work without pretraining is unsupported, because every frame is matched to vowel feature vectors whose source and size the paper does not give (§II.A). Its statement that earlier lip methods could not recognize vowels (§I, §V) ignores the ten earlier vowel classifiers in the Appendix. The frame counts of Table 1 and Table 2 contradict each other.

## Against the field, component by component

### M06 Processing and decoding: single-frame geometric vowel classifier

**Usual approach:** of the 10 earlier machine vowel classifiers in the collection (Appendix), 7 used geometric lip measurements [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), and all 10 trained their classifier on labelled vowels. The paper keeps the geometric front end, scales five one-frame parameters by closed-mouth images, and replaces a trained classifier by Pearson correlation with fixed vowel vectors, output only above 0.5 (§II.A).

**State of the art:** the [later] KUCHIMOJI system (2026) classifies five Japanese vowels and closed lip per frame at 91.2% over ten participants, trained and tested per participant on separate recording sets [[4]](#ref-4). That is 10.5 points above the paper's pooled 80.70%<!--calc-->, but one system trains per participant and the other reports no per-user training, so the gap does not rank the classifiers.

Suh et al. took eight lip ratios "from a snapshot image ... compared with its closing state" for five Korean vowels from ten subjects and reached 75% visual-only [[3]](#ref-3): a single-frame, closed-mouth-referenced geometric vowel classifier thirteen years earlier<!--calc-->. Height, width and area go back to Petajan's 1984 thesis, which the paper credits (§IV); contour-point count and width/height ratio are its additions. Werda et al. matched templates built in a training stage, 72.73% on French vowels from several speakers [[6]](#ref-6). The remaining departure, correlation with fixed vectors and no stated training, earns no credit while the source of those vectors is unstated (§II.A).

Verdict: standard; a geometric vowel matcher of a kind used since 1990 [[2]](#ref-2), with its distinguishing step undocumented.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Five vowels spoken by ten participants; laryngectomy patients not reported | Speech of recorded healthy speakers | – | standard |
| M02 Training-only supervision | Per-frame vowel or silence labels from visual inspection | Labels from the prompted vowel | – | standard |
| M03 Training and adaptation | No per-user training reported; vowel vectors of unstated source | Classifier trained on labelled vowels | – | not reported |
| M04 Use-time action | Five vowel classes (a, i, u, e, o) and silence, decided frame by frame | Small closed vowel set, one decision per utterance | – | standard |
| M05 Sensors | Webcam, 30 fps; three backgrounds, makeup, moustache, 30 and 60 degree views | Frontal camera under controlled lighting | – | standard |
| M06 Processing and decoding | Five one-frame geometric lip parameters scaled by closed-mouth images; Pearson correlation with fixed vowel vectors, output above 0.5 | Geometric lip measurements with a trained classifier (7) | 91.2% frame accuracy, five Japanese vowels and closed lip, per-participant training (2026) [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None (closed-set frame classification) | None for vowel classification | – | not applicable |
| M08 Output | One of five vowels or silence per frame | Vowel class per utterance | – | standard |
| M09 Confirmation | None (offline evaluation) | None | – | not applicable |
| M10 Correction | None (offline evaluation) | None | – | not applicable |
| M11 Reference construction | Frames labelled by visual inspection | Prompted vowel as reference | – | standard |
| M12 Evaluation | Ten participants, seven conditions; pooled frame TPR, PPV, ACC; no per-participant results or chance | Per-speaker or pooled accuracy per utterance | – | standard |
| M13 Device and cost | Laptop with a 2.94 GHz CPU; 0.5 s initialization, 0.27 s tracking | Offline; timing rarely reported | – | standard |

## Where the claims outrun the evidence

- **The frame counts do not reconcile.** Table 2's 584 true negatives and 444 false negatives make 1028 frames output as silence, against 788 in Table 1, and Table 1's 824 silence frames exceed the 584 true negatives plus 156 false positives Table 2 allows<!--calc-->.
- **TPR does not score vowel identity.** A vowel output as another vowel is only a false positive, and a false negative is a vowel output as silence (§II.C), so the 81.26% TPR measures vowel-versus-silence detection. No chance level is given; always answering "e" scores 28.7% of Table 1's frames<!--calc-->.
- **"Over 80% under varying background" (§IV) holds only pooled.** The two dynamic backgrounds score 79.24% and 79.73% ACC (Table 2).
- **Individual differences remain.** The moustache condition falls to 50.11% and the 60-degree view to 61.11% ACC (Table 3), as the authors themselves note (§IV), against the abstract's claim of reduced influence.
- **"Each English vowel" (§V) overstates the vocabulary:** five labels, a, i, u, e and o (Table 1).
- **The motivating users are absent:** the work targets laryngectomy patients (Abstract), yet no patient is reported (§II.C).

## What the field needs next

- M03: build the vowel vectors from speakers outside the test set and report it; the no-pretraining claim needs exactly this test.
- M12: report a six-class confusion matrix, per-participant results and chance beside a per-user trained classifier on the same frames [[4]](#ref-4).
- M01: test laryngectomy patients' silent articulation.

## Questions for the authors

- How were the five vowel feature vectors obtained: from which speakers, how many utterances, and were test participants among them?
- How do the counts of Table 1 and Table 2 reconcile?
- Is the 0.27 s tracking time per frame (§V), and what output rate results against the 30 fps capture?
- Who labelled the frames, and how were transitions assigned?

## Appendix: literature search

**M06 lip-landmark-geometric-stream.** Inclusion rule: machine recognizers that classify vowels from lip or mouth images (vowel-only tasks, or vowel classes reported within phoneme or syllable classification), visual-only or with a visual-only result, first public before 2016-07, dated against the target's online date 2017-01; candidates were every camera-based lip-reading study of the collection up to 2017 whose main text names vowels at least three times, every camera study whose record names vowels, and every decoder the target cites; versions merged by real title; perception, neuroscience, synthesis and articulatory-analysis studies and recognizers of words, sentences, digits or CV syllables with no vowel result excluded.

- Topic table counts (unique studies): 7345 slot-filled; 1116 keyword matches on a lip-reading, VSR or AVSR record.
- Candidates: 254 besides the target; 10 included (all prior), 3 merged as versions, 34 recognizers without a vowel task excluded (3 of them [concurrent]), 196 studies with no machine vowel recognizer excluded, 11 later excluded. Window: prior before 2016-07; [concurrent] 2016-07 to 2017-07.
- Decoders cited by the target and not in the collection: 19, all excluded (tracking, segmentation, biometrics, digits, words or keywords). One prior English-vowel lip-shape study outside the collection (Han, Park and Lee, BigComp 2016) is counted as included but unclassified.
- Design labels (10 prior, confirmed): geometric front end 7, appearance 3; trained classifier 10; closed-mouth reference normalisation 1 [[3]](#ref-3); single frame or instant decision 4.
- Usual design: geometric lip measurements with a trained classifier, 7 of 10; examples [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).
- Papers read: the target [[1]](#ref-1); priors [[2]](#ref-2) (Sec. II, Table 4), [[3]](#ref-3) (Sec. 2, 3.2), [[5]](#ref-5) (Sec. 2.3, 3), [[6]](#ref-6) (Abstract, Sec. 4.2.2), [[7]](#ref-7) (Abstract, Sec. 4.1); [later] state of the art [[4]](#ref-4) (Sec. 5.1).
- State of the art: 91.2% frame accuracy, five Japanese vowels and closed lip, ten participants, participant-dependent [[4]](#ref-4).
- Known-item recall: 4 of 4 vowel classifiers named in earlier entries of the topic table, recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [development-of-novel-lip-reading-recognition-algorithm.bib](development-of-novel-lip-reading-recognition-algorithm.bib).

1. <a id="ref-1"></a>Lin, B., Yao, Y., Liu, C., Lien, C., Lin, B. “Development of Novel Lip-Reading Recognition Algorithm.” *IEEE Access*, 2017, 5, 794-801. doi:[10.1109/ACCESS.2017.2649838](https://doi.org/10.1109/ACCESS.2017.2649838). Target; published online 9 January 2017. [wiki: doi-10.1109-access.2017.2649838](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2017.2649838/article.md)
2. <a id="ref-2"></a>Watanabe, T., Kohda, M. “Lip-reading of Japanese vowels using neural networks.” *First International Conference on Spoken Language Processing (ICSLP 1990)*, 1990, 1373-1376. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). Prior; five Japanese vowels, two speakers, lip width, height and lip-to-jaw distance, speaker-dependent neural network. [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
3. <a id="ref-3"></a>Suh, J., Lee, K., Hong, K., Lee, Y. “Correcting Korean Vowel Speech Recognition Errors with Limited Lip Features.” *Interspeech 2004 (ICSLP)*, 2004, 2529-2532. doi:[10.21437/Interspeech.2004-434](https://doi.org/10.21437/Interspeech.2004-434). Prior; lip ratios from one snapshot at maximum opening relative to the closing state; five Korean vowels, ten subjects. [wiki: isca-hong04_koreanvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hong04_koreanvowel/article.md)
4. <a id="ref-4"></a>Takeuchi, D., Zhang, H., Itoh, K., Saitoh, T. “KUCHIMOJI: A Japanese Vowel-Based Character Entry System Using Mouth Shape Recognition for Assistive Communication.” *Electronics*, 2026, 15(12), 2677. doi:[10.3390/electronics15122677](https://doi.org/10.3390/electronics15122677). Later; frame-level six-class mouth-shape recognition (five Japanese vowels and closed lip), ten participants. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/kuchimoji-a-japanese-vowel-based-character-entry-system-using-mouth-shape-recognition-for-assistive) [wiki: doi-10.3390-electronics15122677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-electronics15122677/article.md)
5. <a id="ref-5"></a>Czap, L. “Lip representation by image ellipse.” *Sixth International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). Prior; ellipse moments of the lips, neural network, nine Hungarian vowels, one speaker. [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
6. <a id="ref-6"></a>Werda, S., Mahdi, W., Ben Hamadou, A. “Lip Localization and Viseme Classification for Visual Speech Recognition.” *International Journal of Computing & Information Sciences*, 2007, 5(1), 62-75. arXiv:[1301.4558](https://arxiv.org/abs/1301.4558). Prior; lip-point distances and inner-mouth darkness, templates built in a training stage, French vowels in /ba/, /bi/, /bou/. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-localization-and-viseme-classification-for-visual-speech-recognition-alife) [wiki: arxiv-1301.4558](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1301.4558/article.md)
7. <a id="ref-7"></a>Aboutabit, N., Beautemps, D., Mathieu, O., Besacier, L. “Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context.” *Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-694](https://doi.org/10.21437/Interspeech.2008-694). Prior; lip width, aperture and area at the vowel target, Gaussian classifier per Cued Speech hand position, one cuer. [wiki: isca-aboutabit08_cuedvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedvowel/article.md) [wiki: isca-aboutabit08_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedspeech/article.md)
