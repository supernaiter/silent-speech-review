# Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates

Heelan C, Lee J, O'Shea R, Lynch L, Brandman DM, Truccolo W, Nurmikko AV. Communications Biology 2:466, 2019 (first public as a bioRxiv preprint, April 2019). [doi:10.1038/s42003-019-0707-9](https://doi.org/10.1038/s42003-019-0707-9)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening, 5 synthetic words | Cued listening trials |  | ● Standard (–) |
| M02 Teacher signal | The played audio as mel targets | Paired stimulus audio |  | ● Standard (–) |
| M03 Train / calibrate | Per array; sequential 80/10/10 split | Within subject |  | ● Standard (–) |
| M04 Use-time act | Passive listening, macaques | Passive listening, humans |  | ● Standard (–) |
| M05 Sensing | Multiunit spikes, 3 arrays, 2 macaques | Human field potentials, 5 of 6 | 5 of 6 | ▲ Ahead (–) |
| M06 Decoding | LSTM to mel, 7 decoders compared | Linear regression, 4 of 6 | 4 of 6 | ● Standard (–) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | Mel spectrogram and audio | Spectrogram or vocoder audio |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (–) |
| M10 Correction | Offline | Offline |  | – Not applicable (–) |
| M11 Eval reference | Spectrogram of the played token | Stimulus spectrogram |  | ● Standard (–) |
| M12 Evaluation | Test words seen in training | Unseen test stimuli, 4 of 6 | 4 of 6 | ▼ Behind (–) |
| M13 Hardware & limits | Chronic 96-channel arrays, wireless headstage | Clinical implants, offline |  | ● Standard (–) |

</details>

## Verdict

