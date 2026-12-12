# Speech Imagery Classification using Length-Wise Training based on Deep Learning

Byeong-Hoo Lee, Do-Yeun Lee, Byeong-Hee Kwon, Ji-Hoon Jeong. 2021 9th International Winter Conference on Brain-Computer Interface (BCI), 2021 (arXiv 2020). [doi:10.1109/BCI51272.2021.9385347](https://doi.org/10.1109/BCI51272.2021.9385347) · [arXiv:2012.03632](https://arxiv.org/abs/2012.03632)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined words | Cued imagery trials |  | ● Standard (Competition recordings.) |
| M02 Teacher signal | Class labels and a syllable-group label | Class labels |  | ● Standard (Group label derived from the word.) |
| M03 Train / calibrate | Per-subject results, AdamW | Per-subject models |  | ● Standard (Training scope not stated.) |
| M04 Use-time act | Five imagined words and phrases | Closed word set |  | ● Standard (Track 3 class set.) |
| M05 Sensing | 64-channel scalp EEG | Multichannel wet EEG |  | ● Standard (No EMG or EOG channels used.) |
| M06 Decoding | Length classifier routes to two word CNNs | Single-stage classifier | 20 of 21 | ● Standard (Group step shown in 2019.) |
| M07 Runtime aids | None | None |  | – Not applicable (Isolated classes.) |
| M08 Output | One of five class labels | Class label |  | ● Standard (No rejection option.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No feedback.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No online use.) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (No post-imagery control.) |
| M12 Evaluation | 5 folds; 50 validation trials as test | No earlier Track 3 study |  | ● Standard (1.2-point lead, no test.) |
| M13 Hardware & limits | Laboratory EEG amplifier | Laboratory EEG |  | – Not applicable (No deployed system.) |

</details>

## Verdict

At publication, the 59.47% five-class accuracy on the 2020 BCI Competition Track 3 imagined words and phrases (released validation trials) [[1]](#ref-1), 15 subjects [[2]](#ref-2), had no earlier result on these recordings to beat (Appendix) and sat 1.2 points above the authors' own EEGNet rerun at 58.27%<!--calc-->; today the best on the released test trials is 82.6% [[2]](#ref-2), and a 2026 transfer model with extra pretraining corpora reports 91.37% on the validation trials the paper scored [[3]](#ref-3). The one changed component, a length classifier that routes each trial to a short-word or long-word classifier, is standard: predicting a coarse group first was done by Saha et al., whose same-model control gained 25 points on 11 tokens [[4]](#ref-4)<!--calc-->, and word length as a cue was reported by Nguyen et al. [[5]](#ref-5). The claim that length-wise training is "proved" efficient does not hold: the lead is far inside the subject spread and no flat model with the same backbone is trained (§ III, Table II). A later analysis decoded these recordings above chance after imagery had ended, which it attributes to trial-order leakage, and on another dataset traced short-versus-long decoding to duration-linked artifacts [[6]](#ref-6); neither supports reading the length contrast as imagery.

## Against the field, component by component

### M06 Processing and decoding: length-gated word classifiers

**Usual approach:** 20 of the 21 earlier scalp-EEG imagined-speech classifiers (Appendix) train one classifier over the whole class set; one predicts phonological categories before 11 tokens [[4]](#ref-4); none routes trials to group-specific classifiers (Appendix). The paper predicts a short (stop, yes) or long group and weights each word classifier's loss by that probability (§ II).

**State of the art:** 82.6% on the released Track 3 test trials (2022 report) [[2]](#ref-2); 91.37% on the paper's validation trials (2026), with extra corpora [[3]](#ref-3).

Saha et al. had the control this paper lacks: one model on covariance input versus phonological features, 28.08% against 53.36% on 11 tokens [[4]](#ref-4). Length as the cue is prior too, in 5 of the 21 earlier studies (Appendix): Nguyen et al. found their highest kappa for one short against one long word and concluded that "different complexity of the words add an extra degree to discriminate speech imagery" [[5]](#ref-5); Alsaleh's duration feature gained 2.25 to 3.94 points on five words, not significant [[7]](#ref-7). What is new is hard routing with a probability-weighted loss, and nothing isolates it: the backbone is never trained flat, and the length classifier, whose majority rate is 60% since three of five balanced classes are long<!--calc-->, has no reported accuracy (§ III). The authors concede it confuses same-length words (thank you as help me, 0.60; § III, Fig. 2). Verdict: standard; the group step and the length cue precede the paper, and the routing has no evidence of its own.

### M12 Evaluation: a 1.2-point lead read as proof

**Usual approach:** No study on the Track 3 recordings preceded this one (Appendix). The paper uses folds of 48 and 12 trials per class within the 300 training trials and treats the 50 released validation trials as its test set (§ III).

**State of the art:** 82.6% on the test trials (2022) [[2]](#ref-2); 91.37% on the paper's validation trials (2026), with early stopping on those trials [[3]](#ref-3).

Table II gives 59.47% (SD 6.86) against EEGNet at 58.27% (SD 9.62), equal medians of 62%, yet the paper concludes "it has been proved that length-wise training is efficient" (§ III). The lead is under a fifth of either standard deviation<!--calc-->; at 50 test trials it is under one trial per subject<!--calc-->, with no seeds or paired test. Fig. 2 disagrees with the table: the proposed model's diagonal averages 54.4% and the three baselines' 51.8%, 48.4% and 53.4%, each 4.3 to 5.1 points below its Table II mean<!--calc-->. With balanced classes that average is accuracy, so the matrices most likely come from another evaluation: the baseline entries are multiples of 1/12, as in a 12-trial fold<!--calc-->. With trials released in randomized order, Tates et al. judge Track 3 results "likely driven by trial temporal leakage" [[6]](#ref-6), so the absolute accuracy is no evidence of imagery. Verdict: standard for the protocol; the comparison does not carry the conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels and a syllable-group label | Class labels | – | standard |
| M03 Training and adaptation | Per-subject results, AdamW | Per-subject models | – | standard |
| M04 Use-time action | Five imagined words and phrases | Closed word set | – | standard |
| M05 Sensors | 64-channel scalp EEG | Multichannel wet EEG | – | standard |
| M06 Processing and decoding | Length classifier routes to two word CNNs | Single-stage classifier (20) | [[2]](#ref-2) (2022): 82.6%, released test trials; [[3]](#ref-3) (2026): 91.37%, validation trials, extra corpora | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of five class labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | 5 folds; 50 validation trials as test | No earlier Track 3 study | [[2]](#ref-2) (2022): 82.6%, released test trials; [[3]](#ref-3) (2026): 91.37%, validation trials, extra corpora | standard |
| M13 Device and cost | Laboratory EEG amplifier | Laboratory EEG | – | not applicable |

## Where the claims outrun the evidence

- "The length of the word is a clue" (Abstract, § IV) restates Nguyen et al. [[5]](#ref-5). On these recordings Tates et al. kept a median 0.71 for hello versus thank you, both long items, in the 500 ms after imagery; on Nguyen's data only the short-versus-long condition was elevated (median 0.75), which they attribute to "task-related artifacts introduced by the contrast in word length" [[6]](#ref-6).
- The hyper-label reads "more than two-syllable" (§ I) for two-syllable items.
- The temporal kernel "sets the receptive field from 4 Hz to remove ocular artifacts" (§ II.A); a learned 0.25 s kernel is not constrained to suppress ocular activity<!--calc-->, and the paper reports no artifact handling or check.

## What the field needs next

- M06: train the same backbone flat and routed on the same folds, and report the length classifier against its 60% majority rate<!--calc-->.
- M12: score the released Track 3 test trials with repeated seeds and a paired test across the 15 subjects.
- M12: decode a post-imagery window, as Tates et al. did [[6]](#ref-6), with block-held-out splits, before crediting word length to imagery.

## Questions for the authors

- What accuracy does the length classifier reach, and how often is a trial routed to the wrong word classifier?
- Were Table II and Fig. 2 computed on the same trials?

## Appendix: literature search

Target date: arXiv v1, 2020-12; [concurrent] window 2020-06 to 2021-06.

- **M06 / imagined-speech-eeg-coarse-to-fine-class-grouping** (new topic table). Inclusion rule: decoders that classify imagined, covert or inner speech from scalp EEG into a closed set (words, phrases, syllables, vowels, tones or commands); design compared is the class structure: one classifier over the full class set, a coarse group or attribute predicted first and used for the word or token decision, or trials routed to group-specific classifiers; intracranial, MEG, fMRI and fNIRS-only studies, perception-only decoding, reviews, datasets without a decoder and analyses without a decoder excluded; a coarse contrast classified as its own task (for example short versus long word) is not a group step; versions count once. Collection counts: 7,345 unique studies with the slot filled; 377 unique studies from the main-text keyword pattern for scalp EEG and imagined speech over the whole collection; 129 candidates first public by 2022-01 or with an unresolved month (population shared with the imagined-speech EEG classifier table) plus 3 works cited by the target, each given a decision: included 21 prior, 10 [concurrent], 9 [later] and the target; 85 excluded; 5 versions; 1 date unresolved. Design counts (21 prior, labelled per study from the main text, read at the matching passages): single-stage classifier over the full class set 20 of 21; coarse category step feeding word or token classification 1 of 21 [[4]](#ref-4); routing to group-specific classifiers 0 of 21; word length used as a cue 5 of 21 (Nguyen et al. 2017 [[5]](#ref-5), Alsaleh 2019 [[7]](#ref-7), Singh and Gumaste 2019 and two 2020 studies by Panachakel et al., the last three classifying a short-versus-long word pair). [concurrent]: 0 of 10 with a group step. The 3 cited works (DaSalla et al. 2009, Torres-García et al. 2016, Chi et al. 2011) have no record in the collection and are excluded from the count, as are two same-group imagined-speech decoders absent from the collection (Lee et al., IEEE SMC 2019, doi:10.1109/SMC.2019.8914645, prior; Lee et al., IEEE TNSRE 2020, doi:10.1109/TNSRE.2020.3040289, [concurrent]). Known-item recall 1.0 (3 of 3). Read: [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7) (prior); [[2]](#ref-2) (state of the art).
- **M12 / bci2020-imagined-speech-benchmark** (topic table, appended). Inclusion rule kept: studies reporting classification results on the 2020 International BCI Competition Track 3 imagined-speech data, classified by the trials scored and the subject scope of training; window of this target added. Collection counts: 6,960 unique studies with the slot filled; 16 unique studies from the record keyword pattern (all years). First public before the target window: 0; [concurrent]: the competition entries (report 2022, [later]); [later]: [[3]](#ref-3) on the validation trials. Known-item recall 0.33 (1 of 3; the target and Lee et al. 2021 were missed and added by identifier). Read: [[2]](#ref-2) (state of the art); [[3]](#ref-3), [[6]](#ref-6) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, B., Lee, D., Kwon, B., Jeong, J. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *2021 9th International Winter Conference on Brain-Computer Interface (BCI)*, 2021, 1-5. doi:[10.1109/BCI51272.2021.9385347](https://doi.org/10.1109/BCI51272.2021.9385347). arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Target. arXiv v1 (7 December 2020). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
2. <a id="ref-2"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Later report of the competition entries; state of the art on the released test trials. [later] [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
3. <a id="ref-3"></a>Duhair, H. T. M., mat Ibrahim, M. b., Alsayaydeh, J. A. J., Bacarra, R., Ahmed, A. H. “Progressive transfer learning Unifies Multi-Corpus EEG for robust and scalable Imagined-Speech decoding.” *Biomedical Signal Processing and Control*, 2026, 116, 109475. doi:[10.1016/j.bspc.2026.109475](https://doi.org/10.1016/j.bspc.2026.109475). Later; best reported result on the released Track 3 validation trials, with pretraining on three other corpora. [later] [wiki: doi-10.1016-j.bspc.2026.109475](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.bspc.2026.109475/article.md)
4. <a id="ref-4"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; deciding prior for M06 (phonological categories predicted first as an intermediate step for 11 tokens). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
5. <a id="ref-5"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; cited by the target as [27]; word complexity as a discrimination cue. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
6. <a id="ref-6"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; post-imagery window control on the Track 3 recordings and on the Nguyen data. [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
7. <a id="ref-7"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, The University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; imagination duration as a classification feature. [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)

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
- [`components/M06/imagined-speech-eeg-coarse-to-fine-class-grouping.csv`](../../components/M06/imagined-speech-eeg-coarse-to-fine-class-grouping.csv): M06 topic "imagined-speech-eeg-coarse-to-fine-class-grouping", every candidate paper with its decision (7345 slot-filled, 377 pattern match, usual design in 20, 4 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
