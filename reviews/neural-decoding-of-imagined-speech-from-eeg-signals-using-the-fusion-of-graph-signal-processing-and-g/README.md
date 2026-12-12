# Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques

Aref Einizade, Mohsen Mozafari, Shayan Jalilpour, Sara Bagheri, Sepideh Hajipour Sardouie. Neuroscience Informatics 2(3):100091, 2022 (available online 30 June 2022). DOI: [10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined words (rock, paper, scissors) or rest | Cued imagined words |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Rest stage per subject; word stage trained on the other 14 subjects | Per-subject training |  | ● Standard (The two-stage advantage rests on Table 3, which disagrees with Sec. 4.) |
| M04 Use-time act | Offline; 100 trials per subject, 25 per class, four classes | Offline cued imagined words, closed set |  | ● Standard (–) |
| M05 Sensing | 64-channel scalp EEG at 2400 Hz; 16 of 63 channels kept by Fisher scores | Scalp EEG, full cap or a priori subset |  | ● Standard (–) |
| M06 Decoding | Wavelet and spectral features plus graph Fourier projection and smoothness-learned graphs; two RBF SVMs fused by maximum score; rest stage, then words | Of 76 classified prior decoders: per-channel features, no cross-channel estimator | 65 of 8,995 | ▲ Ahead (First graph Fourier and learned-graph features for imagined speech; an earlier graph neural network failed; no ablation isolates the gain.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (Closed set.) |
| M08 Output | One of four class labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Within-subject 10-fold cross-validation; tests against the two feature sets only | Within-subject k-fold cross-validation |  | ● Standard (Table 1 spreads conflict with Table 3; no test against CSP.) |
| M13 Hardware & limits | Offline analysis | Offline analysis |  | ● Standard (–) |

</details>

## Verdict

The 50.10% headline on four classes (three imagined words plus rest, 15 subjects, chance 25%) [[1]](#ref-1) is level with, and does not exceed, the best earlier result on the same competition recordings, 51.90% ± 2.73 for a CSP and stacking-ensemble decoder over 10 participants [[2]](#ref-2), which the paper does not cite; subject count and evaluation protocol differ, and no later decoder reports on these recordings. The changed component, graph signal processing features (a graph Fourier projection on electrode geometry) and graphs learned under a smoothness prior used as features, is ahead by design: of 76 classified earlier imagined-speech decoders, 1 trains a graph neural network, which its authors judged unsuitable [[3]](#ref-3), 10 feed a connectivity matrix, and none uses graph Fourier or learned-graph features (Appendix). The credit is for the design, not a shown gain: the learned-graph features alone score 46.10%, below the other feature set (47.86%) and CSP (47.10%) (Table 1), and no condition isolates the graph Fourier features. Table 1's standard deviations of 0.24 to 0.56 points cannot be across-subject spreads when Table 3's per-subject accuracies run from 41% to 62%.

## Against the field, component by component

### M06 Decoder: graph signal processing and learned-graph features

**Usual approach:** Of 76 classified imagined-speech decoders first public before December 2021, 65 use per-channel features or spatial filters with no cross-channel estimator, 10 feed a covariance, coherence or correntropy matrix [[4]](#ref-4) [[5]](#ref-5) [[6]](#ref-6), 1 a graph neural network [[3]](#ref-3), and none graph Fourier or learned-graph features (Appendix). The paper projects the 63 channels onto 16 graph Fourier components of the electrode-distance graph and learns one graph per trial from autoregressive coefficients under a smoothness prior [[7]](#ref-7), whose upper triangle enters an RBF SVM (Sec. 3.2, 3.3).

**State of the art:** On these recordings the best result remains the earlier 51.90% ± 2.73 (10 participants) [[2]](#ref-2). The most recent imagined-speech graph decoder, graph attention with gradient reversal (2026), reaches 31.20% on five words under leave-one-subject-out testing on other recordings [[8]](#ref-8) [later], a different class set and protocol.

Graph Fourier reduction already existed in motor-imagery interfaces [[9]](#ref-9), as the paper notes (Sec. 1). The closest earlier designs are the covariance and cross-correlation connectivity of Qureshi et al. [[10]](#ref-10), which the paper names (Sec. 1), and a graph neural network on covert-speech EEG whose authors found it unsuitable for time series [[3]](#ref-3); the target is the first graph design competitive with its own CSP baseline. Ahead by design. In function the learned graph is one more connectivity matrix fed to a shallow classifier, and the weakest input tested (Table 1). The gain sits only in the fusion: 2.24 points over the better single set, a 4.7% relative change<!--calc-->, while one subject's 100 trials carry a binomial standard error near 5 points<!--calc-->. The three-word stage reaches about 41% against 33.3% chance (Fig. 8)<!--calc-->, and the authors concede that the word connectivity maps are not very discriminative (Fig. 11).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words (rock, paper, scissors) or rest | Cued imagined words | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Rest stage per subject; word stage trained on the other 14 subjects | Per-subject training | – | standard |
| M04 Use-time action | Offline; 100 trials per subject, 25 per class, four classes | Offline cued imagined words, closed set | – | standard |
| M05 Sensors | 64-channel scalp EEG at 2400 Hz; 16 of 63 channels kept by Fisher scores | Scalp EEG, full cap or a priori subset | – | standard |
| M06 Processing and decoding | Wavelet and spectral features plus graph Fourier projection and smoothness-learned graphs; two RBF SVMs fused by maximum score; rest stage, then words | Of 76 classified prior decoders: per-channel features, no cross-channel estimator (65) | 51.90% ± 2.73, same four classes, 10 participants [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four class labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Within-subject 10-fold cross-validation; tests against the two feature sets only | Within-subject k-fold cross-validation | – | standard |
| M13 Device and cost | Offline analysis | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Table 1 never runs the classical features alone, yet the Abstract says graph features "can highly improve" on them; they are pooled with the graph Fourier features (Sec. 3.3).
- Sec. 5 claims "superior accuracy performance and robustness" over CSP on a 3.0-point margin with no significance test (Table 2), while the CSP-based competition winner on the same recordings scored 51.90% [[2]](#ref-2)<!--calc-->.
- The fusion is significant against both single sets in 8 of 15 subjects; the paper's 10 (Fig. 6) and "almost 12" (Sec. 4) are the counts against each set alone (Table 2)<!--calc-->.
- Table 1 gives standard deviations of 0.24 to 0.56 points over subjects (Sec. 4); Table 3's GraphIS column has a standard deviation near 6.1 points and a mean of 49.8%<!--calc-->.
- Sec. 4 gives the one-step baselines as 41.30% subject-independent and 34.5% subject-dependent, yet Table 3's subject-independent column averages 33.9%<!--calc-->; the authors call their explanation "probably" right (Sec. 4).
- The electrode-graph decay parameter 0.4 was set "due to the cross-validation accuracy analysis" (Sec. 3.2) without saying whether test folds were excluded, and the channel ranking of Table 4 is computed from all trials and subjects.

## What the field needs next

- **M06:** an ablation on these recordings (classical features, then graph Fourier, then learned graphs) against the competition winner's CSP pipeline [[2]](#ref-2) and channel covariance [[4]](#ref-4), with paired tests across subjects.
- **M03:** the cross-subject word stage against a within-subject word stage on identical folds, since the two-stage gain rests on Table 3, which contradicts the text.
- **M12:** repeated shuffled cross-validation with across-subject spread and per-subject chance bounds.

## Questions for the authors

- What do the Table 1 standard deviations describe?
- Which scenario does Table 3's second column report, and how does it give 41.30%?
- What do the classical features reach alone?
- Was the graph decay parameter chosen on folds without the test trials?

## Appendix: literature search

Window: prior = first public before 2021-12; [concurrent] 2021-12 to 2022-12; [later] after 2022-12 (target available online 2022-06-30; no earlier version found).

- M06, imagined-speech-eeg-graph-network-decoder. Inclusion rule: decoders of imagined, covert, inner or silent speech from human electrophysiological recordings (scalp EEG, MEG, ECoG, depth), first public before 2021-12, versions merged by title: the 58-study prior population of the connectivity-input topic table (before 2021-03, every candidate decided), the 9 decoders first public 2021-03 to 2021-11 in the same search, the 10 decoders the target cites that lie outside the collection, and 3 further decoders outside the collection [[2]](#ref-2) [[3]](#ref-3) [[11]](#ref-11); design compared: how cross-channel structure enters the decoder (none; a connectivity matrix; a graph network; graph Fourier or learned-graph features). Slot-filled: 7,345 unique studies; keyword match: 26 unique studies (records and main text), plus a main-text search of all source texts for graph terms together with imagined-speech and EEG terms (60 records; decoders with an electrode graph first public before 2022-12 other than the target: 0) and a bibliographic search for graph and iBCIC2020 decoders. Prior designs (of 80; 76 labelled study by study, 4 cited by the target without their features and unclassified): per-channel features without a cross-channel estimator 65, connectivity matrix 10 (covariance 6, coherence 2, covariance and cross-correlation 1, correntropy spectral density 1), graph neural network 1, graph Fourier or learned-graph features 0. Same recordings: 1 prior decoder [[2]](#ref-2). [Concurrent]: a functional-network feature decoder for imagined vowels [[12]](#ref-12). Target reference list: closest prior Qureshi et al. [[10]](#ref-10); graph sources [[9]](#ref-9) [[7]](#ref-7); same group: no earlier speech decoder. Known-item recall 1.0 (5 of 5 decoders the target cites that are in the collection). Read at the deciding passage: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2) and [[3]](#ref-3) (abstracts); [later] graph or connectivity decoders: [[13]](#ref-13), [[14]](#ref-14), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Einizade, A., Mozafari, M., Jalilpour, S., Bagheri, S., Hajipour Sardouie, S. “Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques.” *Neuroscience Informatics*, 2022, 2(3), 100091. doi:[10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091). Target. Version of record, available online 30 June 2022. [wiki: doi-10.1016-j.neuri.2022.100091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuri.2022.100091/article.md)
2. <a id="ref-2"></a>Hamedi, N., Samiei, S., Delrobaei, M., Khadem, A. A. “Imagined Speech Decoding From EEG: The Winner of 3rd Iranian BCI Competition (iBCIC2020).” *2020 27th National and 5th International Iranian Conference on Biomedical Engineering (ICBME)*, 2020, 101-105. doi:[10.1109/ICBME51989.2020.9319439](https://doi.org/10.1109/ICBME51989.2020.9319439). Prior; same four iBCIC2020 classes, 10 participants; mutual-information band choice, CSP, NCA selection and a stacking ensemble, 51.90% ± 2.73; not cited by the target.
3. <a id="ref-3"></a>Liu, S., Chan, J. “Testing the Effectiveness of CNN and GNN and Exploring the Influence of Different Channels on Decoding Covert Speech from EEG Signals.” *Proceedings of the 12th International Conference on Computational Systems-Biology and Bioinformatics (CSBio 2021), ACM*, 2021, 17-26. doi:[10.1145/3486713.3486733](https://doi.org/10.1145/3486713.3486733). Prior; graph neural network on 62-channel covert-speech EEG (ASU, KaraOne), judged unsuitable by its authors; not cited by the target.
4. <a id="ref-4"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; channel-covariance descriptors with a relevance vector machine, up to 70% for three imagined words on other recordings; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
5. <a id="ref-5"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; coherence, partial directed coherence, directed transfer function and transfer entropy as decoder input; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
6. <a id="ref-6"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; mean phase coherence and magnitude-squared coherence as input to a ResNet-50; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
7. <a id="ref-7"></a>Kalofolias, V. “How to learn a graph from smooth signals.” *Proceedings of the 19th International Conference on Artificial Intelligence and Statistics (AISTATS), PMLR 51*, 2016, 920-929. <https://proceedings.mlr.press/v51/kalofolias16.html> Graph-learning method used by the target (its ref. [38]).
8. <a id="ref-8"></a>Duraisamy, S., Leiva, L. A. “Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding.” *Proc. Interspeech 2026*, 2026, 4790-4795. doi:[10.21437/Interspeech.2026-2884](https://doi.org/10.21437/Interspeech.2026-2884). Later; graph attention with gradient reversal, leave-one-subject-out over 15 subjects, 31.20% on five words, other recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-invariant-dynamic-graph-modeling-for-cross-subject-eeg-imagined-speech-decoding) [wiki: isca-duraisamy26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duraisamy26_interspeech/article.md)
9. <a id="ref-9"></a>Tanaka, T., Uehara, T., Tanaka, Y. “Dimensionality reduction of sample covariance matrices by graph Fourier transform for motor imagery brain-machine interface.” *2016 IEEE Statistical Signal Processing Workshop (SSP)*, 2016, 1-5. doi:[10.1109/SSP.2016.7551798](https://doi.org/10.1109/SSP.2016.7551798). Graph Fourier reduction in a motor-imagery interface; cited by the target (its ref. [34]).
10. <a id="ref-10"></a>Qureshi, M. N. I., Min, B., Park, H., Cho, D., Choi, W., Lee, B. “Multiclass Classification of Word Imagination Speech With Hybrid Connectivity Features.” *IEEE Transactions on Biomedical Engineering*, 2018, 65(10), 2168-2177. doi:[10.1109/TBME.2017.2786251](https://doi.org/10.1109/TBME.2017.2786251). Prior; covariance-based connectivity and cross-correlation features with an extreme learning machine, five imagined words; cited by the target as its ref. [22].
11. <a id="ref-11"></a>Bakhshali, M. A., Khademi, M., Ebrahimi-Moghadam, A., Moghimi, S. “EEG signal classification of imagined speech based on Riemannian distance of correntropy spectral density.” *Biomedical Signal Processing and Control*, 2020, 59, 101899. doi:[10.1016/j.bspc.2020.101899](https://doi.org/10.1016/j.bspc.2020.101899). Prior; cross-channel correntropy spectral density matrices with a Riemannian-distance classifier; not cited by the target.
12. <a id="ref-12"></a>Bakhshali, M. A., Khademi, M., Ebrahimi-Moghadam, A. “Investigating the neural correlates of imagined speech: An EEG-based connectivity analysis.” *Digital Signal Processing*, 2022, 123, 103435. doi:[10.1016/j.dsp.2022.103435](https://doi.org/10.1016/j.dsp.2022.103435). Concurrent; functional connectivity networks with graph-theory features and an SVM, imagined vowels. [concurrent]
13. <a id="ref-13"></a>Mohan, A., Anand, R. S. “Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models.” *Research Square preprint*, 2024. doi:[10.21203/rs.3.rs-4809756/v1](https://doi.org/10.21203/rs.3.rs-4809756/v1). Later; functional connectivity graphs as features to machine-learning models; published as Brain Topography 38(2), 2025. [later] [wiki: doi-10.21203-rs.3.rs-4809756-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-4809756-v1/article.md)
14. <a id="ref-14"></a>Lee, J., Jo, H., Lee, S. “Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals.” *arXiv preprint*, 2024. arXiv:[2411.09243](https://arxiv.org/abs/2411.09243). Later; connectivity-based conventional models compared across frequency bands; version of record: 2025 13th International Winter Conference on Brain-Computer Interface (BCI), doi:10.1109/BCI65088.2025.10931366. [later] [wiki: arxiv-2411.09243](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09243/article.md)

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
- [`components/M06/imagined-speech-eeg-graph-network-decoder.csv`](../../components/M06/imagined-speech-eeg-graph-network-decoder.csv): M06 topic "imagined-speech-eeg-graph-network-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Based Multiword Imagined Speech Classification for Persian Words](../eeg-based-multiword-imagined-speech-classification-for-persian-words/) (2022). No shared measure: 32% for six Persian words plus rest on private EEG, up to 88% when each class comes from a different recording, a recording-time confound the paper's own results reveal.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
