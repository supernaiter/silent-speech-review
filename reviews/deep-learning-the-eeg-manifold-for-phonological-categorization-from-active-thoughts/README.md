# Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts

Pramit Saha, Sidney Fels, Muhammad Abdul-Mageed. ICASSP 2019, pp. 2762-2766 (first public April 2019). [arXiv:1904.04358](https://arxiv.org/abs/1904.04358) · [doi:10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | KARA ONE cued imagery | Cued imagery |  | ● Standard (Prompt presented, then imagined (Sec. 3.1).) |
| M02 Teacher signal | Binary labels; reconstruction-only autoencoder | Class labels |  | ● Standard (Autoencoder stage as in the AAAI-19 abstract.) |
| M03 Train / calibrate | Pooled training; settings from a pooled split | Supervised training |  | ● Standard (Held-out subjects inside the selection split (Sec. 3.2).) |
| M04 Use-time act | Cued imagined speech, offline | Cued imagined speech |  | ● Standard (No online use.) |
| M05 Sensing | KARA ONE scalp EEG; covariance-based channel rejection | Scalp EEG |  | ● Standard (Rejection threshold and retained channel count not given (Sec. 2.2).) |
| M06 Decoding | Cross-covariance → 2-D CNN and LSTM → autoencoder → boosted trees | Features + shallow classifier, 19 of 27 prior (source text and published lists) |  | ● Standard (Hierarchy and input from the AAAI-19 abstract; new parts not isolated (Table 2).) |
| M07 Runtime aids | None | No lexicon |  | ● Standard (Closed binary sets.) |
| M08 Output | Binary labels | Class label |  | ● Standard (No token output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | KARA ONE prompts mapped to five categories | Prompt identity |  | ● Standard (Prompt-to-class mapping and class counts not listed (Sec. 3.1).) |
| M12 Evaluation | LOSO without chance or majority reference | Chance term, 8 of 10 prior with text (mention count) |  | ▼ Behind (Comparator C/V value below chance; settings chosen on a split drawn from all 14 subjects.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (No device or latency study.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06) and evaluation (M12). M06 is standard: the cross-covariance input and the CNN, LSTM and autoencoder hierarchy are in the same group's AAAI-19 abstract [[2]](#ref-2), and the new parts (2-D convolution, boosted trees, channel rejection) are never isolated (Table 2). M12 is behind the best comparable work [[3]](#ref-3): the leave-one-subject-out results (Table 3) carry no chance reference and Fig. 4's kappa uses 50% on the pooled split, while a constant majority answer scores about 64% on three tasks and 82% on two (inference). Against that floor the 77.9% mean is about 7 points above a constant guess (inference), the claimed 22.5% gain rests on a comparator C/V value below chance (Table 3), and settings were chosen on a pooled split drawn from all 14 subjects (§3.2). Under leave-one-subject-out with spoken-phase EEG added in training, Sharon and Murthy [later] reach a mean of 80.88% (inference) [[4]](#ref-4).

## Against the field, component by component

### M06 Decoder: covariance input, CNN, LSTM, autoencoder, trees

**Usual approach:** Hand-crafted features and a shallow classifier: 19 of 27 prior scalp-EEG imagined-speech decoders (10 from source text, 17 as the target's §1 and published lists give them; Appendix), as the authors note (§1). Three use a deep network, including Zhao and Rudzicz [[5]](#ref-5) and the group's AAAI-19 abstract; three feed a covariance or cross-correlation matrix to the classifier, among them Nguyen et al. [[6]](#ref-6) (Appendix).

**State of the art:** Sharon and Murthy (2020) [later], same five tasks, 14 subjects, leave-one-subject-out, spoken-phase EEG used only in training: 75.64, 76.5, 89.39, 82.58 and 80.30% for bilabial, nasal, C/V, /uw/ and /iy/ (Table 1) [[4]](#ref-4), with no chance or majority reference; their mean, 80.88%, is 3.0 points above the paper's 77.90% (inference).

§2.2 calls the input "essentially different" from the earlier "per-channel 1-D covariance". The AAAI-19 abstract, [concurrent] by date but cited by the target as its prior work, defines the same lagged cross-covariance between any two electrodes, labels the input 64x64 (Fig. 1) and uses the same "three supervised and single unsupervised learning step" [[2]](#ref-2). What changes is 2-D for 1-D convolution, boosted trees (§3.2) for a softmax head, and channel rejection by cross- against auto-covariance with no threshold (§2.2). Table 2 names no classifier per row, so the 14.45-point gain over CNN+LSTM credited to the autoencoder (§3.3) is not separated from the trees. The authors concede the CNN is "heavily biased" toward the larger class (§3.3). Verdict: standard.

### M12 Evaluation: chance, comparators, selection

**Usual approach:** 8 of 10 prior decoders with source text carry a chance term (4 read and confirmed; term search, mention count; 17 unclassified, Appendix); the paper gives kappa only on the pooled split (Fig. 4).

**State of the art:** Carvalho et al. (2024) [later] score the KARA ONE binary problems by AUC because "most of which are unbalanced", select on the other participants and find subject-independent decoding not significantly above chance (Bonferroni alpha 0.0125) [[7]](#ref-7).

Fig. 4 is kappa against 50%: (87.96 − 50)/50 is the C/V "above-chance accuracy" 75.92 (§3.3, inference). Taking categories from each prompt's phonemes (4, 4, 2, 2 and 4 positive prompts of 11) and near-equal trials, majority rates are about 63.6% (bilabial, nasal, /iy/) and 81.8% (C/V, /uw/), so held-out C/V (85.23%) and /uw/ (81.99%) sit 3.4 and 0.2 points above a constant guess (inference). The Zhao and Rudzicz comparator has 18.08% on C/V (Table 3), below chance; without C/V the mean gain over it falls from 22.51 to 11.35 points (inference). The rule is met by four earlier read decoders that reference chance on their headline accuracy, which Table 3 lacks: Deng et al. [[8]](#ref-8), Yoshimura et al. [[9]](#ref-9), Nguyen et al. and Rezazadeh Sereshkeh et al.; the best comparable, Rezazadeh Sereshkeh et al., sets a binomial 95% chance bound of 57.8% for binary covert-speech problems. Yardstick: best comparable work. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | KARA ONE cued imagery | Cued imagery | – | standard |
| M02 Training-only supervision | Binary labels; reconstruction-only autoencoder | Class labels | – | standard |
| M03 Training and adaptation | Pooled training; settings from a pooled split | Supervised training | – | standard |
| M04 Use-time action | Cued imagined speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | KARA ONE scalp EEG; covariance-based channel rejection | Scalp EEG | – | standard |
| M06 Processing and decoding | Cross-covariance → 2-D CNN and LSTM → autoencoder → boosted trees | Features + shallow classifier, 19 of 27 prior (source text and published lists) | 5 binary tasks, LOSO, 14 subjects, spoken-phase EEG in training: mean 80.88% (inference) [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | None | No lexicon | – | standard |
| M08 Output | Binary labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | KARA ONE prompts mapped to five categories | Prompt identity | – | standard |
| M12 Evaluation | LOSO without chance or majority reference | Chance term, 8 of 10 prior with text (mention count) | AUC; subject-independent not above chance [[7]](#ref-7) [later] | behind |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- Table 1 settings come from a grid search on the PHASE-ONE development set, which "randomly shuffled" signals from all 14 individuals (§3.2); PHASE-TWO reuses them, so each test subject took part in selection (inference).
- §4 calls earlier work mostly subject-dependent, yet §3.2 matches "the previous methods reported on the same dataset"; Table 3 gives no comparator protocol, and its 79.16 and 18.08 for Zhao and Rudzicz (/uw/, C/V) differ from the 80 to 91% of Carvalho et al. [[7]](#ref-7).
- "More reliability" (§3.3) is the spread across tasks (5.41% against 22.59% and 17.52%), not subjects; "significant" (Abstract) has no test.
- 14 participants, 11 presentations, 11 prompts (§3.1) give 1694 signals, not 1913 (§3.2) (inference).

## What the field needs next

- M12: leave-one-subject-out with selection inside the training subjects, per-subject spread, majority baselines and AUC.
- M06: under that protocol, ablate 1-D against 2-D convolution, softmax against trees, the autoencoder, and channel rejection.
- M11: a published prompt-to-category mapping with class counts.

## Questions for the authors

- Which prompts form each positive class, and what is the class balance in Table 3?
- Were the held-out subject's trials excluded from the grid search and from channel rejection?
- What are the per-subject accuracies and the channel-rejection threshold?

## Appendix: literature search

Shared setting for both topics: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2018-10 (target first public 2019-04, arXiv v1; [concurrent] 2018-10 to 2019-10; [later] after). 27 prior unique studies: 10 with source text and 17 without; seven priors from the target's references and the published 2019-06 list (D'Zmura 2009, Zhao and Rudzicz 2015, Sun and Qin 2016, González-Castañeda 2017, Ghane 2015, Balaji 2017, Cooney 2018) are added to the published 2019-04 list. The AAAI-19 abstract (January 2019) falls inside the window by date but is the same group's earlier work, cited by the target as its reference 17, and counts as a prior. Without source text, with designs as the target's §1 and the published study lists give them: DaSalla 2009, D'Zmura 2009, Brigham and Kumar 2010, Chi 2011, Wang 2013, Idrees and Farooq 2016, González-Castañeda 2017, Pawar and Dhage 2017, Balaji 2017, Qureshi 2018 and Cooney 2018 (shallow), Zhao and Rudzicz 2015 and Sree and Kavitha 2017 (deep), Rojas and Ramos 2016, Sun and Qin 2016 [[10]](#ref-10), Torres-García 2016 and Ghane 2015 (unclassified). Excluded: Kim 2014 (perception), Zhang 2018 (motor-imagery typing), Martin 2016 (intracranial). [concurrent]: Jahangiri and Sepulveda (2018-12), Nguyen et al. 2019 and the group's Interspeech 2019 paper. The scalp-EEG boundary follows the published M06 table and holds for both topics.

- M06 imagined-speech-eeg-word-classification (published topic table, appended). Inclusion rule: the shared setting; decoder stack classified as hand-crafted features with a shallow classifier, deep network (convolutional, recurrent, autoencoder or deep belief), other, or unclassified; covariance, cross-covariance or cross-correlation matrix as classifier input recorded separately, covariance used only for a projection a boundary case (Mohanchandra 2016). Counts: slot-filled 7,345 unique studies; topic term search 167 unique studies in 256 folders, each with a decision for this target (3 prior, 7 excluded, 246 not prior by date). Usual design: hand-crafted features with a shallow classifier 19 of 27 (term search; deep 3, other 1, unclassified 4). Covariance-type input 3 of 27 (Nguyen 2018 (online 2017-12), Qureshi 2018, AAAI-19; Nguyen counts as input because its covariance descriptors feed the classifier, where the CVC-vowel entry treats it as a boundary case; 11 classified, 16 unclassified; terms covariance, cross-correlation, connectivity, coherence); deep network on such input 1. KARA ONE binary phonological priors: Zhao and Rudzicz 2015 and Sun and Qin 2016. Read: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4). Known-item recall of the table, computed for an earlier target: 1.0.
- M12 imagined-speech-eeg-chance-reference (published topic table, appended). Inclusion rule: the shared setting; design compared: reported accuracy referenced to chance (stated level, binomial bound, test or kappa); also counted: a decoder scored on subjects held out of training. Counts: slot-filled 6,960 unique studies; topic term search 167 unique studies. Usual design: chance stated or tested, 8 of 10 with source text (term search, mention count; no chance term in Nasrabadi 2017 and AAAI-19; 17 unclassified). Decoder scored on held-out subjects: 1 of 10 (Suppes 1997); 17 unclassified; the subject-independent classifier of the Rezazadeh Sereshkeh thesis (Ch. 6) is date unresolved. Class-balance terms in 4 of 10, none setting a majority baseline. Read: [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7). Known-item recall of the table, computed for an earlier target: 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *Proc. IEEE ICASSP 2019*, 2019, 2762-2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Target. [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
2. <a id="ref-2"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33(01), 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Same group's earlier abstract (AAAI-19, January 2019), cited by the target as its reference 17; counted as a same-group prior; channel cross-covariance into parallel CNN and LSTM, autoencoder, fully connected classifier. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A., Trott, R., Bricout, A., Chau, T. “EEG Classification of Covert Speech Using Regularized Neural Networks.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2292-2300. doi:[10.1109/TASLP.2017.2758164](https://doi.org/10.1109/TASLP.2017.2758164). Prior; binary covert-speech EEG problems with binomial chance bounds; reproduced as Ch. 3 of the first author's 2018 University of Toronto thesis (http://hdl.handle.net/1807/97898); best comparable work for M12. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Proc. Speech, Music and Mind 2020 (SMM20)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Later; KARA ONE five binary tasks, 14 subjects, leave-one-subject-out; state of the art for M06. [later] [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
5. <a id="ref-5"></a>Zhao, S., Rudzicz, F. “Classifying phonological categories in imagined and articulated speech.” *Proc. IEEE ICASSP 2015*, 2015, 992-996. doi:[10.1109/ICASSP.2015.7178118](https://doi.org/10.1109/ICASSP.2015.7178118). Prior; KARA ONE dataset and the five binary phonological tasks; cited by the target as its reference 18.
6. <a id="ref-6"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; covariance matrix descriptors with a relevance vector machine; accuracy tested against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
7. <a id="ref-7"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Later; KARA ONE binary problems scored by AUC, subject-independent not above chance; state of the art for M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md)
8. <a id="ref-8"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound; cited by the target as its reference 11. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
9. <a id="ref-9"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; covert-vowel accuracies tested against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
10. <a id="ref-10"></a>Sun, P., Qin, J. “Neural networks based EEG-speech models.” *arXiv preprint*, 2016. arXiv:[1612.05369](https://arxiv.org/abs/1612.05369). Prior; KARA ONE binary phonological tasks; cited by the target as its reference 19.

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
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote (M06) is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation (M12) is behind: no chance, spread or separate selection data.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/) (2019). M06 standard: deep CNN+LSTM hierarchy absent from 14 priors but unablated, on the baseline's covariance input. M12 behind: one validation split vs copied 10-fold baselines, no spread or chance.
- [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/) (2019). Dorsal hand-knob arrays (M05) are ahead: no prior speech decoder read them, two participants; the SVM (M06) and trial-level split (M12) are standard; overt-speech confounds untested.
- [Online classification of imagined speech using functional near-infrared spectroscopy signals](../online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals/) (2019). Ahead on M04: one online decoder separates covert yes, no and rest, unlike five earlier imagined-speech BCIs, at a binary-level information rate; feedback and evaluation standard.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
