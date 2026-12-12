# State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG

Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. · arXiv preprint · 2019 · [arXiv:1908.05743](https://arxiv.org/abs/1908.05743)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Reading prompts aloud in noise; listening to recorded utterances | Overt or task-evoked production |  | ● Standard (Same 9 sentences for every subject in databases A and B.) |
| M02 Teacher signal | Sentence text labels; MFCC of recorded speech for regression | Text labels |  | ● Standard (No auxiliary loss.) |
| M03 Train / calibrate | Pooled across subjects; random split (subject hold-out for RNN transducer) | Pooled or per-subject models |  | ● Standard (No repeated runs or seeds reported.) |
| M04 Use-time act | Overt speech, listening, and both concatenated | Closed-set recognition of presented sentences (Suppes 1999) |  | ● Standard (With 9 training sentences, sequence decoding is sentence identification.) |
| M05 Sensing | 31-channel wet scalp EEG, 10-20 layout; T7 and T8 subset | Research-grade scalp EEG |  | ● Standard (T7/T8-only results close to all channels (Sec. 8).) |
| M06 Decoding | Three handcrafted feature sets, KPCA; CTC, attention, RNN transducer; LSTM, GAN, WGAN MFCC regression | Scalp EEG: fully connected envelope regressor; of 1 prior | 1 of 1 | ● Standard (Deep spectral regression existed for intracranial listening (Akbari 2019).) |
| M07 Runtime aids | None | None in the group's earlier reports |  | ● Standard (Language model listed as future work (Sec. 10).) |
| M08 Output | Characters or words; 13 MFCC frames, no waveform | Characters or words |  | ● Standard (No audio synthesized or rated.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt text; recorded played utterances as acoustic targets | Prompted text |  | ● Standard (Listening targets are fixed recordings.) |
| M12 Evaluation | Random 80/10/10 split over repeats of 9 sentences | Test sentences repeated from training; of 6 [concurrent] scalp-EEG | 6 of 6 | ● Standard (No chance level; Herff 2015 (ECoG) held out phrases.) |
| M13 Hardware & limits | Offline lab study, wet cap | Offline lab study |  | – Not applicable (No device or latency figures.) |

</details>

## Verdict

No scalp-EEG continuous sentence recognizer predates this paper (Appendix), so its 64.4% attention WER and 67.5% CTC CER on the first seven USC-TIMIT sentences read aloud under 65 dB music (Table 1) [[1]](#ref-1) have no shared prior measure; against the group's own report on a smaller, mostly native speaker pool [[2]](#ref-2) [concurrent], WER is higher at seven sentences (52.8% there) but lower at the largest corpus (60% at nine sentences against 68% at ten), and later work tests unseen sentences instead (M12) [[3]](#ref-3) [later]. The changed components are standard: heard sentences were already recognised from scalp EEG as a closed set (M04) [[4]](#ref-4), and deep regression of a speech spectrogram already existed for intracranial listening (M06) [[5]](#ref-5). The title implies a best result that the paper never tests against any baseline, and its random split puts every test sentence in training (Sections 3 and 8). The spectrum result is weaker: listening targets are recordings of the same nine prompts (Sec. 3), and MCD is undefined and was rescaled between versions (Tables 8-11). Decoding of unseen speech is not shown.

## Against the field, component by component

### M04 Use-time action: listening and combined EEG

**Usual approach:** recognising presented sentences from scalp EEG was a closed-set classification task, as when Suppes et al. identified which of 24 or 48 sentences was processed [[4]](#ref-4); the paper decodes listening and combined EEG as character or word sequences (Tables 3, 4).

**State of the art:** no later work reports this protocol; listening-EEG work moved to mel reconstruction (2025) [[6]](#ref-6) [later].

With nine sentences all present in training (Sec. 3), sequence decoding here does the job of sentence identification. Verdict: standard.

### M06 Processing: acoustic-feature regression from EEG

**Usual approach:** for scalp EEG during listening, the one earlier neural regressor predicted the envelope with fully connected layers [[7]](#ref-7) (1 of 1, Appendix); for intracranial listening, Akbari et al. had regressed the auditory spectrogram and vocoder parameters with deep networks [[5]](#ref-5) (Appendix).

**State of the art:** DMF2Mel (2025) reaches Pearson r 0.074 from listening EEG on held-out stories [[6]](#ref-6) [later]; Kim et al. (2025) reach MCD 4.18 from speaking EEG on unseen sentences [[3]](#ref-3) [later]. The paper reports neither measure in a shared form.

The authors call these results preliminary (Sec. 10). The listening result does not separate decoding from recall: only database B has listening EEG, every subject heard the same nine utterances, those recordings are the targets (Sec. 3), and the split is not described as holding out sentences or subjects (Sec. 6.1). Listening normalized RMSE (0.0291) is under a quarter of speaking normalized RMSE (0.126), which comes from database C with 30 sentences (Tables 8, 11); consistent with fixed targets, though corpus size differs<!--calc-->. Between v1 and v3, MCD values fell by a factor near 169 with RMSE unchanged (Tables 8-11): a rescaling<!--calc-->. Verdict: standard.

### M12 Evaluation: test sentences repeated from training

**Usual approach:** all 6 [concurrent] scalp-EEG continuous sentence recognizers, all from this group, test on repeats of training sentences [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12) (Appendix). Earlier ECoG work tested held-out phrases against a randomized-model chance level [[13]](#ref-13) (Appendix).

**State of the art:** from EEG alone during overt speech, 36.83% phoneme accuracy on unseen sentences, with per-subject models, 128 channels and an 11% chance level (2025) [[3]](#ref-3) [later].

This test undoes the title claim. All subjects read the same sentences (Sec. 3), CTC and attention use a random 80/10/10 split (Sec. 8), and encoder length equals feature rate times utterance length (Sec. 2), so utterance duration alone could separate the nine prompts; no duration-only baseline or chance level is reported (Tables 1-7)<!--calc-->. The [concurrent] report held out subjects, and all but two of its subjects were native [[2]](#ref-2), against 5 of 20 here, a cause of error the authors name (Sec. 10). Verdict: standard against its [concurrent] peers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Reading prompts aloud in noise; listening to recorded utterances | Overt or task-evoked production | – | standard |
| M02 Training-only supervision | Sentence text labels; MFCC of recorded speech for regression | Text labels | – | standard |
| M03 Training and adaptation | Pooled across subjects; random split (subject hold-out for RNN transducer) | Pooled or per-subject models | – | standard |
| M04 Use-time action | Overt speech, listening, and both concatenated | Closed-set recognition of presented sentences (Suppes 1999) | – | standard |
| M05 Sensors | 31-channel wet scalp EEG, 10-20 layout; T7 and T8 subset | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | Three handcrafted feature sets, KPCA; CTC, attention, RNN transducer; LSTM, GAN, WGAN MFCC regression | Scalp EEG: fully connected envelope regressor; of 1 prior (1) | – | standard |
| M07 Lexicon and LM | None | None in the group's earlier reports | – | standard |
| M08 Output | Characters or words; 13 MFCC frames, no waveform | Characters or words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text; recorded played utterances as acoustic targets | Prompted text | – | standard |
| M12 Evaluation | Random 80/10/10 split over repeats of 9 sentences | Test sentences repeated from training; of 6 [concurrent] scalp-EEG (6) | – | standard |
| M13 Device and cost | Offline lab study, wet cap | Offline lab study | – | not applicable |

## Where the claims outrun the evidence

- "State-of-the-art" (title) names the model families in the Abstract; no result is compared with any baseline (Sec. 8).
- Feature sets 1 and 3 are called comparable (Sec. 8), yet listening CTC CER at nine sentences is 73% versus 61% (Tables 3, 6).
- Sec. 10 states that the "attention model and CTC model demonstrated better performance than RNN transducer model", but on data set A the RNN transducer, tested on a held-out subject, has lower CER than CTC at seven and nine sentences (66.22 against 67.5, 64.26 against 69; Tables 1, 2).

## What the field needs next

- M12: tests on unseen sentences, with a duration-only baseline and shuffled-EEG control.
- M06: a stated MCD formula, target correlation and a nearest-training-utterance baseline.
- M04: listening, speaking and combined EEG compared under one held-out-subject split.

## Questions for the authors

- Which database supplied the listening targets, and was the same audio file played to every subject?
- What is the MCD formula, and why were all MCD values rescaled in v3?

## Appendix: literature search

- M06 eeg-acoustic-feature-regression-backbone (topic table, appended for this review). Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded while people listen; linear decoders, attention classifiers without a regressed output, intracranial, MEG, imagery and production tasks, text output, datasets and reviews excluded; versions merged by title. Slot-filled 7,345 unique studies; keyword matches (main text) 116 unique studies; screened population 23 included studies besides the target, relabelled at 14 Aug 2019: 1 prior, 1 [concurrent], 21 [later]. Usual design at the time: fully connected network regressing the envelope, 1 of 1 prior study (confirmed) [[7]](#ref-7); the [concurrent] study is convolutional [[14]](#ref-14). Outside the scalp boundary, which keeps the count to the signal the paper uses, the deciding earlier deep spectral regressor read is [[5]](#ref-5) (intracranial listening). State of the art: [[6]](#ref-6) [later]; for speaking EEG, outside this rule, [[3]](#ref-3) [later]. Known-item recall 1.0 (two seeds), as in the topic table's earlier check (1.0).
- M12 neural-text-unseen-sentence-test (topic table, appended for this review). Inclusion rule: neural text decoders reporting WER; the design compared is whether WER is measured on sentences absent from training or on repeats of training sentences. Slot-filled 6,960 unique studies; keyword matches (main text) 145 unique studies. Subpopulation for this review: scalp-EEG continuous sentence recognizers reporting WER or CER, first public up to February 2020; every candidate of the topic table decided (4 included, the rest excluded), plus two group reports the target cites and one further group paper: 6 included besides the target, 0 prior, 6 [concurrent]. Design labels from each paper's data and split passage, target excluded: test sentences repeated from training 6 of 6 (confirmed); sentence-disjoint 0 of 6. Earlier neural phrase decoder from another signal read: [[13]](#ref-13) (ECoG, held-out phrases). Read in full: [[2]](#ref-2) [concurrent] (arXiv v3, Sec. III, Tables II and IV), [[3]](#ref-3) [later]. Known-item recall 0.75 (3 of 4 group papers; [[11]](#ref-11) not among the keyword matches); the topic table's earlier seed set gave 0.8.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Target. First public as arXiv:1908.05743v1 (14 Aug 2019); read as v5 (4 Mar 2020), whose recognition tables equal v1. arXiv lists no journal reference. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. “Advancing Speech Recognition With No Speech Or With Noisy Speech.” *2019 27th European Signal Processing Conference (EUSIPCO)*, 2019, 1-5. doi:[10.23919/EUSIPCO.2019.8902943](https://doi.org/10.23919/EUSIPCO.2019.8902943). arXiv:[1906.08871](https://arxiv.org/abs/1906.08871). Same group; cited by the target as [2]. Numbers from arXiv:1906.08871v3 (27 Jul 2019), the version current when the target appeared; its tables were revised between versions (CTC 1.8% CER at seven sentences in v1, 66% in v3). [concurrent]
3. <a id="ref-3"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv preprint*, 2025. arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Numbers from arXiv v1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
4. <a id="ref-4"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
5. <a id="ref-5"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md)
6. <a id="ref-6"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, G., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). First public as arXiv:2507.07526v1 (10 Jul 2025). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction) [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
7. <a id="ref-7"></a>de Taillez, T., Kollmeier, B., Meyer, B. T. “Machine learning for decoding listeners' attention from electroencephalography evoked by continuous speech.” *European Journal of Neuroscience*, 2020, 51(5), 1234-1241. doi:[10.1111/ejn.13790](https://doi.org/10.1111/ejn.13790). Published online 4 Jan 2018.
8. <a id="ref-8"></a>Krishna, G., Tran, C., Han, Y., Carnahan, M., Tewfik, A. H. “Speech Recognition With No Speech Or With Noisy Speech Beyond English.” *arXiv preprint*, 2019. arXiv:[1906.08045](https://arxiv.org/abs/1906.08045). Same group; cited in the target's v1. [concurrent]
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Han, Y., Tewfik, A. H. “Improving EEG based Continuous Speech Recognition.” *arXiv preprint*, 2019. arXiv:[1911.11610](https://arxiv.org/abs/1911.11610). Same group. [concurrent] [wiki: arxiv-1911.11610-impeegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11610-impeegasr/article.md)
10. <a id="ref-10"></a>Krishna, G., Carnahan, M., Tran, C., Tewfik, A. H. “Continuous Speech Recognition using EEG and Video.” *arXiv preprint*, 2019. arXiv:[1912.07730](https://arxiv.org/abs/1912.07730). Same group. [concurrent] [wiki: arxiv-1912.07730](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1912.07730/article.md)
11. <a id="ref-11"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2019. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Same group. [concurrent] [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
12. <a id="ref-12"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). Same group. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
13. <a id="ref-13"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: pmc-4464168-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text/article.md) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md)
14. <a id="ref-14"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9, 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). [concurrent] [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md) [wiki: pmc-6687829-twotalker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6687829-twotalker/article.md)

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
- [`components/M06/eeg-acoustic-feature-regression-backbone.csv`](../../components/M06/eeg-acoustic-feature-regression-backbone.csv): M06 topic "eeg-acoustic-feature-regression-backbone", every candidate paper with its decision (7345 slot-filled, 116 pattern match, usual design in 6, 6 read in full)
- [`components/M12/neural-text-unseen-sentence-test.csv`](../../components/M12/neural-text-unseen-sentence-test.csv): M12 topic "neural-text-unseen-sentence-test", every candidate paper with its decision (6960 slot-filled, 145 pattern match, usual design in 21, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG](../a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg/) (2019). 71.8% on imagined 'in' vs 'cooperate', below the 77.6% best prior; later work tops 90%. Splitting channels into voted samples is new, but no test shows it helps.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers.
- [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../classification-of-articulator-movements-and-movement-direction-from-se/) (2019). HD-ECoG articulator and tongue-direction classes and patch sweep are standard; the ca. 1 cm² area picks and scores positions on the same trials (evaluation behind).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation is behind: no chance, spread or separate selection data.
- [Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates](../decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no/) (2019). First speech audio reconstructed from monkey auditory-cortex spikes (a ferret study came earlier), but the five test words are replayed training tokens, so its edge over human ECoG is unshown.
- [Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex](../deep-learning-as-a-tool-for-neural-data-analysis-speech-classification-and-cross-frequency-coupl/) (2019). First ECoG classifier of a 54-57-syllable set (38.3% in the preprint, 55.1% published); its "deep" networks have one hidden layer, and revisions lifted the baseline more than the network.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
