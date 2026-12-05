# A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech

Kusuma Mohanchandra, Snehanshu Saha. Augmented Human Research, 1, article 3, 2016. [doi:10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z)

## Verdict

The paper changes the use-time action (M04), called subvocalized speech, and the decoder (M06), channel-covariance eigen-variances with a linear SVM [[1]](#ref-1); both are standard, as all 3 prior scalp-EEG covert-speech decoders cue covert production and use hand-crafted features with a shallow classifier (Appendix). Its claim to be first fails against its own Table 4, which lists silently spoken words [[2]](#ref-2) and five unspoken words [[3]](#ref-3). Evaluation (M12) is behind: all 3 priors reference chance and report each subject; the paper does neither and pools three subjects by an unstated rule (Table 3). The headline "80–92 %" (Conclusion) is one-against-rest accuracy per word, where always answering "not this word" scores 0.80; the implied five-class accuracy is 0.44 against a chance of 0.20 (inference). The speech output (M08) is a block in Fig. 1 with no synthesizer or listening result, and no EMG or microphone check separates subvocalization from muscle activity.

## Against the field, component by component

### M04 Use-time action: subvocalized speech with a rhythm cue

**Usual approach:** All 3 priors cue covert production of a shown or heard item (pattern match, Appendix): a displayed word said silently [[2]](#ref-2), a syllable imagined in a rhythm set by clicks [[4]](#ref-4), five unspoken words [[5]](#ref-5). The paper's definition (Introduction) is the same action renamed.

**State of the art:** Zhang et al. (2026) [later] cue five covert phrases, five utterances per trial, with a microphone showing no audible production in 57 participants [[6]](#ref-6).

"Nobody has reported about decoding a complete meaningful word" (Related Work) fails the Appendix count: 2 of 3 priors decode whole words, one subject at 91% on seven silently said words, chance 1/7 [[2]](#ref-2). Table 4 itself lists five unspoken words at 45.50% [[3]](#ref-3). The paper lacks the production check that [[2]](#ref-2) made with EMG. Verdict: standard.

### M06 Decoder: covariance eigen-variances and a linear SVM

**Usual approach:** All 3 priors use hand-crafted features with a shallow classifier (pattern match, Appendix): least squares on averaged waveforms [[2]](#ref-2), spectral features after covariance-based source separation [[4]](#ref-4), wavelets with SVM [[5]](#ref-5). Four eigen-variances per trial and a linear SVM stay inside this template.

**State of the art:** Zhang et al. (2026) [later] reach 27.26% ± 6.97% (SD) on five covert phrases with a linear SVM, leave-one-block-out, chance 20% [[6]](#ref-6); the top ledger value, 99.67% on four words (2022) [later], tests on part of each subject after training on all [[7]](#ref-7). The split separates them, not the classifier.

Table 2 gives Feature 1 means of 143.12 to 807.84 with SDs of 0.09 to 0.34 over 50 trials per word, which would separate the words, yet Table 3 recall is 0.20 to 0.60 (inference). Whether the projection was fit on training folds is not stated (Feature Selection). Verdict: standard.

### M08 Output: a word label, not speech

**Usual approach:** All 3 priors output a class label, none audio (pattern match, Appendix); Table 3 also scores labels, though the Abstract says the signals "drive a speech synthesizer".

**State of the art:** Xiong et al. (2025) [later] synthesize speech from imagined-speech EEG of 13 subjects, with listener intelligibility above 90% per word after alignment to reference speech [[8]](#ref-8).

No synthesizer or listening test is reported (Fig. 1). Verdict: standard.

### M12 Evaluation: chance, subjects and split

**Usual approach:** All 3 priors reference chance and report each subject (pattern match, Appendix): a test against 1/7 [[2]](#ref-2), a binomial bound [[4]](#ref-4), 20% for five words with per-subject 10-fold cross-validation [[5]](#ref-5). The paper offers only "better than chance level" from an ROC curve (Fig. 7).

**State of the art:** Zhang et al. (2026) [later] hold out blocks, permute labels (null 20.01%) and test held-out participants, who fall to 20.56% [[6]](#ref-6).

Eq. (19) makes Table 3 one-against-rest accuracy: on a balanced test set the trivial answer scores 0.80, above word 2 (0.76) and word 5 (0.60) (inference). Five-class accuracy is mean recall, 0.44 (inference), level with [[3]](#ref-3). Random folds pool two sessions; no session is held out, though the paper cites work on "temporal effects" (ref. 27). Rule for behind: 3 earlier ledger papers; best comparable work [[4]](#ref-4). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials; subject 1 BCI-trained | Cued trials | – | standard |
| M02 Training-only supervision | Prompt labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject or pooled training unstated | Per-subject training | – | not reported |
| M04 Use-time action | Word subvocalized five times to a beep rhythm; no check | Cued covert production, no check, of 3 prior (pattern match 2) | Microphone check, 57 participants [[6]](#ref-6) [later] | standard |
| M05 Sensors | 64-channel EEG, 0.5–40 Hz, blinks removed only | Scalp EEG | – | standard |
| M06 Processing and decoding | Covariance eigen-variances, linear one-vs-rest SVM | Hand-crafted features + shallow classifier, of 3 prior (pattern match 3) | Five phrases, 27.26%, block folds [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None (five words) | None | – | standard |
| M08 Output | Word label; synthesizer in Fig. 1 only | Class label | Listener intelligibility above 90% [[8]](#ref-8) [later] | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted word | Cue as reference | – | standard |
| M12 Evaluation | Random folds, subjects pooled, no chance level | Chance and per-subject results, of 3 prior (pattern match 3) | Permutation null 20.01%, held-out participants [[6]](#ref-6) [later] | behind |
| M13 Device and cost | Offline lab analysis | Offline | – | standard |

## Where the claims outrun the evidence

- The novelty claim (Abstract) is contradicted by Table 4 and [[2]](#ref-2) (Appendix).
- "80–92 %" (Conclusion) drops the 60% of Results and Table 3.
- Frontal activity read as speech production (Fig. 5) is subject 1 only; FPZ has the largest first-component coefficient, 0.6193 (Table 1); only blinks were removed (Preprocessing).
- "these channels alone is just sufficient" (Table 1) is not tested by classification.
- The synthesizer (Abstract; Fig. 1) is not built. The authors concede accuracy "needs improvement" (Conclusion).

## What the field needs next

- M12: per-subject five-class accuracy, permutation null, session-held-out folds [[6]](#ref-6).
- M04: EMG or microphone during subvocalization.
- M06: projection fit inside training folds.
- M08: a synthesizer scored by listeners [[8]](#ref-8).

## Questions for the authors

- How were the three subjects combined in Table 3?
- Was the projection fit per class, on all trials, or per training fold?
- What does "±" in Table 2 denote?
- Were words blocked within a session?

## Appendix: literature search

Setting for all topics: scalp-EEG decoders of imagined, covert, unspoken, internal or subvocalized speech into a closed set, the population of the published scalp-EEG imagined-speech tables, cut at the target date. Target first public 2016-10; prior before 2016-04, [concurrent] 2016-04 to 2017-04. Prior: 3 unique studies [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), each read for the designs below; [concurrent] 2 (Yoshimura et al. 2016-05, Min et al. 2016-12); nearest [later] arXiv 1705.07771; 0 unclassified. Named by citation in the target's reference list, with no ledger entry: DaSalla et al. 2009, D'Zmura et al. 2009, Brigham and Kumar 2010, and [[3]](#ref-3) (five unspoken words, Table 4). Same-group priors named by citation: Mohanchandra and Saha 2014 (channel selection), Mohanchandra, Saha and Lingaraju 2015 (book chapter on EEG speech BCIs), Mohanchandra et al. 2013 (EEG biometrics); none is described as a speech decoder in the target.

M04, noninvasive-text-production-action (published table, appended). Inclusion rule: scalp-EEG covert-speech decoders of the setting; design compared is the use-time action and cue, and any check of covert production. Published table population: slot-filled 5595, pattern match 1458 unique studies. Among the 3 prior (pattern match): cued covert production 3; whole words 2; rhythm cue 1; EMG during covert production 1; no check 2. Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5) (prior), [[6]](#ref-6) ([later]). Known-item recall of the published table 1.0.

M06, elm-classifier-imagined-speech-eeg (published table, appended). Inclusion rule: the same population; design compared is feature extraction, classifier family, trial averaging and output. Ledger population, all years: pattern match 167 unique studies. Among the 3 prior (pattern match): hand-crafted features with a shallow classifier 3; SVM 1; covariance-based decomposition 1; trial averaging 1; class-label output 3, synthesized audio 0. Read: the three priors, [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) ([later]). Known-item recall of the published table 0.4.

M12, imagined-speech-eeg-chance-reference (published table, appended). Inclusion rule: the same population; design compared is the chance reference, per-subject results, test partition and EMG during covert production. Ledger population, all years: pattern match 167 unique studies. Among the 3 prior (pattern match): chance referenced 3 (tested 2, stated 1); per-subject results 3; within-subject trial split 2; held-out session 0; held-out subject 0; EMG 1. Read: the three priors and [[6]](#ref-6). Known-item recall of the published table 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech.bib](a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech.bib).

1. <a id="ref-1"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1, 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). Target. [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
2. <a id="ref-2"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; silently said words, EMG recorded, chance 1/7 tested; cited by the target (ref. 13). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
3. <a id="ref-3"></a>Porbadnigk, A., Wester, M., Calliess, J., Schultz, T. “EEG-based speech recognition: impact of temporal effects.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009)*, 2009, 376–381. doi:[10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381). Prior; named by citation in the target (ref. 27, Table 4: five unspoken words).
4. <a id="ref-4"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; rhythm-cued imagined syllables, binomial chance bound; best comparable work for M12. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
5. <a id="ref-5"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; five unspoken words, 21 subjects, per-subject 10-fold cross-validation, chance 20% stated. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
6. <a id="ref-6"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). Later; state of the art for M04, M06 and M12: five covert phrases, microphone check, leave-one-block-out, permutation null, held-out participants. [later] [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md)
7. <a id="ref-7"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square (preprint)*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Later; four inner-speech words, training data from all subjects (M06). [later] [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
8. <a id="ref-8"></a>Xiong, W., Ma, L., Li, H. “Synthesizing intelligible utterances from EEG of imagined speech.” *Frontiers in Neuroscience*, 2025, 19, 1565848. doi:[10.3389/fnins.2025.1565848](https://doi.org/10.3389/fnins.2025.1565848). Later; speech synthesized from imagined-speech scalp EEG with a listening test (M08). [later] [wiki: doi-10.3389-fnins.2025.1565848](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2025.1565848/article.md)
