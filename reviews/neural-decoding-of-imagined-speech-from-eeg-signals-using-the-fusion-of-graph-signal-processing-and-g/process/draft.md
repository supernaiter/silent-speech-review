# Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques

Aref Einizade, Mohsen Mozafari, Shayan Jalilpour, Sara Bagheri, Sepideh Hajipour Sardouie. Neuroscience Informatics 2(3):100091, 2022 (available online 30 June 2022). DOI: [10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091)

## Verdict

The 50.10% headline on four classes (three imagined words plus rest, 15 subjects, chance 25%) [[1]](#ref-1) has no shared measure, then or now: no other decoder reports on these recordings, the nearest earlier figure (70% for three imagined words with channel covariance [[2]](#ref-2)) uses other recordings without rest, and the lead over the paper's own CSP front end is 3.0 points<!--calc-->. The changed component, electrode-graph features (a graph Fourier projection on electrode geometry plus graphs learned under a smoothness prior), is ahead by design: none of 73 classified earlier imagined-speech decoders uses an electrode graph, while 9 feed a covariance or coherence matrix (Appendix). The credit is for the design, not a shown gain: the learned-graph features alone score 46.10%, below the other feature set (47.86%) and CSP (47.10%) (Table 1), and no condition isolates the graph Fourier features. The claimed superiority over CSP has no significance test (Table 2 covers only the two feature sets), and the fusion beats both single sets at p < 0.05 in 8 of 15 subjects, not the 10 or 12 the paper states<!--calc-->. Table 1's standard deviations of 0.24 to 0.56 points cannot be across-subject spreads when Table 3's per-subject accuracies run from 41% to 62%.

## Against the field, component by component

### M06 Decoder: electrode-graph features fused with classical features

**Usual approach:** Of 73 classified imagined-speech decoders first public before December 2021, 64 use per-channel features or spatial filters with no cross-channel estimator, 9 feed a covariance, cross-correlation or coherence matrix [[2]](#ref-2) [[3]](#ref-3) [[4]](#ref-4), and none an electrode graph (Appendix). The paper departs by projecting the 63 channels onto 16 graph Fourier components of the electrode-distance graph and by learning one graph per trial from autoregressive coefficients under a smoothness prior [[5]](#ref-5), whose upper triangle enters an RBF SVM (Sec. 3.2, 3.3).

**State of the art:** No later decoder reports on these recordings. The best later imagined-speech graph decoder, graph attention with gradient reversal (2026), reaches 31.20% on five words with leave-one-subject-out testing on other recordings [[6]](#ref-6) [later]; class set and protocol differ, so it does not rank the target.

Graph Fourier reduction already existed in motor-imagery interfaces [[7]](#ref-7), as the paper notes (Sec. 1); new for imagined speech is the electrode graph as a feature source. The closest earlier design is the covariance and cross-correlation connectivity of Qureshi et al., fed to an extreme learning machine [[8]](#ref-8), which the paper itself names as the rare prior use of inter-channel structure (Sec. 1). Ahead by design. In function the learned graph is one more connectivity matrix fed to a shallow classifier, and the weakest input tested (Table 1). The gain sits only in the fusion: 2.24 points over the better single set, a 4.7% relative change<!--calc-->, while one subject's 100 trials carry a binomial standard error near 5 points at this accuracy<!--calc-->. The three-word stage reaches about 41% against 33.3% chance (Fig. 8)<!--calc-->, and the authors concede that the word connectivity maps are not very discriminative (Fig. 11). [Later] graph decoders kept graph features with conventional classifiers [[9]](#ref-9) [[10]](#ref-10) before graph attention [[6]](#ref-6), as the authors anticipated (Sec. 5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words (rock, paper, scissors) or rest | Cued imagined words | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Rest stage per subject; word stage trained on the other 14 subjects | Per-subject training | – | standard |
| M04 Use-time action | Offline; 100 trials per subject, 25 per class, four classes | Offline cued imagined words, closed set | – | standard |
| M05 Sensors | 64-channel scalp EEG at 2400 Hz; 16 of 63 channels kept by Fisher scores | Scalp EEG, full cap or a priori subset | – | standard |
| M06 Processing and decoding | Wavelet and spectral features plus graph Fourier projection and smoothness-learned graphs; two RBF SVMs fused by maximum score; rest stage, then words | Of 73 classified prior decoders: per-channel features, no cross-channel estimator (64) | – | ahead |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four class labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Within-subject 10-fold cross-validation; tests against the two feature sets only | Within-subject k-fold cross-validation | – | standard |
| M13 Device and cost | Offline analysis | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Table 1 never runs the classical features alone, yet the Abstract says graph features "can highly improve" on them; they are pooled with the graph Fourier features (Sec. 3.3).
- Sec. 5 claims "superior accuracy performance and robustness" over CSP on a 3.0-point margin with no test across subjects<!--calc-->; the earlier covariance and coherence decoders [[2]](#ref-2) [[3]](#ref-3) were not run.
- Significance is reported as 10 of 15 subjects (Fig. 6 caption) and "almost 12 out of 15" (Sec. 4); Table 2 supports significance against both single sets in 8 subjects<!--calc-->.
- Table 1 gives standard deviations of 0.24 to 0.56 points over subjects (Sec. 4); Table 3's GraphIS column has a standard deviation near 6.1 points and a mean of 49.8%<!--calc-->.
- Sec. 4 gives the one-step baselines as 41.30% subject-independent and 34.5% subject-dependent, yet Table 3's subject-independent column averages 33.9%<!--calc-->; the authors call their explanation "probably" right (Sec. 4).
- The kernel width 0.4 was set "due to the cross-validation accuracy analysis" (Sec. 3.2) without saying whether test folds were excluded, and the channel ranking of Table 4 is computed from all trials and subjects.

## What the field needs next

- **M06:** an ablation on these recordings (classical features, then graph Fourier, then learned graphs) against CSP and channel covariance [[2]](#ref-2), with paired tests across subjects.
- **M03:** the cross-subject word stage against a within-subject word stage on identical folds, since the two-stage gain rests on Table 3, which contradicts the text.
- **M12:** repeated shuffled cross-validation with across-subject spread and per-subject chance bounds.

## Questions for the authors

- What do the Table 1 standard deviations describe?
- Which scenario does Table 3's second column report, and how does it give 41.30%?
- What do the classical features reach alone?
- Was the kernel width chosen on folds without the test trials?

## Appendix: literature search

Window: prior = first public before 2021-12; [concurrent] 2021-12 to 2022-12; [later] after 2022-12 (target available online 2022-06-30; no earlier version found).

- M06, imagined-speech-eeg-graph-network-decoder. Inclusion rule: decoders of imagined, covert, inner or silent speech from human electrophysiological recordings (scalp EEG, MEG, ECoG, depth), first public before 2021-12, versions merged by title: the 58-study prior population of the connectivity-input topic table (before 2021-03, every candidate decided), the 9 decoders first public 2021-03 to 2021-11 in the same search, and the 10 decoders the target cites that lie outside the collection; design compared: how cross-channel structure enters the decoder (none; a connectivity matrix; an electrode graph). Slot-filled: 7,345 unique studies; keyword match: 26 unique studies (records and main text), plus a main-text search of all source texts for graph terms together with imagined-speech and EEG terms (60 records; decoders with an electrode graph first public before 2022-12 other than the target: 0). Prior designs (of 77; 73 labelled study by study, 4 cited by the target without their features and unclassified): per-channel features without a cross-channel estimator 64, connectivity matrix 9 (covariance 6, coherence 2, covariance and cross-correlation 1), electrode graph 0. [Concurrent]: no graph decoder. Target reference list: closest prior Qureshi et al. [[8]](#ref-8); graph sources [[7]](#ref-7) [[5]](#ref-5); same group: no earlier speech decoder. Known-item recall 1.0 (5 of 5 decoders the target cites that are in the collection). Read at the deciding passage: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); [later] graph decoders: [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g.bib](neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g.bib).

1. <a id="ref-1"></a>Einizade, A., Mozafari, M., Jalilpour, S., Bagheri, S., Hajipour Sardouie, S. “Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques.” *Neuroscience Informatics*, 2022, 2(3), 100091. doi:[10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091). Target. Version of record, available online 30 June 2022. [wiki: doi-10.1016-j.neuri.2022.100091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuri.2022.100091/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; channel-covariance descriptors with a relevance vector machine, up to 70% for three imagined words on other recordings; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; coherence, partial directed coherence, directed transfer function and transfer entropy as decoder input; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
4. <a id="ref-4"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; mean phase coherence and magnitude-squared coherence as input to a ResNet-50; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
5. <a id="ref-5"></a>Kalofolias, V. “How to learn a graph from smooth signals.” *Proceedings of the 19th International Conference on Artificial Intelligence and Statistics (AISTATS), PMLR 51*, 2016, 920-929. <https://proceedings.mlr.press/v51/kalofolias16.html> Graph-learning method used by the target (its ref. [38]).
6. <a id="ref-6"></a>Duraisamy, S., Leiva, L. A. “Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding.” *Proc. Interspeech 2026*, 2026, 4790-4795. doi:[10.21437/Interspeech.2026-2884](https://doi.org/10.21437/Interspeech.2026-2884). Later; graph attention with gradient reversal, leave-one-subject-out over 15 subjects, 31.20% on five words, other recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-invariant-dynamic-graph-modeling-for-cross-subject-eeg-imagined-speech-decoding) [wiki: isca-duraisamy26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duraisamy26_interspeech/article.md)
7. <a id="ref-7"></a>Tanaka, T., Uehara, T., Tanaka, Y. “Dimensionality reduction of sample covariance matrices by graph Fourier transform for motor imagery brain-machine interface.” *2016 IEEE Statistical Signal Processing Workshop (SSP)*, 2016, 1-5. doi:[10.1109/SSP.2016.7551798](https://doi.org/10.1109/SSP.2016.7551798). Graph Fourier reduction in a motor-imagery interface; cited by the target (its ref. [34]).
8. <a id="ref-8"></a>Qureshi, M. N. I., Min, B., Park, H., Cho, D., Choi, W., Lee, B. “Multiclass Classification of Word Imagination Speech With Hybrid Connectivity Features.” *IEEE Transactions on Biomedical Engineering*, 2018, 65(10), 2168-2177. doi:[10.1109/TBME.2017.2786251](https://doi.org/10.1109/TBME.2017.2786251). Prior; covariance-based connectivity and cross-correlation features with an extreme learning machine, five imagined words; cited by the target as its ref. [22].
9. <a id="ref-9"></a>Mohan, A., Anand, R. S. “Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models.” *Research Square preprint*, 2024. doi:[10.21203/rs.3.rs-4809756/v1](https://doi.org/10.21203/rs.3.rs-4809756/v1). Later; functional connectivity graphs as features to machine-learning models. [later] [wiki: doi-10.21203-rs.3.rs-4809756-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-4809756-v1/article.md)
10. <a id="ref-10"></a>Lee, J., Jo, H., Lee, S. “Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals.” *arXiv preprint*, 2024. arXiv:[2411.09243](https://arxiv.org/abs/2411.09243). Later; connectivity-based conventional models compared across frequency bands. [later] [wiki: arxiv-2411.09243](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09243/article.md)
