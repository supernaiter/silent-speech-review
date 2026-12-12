# Relating the fundamental frequency of speech with EEG using a dilated convolutional network

Puffay C, Van Canneyt J, Vanthornhout J, Van hamme H, Francart T. Interspeech 2022 (arXiv preprint 2022). [doi:10.21437/Interspeech.2022-315](https://doi.org/10.21437/Interspeech.2022-315) · [arXiv:2207.01963](https://arxiv.org/abs/2207.01963)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to stories | Listening |  | ● Standard (Passive listening with a comprehension q) |
| M02 Teacher signal | Labels from stimulus timing | Stimulus-derived labels |  | ● Standard (Labels come from segment timing.) |
| M03 Train / calibrate | Per listener vs pooled | Per listener (of 31) | 26 of 31 | ● Standard (Networks mostly pooled (5 of 9 earlier).) |
| M04 Use-time act | Listening only | Listening |  | ● Standard (No task beyond attention checks.) |
| M05 Sensing | 64-channel scalp EEG | Scalp EEG |  | ● Standard (BioSemi, 60 listeners.) |
| M06 Decoding | f0-band stream beside envelope | Low-frequency only (of 38) | 35 of 38 | ▲ Ahead (No earlier network takes an f0-band stre) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon.) |
| M08 Output | Match or mismatch decision | Reconstruction or decision |  | ● Standard (Binary decision per segment.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus segments | Stimulus segments |  | ● Standard (Mismatch is the segment 1 s later.) |
| M12 Evaluation | Accuracy, Wilcoxon tests | Same listeners, held-out data |  | ● Standard (No repeated runs; no artifact control.) |
| M13 Hardware & limits | Laboratory, offline | Laboratory |  | – Not applicable (Shielded booth, insert phones.) |

</details>

## Verdict

At publication the paper [[1]](#ref-1) was the first to feed an f0-band stream to a neural network in an EEG match-mismatch task (Appendix), and its two-stream model raised median accuracy on 2 s segments from about 0.64 with the group's envelope-only dilated design [[2]](#ref-2) to about 0.71 on each male-narrated story (Fig. 5). Today a [later] network with an f0-band (70-220 Hz) stream beside the envelope gains less on another corpus and 3 s segments, 78.41% to 80.89% on unseen listeners [[3]](#ref-3); no study reports the 2 s condition (Appendix). The changed component, the stream related to EEG (M06), is ahead by design: none of 38 earlier listening decoders gives that band to a network (Appendix); cross-listener training (M03) is standard. The f0 evidence has no artifact control and no linear f0 decoder on the same task, so the network is not shown to beat the linear method [[4]](#ref-4); the two-stream gain also adds a second EEG stream, and "subject-specific training data is not required" rests on a non-significant test across 20 listeners (Fig. 6).

## Against the field, component by component

### M06 Processing: an f0-band stream beside the envelope

**Usual approach:** Of 38 earlier decoders relating continuous speech to scalp or ear EEG during listening, 35 use low-frequency features only (envelope, spectrogram, phonetic or word features); 9 are neural networks, all on such features, envelope regressors [[5]](#ref-5), [[6]](#ref-6) and the group's match-mismatch networks [[2]](#ref-2), [[7]](#ref-7) (Appendix). The 3 with an f0-band feature are not networks: a ridge decoder of the frequency-following response to music [[8]](#ref-8), attention decoding from the brainstem response [[9]](#ref-9) and linear f0 tracking of stories [[4]](#ref-4). The paper adds a 75-175 Hz stream (EEG at 1024 Hz, 36 ms receptive field) to the network (§2.2, §2.4).

**State of the art:** A [later] 2024 study adopts the target's mismatch rule (one segment 1 s later) on another corpus with 3 s segments, feeds a 70-220 Hz band to a deep decoder, and combines it post hoc with an envelope decoder: 78.41% to 80.89% on unseen listeners, decoders averaged over 100 training runs [[3]](#ref-3). The group's [later] work lists f0 among features that improve deep decoders [[10]](#ref-10); [later] speech-regressing networks make no f0-band comparison [[11]](#ref-11).

The closest earlier designs differ on this step: Greenlaw et al. reconstruct the 80-300 Hz band linearly [[8]](#ref-8); Monesi et al. already combined envelope and phonetic features in one match-mismatch LSTM [[7]](#ref-7). New is that a high-rate, largely subcortical band survives in a network on the group's 60-listener corpus and adds to the envelope: about 0.71 against 0.64 (Fig. 5; p < 0.001 per story, §3.2), about 0.07 absolute and 11% relative<!--calc-->, with the same split and labels on both sides, against about 2.5 points in the [later] study<!--calc-->. Verdict: ahead (design), repeated across two stories and across listeners, with no repeated training runs. The f0 model failed on all eight female-narrated stories (§3.1), which the authors attribute to skull low-pass filtering or f0 variability (§4).

### M03 Training: one f0 model across listeners

**Usual approach:** 26 of 31 earlier decoders in the searched set train one model per listener [[12]](#ref-12), mostly linear; among the 9 earlier networks at least 5 pool listeners, including the group's dilated and LSTM networks [[2]](#ref-2), [[7]](#ref-7), whose 2020 LSTM by the authors' account "generalizes well to unseen subjects" (Appendix). The paper trains the f0 model both ways and tests both on the same 20 listeners (§2.5).

**State of the art:** The [later] f0-band decoders of 2024 are trained across listeners and generalise to unseen ones; fine-tuning the composite to each seen listener reaches 83.79% [[3]](#ref-3). Subject-independent brainstem-response decoding was prior (2019) [[9]](#ref-9); the [concurrent] VLAAI also trains across listeners [[13]](#ref-13).

Medians are about 0.68 (subject-dependent) against 0.62 (subject-independent) on M1, 0.57 against 0.59 on M2 and 0.60 against 0.65 on both (Fig. 6), non-significant either way. The pooled model sees 40 other listeners, each per-listener model 80% of one recording (§2.5): source and amount of data are confounded. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to stories | Listening | – | standard |
| M02 Training-only supervision | Labels from stimulus timing | Stimulus-derived labels | – | standard |
| M03 Training and adaptation | Per listener vs pooled | Per listener (of 31) (26) | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | f0-band stream beside envelope | Low-frequency only (of 38) (35) | – | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Match or mismatch decision | Reconstruction or decision | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus segments | Stimulus segments | – | standard |
| M12 Evaluation | Accuracy, Wilcoxon tests | Same listeners, held-out data | – | standard |
| M13 Device and cost | Laboratory, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "Evidence of neural tracking of the f0" (Abstract) has no stimulus-artifact control in the 75-175 Hz band. Shielded phones (§2.1) and the failure on female voices argue against a pure artifact; no decoupled-phone recording is reported.
- Nonlinearity is the motivation (Abstract), yet no linear f0 decoder is scored on the same split, although linear match-mismatch [[14]](#ref-14) and linear f0 tracking [[4]](#ref-4) existed.
- The authors read the gain as "additional information carried by f0 is not present in the speech envelope" (§4), but the two-feature model also adds a 75-175 Hz EEG stream and a second 16x32 similarity matrix (§2.4.2); a time-shifted f0 stream would separate information from capacity.
- "Subject-specific training data is not required in practical applications" (§5) generalises from 20 listeners of male voices; the [later] decoders gain from per-listener fine-tuning [[3]](#ref-3).

## What the field needs next

- M06: env+f0 against env plus a time-shifted f0 stream, and against a linear f0 decoder, on the same 2 s split with several training runs.
- M12: recordings with decoupled transducers to bound stimulus artifact.
- M06: an f0 stream for female voices, for example from higher harmonics, which strengthened linear f0 responses (abstract of [[4]](#ref-4)).
- M03: per-listener against pooled training at equal data, in hearing-impaired listeners.

## Questions for the authors

- Are the models of Fig. 4 and Fig. 5 subject-dependent or subject-independent, and how many listeners enter Fig. 5?
- How many training runs lie behind each condition, and what is their spread?

## Appendix: literature search

- M06 eeg-speech-envelope-decoder-architecture. Inclusion rule: the population of this topic table (decoders relating continuous speech, or in one study continuous music streams [[8]](#ref-8), to scalp or ear EEG during listening: linear backward decoders and CCA, network reconstruction, and networks taking EEG and speech), screened at the target's first public date (prior before 2022-01; [concurrent] 2022-01 to 2023-01), plus the decoders the target cites; each study labelled by the speech feature it relates to EEG (low-frequency features only, or an f0-band feature around 75-300 Hz) and by whether it is a neural network. Classifiers of evoked responses to repeated syllables, forward-only encoding, MEG and intracranial work excluded. Pattern match 165 unique studies over the collection; 31 prior studies in the searched set plus 7 cited by the target outside it (Accou 2020, Monesi 2020, Accou 2021, Etard 2019, Van Canneyt 2021, de Cheveigne 2021, Lesenfants 2019), 38 in all. Designs among the 38: low-frequency features only 35; f0-band feature 3, none a network; neural networks 9, none with an f0-band stream; several features combined in one network 1. Main-text keyword scan (EEG, f0 terms, network terms, listening terms) up to 2022: 75 records, 30 sampled and decided, none besides the target a network with an f0-band stream. Read in full: [[8]](#ref-8), [[7]](#ref-7), [[3]](#ref-3); read at the matching passage: [[10]](#ref-10); [[9]](#ref-9) and [[4]](#ref-4) at their abstracts. Also read for this topic table: [[5]](#ref-5), [[6]](#ref-6), [[12]](#ref-12), [[13]](#ref-13), [[11]](#ref-11). Later work on this component outside the searched set: [[3]](#ref-3), which cites the target; no later study reports 2 s segments. Known-item recall 1.0 (2 of 2).
- M03 eeg-speech-envelope-decoder-subject-training. Inclusion rule: the 31 prior studies of the M06 population in the searched set, labelled by training regime; the 7 cited by the target outside it are labelled only where the target or an abstract states the regime, so the count uses 31, with the 9 networks of the 38 counted separately. Pattern match 165 unique studies; one decoder per subject 26, pooled across subjects 5. Networks: pooled 5 (3 in the searched set, plus Accou 2020 and Monesi 2020 per the target's §1), per listener 3, unlabelled 1. Read in full: [[7]](#ref-7). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Puffay, C., Van Canneyt, J., Vanthornhout, J., Van hamme, H., Francart, T. “Relating the fundamental frequency of speech with EEG using a dilated convolutional network.” *Interspeech 2022*, 2022, 4038-4042. doi:[10.21437/Interspeech.2022-315](https://doi.org/10.21437/Interspeech.2022-315). arXiv:[2207.01963](https://arxiv.org/abs/2207.01963). Target. First public as arXiv 2207.01963 (2022-07-05); proceedings version 2022-09. [wiki: isca-puffay22-f0eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22-f0eeg/article.md) [wiki: isca-puffay22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22_interspeech/article.md)
2. <a id="ref-2"></a>Accou, B., Jalilpour Monesi, M., Montoya-Martínez, J., Van hamme, H., Francart, T. “Modeling the relationship between acoustic stimulus and EEG with a dilated convolutional neural network.” *28th European Signal Processing Conference (EUSIPCO 2020)*, 2021, 1175-1179. doi:[10.23919/Eusipco47968.2020.9287417](https://doi.org/10.23919/Eusipco47968.2020.9287417). Same-group prior; cited by the target (ref. 9); envelope-only dilated match-mismatch network.
3. <a id="ref-3"></a>Thornton, M., Mandic, D., Reichenbach, T. “Decoding envelope and frequency-following EEG responses to continuous speech using deep neural networks.” *IEEE Open Journal of Signal Processing*, 2024, 5, 700-716. doi:[10.1109/OJSP.2024.3378593](https://doi.org/10.1109/OJSP.2024.3378593). arXiv:[2312.09768](https://arxiv.org/abs/2312.09768). Later; first public as arXiv 2312.09768 (2023-12-15); extends the authors' ICASSP 2023 Auditory EEG Challenge entry (arXiv 2303.06435, 2023-03); cites the target. [later]
4. <a id="ref-4"></a>Van Canneyt, J., Wouters, J., Francart, T. “Neural tracking of the fundamental frequency of the voice: The effect of voice characteristics.” *European Journal of Neuroscience*, 2021, 53(11), 3640-3653. doi:[10.1111/ejn.15229](https://doi.org/10.1111/ejn.15229). Same-group prior; cited by the target (ref. 6); linear f0 tracking of stories.
5. <a id="ref-5"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O’Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9(1), 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; not cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
6. <a id="ref-6"></a>Zhang, Z., Zhang, G., Dang, J., Wu, S., Zhou, D., Wang, L. “EEG-Based Short-Time Auditory Attention Detection Using Multi-Task Deep Learning.” *Interspeech 2020*, 2020, 2517-2521. doi:[10.21437/Interspeech.2020-2013](https://doi.org/10.21437/Interspeech.2020-2013). Prior; not cited by the target. [wiki: isca-zhang20t_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang20t_interspeech/article.md)
7. <a id="ref-7"></a>Monesi, M. J., Accou, B., Francart, T., Van hamme, H. “Extracting Different Levels of Speech Information from EEG Using an LSTM-Based Model.” *Interspeech 2021*, 2021, 526-530. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). Same-group prior; not cited by the target. [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md) [wiki: isca-monesi21-eeglstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21-eeglstm/article.md)
8. <a id="ref-8"></a>Greenlaw, K. M., Puschmann, S., Coffey, E. B. J. “Decoding of envelope vs. fundamental frequency during complex auditory stream segregation.” *Neurobiology of Language*, 2020, 1(3), 268-287. doi:[10.1162/nol_a_00013](https://doi.org/10.1162/nol_a_00013). Prior; not cited by the target; linear reconstruction of envelope and frequency-following response, music streams. [wiki: pmc-10158587-envf0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10158587-envf0/article.md)
9. <a id="ref-9"></a>Etard, O., Kegler, M., Braiman, C., Forte, A. E., Reichenbach, T. “Decoding of selective attention to continuous speech from the human auditory brainstem response.” *NeuroImage*, 2019, 200, 1-11. doi:[10.1016/j.neuroimage.2019.06.029](https://doi.org/10.1016/j.neuroimage.2019.06.029). Prior; cited by the target (ref. 15).
10. <a id="ref-10"></a>Puffay, C., Vanthornhout, J., Gillis, M., De Clercq, P., Accou, B., Van hamme, H., et al. “Classifying coherent versus nonsense speech perception from EEG using linguistic speech features.” *Scientific Reports*, 2024, 14, 18922. doi:[10.1038/s41598-024-69568-0](https://doi.org/10.1038/s41598-024-69568-0). Later; same group. [later] [wiki: pmc-11324895-coherent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11324895-coherent/article.md)
11. <a id="ref-11"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S., et al. “Toward fully-end-to-end listened speech decoding from EEG signals.” *arXiv preprint*, 2024. arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/toward-fully-end-to-end-listened-speech-decoding-from-eeg-signals) [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md)
12. <a id="ref-12"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Same-group prior; cited by the target (ref. 3). [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
13. <a id="ref-13"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Concurrent; same group; first public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
14. <a id="ref-14"></a>de Cheveigné, A., Slaney, M., Fuglsang, S. A., Hjortkjær, J. “Auditory stimulus-response modeling with a match-mismatch task.” *Journal of Neural Engineering*, 2021, 18(4), 046040. doi:[10.1088/1741-2552/abf771](https://doi.org/10.1088/1741-2552/abf771). Prior; cited by the target (ref. 7).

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
- [`components/M03/eeg-speech-envelope-decoder-subject-training.csv`](../../components/M03/eeg-speech-envelope-decoder-subject-training.csv): M03 topic "eeg-speech-envelope-decoder-subject-training", every candidate paper with its decision (1526 slot-filled, 165 pattern match, usual design in 28, 8 read in full)
- [`components/M06/eeg-speech-envelope-decoder-architecture.csv`](../../components/M06/eeg-speech-envelope-decoder-architecture.csv): M06 topic "eeg-speech-envelope-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Based Multiword Imagined Speech Classification for Persian Words](../eeg-based-multiword-imagined-speech-classification-for-persian-words/) (2022). No shared measure: 32% for six Persian words plus rest on private EEG, up to 88% when each class comes from a different recording, a recording-time confound the paper's own results reveal.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
