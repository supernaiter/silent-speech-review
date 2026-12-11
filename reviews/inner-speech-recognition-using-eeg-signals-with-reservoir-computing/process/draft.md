# Inner Speech Recognition Using EEG Signals with Reservoir Computing

Arie Rachmad Syulistyo, Yuichiro Tanaka, Hakaru Tamukoh. International Journal of Activity and Behavior Computing 2025(2), 1-19, 2025. DOI: [10.60401/ijabc.117](https://doi.org/10.60401/ijabc.117)

## Verdict

No shared measure: the headline 18.94% six-command accuracy [[1]](#ref-1) sits 2.27 points above the 16.67% chance level<!--calc-->, no earlier result exists on the same challenge recordings, and today the only figures on them come from [concurrent] challenge entries under other splits, the highest 49.97% on a held-out session [[2]](#ref-2). The one changed component, a bidirectional reservoir with ridge readouts, is standard: a reservoir decoded speech-related EEG in 2018 [[3]](#ref-3) and the pipeline is adopted from a generic time-series method [[4]](#ref-4); no screened study applies one to inner speech earlier (Appendix), but the paper does not show the transfer works above chance. The margin over chance, the 1.72-point bidirectional gain at 600 units and the 1.33-point lead over GRU each sit within about one binomial standard error of a test set of roughly 340 trials, the size implied by the per-class rates in Sec. 6.2<!--calc-->. With no chance test and no separate selection data, neither the abstract's claim that bidirectional processing wins at all reservoir sizes nor the conclusion that the reservoir beats LSTM and GRU holds. Only the training-time advantage stands.

## Against the field, component by component

### M06 Decoder: bidirectional reservoir with ridge readouts

**Usual approach:** All five other decoders on the same recordings, all [concurrent], are gradient-trained networks (LSTM, a light BERT, a 1D CNN with GRU) or tree and kernel classifiers; none uses a reservoir (Appendix) [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8). The paper runs a fixed random reservoir forward and backward, fits a ridge model of each trial's state dynamics, compresses it with PCA and classifies with a second ridge readout, after Bianchi et al. (Sec. 4) [[4]](#ref-4).

**State of the art:** The highest accuracy on these recordings (2025) is 49.97% for a per-participant 1D CNN with GRU tested on a held-out fourth session [[2]](#ref-2); a subject-wise LSTM reports 22.79% [[5]](#ref-5). Neither uses the target's random trial split, so the 31-point gap<!--calc--> is not a matched comparison.

Moinnereau et al. classified three heard vowels from 64-channel EEG with a reservoir at 83.2% against 48.6% for a deep network (8 subjects, 5-fold cross-validation, chance 33.3%) [[3]](#ref-3); the target does not cite it. Bidirectional minus unidirectional accuracy is +3.27, -0.83 and +1.72 points at 200, 400 and 600 units (Table 1)<!--calc-->, against a standard error of about 2.9 points for a difference of two accuracies on roughly 340 trials<!--calc-->; the authors concede it "was not consistent across all reservoir sizes" (Sec. 6.2). Against GRU, 18.94±1.02 vs 17.61±2.78 (Table 3) is a lead inside the GRU's own spread. What stands is cost: 30.80 s of training against 12 to 23 minutes for the recurrent baselines, at about seven times the GRU's test time (Table 3)<!--calc-->.

### M12 Evaluation: split, selection data and chance

**Usual approach:** The two challenge entries that name their test hold out a session or participants [[2]](#ref-2), [[5]](#ref-5); no decoder on these recordings precedes the target (Appendix). The target uses a random 90/10 trial split repeated five times (Sec. 5.1) without saying whether participants or sessions are pooled.

**State of the art:** As for M06 (2025): 49.97% on a held-out session [[2]](#ref-2), 22.79% subject-wise [[5]](#ref-5), 16.5% over eight subjects for a light BERT [[6]](#ref-6).

Sec. 6.1 picks leak rate, spectral radius and ridge strength by the accuracy each reaches (17.72%, 17.72%, 18.58%), and Sec. 5.1 names only a training and a test set, so the configuration is selected on the scored data. Without a chance test, 18.94% is about one binomial standard error above chance on roughly 340 trials<!--calc-->. This undoes two named conclusions: that bidirectional reservoirs "consistently" outperform unidirectional ones (Abstract), and that the method "was better at recognizing inner speech than other methods like LSTM and GRU" (Sec. 7). The authors do state that performance "remains relatively low" (Sec. 6.4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent repetition of six command words | Silent repetition of a cued word or command | – | standard |
| M02 Training-only supervision | Command labels only | Class labels only | – | standard |
| M03 Training and adaptation | Random 90/10 trial split, five repeats | Per-participant or held-out-participant training | – | not reported |
| M04 Use-time action | Offline, six commands, ten participants | Offline closed command set | – | standard |
| M05 Sensors | Scalp EEG; headset and channels not given | Scalp EEG headset with stated channels | – | not reported |
| M06 Processing and decoding | Bidirectional reservoir, PCA, ridge readouts | Of 5 concurrent decoders on these recordings: gradient-trained or tree and kernel classifiers, no reservoir (5) | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | Six-class command label | Class label | – | standard |
| M09 Confirmation | None, offline | None, offline | – | not applicable |
| M10 Correction | None, offline | None, offline | – | not applicable |
| M11 Reference construction | Trials as distributed by the organisers | Cue-locked trials | – | standard |
| M12 Evaluation | Random split; selection data and chance not given | Of 3 concurrent entries read: held-out session or participant test (2) | – | not reported |
| M13 Device and cost | Offline; training and test times; no code | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- The abstract reports reservoir sizes of 400, 500 and 600 units; Table 1 reports 200, 400 and 600, with the unidirectional reservoir ahead at 400 (17.44% vs 16.61%), as Sec. 6.2 itself says.
- The recordings are cited to a work that describes a Spanish cohort uttering four words [[9]](#ref-9), [concurrent] (Sec. 5.1). The article gives no headset or channel count; the [concurrent] thesis chapter gives an Emotiv Flex 2 with 32 channels at 128 Hz [[10]](#ref-10), and the [concurrent] challenge overview describes the recordings [[11]](#ref-11).
- Sec. 6.1 announces five tuned parameters and lists three.

## What the field needs next

- M12: score the reservoir under the challenge's held-out-session and held-out-participant tests, tuned on a validation split, with a permutation test against chance.
- M06: compare the reservoir with GRU and BiLSTM where at least one decoder is clearly above chance, varying reservoir seeds separately from data splits.
- M13: since cost is the argument, report inference energy or latency on low-power hardware.

## Questions for the authors

- Does the random split pool participants and sessions, or is a model trained per participant? Do the overt sessions enter?
- On which data were leak rate, spectral radius and regularisation strength selected?
- How many trials are in each test split, and is Fig. 6 from one repeat?
- Were 400, 500 and 600 units run (Abstract) or 200, 400 and 600 (Table 1)?

## Appendix: literature search

**M06, speech-neural-decoder-reservoir-computing (reservoir decoders of speech from neural signals).** Inclusion rule: decoders of imagined, inner, overt or heard speech from neural signals whose classifier or encoder is a reservoir (echo state network, liquid state machine, or other fixed random recurrent network with a trained readout); for the usual design, every decoder evaluated on the same challenge recordings. Reservoirs named only in related work or reference lists, reservoirs on audio or video, non-speech EEG tasks and reviews are excluded; versions count once. Window: prior before 2024-12, [concurrent] 2024-12 to 2025-12, [later] after 2025-12. Counts: 7,345 unique studies with the decoder slot filled; 4 unique studies match reservoir terms in their index entries and 26 further records in the main text; 31 candidates in all, each given a decision: 3 records are the target and its thesis chapter, 28 are excluded (reservoir in background or references, reservoir on audio or video, non-speech tasks, reviews). Prior reservoir decoders of speech from neural signals: 1 (heard vowels, EEG, 2018, outside the collection, read) [[3]](#ref-3); prior reservoir decoders of imagined or inner speech: 0. Usual design on the same recordings: 5 of 5 [concurrent] entries are gradient-trained networks (3, read at the abstract) or tree and kernel classifiers (2, design per title); 0 use a reservoir. Read: [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9). Same-group prior: one reservoir study on nursing activities, not speech.

**M12, arabic-ssdc-inner-speech-eeg-evaluation (evaluation on the challenge recordings).** Inclusion rule: decoders evaluated on the ABC 2025 Silent Speech Decoding Challenge recordings (six commands, ten participants); design compared: the test split, whether selection data are separate from test data, and whether chance or a significance test is reported. The challenge overview, reviews and other Arabic EEG datasets are excluded. Counts: 6,960 unique studies with the evaluation slot filled; 4 unique studies match the dataset terms in their index entries and 3 further records in the main text; all excluded except the target and its thesis chapter (other dataset 1, visual speech 1, reviews 3). Prior decoders on these recordings: 0. [Concurrent] entries: 5; of the 3 read at the abstract, 2 report a held-out session or held-out participant test and 1 a per-subject test with the split not named; 2 are unclassified. State of the art: 49.97% inter-session [[2]](#ref-2), [concurrent], different split from the target.

## References

Numbered by first citation. BibTeX in the same order and keys: [inner-speech-recognition-using-eeg-signals-with-reservoir-computing.bib](inner-speech-recognition-using-eeg-signals-with-reservoir-computing.bib).

1. <a id="ref-1"></a>Syulistyo, A. R., Tanaka, Y., Tamukoh, H. “Inner Speech Recognition Using EEG Signals with Reservoir Computing.” *International Journal of Activity and Behavior Computing*, 2025, 1-19. doi:[10.60401/ijabc.117](https://doi.org/10.60401/ijabc.117). Target. Version of record, J-STAGE, 5 June 2025. [wiki: kyutech-neuro157-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/kyutech-neuro157-innerspeech/article.md) [wiki: oa-W7172561507](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W7172561507/article.md)
2. <a id="ref-2"></a>Suri, A., Jabin, S. “A Novel Hybrid AI model for Silent Speech Decoding Challenge with EEG Data.” *International Journal of Activity and Behavior Computing*, 2025. doi:[10.60401/ijabc.118](https://doi.org/10.60401/ijabc.118). [concurrent]
3. <a id="ref-3"></a>Moinnereau, M., Brienne, T., Brodeur, S., Rouat, J., Whittingstall, K., Plourde, E. “Classification of auditory stimuli from EEG signals with a regulated recurrent neural network reservoir.” *arXiv preprint*, 2018. arXiv:[1804.10322](https://arxiv.org/abs/1804.10322).
4. <a id="ref-4"></a>Bianchi, F. M., Scardapane, S., Løkse, S., Jenssen, R. “Reservoir Computing Approaches for Representation and Classification of Multivariate Time Series.” *IEEE Transactions on Neural Networks and Learning Systems*, 2021, 32(5), 2169-2179. doi:[10.1109/TNNLS.2020.3001377](https://doi.org/10.1109/TNNLS.2020.3001377). arXiv:[1803.07870](https://arxiv.org/abs/1803.07870).
5. <a id="ref-5"></a>Lotey, T., Yadav, S., Roy, P. P. “Native Arabic EEG-based Silent Speech Decoding Using Deep Learning Techniques.” *International Journal of Activity and Behavior Computing*, 2025. doi:[10.60401/ijabc.115](https://doi.org/10.60401/ijabc.115). [concurrent]
6. <a id="ref-6"></a>Shuzo, M., Hiramoto, R., Ishigaki, R., Ando, S., Sakai, M. “Development of an EEG-Based Silent Speech Recognition Model on the Native Arabic Silent Speech Dataset Using Light BERT Architecture.” *International Journal of Activity and Behavior Computing*, 2025. doi:[10.60401/ijabc.116](https://doi.org/10.60401/ijabc.116). [concurrent]
7. <a id="ref-7"></a>Shah, R., Riaz, A., Quershi, S., Zia, A., Iqbal, U. “Enhancing Silent Speech Decoding Using EEG and Gradient Boosting Classifiers: A Comparative Analysis of XGBoost and LightGBM on a Native Arabic Silent Speech Dataset.” *2025 International Conference on Activity and Behavior Computing (ABC)*, 2025, 1-11. doi:[10.1109/ABC64332.2025.11118350](https://doi.org/10.1109/ABC64332.2025.11118350). [concurrent]
8. <a id="ref-8"></a>Fathurrahman, M., Sayuti, M., Siregar, K. M., Arta, F. S., Jazuli, M. S., Fortilla, Z. A., et al. “EEG-based Arabic Silent Speech Classification Using Native Arabic Silent Speech Dataset: A Hybrid Model Combining Random Forest and SVM.” *2025 International Conference on Activity and Behavior Computing (ABC)*, 2025, 1-6. doi:[10.1109/ABC64332.2025.11118578](https://doi.org/10.1109/ABC64332.2025.11118578). [concurrent]
9. <a id="ref-9"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). [concurrent] [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
10. <a id="ref-10"></a>Syulistyo, A. R. “Low-Cost Human Activity Recognition Using Enhanced Reservoir Computing Architecture.” *Doctoral thesis, Kyushu Institute of Technology*, 2025. doi:[10.18997/0002002144](https://doi.org/10.18997/0002002144). [concurrent] [wiki: doi-10.18997-0002002144](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18997-0002002144/article.md)
11. <a id="ref-11"></a>Chowdhury, M. E. H., Sarmun, R., Bushnaq, D., Chabbouh, M., Aljindi, R., Pedersen, S., et al. “Summary of the Silent Speech Decoding Challenge Using EEG Data for Arabic Inner Speech Recognition.” *International Journal of Activity and Behavior Computing*, 2025, 1-21. doi:[10.60401/ijabc.104](https://doi.org/10.60401/ijabc.104). [concurrent]
