# Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals

Sandhya Chengaiyan, Anandha Sree Retnapandian, Kavitha Anandan. Cognitive Neurodynamics 14(1):1-19, 2020 (first public October 2019). [doi:10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued overt and imagined CVC words | Cued imagery |  | ● Standard (One recording per word per subject (Sec. Experimental protocol).) |
| M02 Teacher signal | Vowel of the prompted word | Prompt labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Three training subjects; RNN details unstated | Supervised training |  | ✕ Not reported (DBN described three ways (Sec. Deep Belief Network).) |
| M04 Use-time act | Imagined CVC word, offline | Cued imagery |  | ● Standard (Fixed 5-s frame; blinks mark task boundaries.) |
| M05 Sensing | F3, F7, T3, T5 of 14 electrodes | Recorded montage |  | ● Standard (Frontal and temporal choice motivated anatomically (Introduction); no full-montage run.) |
| M06 Decoding | Coherence, DTF, PDC, transfer entropy into RNN and DBN | Features + shallow classifier, 16 of 22 prior (term search) |  | ● Standard (No prior feeds coherence, DTF, PDC or transfer entropy (0 of 16 classified); covariance connectivity preceded it; no ablation.) |
| M07 Runtime aids | None | No lexicon |  | ● Standard (Closed set.) |
| M08 Output | Vowel label | Class label |  | ● Standard (Word recovery proposed, not tested.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Word identity defines the vowel | Prompt identity |  | ● Standard (Each vowel is a fixed set of 10 words (Table 1).) |
| M12 Evaluation | 3 training, 3 test subjects; no chance, spread or held-out words | Chance stated or tested, 9 of 12 prior with source text (term search, mention count) |  | ▼ Behind (Test words seen in training; band chosen on test accuracy; classes follow spelling.) |
| M13 Hardware & limits | Offline, six healthy adults | Offline |  | – Not applicable (Prosthesis use proposed only (Conclusion).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06): coherence, DTF, PDC and transfer entropy among four left frontal and temporal electrodes feed a recurrent network (RNN) and a deep belief network (DBN). M06 is standard: none of 16 classified prior decoders feeds these estimators to a classifier (Appendix), but covariance connectivity already fed an ELM [[2]](#ref-2) and deep networks [[3]](#ref-3), the step joins the group's connectivity analyses [[4]](#ref-4) and DBN vowel classifier [[5]](#ref-5), and no run isolates it. Evaluation (M12) is behind the best comparable work [[6]](#ref-6): 9 of 12 classified priors refer accuracy to chance (mention count, Appendix); this paper gives no chance level for one-against-rest outputs. The strongest confound: each class is a fixed set of 10 words seen by training and testing subjects (Table 1), so vowel is not separated from word identity.

## Against the field, component by component

### M06 Decoder: connectivity features into RNN and DBN

**Usual approach:** Before 2019-04, 16 of 22 imagined-speech EEG decoders use hand-crafted features with a shallow classifier and 2 a deep network, Saha and Fels [[3]](#ref-3) and the group's own [[5]](#ref-5) (term search, Appendix); Min et al., cited by the target, classify five isolated vowels with an extreme learning machine [[7]](#ref-7).

**State of the art:** On five isolated imagined vowels with each participant held out of training, Sarmiento et al. (2021) [later] reach 62.76% (SD 6.45, 50 participants), five-class against 20% chance [[8]](#ref-8). The target's 80% equals the one-against-rest majority rate<!--calc-->.

The authors write that vowel identification from imagined CVC words "using brain connectivity estimators and deep learning techniques have not been attempted so far" (Introduction). The estimator set is new (Appendix); connectivity-type input is not: covariance and cross-correlation features fed an ELM [[2]](#ref-2) and channel covariance fed CNN and LSTM networks [[3]](#ref-3). Each half is the group's: connectivity on speech imagery [[4]](#ref-4), [[9]](#ref-9) and a DBN on vowels [[5]](#ref-5) (Introduction). No band-power input, shallow classifier or single-estimator run isolates the estimators. The last of three DBN descriptions (§ Deep Belief Network), 6 inputs, hidden layers of 500, 500, 1000 and 2000 units and 2 outputs, has about 2.76 million weights<!--calc--> for a training set given as 30 × 20 (600) per band and vowel (Table 2). Verdict: standard.

### M12 Evaluation: subject split, chance and the word confound

**Usual approach:** 9 of 12 prior decoders with source text state or test chance; 10 without it are unclassified (term search, mention count, Appendix).

**State of the art:** On five imagined vowels, Cooney et al. (2020) [later] use nested 4-fold cross-validation per participant and test 30.00% against 20% chance [[10]](#ref-10).

Training on three subjects and testing on three others is the paper's best choice; among the 12 priors with source text only Suppes et al. test on unseen subjects [[11]](#ref-11) (Appendix). The paper calls this 3/3 split, with no repetition reported, "leave one out cross validation" and an "unbiased validation". The RNN decides "either 'a' or not 'a'" and the DBN has "2 output units" (§ Deep Belief Network); with one vowel against four in equal numbers, always answering "not a" scores 80%<!--calc-->, the DBN imagery result, and the RNN's 75% and 70% fall below it. The split was "done for 10 CVC words per each vowel", so every test word was seen in training; the words differ per group (Table 1), and the authors report that words sharing a consonant had similar coherence (§ EEG coherence analysis). The classes follow spelling: no 'u' word contains /u/ and "Her" sits under 'e' (Table 1)<!--calc-->. Per-vowel accuracy was compared across bands on the test subjects and the best band reported (§ Classification of vowels using RNN and DBN). The rule is met by Deng et al. [[12]](#ref-12), Suppes et al. [[11]](#ref-11) and Nguyen et al. [[6]](#ref-6), all read; best comparable work [[6]](#ref-6). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued overt and imagined CVC words | Cued imagery | – | standard |
| M02 Training-only supervision | Vowel of the prompted word | Prompt labels | – | standard |
| M03 Training and adaptation | Three training subjects; RNN details unstated | Supervised training | – | not reported |
| M04 Use-time action | Imagined CVC word, offline | Cued imagery | – | standard |
| M05 Sensors | F3, F7, T3, T5 of 14 electrodes | Recorded montage | – | standard |
| M06 Processing and decoding | Coherence, DTF, PDC, transfer entropy into RNN and DBN | Features + shallow classifier, 16 of 22 prior (term search) | 5 isolated vowels, held-out participants, five-class: 62.76% [[8]](#ref-8) [later] | standard |
| M07 Lexicon and LM | None | No lexicon | – | standard |
| M08 Output | Vowel label | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Word identity defines the vowel | Prompt identity | – | standard |
| M12 Evaluation | 3 training, 3 test subjects; no chance, spread or held-out words | Chance stated or tested, 9 of 12 prior with source text (term search, mention count) | 5 imagined vowels, nested CV, 30.00% vs 20% chance [[10]](#ref-10) [later] | behind |
| M13 Device and cost | Offline, six healthy adults | Offline | – | not applicable |

## Where the claims outrun the evidence

- The Abstract gives 72% (RNN) and 80% (DBN) overall; § Classification accuracy using DBN gives 75% and 82% for speech, 70% and 80% for imagery. 72% matches neither and 80% only imagery<!--calc-->.
- "proving that a vowel can be identified from any CVC word" (§ Classification accuracy using DBN) rests on 10 fixed words per vowel, none held out, one recording each (§ EEG acquisition).
- Table 3 to Table 5 report connectivity for one word ("Can"), with no statistics across words or subjects.
- Speech-protocol gamma relies on an EMG filter with no EMG channel (§ EEG acquisition); muscle activity is not excluded<!--calc-->.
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

**M06 imagined-speech-eeg-word-classification** (published topic table, appended). Inclusion rule: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2019-04 (target first public 2019-10; [concurrent] 2019-04 to 2020-04); decoder stack classified as hand-crafted features with a shallow classifier, deep network (recurrent, convolutional or deep belief), or other; spectral or directed connectivity input (coherence, DTF, PDC, transfer entropy) counted only when it feeds the classifier, covariance or cross-correlation connectivity recorded separately. Reviews, overt-only, perception-only, MEG and intracranial studies excluded; versions once; distinct papers of one group counted separately. Counts: slot-filled 7,345 unique studies; topic term search 167 unique studies. At target time 22 prior unique studies: 12 with source text (the published study list dated before 2019-04, Saha and Fels dated by AAAI-19, January 2019) and 10 without (DaSalla 2009, Brigham and Kumar 2010, Chi 2011, Wang 2013, Torres-Garcia 2016, Pawar and Dhage 2017, Qureshi 2018, the same group's [[5]](#ref-5), Idrees and Farooq 2016 and Rojas and Ramos 2016; designs as described in the target's Introduction and earlier published entries). Usual design: hand-crafted features with a shallow classifier, 16 of 22 (term search); deep network 2 ([[3]](#ref-3), [[5]](#ref-5)); other 2; unclassified 2. Spectral or directed estimators as input: 0 of 16 with known features, 6 unclassified; covariance or cross-correlation connectivity as input: 2 ([[2]](#ref-2), [[3]](#ref-3)); boundary case: covariance descriptors in [[6]](#ref-6). Same-group connectivity analyses before the target: [[4]](#ref-4), [[9]](#ref-9) and Sandhya et al. 2016. Date unresolved: 4, including the group's IJBET 2019 paper on connectivity in CVC words. [concurrent]: 8, including two Saha et al. 2019-04 papers with channel cross-covariance input. Papers read (passages with the cited values): [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8), [[10]](#ref-10). Known-item recall of the table: 1.0.

**M06 imagined-speech-eeg-connectivity-feature-decoder** (new topic). Inclusion rule: scalp-EEG imagined, covert or inner speech decoders that feed coherence, DTF, PDC, transfer entropy, Granger causality, phase locking or phase lag to the classifier, any date; covariance and cross-correlation connectivity fall beyond the term list. Analysis-only connectivity, reviews, fMRI, MEG and intracranial studies excluded; versions once. Counts: slot-filled 7,345 unique studies; slot-record term search 21 unique studies; term search over all source texts (imagined-speech, EEG and connectivity terms; reference lists removed): 196 unique studies, 182 beyond the slot-record term search; together 198, each with a decision, 0 unclassified. Among the term-search hits, decoders first public before 2020-04: 3 prior (Min 2016, Yoshimura 2016, Sereshkeh 2018), 1 [concurrent] (Pawar 2020) and the target; listed estimators as decoder input: the target only. Recall sample of 30 hits: 2 with the design (the target; Einizade et al. 2022, [later]), 0 prior. Known-item recall: 1.0 (5 seeds).

**M12 imagined-speech-eeg-chance-reference** (published topic table, appended). Inclusion rule: same population and date cut as the M06 word-classification entry (22 prior studies before 2019-04, 12 with source text). Design compared: accuracy referenced to chance (stated level, test or permutation null); also counted: a decoder scored on subjects held out of training. Term counts are upper bounds. Counts: slot-filled 6,960 unique studies; topic term search 167 unique studies. Usual design: chance stated or tested, 9 of 12 with source text (term search, mention count); no chance term 3; unclassified 10. Held-out-subject term hits 4 of 12; decoder scored on unseen subjects 1 of 12 [[11]](#ref-11); unclassified 10. Priors read that test or bound chance (passages): [[12]](#ref-12), [[11]](#ref-11), [[6]](#ref-6). Known-item recall of the table, computed for an earlier target: 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Target. Published online 4 October 2019; issue February 2020. [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md)
2. <a id="ref-2"></a>Qureshi, M. N. I., Min, B., Park, H., Cho, D., Choi, W., Lee, B. “Multiclass Classification of Word Imagination Speech With Hybrid Connectivity Features.” *IEEE Transactions on Biomedical Engineering*, 2018, 65(10), 2168-2177. doi:[10.1109/TBME.2017.2786251](https://doi.org/10.1109/TBME.2017.2786251). Prior; covariance-based connectivity and maximum cross-correlation features into an ELM, five imagined words.
3. <a id="ref-3"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33(01), 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; AAAI-19 (January 2019); channel covariance matrix into CNN and LSTM networks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
4. <a id="ref-4"></a>Chengaiyan, S., Anandhan, K. “Analysis of Speech Imagery using Functional and Effective EEG based Brain Connectivity Parameters.” *International Journal of Cognitive Informatics and Natural Intelligence*, 2015, 9(4), 33-48. doi:[10.4018/IJCINI.2015100103](https://doi.org/10.4018/IJCINI.2015100103). Prior, same group; the target's reference Sandhya and Kavitha 2015; coherence, PDC, DTF and transfer entropy as analysis of speech imagery.
5. <a id="ref-5"></a>Sree, R. A., Kavitha, A. “Vowel classification from imagined speech using sub-band EEG frequencies and deep belief networks.” *2017 Fourth International Conference on Signal Processing, Communication and Networking (ICSCN)*, 2017, 1-4. doi:[10.1109/ICSCN.2017.8085710](https://doi.org/10.1109/ICSCN.2017.8085710). Prior, same group; cited by the target; deep belief network vowel classifier.
6. <a id="ref-6"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; imagined vowels and words, accuracy tested against chance; best comparable work for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
7. <a id="ref-7"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; cited by the target; five imagined vowels, segment statistics and ELM, 10-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
8. <a id="ref-8"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Later; five imagined vowels, intra- and inter-subject CNN; state of the art for M06. [later] [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
9. <a id="ref-9"></a>Sandhya, C., Srinidhi, G., Vaishali, R., Visali, M., Kavitha, A. “Analysis of speech imagery using brain connectivity estimators.” *2015 IEEE 14th International Conference on Cognitive Informatics and Cognitive Computing (ICCI*CC)*, 2015, 352-359. doi:[10.1109/ICCI-CC.2015.7259410](https://doi.org/10.1109/ICCI-CC.2015.7259410). Prior, same group; cited by the target (2015B).
10. <a id="ref-10"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Later; five imagined vowels, per-participant nested cross-validation, test against chance; state of the art for M12. [later] [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md)
11. <a id="ref-11"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; internal-speech EEG, prototypes of one subject tested on another subject. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
12. <a id="ref-12"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv`](../../components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv): M06 topic "imagined-speech-eeg-connectivity-feature-decoder", every candidate paper with its decision (7345 slot-filled, 21 pattern match, usual design in 3, 1 read in full)
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/) (2020). No shared benchmark: 88.1% on 36 smart-home objects after seven flash sequences on a phone. Imagined speech at each flash is new; a meaningless 'Ah' did not do significantly worse than the name.
- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Brain2Word: Decoding Brain Activity for Language Generation](../brain2word-decoding-brain-activity-for-language-generation/) (2020). First 180-word fMRI word classifier for unseen subjects (5.22% Top-1, not reproduced: the authors later report 2.62%) and first fMRI decoder to steer GPT-2; no wrong-anchor control.
- [Classification of Imagined Speech Using Siamese Neural Network](../classification-of-imagined-speech-using-siamese-neural-network/) (2020). Level with, not above, the best earlier six-word result on its dataset (31.4% vs a reported 33.6%); the earliest Siamese imagined-speech EEG decoder, with margins over near-chance in-house baselines.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
