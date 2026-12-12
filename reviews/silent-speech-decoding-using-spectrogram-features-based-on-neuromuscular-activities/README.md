# Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities

Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., Li, G. · Brain Sciences 10(7):442 · 2020 · [doi:10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 69,296 valid samples, 7 subjects | Cued repetitions per word |  | ● Standard (Per-subject counts not given.) |
| M02 Teacher signal | Word labels only | Class labels |  | ● Standard (No audio or text target.) |
| M03 Train / calibrate | Frozen image-pretrained Xception features; decoders trained on 7 subjects pooled | Training on own EMG only | 0 of 23 | ▲ Ahead (0 of 23 earlier speech sEMG classifiers; same pipeline for sEMG actions [@demir2019semg]; no from-scratch control.) |
| M04 Use-time act | Ten classes (nine words and null), mimed or imagined | Silent articulation |  | ✕ Not reported (Abstract says mimed; Sec. 2.1 says no articulator motion.) |
| M05 Sensing | 6 channels, face and neck, gel electrodes | Several facial and neck channels |  | ● Standard (Authors plan channel optimisation.) |
| M06 Decoding | Per-channel spectrogram images, Xception, bLSTM across 6 channel vectors | Hand-crafted features and a classical classifier | 14 of 23 | ● Standard (Spectrograms of microphone plus sEMG with a bidirectional recurrent network since 2017 [@elmahdy2017subvocal].) |
| M07 Runtime aids | None (closed 10-class decision) | Lexicon or LM |  | – Not applicable (Isolated words.) |
| M08 Output | Class label | Word label |  | ● Standard (Text or speech output named as future forms.) |
| M09 Confirmation | No confirmation step | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | No correction step | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels; 'valid' samples kept | Cue labels |  | ✕ Not reported (Validity criterion not stated.) |
| M12 Evaluation | One random 7:2:1 split of pooled samples | Test trials from the training recordings | 10 of 23 | ● Standard (Sec. 5 values differ from the Sec. 4.2 test values.) |
| M13 Hardware & limits | Offline; under 50 ms per prediction on a CPU | Offline evaluation |  | ● Standard (No online test.) |

</details>

## Verdict

At publication the paper's 90% test accuracy on ten classes (nine Chinese command words and a null class), from seven subjects pooled under a random 7:2:1 sample split [[1]](#ref-1), sat below the best earlier comparable surface-EMG result if the words were mouthed, as the abstract says: 97.3% on ten non-audibly articulated English digits with seven channels, within session, per-speaker models over three speakers [[2]](#ref-2); today per-user models reach 97.2% on 30 silent words [[3]](#ref-3). Training (M03) is ahead by design among speech sEMG classifiers: none of 23 earlier closed-set ones uses features from a network pretrained on natural images (Appendix), but the pipeline itself was used for sEMG action classification in 2019 [[4]](#ref-4), and no decoder is trained without it, so the gain is untested. The decoder (M06) is standard: spectrograms of microphone plus sEMG fed to a convolutional and bidirectional recurrent network date from 2017 [[5]](#ref-5). The strongest overreach is the "synergic information" conclusion (Sec. 6), which no comparison isolates.

## Against the field, component by component

### M03 Training: frozen image-pretrained Xception as feature extractor

**Usual approach:** all 23 earlier closed-set sEMG classifiers learn only from their own EMG (Appendix), deep ones from random weights [[5]](#ref-5), [[6]](#ref-6); here a frozen image-pretrained Xception encodes each channel's spectrogram (Sec. 3.2).

**State of the art:** no later speech sEMG result isolates image pretraining; the later 90.76% on 101 low-voice phrase classes [[7]](#ref-7) (2022, [later]) transfers its own EMG network between subjects.

The design itself was not new: Demir et al. fed STFT time-frequency images of sEMG to ImageNet-pretrained AlexNet and VGG16 for features and classified physical actions with an SVM [[4]](#ref-4), and a MEG phrase decoder used ImageNet-pretrained CNNs on scalograms [[8]](#ref-8) ([concurrent]). The verdict is ahead by design as the first use for speech sEMG. Neither the same group's [concurrent] random-forest paper [[9]](#ref-9) nor its [later] spectrogram Bi-LSTM paper [[10]](#ref-10) isolates the pretrained features. All three decoders use the same Xception features (Sec. 3.3); no network is trained from scratch and no channel-wise feature baseline is run. The 1,000 outputs per image (Sec. 3.2) match Xception's image-class layer, so the decoders most likely see object-class scores (an inference).

### M06 Decoder: spectrogram images and a bLSTM across channels

**Usual approach:** hand-crafted features with a classical or shallow classifier, 14 of 23 earlier closed-set sEMG classifiers (Appendix), e.g. a feature SVM [[11]](#ref-11) or an HMM on per-channel Fourier features [[2]](#ref-2); 3 of 23 used deep networks.

**State of the art:** 97.2% on 30 silent words with per-user models over three subjects [[3]](#ref-3) (2026, [later]); with pooled subjects and a shuffled split, 90.76% on 101 classes of phrases uttered in a low voice [[7]](#ref-7) (2022, [later]).

Spectral input is not the departure [[2]](#ref-2), [[5]](#ref-5); where the recurrence runs is. The bLSTM input is six channel vectors (Fig. 9), so its "bidirectional dependencies" (Sec. 3.3.3) run along the electrode numbering, not time. The authors credit the bidirectional structure for 0.92 against 0.88 and 0.87 (Sec. 5; test accuracies 0.90, 0.87 and 0.85 in Sec. 4.2), but the three decoders also differ in optimizer and dropout (Table 2), so the ranking does not isolate bidirectionality. At ten classes the result is below the 97.3% of 2005 [[2]](#ref-2). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 69,296 valid samples, 7 subjects | Cued repetitions per word | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Frozen image-pretrained Xception features; decoders trained on 7 subjects pooled | Training on own EMG only (0) | – | ahead |
| M04 Use-time action | Ten classes (nine words and null), mimed or imagined | Silent articulation | – | not reported |
| M05 Sensors | 6 channels, face and neck, gel electrodes | Several facial and neck channels | – | standard |
| M06 Processing and decoding | Per-channel spectrogram images, Xception, bLSTM across 6 channel vectors | Hand-crafted features and a classical classifier (14) | 97.2%, 30 silent words, per-user models, 3 subjects [[3]](#ref-3) (2026) | standard |
| M07 Lexicon and LM | None (closed 10-class decision) | Lexicon or LM | – | not applicable |
| M08 Output | Class label | Word label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | not applicable |
| M10 Correction | No correction step | Mostly absent | – | not applicable |
| M11 Reference construction | Cue labels; 'valid' samples kept | Cue labels | – | not reported |
| M12 Evaluation | One random 7:2:1 split of pooled samples | Test trials from the training recordings (10) | – | standard |
| M13 Device and cost | Offline; under 50 ms per prediction on a CPU | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- The abstract calls the spectrograms "channel-interactive" and Sec. 6 credits "synergic information", yet Xception encodes each channel separately (Sec. 3.2) and no single-channel or channel-shuffled control is run.
- The abstract records "mimed speech"; Sec. 2.1 has subjects "imagine speaking" with "no articulator motion". Which one holds decides the comparable earlier work.
- Sec. 5 repeats the bLSTM validation accuracy (0.92, Sec. 4.2, Fig. 12c) as its headline, and its CNN and MLP values (0.88, 0.87) match neither the test values (0.87, 0.85) nor a stated set.
- The 90% comes from one random split of 69,296 samples pooled over seven subjects (Sec. 2.1, Sec. 4.1); a random split of the whole data set almost certainly puts every subject's recordings in both training and test, so it does not test a new user or session (Sec. 4.1).
- The real-time claim rests on under 50 ms per prediction (Sec. 5), with no online test. The authors themselves note that single-word accuracy is not yet high enough for practical use (Sec. 5).

## What the field needs next

- M03: train the same decoders from scratch, and compare class scores with pooled pretrained features.
- M06: a channel-permutation test for the bLSTM and a recurrence over time frames, against the same group's channel-wise random-forest pipeline [[9]](#ref-9).
- M12: per-subject accuracy under leave-one-subject-out and held-out-session tests.
- M04: monitor articulation to separate mouthed from imagined trials.

## Questions for the authors

- Were the words mouthed or only imagined?
- How were the 69,296 samples cut, what made a sample valid, and how many come from each subject and session?
- Are the 1,000 Xception outputs per image the class scores or pooled features?
- Window length 512 with FFT length 64 (Sec. 3.1): which is correct?
- Which accuracies are final (Sec. 4.2 or Sec. 5), and on which data was Fig. 10 measured?

## Appendix: literature search

**Population (one setting for M03, M06 and M12).** Surface-EMG closed-set classifiers of isolated words, phrases, syllables, vowels or commands (silent or voiced), first public before 2020-01 (target first public 2020-07; [concurrent] 2020-01 to 2021-01); continuous recognizers, EMG-to-speech synthesis, non-decoders and reviews excluded; versions merged by title. Members: the 14 members of the topic table emg-command-classifier-family first public before 2020-01; a CNN on suprahyoid EMG for silent vowels [[6]](#ref-6) and a 2016 Polish word classifier with a Bayes network and cross-validation [[12]](#ref-12); seven closed-set classifiers the target cites in Sec. 1 that have no source text in the collection (Sugie and Tsunoda 1985; Morse et al. 1986, 1989 and 1991; Chan et al. 2001; Jorgensen et al. 2003; Soon et al. 2017): 23 unique studies, each labelled per member. Speech sEMG only; image-pretrained decoders of non-speech sEMG and of MEG are named in the text. Same-group [concurrent] and [later] papers [[9]](#ref-9), [[10]](#ref-10) are outside the prior population.

- M06, topic emg-command-classifier-family. Inclusion rule: the population above; design compared is the classifier family. Keyword matches, main text: 95 unique studies (pattern match; they miss the read priors and are not used for any count); slot-filled: 7345 unique studies. Features with a classical or shallow classifier 14 of 23; learned deep network 3 of 23 (spectrogram with bidirectional recurrent layer [[5]](#ref-5); CNN on raw EMG [[6]](#ref-6); AlterEgo, CNN); not resolved 6. Read: [[2]](#ref-2), [[11]](#ref-11), [[5]](#ref-5), [[6]](#ref-6); state of the art: [[7]](#ref-7), [[3]](#ref-3).
- M03, topic image-pretrained-network-in-emg-speech-classifier. Inclusion rule: the population above; design compared is the training source of the features. Network pretrained on natural images 0 of 23; trained only on the study's own EMG 23 of 23. Keyword matches, EMG (pattern match): 238 unique studies; slot-filled: 1526 unique studies; known-item recall for three seeds: 1.0. Absence check: search of all paper texts for ImageNet, Xception, AlexNet, GoogLeNet or VGG with an EMG term in the main text; no other surface-EMG speech classifier first public before 2020-07. Deciding priors read: [[5]](#ref-5), [[6]](#ref-6).
- M12, topic emg-command-evaluation-reporting. Inclusion rule: the population above; design compared is test separation. Keyword matches, main text: 95 unique studies (pattern match; not used for any count). Test trials from the training recordings 10 of 23; held-out recording session 1 of 23 [[2]](#ref-2); not resolved 12.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, Y., Zhang, M., Wu, R., Gao, H., Yang, M., Luo, Z., et al. “Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities.” *Brain Sciences*, 2020, 10(7), 442. doi:[10.3390/brainsci10070442](https://doi.org/10.3390/brainsci10070442). Target. [wiki: doi-10.3390-brainsci10070442](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci10070442/article.md) [wiki: pmc-7407985-spectrogram-emg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7407985-spectrogram-emg/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; best earlier comparable result at ten classes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). Later; per-user models, 30 words. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)
4. <a id="ref-4"></a>Demir, F., Bajaj, V., Ince, M. C., Taran, S., Şengür, A. “Surface EMG signals and deep transfer learning-based physical action classification.” *Neural Computing and Applications*, 2019, 31(12), 8455-8462. doi:[10.1007/s00521-019-04553-7](https://doi.org/10.1007/s00521-019-04553-7). Prior; image-pretrained features from sEMG time-frequency images, non-speech.
5. <a id="ref-5"></a>Elmahdy, M. S., Morsy, A. A. “Subvocal Speech Recognition via Close-Talk Microphone and Surface Electromyogram Using Deep Learning.” *Proceedings of the 2017 Federated Conference on Computer Science and Information Systems (FedCSIS), ACSIS vol. 11*, 2017, 165-168. doi:[10.15439/2017F153](https://doi.org/10.15439/2017F153). Prior; deciding prior for M03 and M06. [wiki: doi-10.15439-2017f153](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.15439-2017f153/article.md)
6. <a id="ref-6"></a>Watanabe, T., Oyama, T., Fukumi, M. “Estimation of Tongue Motion and Vowels of Silent Speech Based on EMG from Suprahyoid Muscles using CNN.” *IEEJ Transactions on Electronics, Information and Systems*, 2018, 138(7), 828-837. doi:[10.1541/ieejeiss.138.828](https://doi.org/10.1541/ieejeiss.138.828). Prior; deciding prior for M03. [wiki: doi-10.1541-ieejeiss-138-828](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1541-ieejeiss-138-828/article.md)
7. <a id="ref-7"></a>Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., et al. “A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient.” *Frontiers in Neurorobotics*, 2022, 16, 971446. doi:[10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446). Later; same pooled shuffled protocol, 101 classes. [later] [wiki: doi-10.3389-fnbot.2022.971446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnbot.2022.971446/article.md) [wiki: pmc-9478652-picnn-semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9478652-picnn-semg/article.md)
8. <a id="ref-8"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Concurrent, other signal (MEG). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md)
9. <a id="ref-9"></a>Zhang, M., Wang, Y., Zhang, W., Yang, M., Luo, Z., Li, G. “Inductive conformal prediction for silent speech recognition.” *Journal of Neural Engineering*, 2020, 17(6), 066019. doi:[10.1088/1741-2552/ab7ba0](https://doi.org/10.1088/1741-2552/ab7ba0). Same group; concurrent. [concurrent]
10. <a id="ref-10"></a>Wang, Y., Zhang, M., Wu, R., Wang, H., Luo, Z., Li, G. “Speech neuromuscular decoding based on spectrogram images using conformal predictors with Bi-LSTM.” *Neurocomputing*, 2021, 451, 25-34. doi:[10.1016/j.neucom.2021.03.025](https://doi.org/10.1016/j.neucom.2021.03.025). Same group; later. [later]
11. <a id="ref-11"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; 65 mouthed words. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
12. <a id="ref-12"></a>Dobrucki, A. B., Pruchnicki, P., Plaskota, P., Staroniewicz, P., Brachmański, S., Walczyński, M. “Silent Speech Recognition by Surface Electromyography.” *New Trends and Developments in Metrology (InTech)*, 2016. doi:[10.5772/60467](https://doi.org/10.5772/60467). Prior; population member. [wiki: doi-10.5772-60467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-60467/article.md)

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
- [`components/M03/image-pretrained-network-in-emg-speech-classifier.csv`](../../components/M03/image-pretrained-network-in-emg-speech-classifier.csv): M03 topic "image-pretrained-network-in-emg-speech-classifier", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/emg-command-classifier-family.csv`](../../components/M06/emg-command-classifier-family.csv): M06 topic "emg-command-classifier-family", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/emg-command-evaluation-reporting.csv`](../../components/M12/emg-command-evaluation-reporting.csv): M12 topic "emg-command-evaluation-reporting", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Other sensors

- ["Notic My Speech" - Blending Speech Patterns With Multimedia](../notic-my-speech-blending-speech-patterns-with-multimedia/) (2020). No shared measure at publication: 13.70% viseme error on five-view OuluVS2; a later table puts the architecture at 87.0% phrase accuracy, below 96.8%. Its 4.99-point gain is over its own baseline.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis](../multi-view-temporal-alignment-for-non-parallel-articulatory-to-acoustic-speech-synthesis/) (2021). First articulator-to-speech system trained on audio aligned directly from another session or speaker: 7.65 dB distortion vs 7.81 dB oracle; shown only for reading aloud, not silent users.
- [Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface](../permanent-magnetic-articulograph-pma-vs-electromagnetic-articulograph-ema-in-articulation-to-speech/) (2019). First test of a wireless magnet tongue tracker against a commercial coil tracker for speech synthesis; the ranking is confounded by different speakers, labs and audio rates.
- [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/) (2022). Below the best earlier result: 29.21% on six imagined words against 45.00% on the same recordings in 2021; the claimed state of the art does not hold, and the tuning gains rest on pooled-trial tests.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
