# Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals

Sandhya Chengaiyan, Anandha Sree Retnapandian, Kavitha Anandan. Cognitive Neurodynamics 14(1):1-19, 2020 (first public October 2019). [doi:10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5)

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06): coherence, DTF, PDC and transfer entropy among four left frontal and temporal electrodes feed a recurrent network (RNN) and a deep belief network (DBN). M06 is standard: none of 11 prior imagined-speech EEG decoders feeds connectivity to a classifier (Appendix), but the step joins the group's own connectivity analyses [[2]](#ref-2) and DBN vowel classifier [[3]](#ref-3), and no run isolates it. Evaluation (M12) is behind the best comparable work [[4]](#ref-4): 9 of 11 priors refer accuracy to chance (Appendix); this paper gives no chance level for one-against-rest outputs. The strongest confound: each vowel is a fixed set of 10 words seen by training and testing subjects (Table 1), so vowel is not separated from word identity. The 80% for imagery is not evidence of a better decoder than the 62.76% later reported on held-out participants [[5]](#ref-5).

## Against the field, component by component

### M06 Decoder: connectivity features into RNN and DBN

**Usual approach:** Before 2019-04, 9 of 11 imagined-speech EEG decoders use hand-crafted features with a shallow classifier, none a deep network, none connectivity input (term search, unique studies, Appendix); Min et al., cited by the target, classify the same five vowels with segment statistics and an extreme learning machine [[6]](#ref-6). The target departs on both.

**State of the art:** On five imagined vowels with each participant held out of training, Sarmiento et al. (2021) [later] reach 62.76% (SD 6.45, 50 participants) [[5]](#ref-5); per participant, Cooney et al. (2020) [later] reach 30.00% against 20% chance [[7]](#ref-7). The target's 80% (imagery, DBN, three test subjects) is 17.24 points higher (inference), under conditions that are not like-for-like.

The authors write that vowel identification from imagined CVC words "using brain connectivity estimators and deep learning techniques have not been attempted so far" (Introduction). The pairing is new (Appendix), but each half is the group's: connectivity on speech imagery [[2]](#ref-2), [[8]](#ref-8) and vowels via "wavelet decomposition of EEG signals and Deep Belief Networks" [[3]](#ref-3) (Introduction). No band-power input, shallow classifier or single-estimator run isolates the new half. The DBN is described three ways (§ Deep Belief Network); the last, 6 inputs, hidden layers of 500, 500, 1000 and 2000 units and 2 outputs, has about 2.76 million weights (inference) for a training set given as 30 × 20 (600) per band and vowel (Table 2). Verdict: standard.

### M12 Evaluation: subject split, chance and the word confound

**Usual approach:** 9 of 11 prior decoders state or test chance (term search, mention count, Appendix): Deng et al. a binomial bound [[9]](#ref-9), Suppes et al. a 1/7 null [[10]](#ref-10), Nguyen et al. accuracy "in all cases significantly above chance level" (Abstract) [[4]](#ref-4).

**State of the art:** On five imagined vowels, Cooney et al. (2020) [later] use nested 4-fold cross-validation per participant and test 30.00% against 20% chance [[7]](#ref-7); Sarmiento et al. (2021) [later] hold out every participant in turn [[5]](#ref-5).

Training on three subjects and testing on three others is the paper's best design choice; among the 11 priors only Suppes et al. test on unseen subjects (Appendix). Four problems undercut it. The same paragraph calls one unrepeated split "leave one out cross validation" and an "unbiased validation". The RNN decides "either 'a' or not 'a'" and the DBN has "2 output units" (§ Deep Belief Network); if each binary test holds one vowel against four in equal numbers, always answering "not a" scores 80% (inference), the reported imagery accuracy. The split was "done for 10 CVC words per each vowel", so every test word was seen in training and the label equals word-group identity, with different consonants per group (Table 1). Fig. 18 reports speech in gamma and imagery in theta, while the text says gamma was higher "for both the protocols"; the band is chosen after testing. Yardstick: best comparable work [[4]](#ref-4). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued overt and imagined CVC words | Cued imagery | – | standard |
| M02 Training-only supervision | Vowel of the prompted word | Prompt labels | – | standard |
| M03 Training and adaptation | Three training subjects; RNN details unstated | Supervised training | – | not reported |
| M04 Use-time action | Imagined CVC word, offline | Cued imagery | – | standard |
| M05 Sensors | F3, F7, T3, T5 of 16 electrodes | Recorded montage | – | standard |
| M06 Processing and decoding | Coherence, DTF, PDC, transfer entropy into RNN and DBN | Features + shallow classifier, 9 of 11 prior (term search) | 5 imagined vowels, held-out participants: 62.76% [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None | No lexicon | – | standard |
| M08 Output | Vowel label | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Word identity defines the vowel | Prompt identity | – | standard |
| M12 Evaluation | 3 training, 3 test subjects; no chance, spread or held-out words | Chance stated or tested, 9 of 11 prior (term search, mention count) | 5 imagined vowels, nested CV, 30.00% vs 20% chance [[7]](#ref-7) [later] | behind |
| M13 Device and cost | Offline, six healthy adults | Offline | – | not applicable |

## Where the claims outrun the evidence

- The Abstract gives 72% (RNN) and 80% (DBN) overall; § Classification accuracy using DBN gives 75% and 82% for speech, 70% and 80% for imagery. 72% matches neither; the mean of 75% and 70% is 72.5% (inference).
- "proving that a vowel can be identified from any CVC word" (§ Classification accuracy using DBN) rests on 10 fixed words per vowel, none held out, one recording each (§ Experimental protocol).
- Table 3 to Table 5 report connectivity for one word ("Can"), with no statistics across words or subjects.
- Speech-protocol gamma relies on an EMG filter and manual artifact removal with no EMG channel (§ EEG acquisition); muscle activity is not excluded (inference).
- The authors call the work "preliminary" (§ Conclusion); the prosthesis control scheme there is untested.

## What the field needs next

- M12: hold out words: train on 7 words per vowel, test on 3 unseen ones, with a permutation null at the true class balance.
- M06: the same features with a linear classifier, and band power with the same networks, on identical folds.
- M12: leave-one-subject-out over all participants with several recordings per word and fold spread.

## Questions for the authors

- How do the one-against-rest outputs become the reported accuracies, and what is the negative class?
- Which band do the overall accuracies use, and was it chosen on test subjects?
- What do 30 and 20 in Table 2 count?
- Which subjects were tested, and was the split repeated?
- How were F3, F7, T3 and T5 chosen?

## Appendix: literature search

**M06 imagined-speech-eeg-word-classification** (published topic table, appended). Inclusion rule: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2019-04 (target first public 2019-10; [concurrent] 2019-04 to 2020-04); decoder stack classified as hand-crafted features with a shallow classifier, recurrent, convolutional or deep belief network, or other; connectivity input counted only when the estimator feeds the classifier. Reviews, overt-only, perception-only, MEG and intracranial studies excluded; versions once. Counts: slot-filled 7,345 unique studies; topic term search 167 unique studies; at target time 11 prior unique studies, 0 unclassified. Usual design: hand-crafted features with a shallow classifier, 9 of 11 (term search); deep networks 0; other 2. Connectivity term hits among the 11: 2 (Min 2016, a reference title; Yoshimura 2016, analysis after classification); connectivity as input: 0 of 11. Same-group priors beyond the 11: three connectivity analyses of speech imagery (2015 to 2016, [[2]](#ref-2), [[8]](#ref-8) and Sandhya et al. 2016) and one deep belief network vowel classifier [[3]](#ref-3). Cited by the target beyond the 11: DaSalla 2009, Idrees and Farooq 2016, Rojas and Ramos 2016, all with shallow classifiers per the target's Introduction. Date unresolved: 4, including the group's IJBET 2019 paper on connectivity in CVC words. [concurrent]: 9. Papers read (passages with the cited values): [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7). Known-item recall of the table: 1.0.

**M06 imagined-speech-eeg-connectivity-feature-decoder** (new topic). Inclusion rule: scalp-EEG imagined, covert or inner speech decoders that feed coherence, DTF, PDC, transfer entropy, Granger causality, phase locking or phase lag to the classifier, any date. Analysis-only connectivity, reviews, fMRI, MEG and intracranial studies excluded; versions once. Counts: slot-filled 7,345 unique studies; slot-record term search 21 unique studies; term search over all source texts (imagined-speech term, EEG term and connectivity term; reference lists removed): 196 unique studies, 182 of them beyond the slot-record term search; together 198 unique studies, each with a decision, 0 unclassified. First public before 2020-04 and scalp-EEG imagined-speech decoders: 3 prior (Min 2016, Yoshimura 2016, Sereshkeh 2018), 1 [concurrent] (Pawar 2020) and the target; connectivity as decoder input: the target only (0 of 3 prior, 0 of 1 [concurrent]). Usual design: no connectivity input, 3 of 3 prior (term search). Recall sample of 30 term-search hits: 2 with the design (the target; Einizade et al. 2022, [later]), 0 prior. Known-item recall: 1.0 (5 seeds).

**M12 imagined-speech-eeg-chance-reference** (published topic table, appended). Inclusion rule: same population and date cut as the M06 word-classification entry (11 prior studies before 2019-04). Design compared: accuracy referenced to chance (stated level, test or permutation null); also counted: a decoder scored on subjects held out of training. Term counts are upper bounds. Counts: slot-filled 6,960 unique studies; topic term search 167 unique studies; at target time 11 prior unique studies, 0 unclassified. Usual design: chance stated or tested, 9 of 11 (term search, mention count); no chance term 2. Held-out-subject term hits 4 of 11; decoder scored on unseen subjects 1 of 11 [[10]](#ref-10). Priors read that test or bound chance (passages): [[9]](#ref-9), [[10]](#ref-10), [[4]](#ref-4). Known-item recall of the table, computed for an earlier target: 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals.bib](identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals.bib).

1. <a id="ref-1"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Target. Published online 4 October 2019; issue February 2020. [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md)
2. <a id="ref-2"></a>Chengaiyan, S., Anandhan, K. “Analysis of Speech Imagery using Functional and Effective EEG based Brain Connectivity Parameters.” *International Journal of Cognitive Informatics and Natural Intelligence*, 2015, 9(4), 33-48. doi:[10.4018/IJCINI.2015100103](https://doi.org/10.4018/IJCINI.2015100103). Prior, same group; the target's reference Sandhya and Kavitha 2015; coherence, PDC, DTF and transfer entropy as analysis of speech imagery.
3. <a id="ref-3"></a>Sree, R. A., Kavitha, A. “Vowel classification from imagined speech using sub-band EEG frequencies and deep belief networks.” *2017 Fourth International Conference on Signal Processing, Communication and Networking (ICSCN)*, 2017, 1-4. doi:[10.1109/ICSCN.2017.8085710](https://doi.org/10.1109/ICSCN.2017.8085710). Prior, same group; cited by the target; deep belief network vowel classifier.
4. <a id="ref-4"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; imagined vowels and words, accuracy tested against chance; best comparable work for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
5. <a id="ref-5"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Later; five imagined vowels, intra- and inter-subject CNN; state of the art for M06. [later] [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
6. <a id="ref-6"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; cited by the target; five imagined vowels, segment statistics and ELM, 10-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
7. <a id="ref-7"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Later; five imagined vowels, per-participant nested cross-validation, test against chance; state of the art for M12. [later] [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md)
8. <a id="ref-8"></a>Sandhya, C., Srinidhi, G., Vaishali, R., Visali, M., Kavitha, A. “Analysis of speech imagery using brain connectivity estimators.” *2015 IEEE 14th International Conference on Cognitive Informatics and Cognitive Computing (ICCI*CC)*, 2015, 352-359. doi:[10.1109/ICCI-CC.2015.7259410](https://doi.org/10.1109/ICCI-CC.2015.7259410). Prior, same group; cited by the target (2015B).
9. <a id="ref-9"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
10. <a id="ref-10"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; internal-speech EEG, prototypes of one subject tested on another subject. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
