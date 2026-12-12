# Decoding Imagined Speech and Computer Control using Brain Waves

Abhiram Singh, Ashwin Gumaste. Journal of Neuroscience Methods 358, 109196, 2021 (first public November 2019). [arXiv:1911.04255](https://arxiv.org/abs/1911.04255) · [doi:10.1016/j.jneumeth.2021.109196](https://doi.org/10.1016/j.jneumeth.2021.109196)

## Verdict

On the Nguyen et al. dataset the paper [[1]](#ref-1) reported the highest vowel and short-word means of its time, 58.6% and 60.35% against 49.0% and 50.1% [[2]](#ref-2), but its folds split each trial's three imagery repetitions over training and test while the comparator held out whole trials; it was below earlier values on short versus long (78.5% against 80.1%) and long words (69.43% against 80.0% on one 80/20 split [[3]](#ref-3)), and today the same data give mean kappa 0.78 on vowels under whole-trial testing [[4]](#ref-4), against about 0.38 here<!--calc-->. The decoder (M06) is standard: every part but the bagged network was already in use (Appendix). Evaluation (M12) is behind: the claimed 9- and 11-point margins rest on a split that a [later] re-analysis of the same data shows inflates tangent-space accuracy [[5]](#ref-5). Computer control (M13) is behind: mouse clicks picked recorded test trials (§5.1), while 3 of 21 earlier imagined-speech decoders were used online (Appendix), one by the dataset's own authors [[6]](#ref-6).

## Against the field, component by component

### M06 Decoder: tangent-space covariance with a bagged network

**Usual approach:** 16 of 21 earlier imagined-speech decoders use per-channel, CSP or source features without a covariance descriptor and a shallow classifier (Appendix). The paper keeps the comparator's tangent space and replaces its relevance vector machine with bagged one-hidden-layer networks.

**State of the art:** On the same dataset a 2021 [later] decoder testing whole trials reports mean kappa 0.78 on vowels and 0.75 on short words [[4]](#ref-4); on vowels that is about 85% accuracy against 58.6% here<!--calc-->.

Covariance descriptors appear in 5 of the 21 earlier decoders, tangent vectors in 2, covariance fed to neural networks in 3 and bagging in 1 (Appendix): Nguyen et al. already reduce tangent vectors with PCA (§5.2) [[2]](#ref-2), Saha and Fels feed covariance to CNN and LSTM branches on this dataset [[3]](#ref-3), and Torres-García et al. bag random forests [[7]](#ref-7). The authors' own ablation finds PCA and bagging hurting three of five short-word subjects (§4.1.6). Verdict: standard.

### M12 Evaluation: the test unit behind the margin

**Usual approach:** 4 of the 21 earlier decoders are confirmed to test whole trials or separate online runs (Appendix), the comparator among them with 270 training and 30 test trials per fold [[2]](#ref-2). Here 900 repetition samples per subject, three per trial, are shuffled within class into stratified 10-fold splits (§3.1, §4.1.1), with no grouping by trial.

**State of the art:** A 2026 [later] re-analysis of the same data finds tangent-space medians of 0.89 with stratified folds, 0.74 with trial-grouped folds and 0.55 after imagery [[5]](#ref-5).

This undoes the abstract's 11% and 9% margins: the comparator values are copied (Table 5 caption), come from whole held-out trials and, for vowels, from eight subjects against six here (§3.1), and the paired tests (§4.1.5) pair different fold schemes. The 9.6- and 10.25-point gains are smaller than the 15-point drop the re-analysis attributes to ungrouped folds<!--calc-->; its segments overlap and these repetitions do not, so only the direction carries over. Verdict: behind; yardstick, the best comparable work [[2]](#ref-2).

### M13 Device: computer control through a finite-state interface

**Usual approach:** 18 of 21 earlier decoders are offline analyses (Appendix). In the paper's partial online setting, as the authors state, a mouse click selects a recorded test trial (§5.1).

**State of the art:** A 2024 [later] study ran binary syllable-imagery control online with 20 participants at 55.7% [[8]](#ref-8).

Earlier online use (Appendix): imagined phonemes moved an ECoG cursor at 68–91% final target accuracy [[9]](#ref-9); twelve participants answered yes/no questions by covert speech in EEG, yes versus no at 69.3% [[10]](#ref-10); eight participants controlled a simulated robot swarm by imagining a long and a short word with motor imagery [[6]](#ref-6). The first-control claim (§1) holds for the state machine as a design only; nobody drove it with imagined speech. Verdict: behind; yardstick, the best comparable work [[6]](#ref-6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class-label supervision | – | standard |
| M03 Training and adaptation | Per-subject training; hidden size by cross-validation | Per-subject calibration | – | standard |
| M04 Use-time action | Cued covert vowels and words; imagery vs rest | Cued imagined speech | – | standard |
| M05 Sensors | 60-channel scalp EEG, 256 Hz, 8-70 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Covariance, tangent space, PCA, bagged one-hidden-layer ANN | No covariance descriptor, shallow classifier (16) | Same dataset, whole-trial 10-fold: vowels kappa 0.78 [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | standard |
| M08 Output | Class label mapped to state-machine actions | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | Undo by a long-word decision, not run online | None | – | not applicable |
| M11 Reference construction | Cued class label | Cue as reference | – | standard |
| M12 Evaluation | Stratified 10-fold over three repetition samples per trial | Whole trials or separate runs held out (4) | Trial-grouped vs stratified folds on the same data, median 0.74 vs 0.89 [[5]](#ref-5) [later] | behind |
| M13 Device and cost | State-machine interface replaying recorded test trials | Offline analysis (18) | Online syllable-imagery control, 20 participants, 55.7% [[8]](#ref-8) [later] | behind |

## Where the claims outrun the evidence

- The 21 bits per minute use a = 0.95, subject s9 on long words versus rest, with T = 2 s (§4.1.7). The interface needs short-versus-long decisions, 78.5% on average (Table 7): about 7.5 bits per minute, 5.0 with the decision second of §2.1.4<!--calc-->.
- The abstract's mean 85% (long versus short) and 94% (imagery versus rest) are subject s9 (§4.1.5, Table 3); the means are 78.5% (Table 7) and 0.8033 to 0.858 (Table 2). Imagery samples carry a visual cue, rest samples none (§4.1.3).
- "Highest accuracy across all the IS classification tasks" (§4.1.5) ignores Nguyen et al.'s 80.1% on short versus long [[2]](#ref-2).

## What the field needs next

- M12: both tangent-space classifiers on identical subjects with trial-grouped folds and a post-imagery control [[5]](#ref-5).
- M13: the state machine run online with EEG, rate counted from decisions actually made.

## Questions for the authors

- Did repetitions of one trial fall in both training and test folds?
- How many networks were bagged, with which seeds, and was the hidden size chosen apart from the test folds?
- Which three vowel subjects were rejected, given that Nguyen et al. report eight?

## Appendix: literature search

Population for all three topics: decoders of imagined, covert, inner or internal speech from human electrophysiological recordings (scalp EEG, MEG, ECoG) first public before 2019-05-08 (target first public 2019-11-08; [concurrent] to 2020-05-08). 276 candidates with an include or exclude decision each (keyword population of the topic tables, the decoders the target cites, and electrophysiological priors of earlier topic tables); 21 prior unique studies included, DaSalla et al. 2009 among them without source text; 8 [concurrent] and 1 with month unresolved excluded; reviews, subject identification, synthetic-data simulation and analyses without a decoder excluded; versions once. Design counts are pattern match over the main text, each hit checked in context.

M06, covariance-tangent-space-features-imagined-speech-eeg. Inclusion rule: per-trial channel covariance used as decoder input or descriptor, classifier family, PCA on tangent vectors and bagged ensembles; covariance only inside CSP counts as CSP. Keyword population 167 unique studies (pattern match, all years). Among the 21 prior: no covariance descriptor 16; covariance descriptor 5; tangent vectors 2; PCA on tangent vectors 1; neural-network classifier 5; covariance fed to a neural network 3; bagged ensemble 1; tangent space with a neural network 0. Read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7) (prior), [[4]](#ref-4) (state of the art, [later]); [[5]](#ref-5) ([later]). Known-item recall 0.0 for the keyword population (the two cited decoders with source text, Nguyen et al. 2017 and Min et al. 2016, enter through the extension; the topic table's earlier value, 0.25, used other seeds).

M12 (same population, classified under the M13 topic). Test unit confirmed as whole trials or separate online runs in 4 of 21.

M13, online-imagined-speech-eeg. Inclusion rule: decoder used online with feedback by a person, against offline analysis or replay of recorded trials. Keyword population 167 unique studies (pattern match, all years). Among the 21 prior: offline only 18; online with users 3. Read: [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6) (prior), [[8]](#ref-8) (state of the art, [later]). Known-item recall 0.0 for the keyword population, as for M06 (the topic table's earlier value, 0.5, used other seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-and-computer-control-using-brain-waves.bib](decoding-imagined-speech-and-computer-control-using-brain-waves.bib).

1. <a id="ref-1"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *Journal of Neuroscience Methods*, 2021, 358, 109196. doi:[10.1016/j.jneumeth.2021.109196](https://doi.org/10.1016/j.jneumeth.2021.109196). arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). Target. [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the dataset and comparator; whole-trial 10-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33, 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; same dataset; covariance input to neural networks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
4. <a id="ref-4"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Later; same dataset; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
5. <a id="ref-5"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; same-dataset re-evaluation of fold grouping (M12). [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
6. <a id="ref-6"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLOS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). Prior; authors of the target dataset; online control with imagined words and motor imagery (M13). [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
7. <a id="ref-7"></a>Torres-García, A. A., Reyes-García, C. A., Villaseñor-Pineda, L. “Toward a Silent Speech Interface Based on Unspoken Speech.” *Proc. International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS)*, 2012. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; bagged random forests on unspoken-speech EEG (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/toward-a-silent-speech-interface-based-on-unspoken-speech) [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
8. <a id="ref-8"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables.” *Brain Sciences*, 2024, 14(3), 196. doi:[10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196). Later; state of the art for M13. [later] [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md)
9. <a id="ref-9"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; online cursor control by imagined phonemes (M13). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md)
10. <a id="ref-10"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; Chapter 4 reproduces the 2017 online EEG covert-speech study (M13). [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