This is the first acoustic reconstruction of heard speech from spiking in a primate and in nonprimary auditory cortex (Appendix): test mel-band correlation 0.79 and ESTOI 0.54 on five synthetic words that also occur in training [[1]](#ref-1); a ferret spike study came earlier, without an intelligibility measure [[2]](#ref-2), and human ECoG reached 0.28 on a related measure over out-of-sample words, conditions not matched [[3]](#ref-3); the best later ECoG decoder reaches ESTOI 0.377 on a held-out 10% of TIMIT recordings [[4]](#ref-4) [later].
The recording (M05) is ahead as a primate first demonstration: 5 of 6 earlier heard-speech reconstructions decoded human intracranial field potentials, the sixth ferret single units,.
The decoder (M06) is standard: nonlinear decoders had beaten linear ones on this task before [[5]](#ref-5), [[6]](#ref-6), and the LSTM's lead rests on one array and is not significant against the GRU.
The evaluation (M12) is behind and undoes the claimed advantage over human ECoG: 4 of 6 earlier studies scored stimuli absent from training (Appendix), whereas here each word is one synthetic token replayed 40–60 times and present in training, validation and test.
Parabelt spiking separates and times five words; transfer to new words is not shown (0.65 and 0.56 for two of three unseen words).

## Against the field, component by component

### M05 Sensors: intracortical spiking in macaque parabelt

**Usual approach:** 5 of 6 earlier heard-speech reconstructions (2009–2018) decoded high-gamma intracranial field potentials in human patients [[3]](#ref-3), [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6); the sixth decoded ferret single units [[2]](#ref-2) (Appendix); here, multiunit threshold crossings from three chronic 96-channel arrays in two macaques.
**State of the art:** No later spike-based heard-speech reconstruction (Appendix); the best later ECoG system (2024) reaches ESTOI 0.377 on a held-out 10% of TIMIT recordings [[4]](#ref-4) [later].

Linear reconstruction of TIMIT speech spectrograms from ferret primary auditory cortex single units predates the paper [[2]](#ref-2), without an intelligibility measure. The closest macaque prior classified vocalizations from parabelt arrays within 15% of chance [[9]](#ref-9). Reconstructions scored for intelligibility from all three arrays here (Fig. 6) have no primate counterpart among the 6 prior studies (Appendix) and repeat in two animals: ahead.

### M06 Decoder: recurrent network against linear filters

**Usual approach:** Linear regression to a spectrogram in 4 of 6 earlier studies, a feedforward network in 2, a recurrent decoder in none (Appendix) [[5]](#ref-5), [[6]](#ref-6); the paper searches 12,779 models over seven decoders [[10]](#ref-10) and keeps a one-layer LSTM to 128 mel bands.
**State of the art:** A pre-trained encoder-decoder from human ECoG, 71.6% of words recognized on a held-out 10% of TIMIT recordings (2024) [[4]](#ref-4) [later].

The ranking (validation correlation: Kalman 0.57, Wiener 0.60, GRU 0.85, LSTM 0.88; Fig. 2) repeats on spikes what Akbari et al. showed on ECoG, where the network-and-vocoder system was recognized 67% more often than the linear baseline [[6]](#ref-6). Recurrence is new, tested on one array of one animal (Fig. 2), with no significant LSTM–GRU difference (Discussion). Standard.

### M12 Evaluation: test words seen in training

**Usual approach:** 4 of 6 earlier studies scored stimuli absent from training: out-of-sample words [[3]](#ref-3), unseen talkers and phrases [[7]](#ref-7), filters from a separate corpus [[8]](#ref-8), unseen digits and speakers [[6]](#ref-6) (Appendix); here every test word is a replay of a training token.
**State of the art:** Listener transcription of speech decoded from human ECoG on a held-out 10% of TIMIT recordings, 71.6% of words (2024) [[4]](#ref-4) [later].

This undoes the Discussion's claim of higher correlation and ESTOI than human ECoG work, which scored unseen words or digits [[3]](#ref-3), [[6]](#ref-6). With one fixed waveform per word, a decoder that only identified which word played, and when, could output a near-perfect spectrogram (a reviewer inference, untested). The paper's own tests agree: a 17-word model scores 0.90 mean validation correlation (Table 2: all 20 words; Results: the 17 training words) but 0.88, 0.65 and 0.56 on three unseen words heard once (Table 2), and the macaque call raised correlation from 0.88 to 0.95 while ESTOI fell from 0.59 to 0.56. Behind, judged against the best comparable work [[6]](#ref-6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening, 5 synthetic words | Cued listening trials | – | standard |
| M02 Training-only supervision | The played audio as mel targets | Paired stimulus audio | – | standard |
| M03 Training and adaptation | Per array; sequential 80/10/10 split | Within subject | – | standard |
| M04 Use-time action | Passive listening, macaques | Passive listening, humans | – | standard |
| M05 Sensors | Multiunit spikes, 3 arrays, 2 macaques | Human field potentials, 5 of 6 (5) | – | ahead |
| M06 Processing and decoding | LSTM to mel, 7 decoders compared | Linear regression, 4 of 6 (4) | [[4]](#ref-4) (2024): human ECoG, TIMIT sentences, 71.6% words by listeners | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram and audio | Spectrogram or vocoder audio | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Spectrogram of the played token | Stimulus spectrogram | – | standard |
| M12 Evaluation | Test words seen in training | Unseen test stimuli, 4 of 6 (4) | [[4]](#ref-4) (2024): human ECoG, held-out 10% of TIMIT recordings, listener transcription 71.6% | behind |
| M13 Device and cost | Chronic 96-channel arrays, wireless headstage | Clinical implants, offline | – | standard |

## Where the claims outrun the evidence

- "High intelligibility" (Abstract) is ESTOI against the identical played token (Fig. 3); no listener test, unlike [[6]](#ref-6).
- The LSTM's significant lead (Fig. 2) is tested on validation values of models ranked on that same set; the headline 0.88 and ESTOI 0.59 are selection-set values, test values are 0.79 and 0.54 [[1]](#ref-1).
- No chance level: no shuffled-label or time-shifted control for correlation or ESTOI [[1]](#ref-1).

## What the field needs next

- M12: score on words, tokens and voices absent from training, with listener transcription and a shuffled-label null.
- M05: decode spikes and high-gamma field potentials from the same broadband arrays on the same held-out words; the claimed spatially distributed code (Fig. 6) needs arrays recorded and decoded jointly.
- M06: compare LSTM, linear and feedforward decoders on all three arrays, with repeated runs and test values.

## Questions for the authors

- How many test presentations per word does each array have after the sequential 80/10/10 split, and what are the per-word test values?
- Were the unseen words in Table 2 synthesized with the training voice, and how were they aligned for scoring?

## Appendix: literature search

Dating: first public as bioRxiv 10.1101/614248 on 2019-04-20 (version of record 2019-12-11), so prior before 2018-10-20, [concurrent] to 2019-10-20, [later] after; the target's values are taken from the version of record. One population serves all three topics: decoders that reconstruct a spectral acoustic representation of heard speech (spectrogram, mel or vocoder features, or audio) from neural recordings of any kind and species; envelope-only trackers, attention decoders that do not reconstruct a spectrogram, classifiers, non-speech sounds, produced or imagined speech, analyses without a decoder and reviews excluded; versions count once. 6 prior studies: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6); one [concurrent] study [[11]](#ref-11) (ECoG, spectrogram reconstruction inside attention decoding). Read in full: the five in the collection; [[2]](#ref-2) at its abstract and methods terms; state of the art [[4]](#ref-4). Works the target cites outside the collection: [[9]](#ref-9) (array classification in macaque, no reconstruction) and Chan et al. 2014 (human anterior STG units, no reconstruction).

**M05, heard-speech-reconstruction-recording-type.** Inclusion rule: the population above; design compared: the signal decoded (field potentials or spiking) and species. Counts: 7,329 slot-filled unique studies; 236 keyword matches (unique, main text), screened with the target's versions and cited works, 285 candidates each decided; 6 prior studies (confirmed): human intracranial field potentials 5 of 6, spiking 1 of 6 (ferret), primate spiking 0 of 6. Recall sample: a main-text search over the whole collection for a spiking term within 600 characters of a reconstruction phrase and a listening term returned 54 records; the only spike-based heard-speech reconstruction among them is the target, in two versions [[1]](#ref-1). Known-item recall: 1.0 (2 of 2 heard-speech decoders cited by the target).

**M06, heard-speech-reconstruction-target-representation.** Inclusion rule: the population above; design compared: the neural-to-acoustic decoder. Topic table counts: 7,345 slot-filled unique studies; 64 keyword matches (unique); its usual target is a spectrogram (24 keyword matches, all years). In the 6 prior studies (confirmed): linear only 4 of 6, feedforward network with a linear baseline 2 of 6, recurrent 0 of 6. Known-item recall: 1.0 (2 of 2).

**M12, neural-speech-reconstruction-identification-test.** Inclusion rule: the population above; design compared: whether the scored test stimuli were absent from training. Topic table counts: 6,960 slot-filled unique studies; 173 keyword matches (unique); its usual measure is correlation (122 keyword matches). In the 6 prior studies (confirmed): test stimuli absent from training 4 of 6, not established 2 of 6 ([[5]](#ref-5), [[2]](#ref-2)), all test stimuli seen in training 0 of 6; the target: all seen. Known-item recall: 1.0 for this review's seeds (2 of 2); the topic table's earlier seed set: 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heelan, C., Lee, J., O'Shea, R., Lynch, L., Brandman, D. M., Truccolo, W., et al. “Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates.” *Communications Biology*, 2019, 2, 466. doi:[10.1038/s42003-019-0707-9](https://doi.org/10.1038/s42003-019-0707-9). Target. Published 2019-12-11 (received 2019-06-07); first public as bioRxiv 10.1101/614248 (2019-04-20), 'Decoding Complex Sounds Using Broadband Population Recordings from Secondary Auditory Cortex of Macaques'. [wiki: doi-10.1038-s42003-019-0707-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-019-0707-9/article.md) [wiki: pmc-6906475-spikedec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6906475-spikedec/article.md)
2. <a id="ref-2"></a>Mesgarani, N., David, S. V., Fritz, J. B., Shamma, S. A. “Influence of Context and Behavior on Stimulus Reconstruction From Neural Activity in Primary Auditory Cortex.” *Journal of Neurophysiology*, 2009, 102(6), 3329-3339. doi:[10.1152/jn.91128.2008](https://doi.org/10.1152/jn.91128.2008). Prior; heard-speech spectrogram reconstruction (TIMIT) from ferret primary auditory cortex single units; cited by Pasley et al. 2012.
3. <a id="ref-3"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). Prior; deciding prior (heard speech, ECoG, linear spectrogram reconstruction). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md)
4. <a id="ref-4"></a>Li, J., Guo, C., Chang, E. F., Li, Y. “Natural speech re-synthesis from direct cortical recordings using a pre-trained encoder-decoder framework.” *bioRxiv*, 2024. doi:[10.1101/2024.12.16.628596](https://doi.org/10.1101/2024.12.16.628596). Later; heard-speech state of the art. [later] [wiki: doi-10.1101-2024.12.16.628596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.12.16.628596/article.md)
5. <a id="ref-5"></a>Yang, M., Sheth, S. A., Schevon, C. A., McKhann, G. M., Mesgarani, N. “Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks.” *Proc. Interspeech 2015*, 2015. doi:[10.21437/Interspeech.2015-294](https://doi.org/10.21437/Interspeech.2015-294). Prior; deciding prior (heard speech, ECoG, DNN versus linear regression). [wiki: isca-yang15c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang15c_interspeech/article.md)
6. <a id="ref-6"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). Prior (bioRxiv 10.1101/350124, 2018-06); deciding prior and best comparable work for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md) [wiki: pmc-6351601-intelligible](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-intelligible/article.md)
7. <a id="ref-7"></a>Mesgarani, N., Chang, E. F. “Selective cortical representation of attended speaker in multi-talker speech perception.” *Nature*, 2012, 485(7397), 233-236. doi:[10.1038/nature11020](https://doi.org/10.1038/nature11020). Prior; heard-speech spectrogram reconstruction from ECoG. [wiki: doi-10.1038-nature11020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-nature11020/article.md)
8. <a id="ref-8"></a>Leonard, M. K., Baud, M. O., Sjerps, M. J., Chang, E. F. “Perceptual restoration of masked speech in human cortex.” *Nature Communications*, 2016, 7, 13619. doi:[10.1038/ncomms13619](https://doi.org/10.1038/ncomms13619). Prior; heard-speech linear spectrogram reconstruction from ECoG. [wiki: pmc-5187421-restoration](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5187421-restoration/article.md)
9. <a id="ref-9"></a>Smith, E., Kellis, S., House, P., Greger, B. “Decoding stimulus identity from multi-unit activity and local field potentials along the ventral auditory stream in the awake primate: implications for cortical neural prostheses.” *Journal of Neural Engineering*, 2013, 10(1), 016010. doi:[10.1088/1741-2560/10/1/016010](https://doi.org/10.1088/1741-2560/10/1/016010). Prior; cited by the target (ref. 38); macaque AI and rostral parabelt arrays, vocalization classification.
10. <a id="ref-10"></a>Glaser, J. I., Benjamin, A. S., Chowdhury, R. H., Perich, M. G., Miller, L. E., Kording, K. P. “Machine learning for neural decoding.” *arXiv*, 2017. arXiv:[1708.00909](https://arxiv.org/abs/1708.00909). Prior; the decoder library the target uses (ref. 52).
11. <a id="ref-11"></a>Han, C., O'Sullivan, J., Luo, Y., Herrero, J., Mehta, A. D., Mesgarani, N. “Speaker-independent auditory attention decoding without access to clean speech sources.” *Science Advances*, 2019, 5(5), eaav6134. doi:[10.1126/sciadv.aav6134](https://doi.org/10.1126/sciadv.aav6134). Concurrent; ECoG spectrogram reconstruction inside attention decoding. [concurrent] [wiki: doi-10.1126-sciadv.aav6134](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.aav6134/article.md)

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
- [`components/M05/heard-speech-reconstruction-recording-type.csv`](../../components/M05/heard-speech-reconstruction-recording-type.csv): M05 topic "heard-speech-reconstruction-recording-type", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/heard-speech-reconstruction-target-representation.csv`](../../components/M06/heard-speech-reconstruction-target-representation.csv): M06 topic "heard-speech-reconstruction-target-representation", every candidate paper with its decision (7345 slot-filled, 64 pattern match, usual design in 24, 4 read in full)
- [`components/M12/neural-speech-reconstruction-identification-test.csv`](../../components/M12/neural-speech-reconstruction-identification-test.csv): M12 topic "neural-speech-reconstruction-identification-test", every candidate paper with its decision (6960 slot-filled, 173 pattern match, usual design in 122, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface](../a-continuous-silent-speech-recognition-system-for-alterego-a-silent-speech-interface/) (2019). No shared measure: 14.8-16.4% error on unseen sentences (20-word vocabulary) from silent EMG; CTC beats the thesis's own classifier, but 10.7% likely relies on test sentences in its language model.
- [A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG](../a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg/) (2019). 71.8% on imagined 'in' vs 'cooperate', below the 77.6% best prior; later work tops 90%. Splitting channels into voted samples is new, but no test shows it helps.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers.
- [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../classification-of-articulator-movements-and-movement-direction-from-se/) (2019). HD-ECoG articulator and tongue-direction classes and patch sweep are standard; the ca. 1 cm² area picks and scores positions on the same trials (evaluation behind).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation is behind: no chance, spread or separate selection data.
- [Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex](../deep-learning-as-a-tool-for-neural-data-analysis-speech-classification-and-cross-frequency-coupl/) (2019). First ECoG classifier of a 54-57-syllable set (38.3% in the preprint, 55.1% published); its "deep" networks have one hidden layer, and revisions lifted the baseline more than the network.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
