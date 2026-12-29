# Synthesizing intelligible utterances from EEG of imagined speech

Xiong W, Ma L, Li H. Frontiers in Neuroscience 19:1565848, 2025. [doi:10.3389/fnins.2025.1565848](https://doi.org/10.3389/fnins.2025.1565848)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued overt and imagined trials | Cued trials |  | ● Standard (Paired overt and imagined task in each trial.) |
| M02 Teacher signal | Overt-trial audio as imagined target | Paired audio |  | ● Standard (Audio carried to imagined EEG through overt EEG.) |
| M03 Train / calibrate | Per participant | Within participant |  | ● Standard (Split proportions not stated.) |
| M04 Use-time act | Imagined speech, four Chinese words | Imagined words |  | ● Standard (Closed set of four words, 15 trials each.) |
| M05 Sensing | 45 of 64 EEG channels | Scalp EEG |  | ● Standard (Channels chosen a priori.) |
| M06 Decoding | X-shaped autoencoders to waveform | Regression to acoustics, of 6 | 5 of 6 | ● Standard (No vocoder; inseparable from the inference loop.) |
| M07 Runtime aids | None | Lexicon |  | – Not applicable (Closed four-word set, no language model.) |
| M08 Output | Waveform, feedback loop | Waveform |  | ● Standard (Iterative loop with DTW against reference speech.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline.) |
| M11 Eval reference | Imagined EEG warped onto overt EEG | Overt-trained, DTW at scoring, of 6 | 3 of 6 | ● Standard (New combination of known parts; untested, its only check is circular.) |
| M12 Evaluation | Four-word listener choice; no null | Decoder-level null, of 6 | 4 of 6 | ▼ Behind (Reference speech enters the inference loop; no shuffled-EEG baseline.) |
| M13 Hardware & limits | Latency not reported | Latency |  | ✕ Not reported (Iterative synthesis loop without timing.) |

</details>

## Verdict

At first public (April 2025) its 91.23% listener identification of four imagined Chinese words (13 participants, four-option choice) [[1]](#ref-1) shares no measure with the best earlier imagined-speech synthesis, ASR CER 68.26% from six participants' EEG [[2]](#ref-2) and the best participant's covert ECoG dictation error of 42.2% against 50.0% chance [[3]](#ref-3), nor with today's [later] imagined-EEG CER 0.2474 on ten sentence classes from 12 subjects, before language-model correction [[4]](#ref-4). The reference construction (M11) is standard: warping imagined EEG onto the same trial's overt EEG combines two earlier parts, covert-to-overt neural warping [[5]](#ref-5) and overt EEG as a bridge to imagined EEG [[2]](#ref-2), and is untested; the X-shaped regression decoder (M06) is also standard. The evaluation (M12) is behind: no shuffled-EEG or noise-input baseline is given, although the best comparable prior found covert decoding no better than Gaussian-noise input across participants [[3]](#ref-3), and DTW against reference speech runs inside the inference loop (Fig. 8); if that reference is the true word's, as the §3 evaluation references are, word identity enters before listeners hear the output. The claim that no non-invasive imagined-speech synthesis existed (§1) is wrong: NeuroTalk did it two years earlier [[2]](#ref-2).

## Against the field, component by component

### M11 Reference construction: imagined EEG warped onto overt EEG

**Usual approach:** Train on overt data and score non-overt output after DTW to the overt recording, 3 of 6 earlier synthesizers from imagined, covert or mimed speech (Appendix) [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8); output DTW to the spoken voice as the training target, 1 of 6 [[2]](#ref-2); protocol timing, 1 of 6 [[3]](#ref-3). Here DTW warps the imagined EEG onto the denoised overt EEG, whose audio becomes the target (Fig. 3).

**State of the art:** Park et al. (2025) [later] drop DTW and fix timing by protocol [[4]](#ref-4); no matched comparison of alignments exists.

None of the 6 earlier synthesizers aligns in the neural input (Appendix), but both parts existed: covert ECoG power warped onto overt ECoG [[5]](#ref-5), DTW realignment of ECoG trials in an imagined-word classifier [[9]](#ref-9), and overt EEG linking imagined EEG to audio [[2]](#ref-2) [[10]](#ref-10). Verdict: standard, a new combination that is untested: the XI decoders are trained to output the imagined EEG (§2.4), and Table 1 scores the denoised overt EEG by correlation with that same imagined EEG (0.53 against 0.44 for ICA on "nao dian"), which measures fit to the training target; no run drops the alignment.

### M06 Decoder: X-shaped autoencoder regressing waveform frames

**Usual approach:** Regression from neural features to acoustic features, 5 of 6 earlier non-overt synthesizers (Appendix); one adversarial generator [[2]](#ref-2). Here fully connected autoencoders regress 400 ms waveform frames without a vocoder (§2.4).

**State of the art:** A Transformer to log-mel with a pretrained vocoder, DTW correlation 0.85 to 0.95 from covert ECoG (2024, prior) [[3]](#ref-3).

At test it receives its own reference-aligned output as input (Fig. 8), so its share of the result is inseparable from that loop. Verdict: standard.

### M12 Evaluation: a four-word choice without a null

**Usual approach:** A decoder-level null, 4 of 6 earlier non-overt synthesizers (Appendix): a control condition through the same DTW [[6]](#ref-6), DTW to a random sentence [[7]](#ref-7), chance correlation 0.17 against 0.32 [[8]](#ref-8), Gaussian-noise input [[3]](#ref-3). Here 24 listeners pick each item from the four words (§3).

**State of the art:** Komeiji et al. (2024, prior), covert ECoG: best participant's error 42.2% against 50.0% chance, but across participants not significantly below Gaussian-noise input [[3]](#ref-3).

A closed-set decoder can emit a class template from any input, as the NeuroTalk authors concede [[2]](#ref-2). Word identity can reach the output besides the EEG: through DTW against reference speech inside the inference loop (Fig. 8), if the true word's reference is used, and through parameters chosen by synthesis SNR on unnamed data (§2.4); DTW alone lifts control reconstructions above zero [[6]](#ref-6). Verdict: behind the best comparable work [[3]](#ref-3); four earlier studies meet the condition (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued overt and imagined trials | Cued trials | – | standard |
| M02 Training-only supervision | Overt-trial audio as imagined target | Paired audio | – | standard |
| M03 Training and adaptation | Per participant | Within participant | – | standard |
| M04 Use-time action | Imagined speech, four Chinese words | Imagined words | – | standard |
| M05 Sensors | 45 of 64 EEG channels | Scalp EEG | – | standard |
| M06 Processing and decoding | X-shaped autoencoders to waveform | Regression to acoustics, of 6 (5) | [[3]](#ref-3) (2024): DTW r 0.85-0.95 | standard |
| M07 Lexicon and LM | None | Lexicon | – | not applicable |
| M08 Output | Waveform, feedback loop | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Imagined EEG warped onto overt EEG | Overt-trained, DTW at scoring, of 6 (3) | [[4]](#ref-4) (2025): no DTW | standard |
| M12 Evaluation | Four-word listener choice; no null | Decoder-level null, of 6 (4) | [[3]](#ref-3) (2024): best TER 42.2%, noise-input null | behind |
| M13 Device and cost | Latency not reported | Latency | – | not reported |

## Where the claims outrun the evidence

- "First time" (§4) is contradicted by the target's own citation of imagined sEEG synthesis [[8]](#ref-8); "no synthesis of imagined speech through non-invasive" interfaces (§1) by NeuroTalk [[2]](#ref-2); neither NeuroTalk nor [[3]](#ref-3) is cited.
- Listener accuracy this far above earlier four-class imagined-EEG classifiers, such as 48.41% on other words and subjects [[10]](#ref-10), calls for a classifier on the same trials before it is credited to the EEG.
- Synthesized speech is closer to the reference than recorded speech for 8 of 13 participants (Table 2) and the authors credit DTW frame correction against the reference (§3).
- MFCC similarity is near ceiling for synthesized and recorded speech alike, the worst above 0.95 (Table 3); its comparison with 0.69 for overt English ECoG synthesis (§3) is not like-for-like.

## What the field needs next

- M12: pass shuffled and resting EEG through the full loop with a random word's reference, and report a four-way classifier on the same trials.
- M11: compare EEG-domain alignment with output-space DTW [[2]](#ref-2) and protocol timing [[4]](#ref-4) on the same recordings.
- M04 and M12: hold out words, as NeuroTalk did [[2]](#ref-2), and score open transcription.

## Questions for the authors

- Which reference speech enters the test-time DTW step (Fig. 8): the true word's?
- How many trials per word were held out for the listener samples?
- On which data were the 20 SNR evaluations run that selected the final parameters (§2.4), and why the lowest SNR?

## Appendix: literature search

Dating: target first public 2025-04 (published 2025-04-17, no preprint); prior before 2024-10, [concurrent] 2024-10 to 2025-10, [later] after 2025-10. One population serves all three topics: acoustic synthesis from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) during imagined, covert or mimed speech. Overt-only synthesizers, attempted speech by paralysed participants (including Guenther 2009, cited by the target), perception-only reconstruction, text or class decoders, analysis studies without a decoder [[5]](#ref-5), classifiers with neural DTW [[9]](#ref-9), overviews (including a same-group embedding analysis of the NeuroTalk recordings, arXiv 2312.05814) and data sets are excluded; versions count once. Population: 6 prior studies, each design checked in its text: [[6]](#ref-6), [[7]](#ref-7), [[11]](#ref-11), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3); [concurrent] candidates (a data set, an EEG-to-text model, a perception study) excluded; [later] [[4]](#ref-4) and an overt, whispered and imagined EEG study (2025-10). Known-item recall: 1.0 (2 of 2 decoders cited by the target that fall in the population).

**M11, imagined-speech-acoustic-reference.** Inclusion rule: the population above; design compared: overt recording of the same item with the output time-warped, protocol timing, or alignment in the neural input. Counts: 234 slot-filled (unique studies); keyword matches 179 unique studies (main text). Usual design: overt-trained, non-overt output scored after DTW, 3 of 6; output DTW as the training target 1 of 6; protocol timing 1 of 6; reference not stated 1 of 6; neural-input alignment 0 of 6. Precedents for its parts: neural covert-to-overt warping [[5]](#ref-5), neural DTW in a classifier [[9]](#ref-9), overt EEG as a bridge [[10]](#ref-10) [[2]](#ref-2). Keyword search of the whole collection (main text) for DTW with non-overt, overt and neural terms in one sentence: 10 records, 4 unique studies (the target, [[2]](#ref-2), [[5]](#ref-5), and one paper describing [[6]](#ref-6)); none besides the target aligns in the neural input to build training pairs. Read: [[2]](#ref-2) Method and Introduction, [[5]](#ref-5) Methods, [[9]](#ref-9) Methods, [[10]](#ref-10) Abstract, [[7]](#ref-7) Results, [[3]](#ref-3) Sec. 1, [[6]](#ref-6) and [[8]](#ref-8) (prior); [[4]](#ref-4) Abstract (state of the art).

**M06, neural-speech-synthesis-decoder.** Inclusion rule: the population above; design compared: the mapping to acoustics. Counts: 7,345 slot-filled (unique studies); keyword matches 179 unique studies (main text). Usual design: regression to acoustic features, 5 of 6; adversarial generator 1 of 6. Read: [[11]](#ref-11) Sec. 5.3 (prior); [[3]](#ref-3) Abstract (state of the art). Known-item recall: 1.0.

**M12, neural-speech-synthesis-null-reference.** Inclusion rule: the population above; design compared: a decoder-level null (control condition, random alignment, chance from non-speech data, noise input); a chance level for a listener test alone, or for an unseen item only, does not count. Counts: 6,960 slot-filled (unique studies); keyword matches 179 unique studies (main text). Usual design: decoder-level null, 4 of 6; no null 2 of 6; listener test 2 of 6. Read: [[3]](#ref-3) Sec. 3 and Abstract, [[7]](#ref-7) Results, [[10]](#ref-10) Abstract (prior); [[3]](#ref-3) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xiong, W., Ma, L., Li, H. “Synthesizing intelligible utterances from EEG of imagined speech.” *Frontiers in Neuroscience*, 2025, 19, 1565848. doi:[10.3389/fnins.2025.1565848](https://doi.org/10.3389/fnins.2025.1565848). Target. Published 2025-04-17 (received 2025-01-23, accepted 2025-04-02). [wiki: doi-10.3389-fnins.2025.1565848](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2025.1565848/article.md) [wiki: pmc-12043648-eegsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-eegsynth/article.md) [wiki: pmc-12043648-ets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-ets/article.md) [wiki: pmc-12043648-synthutt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-synthutt/article.md) [wiki: pmc-12043648-eeg-utterance-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12043648-eeg-utterance-synth/article.md)
2. <a id="ref-2"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior (NeuroTalk); not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
3. <a id="ref-3"></a>Komeiji, S., Shigemi, K., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Speech Synthesis from Electrocorticogram During Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder.” *bioRxiv*, 2024. doi:[10.1101/2024.08.21.608927](https://doi.org/10.1101/2024.08.21.608927). Prior (bioRxiv v1 2024-08-22); not cited by the target. [wiki: doi-10.1101-2024.08.21.608927](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.21.608927/article.md)
4. <a id="ref-4"></a>Park, H., Cho, Y., Kim, H. “EEG-to-Voice Decoding of Spoken and Imagined speech Using Non-Invasive EEG.” *arXiv preprint*, 2025. arXiv:[2512.22146](https://arxiv.org/abs/2512.22146). arXiv v1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-to-voice-decoding-of-spoken-and-imagined-speech-using-non-invasive-eeg) [wiki: arxiv-2512.22146](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.22146/article.md) [wiki: arxiv-2512-22146-eegvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eegvoice/article.md) [wiki: arxiv-2512-22146-eeg2voice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-22146-eeg2voice/article.md) [wiki: arxiv-2512.22146-e2voice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.22146-e2voice/article.md)
5. <a id="ref-5"></a>Brumberg, J. S., Krusienski, D. J., Chakrabarti, S., Gunduz, A., Brunner, P., Ritaccio, A. L., et al. “Spatio-Temporal Progression of Cortical Activity Related to Continuous Overt and Covert Speech Production in a Reading Task.” *PLoS ONE*, 2016, 11(11), e0166872. doi:[10.1371/journal.pone.0166872](https://doi.org/10.1371/journal.pone.0166872). Prior; analysis study. [wiki: doi-10.1371-journal.pone.0166872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0166872/article.md) [wiki: pmc-5119784-cortprog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5119784-cortprog/article.md) [wiki: pmc-5119784-spatio](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5119784-spatio/article.md)
6. <a id="ref-6"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md)
7. <a id="ref-7"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior (bioRxiv 2018-11); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
8. <a id="ref-8"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior (bioRxiv 2020-12); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
9. <a id="ref-9"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6, 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Prior; classifier, not a synthesizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md)
10. <a id="ref-10"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior. [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
11. <a id="ref-11"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Interspeech 2020*, 2020. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)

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
- [`components/M06/neural-speech-synthesis-decoder.csv`](../../components/M06/neural-speech-synthesis-decoder.csv): M06 topic "neural-speech-synthesis-decoder", every candidate paper with its decision (7345 slot-filled, 179 pattern match, usual design in 12, 4 read in full)
- [`components/M11/imagined-speech-acoustic-reference.csv`](../../components/M11/imagined-speech-acoustic-reference.csv): M11 topic "imagined-speech-acoustic-reference", every candidate paper with its decision (234 slot-filled, 179 pattern match, usual design in 3, 3 read in full)
- [`components/M12/neural-speech-synthesis-null-reference.csv`](../../components/M12/neural-speech-synthesis-null-reference.csv): M12 topic "neural-speech-synthesis-null-reference", every candidate paper with its decision (6960 slot-filled, 179 pattern match, usual design in 9, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
