# Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions

Seo-Hyun Lee, Young-Eun Lee, Seong-Whan Lee. 2022 10th International Winter Conference on Brain-Computer Interface (BCI), 2022. [doi:10.1109/BCI53720.2022.9734827](https://doi.org/10.1109/BCI53720.2022.9734827) [arXiv:2112.08569](https://arxiv.org/abs/2112.08569)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined words and phrases | Cued imagery |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class-label supervision |  | ● Standard (–) |
| M03 Train / calibrate | Per-subject classifier on 80 trials per class | Per-subject training |  | ● Standard (–) |
| M04 Use-time act | Cued imagined speech, 12 words plus rest, 9 subjects | Cued imagined speech, closed set |  | ● Standard (Twelve items listed for thirteen classes; rest is the thirteenth.) |
| M05 Sensing | 64-channel scalp EEG | Scalp EEG |  | ● Standard (–) |
| M06 Decoding | High-gamma (30-120 Hz) CSP features, SVM | Hand-crafted features with a shallow classifier |  | ● Standard (No EOG or EMG handling stated.) |
| M07 Runtime aids | Closed set, no language model | No lexicon |  | – Not applicable (–) |
| M08 Output | Class label played as a sound | Class label |  | ● Standard (Label playback, not synthesis; done in 2016 [@mohanchandra2016communication].) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue as reference |  | ● Standard (–) |
| M12 Evaluation | One random 80/20 split per subject, 20 test trials per class | Offline split on recorded trials |  | ● Standard (No whole-epoch control on the same split.) |
| M13 Hardware & limits | Pseudo-online: 1-s windows inside each cued 2-s trial, majority vote; virtual-assistant demo | Of 36 classified prior: offline cue-locked epochs | 32 of 36 | ● Standard (Two earlier studies ran online with feedback.) |

</details>

## Verdict

At first public (December 2021) the paper's [[1]](#ref-1) 46.54% thirteen-class result (chance 7.7%) had no shared measure: the nearest earlier figure is the group's own offline 39.73% on the same twelve words plus rest from 22 subjects of the same recording [[2]](#ref-2), against 9 subjects, windowed voting and a different split here, and the binary 75.56% for "help me" against rest is numerically close to the 75.9% that a 2017 no-against-rest BCI reached online with twelve participants in the loop [[3]](#ref-3); today the same word set reaches 60.63% offline [[4]](#ref-4) [later]. The one changed component, operation (M13), is standard: 32 of 36 classified earlier imagined-speech EEG decoders classify cue-locked epochs offline, and both steps beyond that, replaying recorded EEG into an application and windowing a continuous recording, came earlier [[5]](#ref-5) [[6]](#ref-6). Each output is tied to a cued 2,000-ms epoch (§II.C), so onset, idle state and latency are not tested (§III.B), although the Fig. 2 caption speaks of real-time decoding. No whole-epoch accuracy on the same split is given, so what the windowed voting adds is not measured (Table I). The metaverse and smart-home claims rest on a demonstration whose drive (live or replayed EEG) is not described.

## Against the field, component by component

### M13 Device and operation: pseudo-online windowed decoding and a virtual assistant

**Usual approach:** Of 36 classified imagined-speech EEG decoders first public before June 2021, 32 classify cue-locked epochs offline (including the group's own [[7]](#ref-7) [[2]](#ref-2)), 2 run online with the participant receiving feedback [[3]](#ref-3) [[8]](#ref-8), and 2 simulate operation on recorded EEG [[5]](#ref-5) [[6]](#ref-6) (Appendix). The paper slides 1000-ms windows in 100-ms steps and plays the most frequent label of each 2000-ms epoch as sound (Fig. 2).

**State of the art:** At the time, the best online result was 75.9% for imagined "no" against rest in 12 participants with 10-s trials, and 69.3% for "yes" against "no" (2017) [[3]](#ref-3). Offline, Diff-E reaches 60.63% on 22 participants of the same protocol (2023) [[4]](#ref-4) [later].

The binary 75.56% is numerically close to the 75.9% online figure, but the conditions differ in both directions: here decisions come from cue-locked trials without feedback and the test set holds 20 trials per class from one random 80/20 split (Sec. II.C); there each decision used 10 s of imagery rather than 2 s. Singh and Gumaste had already driven a computer interface by replaying recorded test trials, reporting 21 bits per minute [[5]](#ref-5); Hernandez-del-Toro et al. had detected imagined-word segments in continuous EEG, the step the paper leaves for later (Sec. III.B) [[6]](#ref-6). The virtual smart home is not new either: the same department built one with 36 objects driven by ERP selection combined with speech imagery, at 88.1% [[9]](#ref-9), uncited. The authors themselves call the analysis pseudo-online (Sec. III.C) and the demonstration "very basic and preliminary" (Sec. II.A). Verdict: standard. Two online priors fall short of the three that behind requires; the gap to them is the closed loop.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words and phrases | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class-label supervision | – | standard |
| M03 Training and adaptation | Per-subject classifier on 80 trials per class | Per-subject training | – | standard |
| M04 Use-time action | Cued imagined speech, 12 words plus rest, 9 subjects | Cued imagined speech, closed set | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | High-gamma (30-120 Hz) CSP features, SVM | Hand-crafted features with a shallow classifier | 60.63%, same 13 classes, offline [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | Closed set, no language model | No lexicon | – | not applicable |
| M08 Output | Class label played as a sound | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue as reference | – | standard |
| M12 Evaluation | One random 80/20 split per subject, 20 test trials per class | Offline split on recorded trials | – | standard |
| M13 Device and cost | Pseudo-online: 1-s windows inside each cued 2-s trial, majority vote; virtual-assistant demo | Of 36 classified prior: offline cue-locked epochs (32) | 75.9%, no vs rest, online, 12 participants [[3]](#ref-3) | standard |

## Where the claims outrun the evidence

- "Brain-to-speech" (Sec. I, Sec. IV) is a class label played as audio (Fig. 2). Mohanchandra and Saha proposed exactly this, classified subvocalized words driving a synthesizer, in 2016 [[10]](#ref-10); the label does not imply speech synthesis.
- The Fig. 2 caption calls the system "real-time decoding" and §IV speaks of the "potential of online BCI communication", while §III.C concedes the analysis is pseudo-online on recorded trials.
- The windowed voting has no control. Table I gives no whole-epoch accuracy on the same split; the external offline figures on this word set, 39.73% in the group's 2020 study [[2]](#ref-2) and 46.27% in a later re-run with artifact removal [[4]](#ref-4) [later], both use 22 subjects and other splits, so neither isolates the voting.
- The decoder uses 30-120 Hz scalp EEG (Sec. II.C) with no stated EOG or EMG removal; the 2017 online study removed EMG and motor channels and kept 74.38% [[3]](#ref-3), and Diff-E removes both artifacts on the same protocol [[4]](#ref-4).
- "Thirteen words/phrases" (§II.B) lists twelve; the thirteenth class is rest, which also makes the binary pair imagery against rest rather than word against word (§II.C).
- The onset claim rests on one epoch of one subject with no test (Fig. 3, Sec. III.B).
- Per-subject binary results carry little margin: with 40 test trials, 26 correct is the one-sided 5% threshold, which Subject 7 meets exactly at 65% (§III.A, Table I)<!--calc-->.

## What the field needs next

- M13: run the thirteen-class decoder online with free-running onset, reporting latency, false activations during rest and accuracy against the 2017 online binary baseline.
- M06: report whole-epoch and windowed accuracy on identical splits, with and without EMG removal, so that any gain from windows is separable from muscle activity.
- M12: repeat the 80/20 split or use session-wise hold-out, and give per-class confusion for the twelve words.

## Questions for the authors

- Was the virtual-assistant demonstration driven by live EEG, by replayed decoder outputs, or scripted?
- Do the 1000-ms windows ever cross trial boundaries, and how is rest handled in continuous playback?
- Which artifact handling was applied to the 30-120 Hz band?
- Are the nine subjects a subset of the 22 recorded under the same ethics approval, and how were they chosen?
- What is the whole-epoch accuracy of the same classifier on the same split?

## Appendix: literature search

M13 online-imagined-speech-eeg. Inclusion rule: scalp-EEG decoders of imagined, inner, covert or subvocalized speech (words, phrases, syllables, vowels, tones, or imagery against rest), merged by title into studies; reviews, data descriptors, neural analyses without a decoder, subject identification, decoders of synthetic EEG, intracranial, MEG, fNIRS-only and non-EEG sensors excluded. Prior = first public before 2021-06-16; [concurrent] to 2022-06-16. Design compared: online with the participant in the loop; simulated on recorded EEG; offline classification of cue-locked epochs. Counts: the topic table's keyword matches (pattern match) cover 167 unique studies (main text); this screen took 487 records (the table's candidates, every record naming imagined, inner, covert or silent speech with EEG, and the target's cited decoders), each given an include or exclude decision. Prior population 37 studies: 34 in the collection plus the target's reference numbers 5, 13 and 15 (same group, outside the collection). 36 classified: offline epochs 32 (including references 5 and 13 [[2]](#ref-2) [[7]](#ref-7)), online 2, simulated 2; reference 15 unclassified. 15 [concurrent] studies included, not classified. Known-item recall: 1 of 1 cited decoders in the collection found (the topic table's earlier run: 0.5). Read in full: [[3]](#ref-3) (in the 2018 thesis that reproduces it), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, S., Lee, Y., Lee, S. “Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022. doi:[10.1109/BCI53720.2022.9734827](https://doi.org/10.1109/BCI53720.2022.9734827). arXiv:[2112.08569](https://arxiv.org/abs/2112.08569). Target. arXiv v3, 7 February 2022; v1 16 December 2021 has the same headline numbers. [wiki: arxiv-2112.08569](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.08569/article.md)
2. <a id="ref-2"></a>Lee, S., Lee, M., Lee, S. “Neural Decoding of Imagined Speech and Visual Imagery as Intuitive Paradigms for BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2020, 28(12), 2647-2659. doi:[10.1109/TNSRE.2020.3040289](https://doi.org/10.1109/TNSRE.2020.3040289).
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A., Trott, R., Bricout, A., Chau, T. “Online EEG Classification of Covert Speech for Brain–Computer Interfacing.” *International Journal of Neural Systems*, 2017, 27(8), 1750033. doi:[10.1142/S0129065717500332](https://doi.org/10.1142/S0129065717500332). Read in Chapter 4 of the first author's 2018 University of Toronto PhD thesis, which reproduces the article (http://hdl.handle.net/1807/97898). [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Interspeech 2023*, 2023. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
5. <a id="ref-5"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *Journal of Neuroscience Methods*, 2021, 358, 109196. doi:[10.1016/j.jneumeth.2021.109196](https://doi.org/10.1016/j.jneumeth.2021.109196). arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)
6. <a id="ref-6"></a>Hernández-Del-Toro, T., Reyes-García, C. A., Villaseñor-Pineda, L. “Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals.” *Biomedical Signal Processing and Control*, 2021, 65, 102351. doi:[10.1016/j.bspc.2020.102351](https://doi.org/10.1016/j.bspc.2020.102351). arXiv:[2105.04294](https://arxiv.org/abs/2105.04294). [wiki: arxiv-2105.04294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.04294/article.md)
7. <a id="ref-7"></a>Lee, S., Lee, M., Jeong, J., Lee, S. “Towards an EEG-based Intuitive BCI Communication System Using Imagined Speech and Visual Imagery.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019, 4409-4414. doi:[10.1109/SMC.2019.8914645](https://doi.org/10.1109/SMC.2019.8914645).
8. <a id="ref-8"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLOS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
9. <a id="ref-9"></a>Kim, H., Lee, M., Lee, M. “A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task.” *arXiv*, 2020. arXiv:[2002.01116](https://arxiv.org/abs/2002.01116). [wiki: arxiv-2002.01116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.01116/article.md)
10. <a id="ref-10"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1(1), 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech) [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
11. <a id="ref-11"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *arXiv*, 2020. arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-imagined-speech-using-siamese-neural-network) [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)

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
- [`components/M13/online-imagined-speech-eeg.csv`](../../components/M13/online-imagined-speech-eeg.csv): M13 topic "online-imagined-speech-eeg", every candidate paper with its decision (6075 slot-filled, 167 pattern match, usual design in 112, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). Decoding standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors). Evaluation standard; four-class trial counts exceed the inner-speech trials.
- [Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques](../neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g/) (2022). Level with, not above, the earlier 51.90% on the same four imagined-speech classes (50.10%); first graph Fourier and learned-graph features, but no ablation shows they add accuracy.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
