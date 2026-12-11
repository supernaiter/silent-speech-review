# State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG

Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. · arXiv preprint · 2019 · [arXiv:1908.05743](https://arxiv.org/abs/1908.05743)

## Verdict

On the first seven USC-TIMIT sentences read aloud under 65 dB music, the paper's EEG-only attention decoder reaches 64.4% WER and its CTC decoder 67.5% CER (Table 1) [[1]](#ref-1), worse than the 52.8% WER and level with the 66% CER of the group's own report two months earlier, which tested a held-out subject [[2]](#ref-2) [concurrent]; no later work reports this closed-set measure, and on sentences absent from training, EEG alone during overt speech now reaches 36.83% phoneme accuracy [[3]](#ref-3) [later]. The changed components, listening and combined EEG (M04), new feature sets, an RNN transducer and MFCC regression (M06), and MFCC output (M08), are all standard: CTC and attention come from [[2]](#ref-2), and the one earlier neural regressor from listening EEG regressed the envelope [[4]](#ref-4) (Appendix). The title's "state-of-the-art" claim does not hold, because the paper beats no earlier number and its random split puts every test sentence in training (Sections 3 and 8). The spectrum result is weaker still: listening targets are recordings of the same nine prompts (Sec. 3), and the LSTM's MCD changed from 239.41 in v1 to 1.413 in v5 while its normalized RMSE stayed 0.0291 (Table 8). Decoding of a sentence or sound absent from training is not shown.

## Against the field, component by component

### M06 Processing: acoustic-feature regression from EEG

**Usual approach:** at first public, the one earlier neural regressor of a heard-speech feature from scalp EEG used fully connected layers to predict the envelope [[4]](#ref-4) (1 of 1, Appendix); a convolutional one appeared the same month [[5]](#ref-5) [concurrent]. The paper instead regresses 13 MFCCs with a two-layer LSTM, GAN or WGAN, also from EEG recorded while speaking (Sec. 7).

**State of the art:** from listening EEG, DMF2Mel (2025) reaches Pearson r 0.074 on held-out stories [[6]](#ref-6) [later]; the paper reports no correlation, so there is no shared measure. From speaking EEG alone, Kim et al. (2025) reach MCD 4.18 on unseen sentences [[3]](#ref-3) [later], against the paper's 5.737 on 30 repeated sentences (Table 11), with different MFCC orders.

The authors call the spectrum results preliminary (Sec. 10). The listening result does not separate decoding from recall: only database B has listening EEG, every subject heard the same nine utterances, those recordings are the targets (Sec. 3), and the 90/10 split is not described as holding out sentences or subjects (Sec. 6.1). Listening normalized RMSE (0.0291) is under a quarter of speaking normalized RMSE (0.126; Tables 8, 11), the pattern expected when targets are fixed recordings<!--calc-->. Verdict: standard; the MFCC target is new against the envelope regressor (Appendix), but recall is not ruled out.

### M12 Evaluation: test sentences repeated from training

**Usual approach:** all 7 scalp-EEG continuous sentence recognizers first public up to February 2020 test on repeats of training sentences, all from this group [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) [concurrent] (Appendix). [[2]](#ref-2) [concurrent] held out subjects; this paper splits recordings at random (Sec. 8).

**State of the art:** decoders are now tested on unseen sentences; from EEG alone during overt speech the best such result is 36.83% phoneme accuracy (2025) [[3]](#ref-3) [later].

This test undoes the title claim. All subjects read the same sentences (Sec. 3), CTC and attention use a random 80/10/10 split (Sec. 8), and encoder length equals feature rate times utterance length (Sec. 2), so duration alone separates prompts; no chance level is given (Tables 1-7). The split is easier than the earlier held-out-subject test [[2]](#ref-2) [concurrent], yet attention WER at seven sentences is 11.6 points, 22% relative, worse than the 52.8% there<!--calc-->. The authors offer one cause: only 5 of 20 speakers in database A are native (Sec. 3, 10). Verdict: standard for its time (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Reading prompts aloud in noise; listening to recorded utterances | Overt or task-evoked production | – | standard |
| M02 Training-only supervision | Sentence text labels; MFCC of recorded speech for regression | Text labels | – | standard |
| M03 Training and adaptation | Pooled across subjects; random split (subject hold-out for RNN transducer) | Pooled or per-subject models | – | standard |
| M04 Use-time action | Overt speech, listening, and both concatenated | Overt speech in the group's earlier report | – | standard |
| M05 Sensors | 31-channel wet scalp EEG, 10-20 layout; T7 and T8 subset | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | Three handcrafted feature sets, KPCA; CTC, attention, RNN transducer; LSTM, GAN, WGAN MFCC regression | Fully connected network regressing the envelope; of 1 prior (1) | – | standard |
| M07 Lexicon and LM | None | None in the group's earlier reports | – | standard |
| M08 Output | Characters or words; 13 MFCC frames, no waveform | Characters or words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text; recorded played utterances as acoustic targets | Prompted text | – | standard |
| M12 Evaluation | Random 80/10/10 split over repeats of 9 sentences | Test sentences repeated from training; of 7 up to Feb 2020 (7) | – | standard |
| M13 Device and cost | Offline lab study, wet cap | Offline lab study | – | not applicable |

## Where the claims outrun the evidence

- "State-of-the-art" (title) names the model families (Abstract); no table compares with [[2]](#ref-2) [concurrent] or any baseline.
- "Very low normalized RMSE" (Sec. 10) is scaled by the test-set range (Sec. 6) and measured on fixed stimulus recordings (Sec. 3); MCD values in Tables 8-11 changed from v1 to v5 without a note.
- Feature sets 1 and 3 are called comparable (Sec. 8), yet listening CTC CER at nine sentences is 73% versus 61% (Tables 3, 6), with no repeated runs.
- "Attention and CTC beat the RNN transducer" (Sec. 10) compares a random split with one held-out test subject (Sec. 8).

## What the field needs next

- M12: tests on unseen sentences, with a duration-only baseline and shuffled-EEG control.
- M06: a nearest-training-utterance baseline and target correlation for the MFCC regressor, so recall and decoding can be told apart.
- M04: listening, speaking and combined EEG compared under one held-out-subject split.

## Questions for the authors

- Which database supplied the listening targets, and was the same audio file played to every subject?
- How many test recordings per sentence and subject did the 80/10/10 split give?
- Why did MCD values change between v1 and v5 while normalized RMSE did not?

## Appendix: literature search

- M06 eeg-acoustic-feature-regression-backbone (topic table, appended for this review). Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded while people listen; linear decoders, attention classifiers without a regressed output, intracranial, MEG, imagery and production tasks, text output, datasets and reviews excluded; versions merged by title. Slot-filled 7,345 unique studies; keyword matches (main text) 116 unique studies; screened population 23 included studies besides the target, relabelled at 14 Aug 2019: 1 prior, 1 [concurrent], 21 [later]. Usual design at the time: fully connected network regressing the envelope, 1 of 1 prior study (confirmed) [[4]](#ref-4); the [concurrent] study is convolutional [[5]](#ref-5). State of the art: [[6]](#ref-6) [later]; for speaking EEG, outside this rule, [[3]](#ref-3) [later]. Known-item recall 1.0 (two seeds), as in the topic table's earlier check (1.0).
- M12 neural-text-unseen-sentence-test (topic table, appended for this review). Inclusion rule: neural text decoders reporting WER; the design compared is whether WER is measured on sentences absent from training or on repeats of training sentences. Slot-filled 6,960 unique studies; keyword matches (main text) 145 unique studies. Subpopulation for this review: scalp-EEG continuous sentence recognizers reporting WER or CER, first public up to February 2020; every candidate of the topic table decided (4 included, the rest excluded), plus two group reports the target cites and one further group paper: 7 included, 0 prior, 6 [concurrent] besides the target. Design labels from each paper's data and split passage: test sentences repeated from training 7 of 7 (confirmed); sentence-disjoint 0 of 7. Read in full: [[2]](#ref-2) [concurrent] (arXiv v3, Sec. III, Tables II and IV), [[3]](#ref-3) [later]. Known-item recall 0.75 (3 of 4 group papers; [[10]](#ref-10) missed by the keyword step); the topic table's earlier seed set gave 0.8.

## References

Numbered by first citation. BibTeX in the same order and keys: [state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg.bib](state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg.bib).

1. <a id="ref-1"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Target. First public as arXiv:1908.05743v1 (14 Aug 2019); read as v5 (4 Mar 2020), whose recognition tables equal v1. arXiv lists no journal reference. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. “Advancing Speech Recognition With No Speech Or With Noisy Speech.” *2019 27th European Signal Processing Conference (EUSIPCO)*, 2019, 1-5. doi:[10.23919/EUSIPCO.2019.8902943](https://doi.org/10.23919/EUSIPCO.2019.8902943). arXiv:[1906.08871](https://arxiv.org/abs/1906.08871). Same group; cited by the target as [2]. Numbers from arXiv:1906.08871v3 (27 Jul 2019), the version current when the target appeared. [concurrent]
3. <a id="ref-3"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv preprint*, 2025. arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Numbers from arXiv v1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
4. <a id="ref-4"></a>de Taillez, T., Kollmeier, B., Meyer, B. T. “Machine learning for decoding listeners' attention from electroencephalography evoked by continuous speech.” *European Journal of Neuroscience*, 2020, 51(5), 1234-1241. doi:[10.1111/ejn.13790](https://doi.org/10.1111/ejn.13790). Published online 4 Jan 2018.
5. <a id="ref-5"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9, 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). [concurrent] [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md) [wiki: pmc-6687829-twotalker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6687829-twotalker/article.md)
6. <a id="ref-6"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, G., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). First public as arXiv:2507.07526v1 (10 Jul 2025). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction) [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
7. <a id="ref-7"></a>Krishna, G., Tran, C., Han, Y., Carnahan, M., Tewfik, A. H. “Speech Recognition With No Speech Or With Noisy Speech Beyond English.” *arXiv preprint*, 2019. arXiv:[1906.08045](https://arxiv.org/abs/1906.08045). Same group; cited in the target's v1. [concurrent]
8. <a id="ref-8"></a>Krishna, G., Tran, C., Carnahan, M., Han, Y., Tewfik, A. H. “Improving EEG based Continuous Speech Recognition.” *arXiv preprint*, 2019. arXiv:[1911.11610](https://arxiv.org/abs/1911.11610). Same group. [concurrent] [wiki: arxiv-1911.11610-impeegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11610-impeegasr/article.md)
9. <a id="ref-9"></a>Krishna, G., Carnahan, M., Tran, C., Tewfik, A. H. “Continuous Speech Recognition using EEG and Video.” *arXiv preprint*, 2019. arXiv:[1912.07730](https://arxiv.org/abs/1912.07730). Same group. [concurrent] [wiki: arxiv-1912.07730](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1912.07730/article.md)
10. <a id="ref-10"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2019. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Same group. [concurrent] [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
11. <a id="ref-11"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). Same group. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
