# Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities

Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., Li, G. · Brain Sciences 10(7):442 · 2020 · [doi:10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442)

## Verdict

At publication the paper's 90% test accuracy on ten classes (nine Chinese command words and a null class), from seven subjects pooled under a random 7:2:1 sample split [[1]](#ref-1), sat below the best earlier comparable surface-EMG result, 97.3% on ten non-audible English digits with seven channels within session over three speakers [[2]](#ref-2); today the same pooled shuffled protocol reaches 90.76% on 101 Chinese classes from 28 subjects [[3]](#ref-3), and per-user models reach 97.2% on 30 silent words [[4]](#ref-4). Training (M03) is ahead by design for muscle signals: none of 23 earlier closed-set sEMG classifiers uses features from a network pretrained on natural images (Appendix), but no decoder is trained without them, so the gain is untested. The decoder (M06) is standard: sEMG spectrograms fed to a deep network with a bidirectional recurrent layer date from 2017 [[5]](#ref-5). The strongest overreach is the conclusion that "synergic information" across channels drives recognition (Sec. 6): no comparison isolates information between channels.

## Against the field, component by component

### M03 Training: frozen image-pretrained Xception as feature extractor

**Usual approach:** all 23 earlier closed-set sEMG classifiers learn only from their own EMG (Appendix); the deep ones start from random weights [[5]](#ref-5), [[6]](#ref-6). The paper passes each channel's spectrogram through a frozen image-pretrained Xception and trains only the decoder (Abstract, Sec. 3.2).

**State of the art:** the best later result under the same pooled protocol, 90.76% on 101 classes [[3]](#ref-3) (2022, [later]), transfers between subjects of its own EMG network, not from images.

Across signals the idea was not new: a 2019 MEG phrase decoder reports transfer learning for CNN initialisation in its abstract [[7]](#ref-7), and its journal version used ImageNet-pretrained CNNs on scalograms [[8]](#ref-8) ([concurrent]); the verdict is ahead by design within sEMG speech. All three decoders use the same Xception features (Sec. 3.3); no network is trained from scratch and no channel-wise feature baseline is run. Xception gives 1,000 outputs per image (Sec. 3.2), the size of its image-class layer, so the decoders most likely see object-class scores rather than pooled image features<!--calc-->.

### M06 Decoder: spectrogram images and a bLSTM across channels

**Usual approach:** hand-crafted features with a classical or shallow classifier, 14 of 23 earlier closed-set sEMG classifiers (Appendix), e.g. a feature SVM [[9]](#ref-9) or an HMM on per-channel Fourier features [[2]](#ref-2); 3 of 23 used deep networks.

**State of the art:** 90.76% on 101 classes, 28 subjects, whole dataset shuffled before splitting [[3]](#ref-3) (2022, [later]); 97.2% on 30 silent words with per-user models over three subjects [[4]](#ref-4) (2026, [later]).

Spectral input is not the departure [[2]](#ref-2), [[5]](#ref-5); where the recurrence runs is. Xception reduces each channel image to one vector, so the bLSTM input is six channel vectors (Fig. 9) and the "bidirectional dependencies" it models (Sec. 3.3.3) run along the electrode numbering, not along time. The authors credit the bidirectional structure for the 0.90 against 0.87 and 0.85 (Sec. 5), but the three decoders also differ in optimizer and dropout (Table 2), so the ranking does not isolate bidirectionality. At ten classes the result is below the 97.3% of 2005 [[2]](#ref-2); Raugas et al. reached 95.13% on 65 mouthed words [[9]](#ref-9). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 69,296 valid samples, 7 subjects | Cued repetitions per word | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Frozen image-pretrained Xception features; decoders trained on 7 subjects pooled | Training on own EMG only (0) | – | ahead |
| M04 Use-time action | Ten classes (nine words and null), mimed or imagined | Silent articulation | – | not reported |
| M05 Sensors | 6 channels, face and neck, gel electrodes | Several facial and neck channels | – | standard |
| M06 Processing and decoding | Per-channel spectrogram images, Xception, bLSTM across 6 channel vectors | Hand-crafted features and a classical classifier (14) | 90.76%, 101 classes, 28 subjects pooled [[3]](#ref-3) (2022) | standard |
| M07 Lexicon and LM | None (closed 10-class decision) | Lexicon or LM | – | not applicable |
| M08 Output | Class label | Word label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | not applicable |
| M10 Correction | No correction step | Mostly absent | – | not applicable |
| M11 Reference construction | Cue labels; 'valid' samples kept | Cue labels | – | not reported |
| M12 Evaluation | One random 7:2:1 split of pooled samples | Test trials from the training recordings (10) | – | standard |
| M13 Device and cost | Offline; under 50 ms per prediction on a CPU | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- The abstract calls the spectrograms "channel-interactive" and Sec. 6 credits "synergic information hidden in multi-channel sEMG", yet Xception processes each channel separately (Sec. 3.2) and no single-channel or channel-shuffled control is reported.
- The abstract records "mimed speech"; Sec. 2.1 has subjects "imagine speaking" with "no articulator motion". Which one holds decides the comparable earlier work.
- The accuracies disagree within the paper: 0.85, 0.87 and 0.90 on the test set (Sec. 4.2) against about 0.92, 0.88 and 0.87 in Sec. 5, where the set is not named.
- The 90% comes from one random split of 69,296 samples pooled over seven subjects (Sec. 2.1, Sec. 4.1), which puts each subject's recordings in both training and test<!--calc-->, so it says nothing about a new user or session.
- The real-time claim rests on under 50 ms per prediction on a CPU (Sec. 5), with no online test. The authors themselves note that single-word accuracy is not yet high enough for practical use (Sec. 5).

## What the field needs next

- M03: train the same decoders from scratch on spectrograms and raw EMG, and compare class scores with pooled pretrained features.
- M06: a channel-permutation test for the bLSTM and a recurrence over time frames.
- M12: report per-subject accuracy under leave-one-subject-out and held-out-session tests.
- M04: monitor articulation (video or contact microphone) to separate mouthed from imagined trials.

## Questions for the authors

- Were the words mouthed or only imagined, and how was the absence of movement checked?
- How were the 69,296 samples cut, what made a sample valid, and how many come from each subject and session?
- Are the 1,000 Xception outputs per image the class scores or pooled features?
- The STFT is listed with window length 512 and FFT length 64 (Sec. 3.1); which is correct?
- Which accuracies are final (Sec. 4.2 or Sec. 5), and on which data was Fig. 10 measured?

## Appendix: literature search

**Population (one setting for M03, M06 and M12).** Surface-EMG closed-set classifiers of isolated words, phrases, syllables, vowels or commands (silent or voiced), first public before 2020-01 (target first public 2020-07; [concurrent] 2020-01 to 2021-01); continuous recognizers, EMG-to-speech synthesis, non-decoders and reviews excluded; versions merged by title. Members: the 14 members of the topic table emg-command-classifier-family first public before 2020-01; a CNN on suprahyoid EMG for silent vowels [[6]](#ref-6) and a 2016 Polish word classifier with a Bayes network and cross-validation [[10]](#ref-10); seven closed-set classifiers the target cites in Sec. 1 that have no source text in the collection (Sugie and Tsunoda 1985; Morse et al. 1986, 1989 and 1991; Chan et al. 2001; Jorgensen et al. 2003; Soon et al. 2017): 23 unique studies, each labelled per member (tier confirmed). Muscle signals only, because the input is a muscle signal; MEG decoders are named in the text.

- M06, topic emg-command-classifier-family. Inclusion rule: the population above; design compared is the classifier family. Keyword matches (pattern match, main text): 95 unique studies; slot-filled: 7345 unique studies; known-item recall of the keyword matches for five priors in the population: 0.0. Features with a classical or shallow classifier 14 of 23; learned deep network 3 of 23 (spectrogram with bidirectional recurrent layer [[5]](#ref-5); CNN on raw EMG [[6]](#ref-6); AlterEgo, CNN); not resolved 6. Read: [[2]](#ref-2), [[9]](#ref-9), [[5]](#ref-5), [[6]](#ref-6); state of the art: [[3]](#ref-3), [[4]](#ref-4).
- M03, topic image-pretrained-network-in-emg-speech-classifier. Inclusion rule: the population above; design compared is the training source of the features. Network pretrained on natural images 0 of 23; trained only on the study's own EMG 23 of 23. Keyword matches (pattern match, EMG): 238 unique studies; slot-filled: 1526 unique studies; known-item recall for three seeds: 1.0. Absence check: whole-collection full-text search for ImageNet, Xception, AlexNet, GoogLeNet or VGG with an EMG term in the main text; no other surface-EMG speech classifier first public before 2020-07. Deciding priors read: [[5]](#ref-5), [[6]](#ref-6).
- M12, topic emg-command-evaluation-reporting. Inclusion rule: the population above; design compared is test separation. Keyword matches (pattern match, main text): 95 unique studies; known-item recall for three priors: 0.0. Test trials from the training recordings 10 of 23; held-out recording session 1 of 23 [[2]](#ref-2); not resolved 12.

## References

Numbered by first citation. BibTeX in the same order and keys: [silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities.bib](silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities.bib).

1. <a id="ref-1"></a>Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., et al. “Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities.” *Brain Sciences*, 2020, 10(7), 442. doi:[10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442). Target. [wiki: doi-10.3390-brainsci10070442](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci10070442/article.md) [wiki: pmc-7407985-spectrogram-emg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7407985-spectrogram-emg/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; best earlier comparable result at ten classes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., et al. “A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient.” *Frontiers in Neurorobotics*, 2022, 16, 971446. doi:[10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446). Later; same pooled shuffled protocol, 101 classes. [later] [wiki: doi-10.3389-fnbot.2022.971446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnbot.2022.971446/article.md) [wiki: pmc-9478652-picnn-semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9478652-picnn-semg/article.md)
4. <a id="ref-4"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). Later; per-user models, 30 words. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)
5. <a id="ref-5"></a>Elmahdy, M. S., Morsy, A. A. “Subvocal Speech Recognition via Close-Talk Microphone and Surface Electromyogram Using Deep Learning.” *Proceedings of the 2017 Federated Conference on Computer Science and Information Systems (FedCSIS), ACSIS vol. 11*, 2017, 165-168. doi:[10.15439/2017F153](https://doi.org/10.15439/2017F153). Prior; deciding prior for M03 and M06. [wiki: doi-10.15439-2017f153](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.15439-2017f153/article.md)
6. <a id="ref-6"></a>Watanabe, T., Oyama, T., Fukumi, M. “Estimation of Tongue Motion and Vowels of Silent Speech Based on EMG from Suprahyoid Muscles using CNN.” *IEEJ Transactions on Electronics, Information and Systems*, 2018, 138(7), 828-837. doi:[10.1541/ieejeiss.138.828](https://doi.org/10.1541/ieejeiss.138.828). Prior; deciding prior for M03. [wiki: doi-10.1541-ieejeiss-138-828](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1541-ieejeiss-138-828/article.md)
7. <a id="ref-7"></a>Dash, D., Ferrari, P., Heitzman, D., Wang, J. “Decoding Speech from Single Trial MEG Signals Using Convolutional Neural Networks and Transfer Learning.” *41st Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2019, 5531-5535. doi:[10.1109/EMBC.2019.8857874](https://doi.org/10.1109/EMBC.2019.8857874). Prior, other signal (MEG).
8. <a id="ref-8"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Concurrent, other signal (MEG). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md)
9. <a id="ref-9"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; 65 mouthed words. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
10. <a id="ref-10"></a>Dobrucki, A. B., Pruchnicki, P., Plaskota, P., Staroniewicz, P., Brachmański, S., Walczyński, M. “Silent Speech Recognition by Surface Electromyography.” *New Trends and Developments in Metrology (InTech)*, 2016. doi:[10.5772/60467](https://doi.org/10.5772/60467). Prior; population member. [wiki: doi-10.5772-60467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-60467/article.md)
