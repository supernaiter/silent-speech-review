# A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient

Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., An, X., Yin, E., Ming, D. · Frontiers in Neurorobotics 16:971446 · 2022 · [doi:10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446)

## Verdict

At publication the paper's 90.76% on 101 classes (low-voiced Mandarin phrases and a rest class, 28 subjects pooled, one shuffled 80/20 split) [[1]](#ref-1) sat below the best earlier large closed-set surface-EMG result, 92.64% on 110 silent words with LDA and tenfold cross-validation [[2]](#ref-2); the strongest later figure, 97.2% with per-user models [[3]](#ref-3), covers only 30 words. The decoder (M06) is standard: a CNN with one inception branch per channel is the same group's 2021 design [[4]](#ref-4), and its MFSC differs from the mel filter-bank sEMG features of 2009 [[5]](#ref-5) only by dropping the DCT (Appendix). The gain belongs to the feature: MFSC adds 6.4 to 8.4 points over MFCC in every network, PICNN 0.96 points over Inception on one split<!--calc-->. The cross-subject label is wrong: the pooled dataset is shuffled before the split (Sec. 4.3), so every test subject is also in training, and the fine-tuning on four new subjects (M03), standard since 2008 [[6]](#ref-6), gives accuracies only in Fig. 6. Nor is it silent speech: subjects speak in a low voice (Sec. 2.2).

## Against the field, component by component

### M06 Decoder: per-channel inception branches on MFSC

**Usual approach:** hand-crafted features with a classical or shallow classifier, in 26 of 39 earlier closed-set surface-EMG classifiers (Appendix), e.g. LDA [[2]](#ref-2) or a feature SVM [[7]](#ref-7); 5 of 39 use deep networks, two of them with one branch per channel [[8]](#ref-8), [[4]](#ref-4). The paper feeds MFSC maps of each channel to six parallel inception modules and a shared CNN (Sec. 3.1, Sec. 4.1).

**State of the art:** 97.2% on a 30-word vocabulary with per-subject models over three subjects [[3]](#ref-3) (2026, [later]); at a vocabulary near this one's size the reference point is still the earlier 92.64% on 110 silent words [[2]](#ref-2), 1.88 points above the target with nine more classes<!--calc-->.

The authors' own 2021 paper already proposed the parallel-inception CNN for facial sEMG [[4]](#ref-4), and Wang et al. encoded each channel's spectrogram separately [[8]](#ref-8). Mel-scale filter banks were applied to sEMG words in 2009 [[5]](#ref-5) and sEMG MFCCs with 15 filter banks in 2017 [[9]](#ref-9); MFSC is that pipeline without the DCT (Sec. 4.1). Table 2 shows where the gain comes from: replacing MFCC with MFSC lifts the CNN from 80.93% to 87.34%, Inception from 81.36% to 89.80% and PICNN from 82.67% to 90.76%, whereas PICNN adds 0.96 points over Inception on the same MFSC input. Even that comparison is confounded: MFCC keeps 12 coefficients plus two derivatives, MFSC all 36 filters (Sec. 4.1), so resolution and the DCT change together. Verdict standard: the design existed [[4]](#ref-4).

### M12 Evaluation: a pooled shuffle reported as cross-subject

**Usual approach:** test trials drawn from the training recordings, in 16 of 39 earlier closed-set classifiers (Appendix), e.g. tenfold cross-validation [[2]](#ref-2) or a random split of pooled subjects [[8]](#ref-8); one held out a session (Appendix). The paper follows it.

**State of the art:** per-subject models with stratified splitting and cross-validation, reported per subject and as 97.2 ± 1.3% over three subjects on 30 words [[3]](#ref-3) (2026, [later]).

The protocol undoes two named conclusions. Sec. 4.3 says the split tests "the cross-subject recognition ability of our model", but the 28 subjects' samples are shuffled together before the 80/20 split, so every test subject and session also contributes training samples; the 90.76% is a within-subject figure. The claim that PICNN is "more effective than previous and commonly used CNN architectures" (Sec. 6.2) rests on a 0.96-point lead, about 54 of roughly 5,600 test samples, from one split with no repeated runs or spread (Table 2)<!--calc-->. Verdict standard: the protocol is the field's usual one; the wording is not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 28 subjects x 10 sessions, 28,078 samples | Cued repetitions per word | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Pooled training; fine-tuning on 1-8 sessions of 4 new subjects | Held-out-speaker test, sometimes with adaptation | – | standard |
| M04 Use-time action | 100 Mandarin phrases uttered in a low voice, plus a rest class | Silent or voiced articulation | – | standard |
| M05 Sensors | 6 bipolar channels, face and neck | Several facial and neck channels | – | standard |
| M06 Processing and decoding | MFSC per channel, one inception branch per channel, CNN | Hand-crafted features and a classical classifier (26) | 97.2%, 30 words, per-user models, 3 subjects [[3]](#ref-3) (2026) | standard |
| M07 Lexicon and LM | None (closed 101-class decision) | Lexicon or LM | – | not applicable |
| M08 Output | Class label | Word or phrase label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | not applicable |
| M10 Correction | No correction step | Mostly absent | – | not applicable |
| M11 Reference construction | Cue labels; misspoken trials deleted | Cue labels | – | standard |
| M12 Evaluation | One shuffled 80/20 split of pooled samples | Test trials from the training recordings (16) | – | standard |
| M13 Device and cost | Offline; wet bipolar electrodes | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- The title claims silent speech, but subjects "utter the Chinese phrases in a low voice" (Sec. 2.2); unlike the earlier 110-word result [[2]](#ref-2), the 90.76% is on audible speech.
- "Steady performance" for new users (Abstract) rests on four subjects shown only in Fig. 6 (Sec. 5.3); the authors themselves note that results differed across subjects (Sec. 6.3).
- The abstract's "outperforms state-of-the-art" compares only the authors' own LDA, RF, SVM, CNN and Inception implementations (Sec. 4.2).
- The authors themselves blame "the curse of dimensionality for spectral features" for the weak classical results (Sec. 6.1); no classical baseline received a reduced spectral input (Sec. 4.2).

## What the field needs next

- M12: the 101-class task with held-out subjects and sessions, with spread over repeated splits.
- M06: MFCC with 36 coefficients against MFSC, and PICNN against Inception over repeated splits.
- M04: the same corpus mouthed without voicing, as Deng et al. recorded both modes [[5]](#ref-5).
- M03: zero-shot and fine-tuned accuracy for new subjects, against training from scratch.

## Questions for the authors

- What is the test accuracy per subject?
- What accuracy do the four new subjects reach before fine-tuning and after each number of fine-tuning sessions (Fig. 6)?
- Which data scored the window-length experiments (Sec. 4.1), and how much of the 80% was validation?
- Table 2 prints the PICNN cell for MFCC as "f82.67"; is 82.67% the intended value?

## Appendix: literature search

**Population (one setting for M06 and M12).** Surface-EMG closed-set classifiers of isolated words, phrases, syllables, vowels or commands (silent or voiced), first public before 2022-03 (target first public 2022-09-02; [concurrent] 2022-03 to 2023-03); continuous recognizers, EMG-to-speech synthesis, non-EMG sensors, non-decoders and reviews excluded; versions merged by title; same-group papers count separately. Members, 39 unique studies, each labelled per member: the 23 members of the earlier population of the topic table emg-command-classifier-family (cutoff 2020-01); the seven table members first public from 2020-01 to 2021-08, among them [[8]](#ref-8) and [[2]](#ref-2); and nine closed-set classifiers the target cites that have no source text in the collection, labelled from the target's own description (Zhou et al. 2009; Kubo et al. 2013; Lyu et al. 2014; Srisuwan et al. 2018; Khan and Jahan 2018; Jong and Phukpattaranont 2019; Rameau 2020; Zhang et al. 2020; [[4]](#ref-4)). Excluded from the target's references: continuous recognizers (Jou et al. 2006; Wand et al. 2014; Meltzner et al. 2017 and 2018), Meltzner et al. 2011 (task not resolved from the target), and magnetic, articulograph, ultrasound and optical systems.

- M06, topic emg-command-classifier-family. Inclusion rule: the population above; design compared is the classifier family and whether channels get separate branches. Keyword matches, main text: 95 unique studies (pattern match; not used for any count); slot-filled: 7345 unique studies. Features with a classical or shallow classifier 26 of 39; learned deep network 5 of 39, one branch per channel in 2 of the 5 ([[8]](#ref-8), [[4]](#ref-4)); not resolved 8. Mel filter-bank sEMG features found by a keyword search of all paper texts with an EMG term: [[5]](#ref-5), [[9]](#ref-9). Read: [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[9]](#ref-9), [[8]](#ref-8); state of the art: [[3]](#ref-3).
- M12, topic emg-command-evaluation-reporting. Inclusion rule: the population above; design compared is test separation. Keyword matches, main text: 95 unique studies (pattern match; not used for any count); slot-filled: 6960 unique studies. Test trials from the training recordings 16 of 39; held-out recording session 1 of 39; not resolved 22. Read: [[2]](#ref-2); state of the art: [[3]](#ref-3).
- M03, topic emg-cross-speaker-training-and-calibration. Inclusion rule: surface-EMG speech decoders that train on several speakers and test on a speaker held out of that pool, with or without target-speaker calibration. Keyword matches: 64 unique studies (pattern match); slot-filled: 1526 unique studies. Read: [[6]](#ref-6). Known-item recall for three seeds: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-novel-silent-speech-recognition-approach-based-on-parallel-inception-convolutional-neural-network.bib](a-novel-silent-speech-recognition-approach-based-on-parallel-inception-convolutional-neural-network.bib).

1. <a id="ref-1"></a>Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., et al. “A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient.” *Frontiers in Neurorobotics*, 2022, 16, 971446. doi:[10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446). Target. [wiki: doi-10.3389-fnbot.2022.971446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnbot.2022.971446/article.md) [wiki: pmc-9478652-picnn-semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9478652-picnn-semg/article.md)
2. <a id="ref-2"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). Prior; best earlier large closed set (110 silent words). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
3. <a id="ref-3"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). Later; per-user models, 30 words. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)
4. <a id="ref-4"></a>Wu, J., Zhao, T., Zhang, Y., Xie, L., Yan, Y., Yin, E. “Parallel-Inception CNN Approach for Facial sEMG based Silent Speech Recognition.” *2021 43rd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2021, 554-557. doi:[10.1109/EMBC46164.2021.9630373](https://doi.org/10.1109/EMBC46164.2021.9630373). Prior; same group, parallel inception CNN.
5. <a id="ref-5"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior; Mel-scale filter bank on sEMG. [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md) [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md)
6. <a id="ref-6"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2008*, 2008, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). Prior; speaker-adaptive training on all but the test speaker. [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
7. <a id="ref-7"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; 65 mouthed words. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
8. <a id="ref-8"></a>Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., et al. “Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities.” *Brain Sciences*, 2020, 10(7), 442. doi:[10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442). Prior; per-channel encoding, pooled random split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities) [wiki: doi-10.3390-brainsci10070442](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci10070442/article.md) [wiki: pmc-7407985-spectrogram-emg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7407985-spectrogram-emg/article.md)
9. <a id="ref-9"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). Prior; sEMG MFCC with 15 filterbanks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
