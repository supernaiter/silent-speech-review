# Decoding Imagined Speech and Computer Control using Brain Waves

Abhiram Singh, Ashwin Gumaste. Journal of Neuroscience Methods 358, 109196, 2021 (first public November 2019). [arXiv:1911.04255](https://arxiv.org/abs/1911.04255) · [doi:10.1016/j.jneumeth.2021.109196](https://doi.org/10.1016/j.jneumeth.2021.109196)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery, no user training | Prompted imagery |  | ● Standard (Dataset protocol of Nguyen et al.) |
| M02 Teacher signal | Class labels only | Class-label supervision |  | ● Standard (No auxiliary signal.) |
| M03 Train / calibrate | Per-subject training; hidden size by cross-validation | Per-subject calibration |  | ● Standard (No selection data named apart from test folds.) |
| M04 Use-time act | Cued covert vowels and words; imagery vs rest | Cued imagined speech |  | ● Standard (Cue presence confounds imagery vs rest.) |
| M05 Sensing | 60-channel scalp EEG, 256 Hz, 8-70 Hz | Scalp EEG |  | ● Standard (Three vowel subjects and one per other task rejected for channel mismatch.) |
| M06 Decoding | Covariance, tangent space, PCA, bagged one-hidden-layer ANN | No covariance descriptor | 16 of 21 | ● Standard (Covariance tangent vectors and PCA from the comparator; covariance-fed networks and bagging already used.) |
| M07 Runtime aids | None (closed set) | No lexicon |  | ● Standard (Closed class set.) |
| M08 Output | Class label mapped to state-machine actions | Class label |  | ● Standard (Binary decisions drive crop, switch and undo actions.) |
| M09 Confirmation | None | None |  | – Not applicable (No live use.) |
| M10 Correction | Undo by a long-word decision, not run online | None |  | – Not applicable (Designed, not run with users.) |
| M11 Eval reference | Cued class label | Cue as reference |  | ● Standard (Labels from the cue.) |
| M12 Evaluation | Stratified 10-fold over three repetition samples per trial | Whole trials or runs held out, where stated |  | ▼ Behind (Margins not established; yardstick the best comparable work (comparator plus three online studies).) |
| M13 Hardware & limits | State-machine interface replaying recorded test trials | Offline analysis | 18 of 21 | ▼ Behind (3 of 21 earlier decoders were used online, none cited; yardstick the best comparable work.) |

</details>

## Verdict

On the Nguyen et al. dataset the paper [[1]](#ref-1) was below the best earlier result on all four tasks: its vowel and short-word means, 58.6% and 60.35%, beat the whole-trial comparator's 49.0% and 50.1% [[2]](#ref-2) but not an earlier deep network's roughly 70–85% and 72–88% per subject (Fig. 2, one 80/20 split [[3]](#ref-3)), and it trailed on short versus long (78.5% against 80.1% [[2]](#ref-2)) and long words (69.43% against 77.8% on the shared subjects<!--calc-->); today the same data give mean kappa 0.78 on vowels under whole-trial testing [[4]](#ref-4), against 0.38 here (Table 8). The decoder (M06) is standard: every part but the bagged network was already in use (Appendix). Evaluation (M12) is behind: the claimed 9- and 11-point margins compare folds that split each trial's three imagery repetitions with whole-trial folds, a split a [later] re-analysis shows inflates accuracy on these data [[5]](#ref-5). Computer control (M13) is behind: mouse clicks picked recorded test trials (§5.1), while 3 of 21 earlier imagined-speech decoders, none cited, were used online (Appendix), one by the dataset's own authors [[6]](#ref-6).

## Against the field, component by component

### M06 Decoder: tangent-space covariance with a bagged network

**Usual approach:** 16 of 21 earlier imagined-speech decoders use no covariance descriptor (Appendix). The paper swaps the comparator's relevance vector machine for bagged one-hidden-layer networks.

**State of the art:** On the same dataset a 2021 [later] decoder testing whole trials reports mean kappa 0.78 on vowels and 0.75 on short words [[4]](#ref-4); on vowels that is about 85% accuracy against 58.6% here<!--calc-->.

Of the 21 earlier decoders, 5 use covariance descriptors, 2 tangent vectors, 3 covariance-fed networks and 1 bagging (Appendix): Nguyen et al. already reduce tangent vectors with PCA (§5.2) [[2]](#ref-2), Saha and Fels feed covariance to CNN and LSTM branches on this dataset [[3]](#ref-3), and Torres-García et al. bag random forests [[7]](#ref-7). Their own ablation finds PCA and bagging hurting three of five short-word subjects (§4.1.6). Verdict: standard.

### M12 Evaluation: the test unit behind the margin

**Usual approach:** Where the test unit is stated, earlier decoders hold out whole trials or separate online runs: 4 of 21 confirmed, 16 not stated, 1 with segment samples (Appendix); the comparator uses 270 training and 30 test trials per fold [[2]](#ref-2). Here 900 repetition samples per subject, three per trial, are shuffled within class into stratified 10-fold splits (§3.1, §4.1.1), with no grouping by trial.

**State of the art:** A 2026 [later] re-analysis of the same data groups each trial's segments in one fold: pooled two-class medians fall from 0.89 to 0.74 on overlapping segments, still above chance [[5]](#ref-5).

The abstract's 11% and 9% margins (§1: 49.3% to 60.35%, 49.2% to 58.61%) are therefore not established: the comparator values are copied (Table 5 caption) from whole held-out trials, Table 7 uses means over more subjects (eight, six and six against six, five and five, §3.1), and the paired tests pair fold schemes (§4.1.5). The re-analysis gives the direction of the bias, not its size here. The rule is met by the comparator and the three online studies below. Verdict: behind; yardstick, the best comparable work [[2]](#ref-2).

### M13 Device: computer control through a finite-state interface

**Usual approach:** 18 of 21 earlier decoders are offline analyses (Appendix). In the paper's partial online setting, as the authors state, a mouse click selects a recorded test trial (§5.1).

**State of the art:** A 2024 [later] study ran closed-loop binary syllable-imagery control with 20 participants at 55.7% (chance 50%) [[8]](#ref-8).

Earlier online use (Appendix): imagined phoneme versus rest moved an ECoG cursor at 73% and 69% in two patients (chance 46.2%) [[9]](#ref-9); twelve participants answered yes/no questions by covert speech in EEG, yes versus no at 69.3% [[10]](#ref-10); eight participants steered a simulated robot swarm by imagining a long and a short word, with motor imagery [[6]](#ref-6). The paper cites none of them; its first-control claim (§1) holds for the state machine as a design only, which nobody drove with imagined speech. Verdict: behind; yardstick, the best comparable work [[6]](#ref-6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class-label supervision | – | standard |
| M03 Training and adaptation | Per-subject training; hidden size by cross-validation | Per-subject calibration | – | standard |
| M04 Use-time action | Cued covert vowels and words; imagery vs rest | Cued imagined speech | – | standard |
| M05 Sensors | 60-channel scalp EEG, 256 Hz, 8-70 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Covariance, tangent space, PCA, bagged one-hidden-layer ANN | No covariance descriptor (16) | Same dataset, whole-trial 10-fold: vowels kappa 0.78 [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | standard |
| M08 Output | Class label mapped to state-machine actions | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | Undo by a long-word decision, not run online | None | – | not applicable |
| M11 Reference construction | Cued class label | Cue as reference | – | standard |
| M12 Evaluation | Stratified 10-fold over three repetition samples per trial | Whole trials or runs held out, where stated | – | behind |
| M13 Device and cost | State-machine interface replaying recorded test trials | Offline analysis (18) | Closed-loop binary syllable-imagery control, 20 participants, 55.7% (chance 50%) [[8]](#ref-8) [later] | behind |

## Where the claims outrun the evidence

- The 21 bits per minute use a = 0.95, subject s9 on long words versus rest, with T = 2 s (§4.1.7). The interface needs short-versus-long decisions, 78.5% on average (Table 7): about 7.5 bits per minute, 5.0 with the decision second of §2.1.4<!--calc-->.
- The abstract's mean 85% (long versus short) and 94% (imagery versus rest) are subject s9 (§4.1.5, Table 3); the means are 78.5% (Table 7) and 0.8033 to 0.858 (Table 2).
- "Highest accuracy across all the IS classification tasks" (§4.1.5) ignores Nguyen et al.'s 80.1% on short versus long [[2]](#ref-2).
- The short-versus-long contrast that drives the interface is the one a [later] re-analysis ties to word-duration confounds, with the other tasks near chance under grouped folds [[5]](#ref-5).

## What the field needs next

- M12: both tangent-space classifiers on identical subjects with trial-grouped folds and a post-imagery control [[5]](#ref-5).
- M13: the state machine run online with EEG.

## Questions for the authors

- Did repetitions of one trial fall in both training and test folds?
- How many networks were bagged, with which seeds, and was the hidden size chosen apart from the test folds?

## Appendix: literature search

Population for all three topics: decoders of imagined, covert, inner or internal speech from human electrophysiological recordings (scalp EEG, MEG, ECoG) first public before 2019-05-08 (target first public 2019-11-08; [concurrent] to 2020-05-08). 276 candidates with an include or exclude decision each (keyword population of the topic tables, the decoders the target cites, and electrophysiological priors of earlier topic tables); 21 prior unique studies included, DaSalla et al. 2009 among them on the account given by the target and by Nguyen et al.; 8 [concurrent] and 1 with month unresolved excluded; reviews, subject identification, synthetic-data simulation and analyses without a decoder excluded; versions once. Design counts are pattern match (keyword matches over the main text), each classified.

M06, covariance-tangent-space-features-imagined-speech-eeg. Inclusion rule: per-trial channel covariance used as decoder input or descriptor, classifier family, PCA on tangent vectors and bagged ensembles; covariance only inside CSP counts as CSP. Keyword population 167 unique studies (pattern match, all years). Among the 21 prior: no covariance descriptor 16; covariance descriptor 5; tangent vectors 2; PCA on tangent vectors 1; neural-network classifier 5; covariance fed to a neural network 3; bagged ensemble 1; tangent space with a neural network 0. Read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7) (prior), [[4]](#ref-4) (state of the art, [later]); [[5]](#ref-5) ([later]). Known-item recall 0.0 for the keyword population (topic table: 0.25).

M12 (same population, classified under the M13 topic). Test unit: whole trials or separate online runs confirmed in 4 of 21, segment samples 1, not stated 16.

M13, online-imagined-speech-eeg. Inclusion rule: decoder used online with feedback by a person, against offline analysis or replay of recorded trials. Keyword population 167 unique studies (pattern match, all years). Among the 21 prior: offline only 18; online with users 3. Read: [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6) (prior), [[8]](#ref-8) (state of the art, [later]). Known-item recall 0.0 for the keyword population (topic table: 0.5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *Journal of Neuroscience Methods*, 2021, 358, 109196. doi:[10.1016/j.jneumeth.2021.109196](https://doi.org/10.1016/j.jneumeth.2021.109196). arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). Target. [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the dataset and comparator; whole-trial 10-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33, 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; same dataset; covariance input to neural networks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
4. <a id="ref-4"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Later; same dataset; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
5. <a id="ref-5"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; same-dataset re-evaluation of fold grouping (M12). [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
6. <a id="ref-6"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLOS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). Prior; authors of the target dataset; online control with imagined words and motor imagery (M13). [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
7. <a id="ref-7"></a>Torres-García, A. A., Reyes-García, C. A., Villaseñor-Pineda, L. “Toward a Silent Speech Interface Based on Unspoken Speech.” *Proc. International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS)*, 2012. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; bagged random forests on unspoken-speech EEG (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/toward-a-silent-speech-interface-based-on-unspoken-speech) [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
8. <a id="ref-8"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables.” *Brain Sciences*, 2024, 14(3), 196. doi:[10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196). Later; state of the art for M13. [later] [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md)
9. <a id="ref-9"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; online cursor control by imagined phonemes (M13). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md)
10. <a id="ref-10"></a>Sereshkeh, A. R., Trott, R., Bricout, A., Chau, T. “Online EEG Classification of Covert Speech for Brain-Computer Interfacing.” *International Journal of Neural Systems*, 2017, 27(8), 1750033. doi:[10.1142/S0129065717500332](https://doi.org/10.1142/S0129065717500332). Prior; online EEG covert yes/no BCI (M13); text read in the 2018 thesis that reproduces it. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)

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
- [`components/M06/covariance-tangent-space-features-imagined-speech-eeg.csv`](../../components/M06/covariance-tangent-space-features-imagined-speech-eeg.csv): M06 topic "covariance-tangent-space-features-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 6, 3 read in full)
- [`components/M13/online-imagined-speech-eeg.csv`](../../components/M13/online-imagined-speech-eeg.csv): M13 topic "online-imagined-speech-eeg", every candidate paper with its decision (6075 slot-filled, 167 pattern match, usual design in 112, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder and word addition are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
