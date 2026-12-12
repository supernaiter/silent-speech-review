# Overt speech decoding from cortical activity: a comparison of different linear methods

Le Godais, Roussel, Bocquelet, Aubert, Kahane, Chabardès, Yvert · Frontiers in Human Neuroscience 17:1124065 · 2023 · [doi:10.3389/fnhum.2023.1124065](https://doi.org/10.3389/fnhum.2023.1124065)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading and repetition, 641 French sentences, one participant | Overt reading or repetition |  | ● Standard |
| M02 Teacher signal | Own audio; articulatory targets from another speaker | Spectral targets from paired audio |  | ● Standard (Targets not the participant's (§2.4.2).) |
| M03 Train / calibrate | Per participant; synthesizer pretrained, then fine-tuned | Per-participant training |  | ● Standard |
| M04 Use-time act | Overt speech, offline | Overt speech production |  | ● Standard |
| M05 Sensing | 72-electrode ECoG, 0-200 Hz features | Clinical ECoG or sEEG |  | ● Standard |
| M06 Decoding | Least squares, ridge, PLS; direct vs articulatory route | Linear 7, deep network 7, unit selection 3 of 17 | 7 of 17 | ● Standard (PLS matches ridge; articulatory route weaker than its prior.) |
| M07 Runtime aids | None | No language model |  | – Not applicable |
| M08 Output | Mel cepstrum and F0 to MLSA vocoder | Spectral or vocoder parameters to a vocoder |  | ● Standard (Not intelligible (§4).) |
| M09 Confirmation | Offline | Offline |  | – Not applicable |
| M10 Correction | Offline | Offline |  | – Not applicable |
| M11 Eval reference | Recorded audio; articulation aligned from another speaker | Recorded audio of the same trial |  | ● Standard (Borrowed reference caps the indirect route (§4).) |
| M12 Evaluation | Whole-sentence correlation, 10-fold, shuffled chance | Spectral correlation against a chance reference |  | ● Standard (No speech-only score (§2.6.4).) |
| M13 Hardware & limits | Offline; headline uses about 100 ms future context | Clinical monitoring, offline |  | ✕ Not reported (Only a 10 ms synthesizer lookahead stated (§2.5); no latency.) |

</details>

## Verdict

The paper's [[1]](#ref-1) linear decoders reach a median per-sentence Mel-cepstrum correlation of 0.46 from one participant's ECoG, below the about 0.55 that the authors themselves cite for deep networks on the same features and sentences (§4; [[2]](#ref-2)), and far from today's 0.817 on a different, word-level spectrogram metric [[3]](#ref-3) [later]. The decoder (M06), its one changed component, is standard: linear and deep-network decoders tie at 7 each among 17 earlier intracranial speech synthesizers (Appendix), and the PLS variant it adds gives the same 0.46 as ridge regression. The articulatory route follows its one intracranial prior [[2]](#ref-2) with a linear first stage and another speaker's trajectories, so its loss to direct decoding (0.40 against 0.46) does not test articulatory intermediates as such; the authors name both confounds as possible reasons (§4). The abstract's "never" for linear decoding of articulatory movements from intracranial activity overlooks a study the paper cites, which decoded vowel kinematics per time window [[4]](#ref-4). Scores include 500 ms of silence at each sentence end against a shuffled-sample chance (§2.1.2.3, §2.6.4.2), so "well above chance" does not show spectral detail beyond speech versus silence, the part an earlier linear baseline captured [[5]](#ref-5).

## Against the field, component by component

### M06 Decoding: five linear variants, including PLS

**Usual approach:** Of 17 intracranial speech synthesizers first public before 2022-12, 7 are linear, 7 deep networks and 3 unit selection (Appendix); 4 linear ones regress continuous spectral targets, each with one model where reported [[6]](#ref-6). The paper runs least squares, ridge with three penalty rules, and PLS side by side.

**State of the art:** A subject-specific transformer reaches a grid-only spectrogram correlation of 0.817 on words over 43 participants (2024) [[3]](#ref-3) [later]; on their own metric the authors place deep networks at 0.55 against 0.45 for linear decoders (§4).

The comparison is a clean null: 0.45 for least squares, 0.46 for ridge and PLS, 0.63 for all on F0 (§3.1, Fig. 2). The authors' first-use claim for PLS (§4) holds (0 of 17, Appendix), but PLS only matches ridge, and its claimed benefits, less overfitting and "lower dimensional controls for the user" (§4), are not tested. The null result does not show linear decoders are adequate: a linear baseline "captures speech and silent intervals very accurately" while "the finer spectral dynamics within speech are lost" [[5]](#ref-5), and the paper gives no speech-only score. Verdict: standard.

### M06 Decoding: articulatory intermediate from borrowed trajectories

**Usual approach:** One of the 17 earlier synthesizers decodes articulation first, from audio-inferred trajectories with a recurrent network [[2]](#ref-2). The paper uses a linear first stage and time-aligns a male reference speaker's articulography to its participant's audio (§2.4.2).

**State of the art:** That 2019 study remains the reference: its direct decoder was 0.54 dB worse in mel-cepstral distortion than the articulatory route [[2]](#ref-2); no later intracranial study in the Appendix re-tests it.

The order reverses: direct 0.46, indirect with a fine-tuned synthesizer 0.40, without fine-tuning 0.08 (§3.3, Fig. 4E), a 13% relative loss<!--calc-->. Two parts change at once: linear articulatory decoding reaches about 0.25 against about 0.65 for the earlier network, and the targets are another speaker's warped movements, a ceiling for any decoder; the authors name both reasons (§4). The "never" in the abstract is too broad: the cited vowel study fitted L1-regularized linear models from sensorimotor high-gamma activity to measured articulator kinematics [[4]](#ref-4), though per 100 ms window, not as sentence trajectories. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading and repetition, 641 French sentences, one participant | Overt reading or repetition | – | standard |
| M02 Training-only supervision | Own audio; articulatory targets from another speaker | Spectral targets from paired audio | – | standard |
| M03 Training and adaptation | Per participant; synthesizer pretrained, then fine-tuned | Per-participant training | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech production | – | standard |
| M05 Sensors | 72-electrode ECoG, 0-200 Hz features | Clinical ECoG or sEEG | – | standard |
| M06 Processing and decoding | Least squares, ridge, PLS; direct vs articulatory route | Linear 7, deep network 7, unit selection 3 of 17 (7) | – | standard |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | Mel cepstrum and F0 to MLSA vocoder | Spectral or vocoder parameters to a vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Recorded audio; articulation aligned from another speaker | Recorded audio of the same trial | – | standard |
| M12 Evaluation | Whole-sentence correlation, 10-fold, shuffled chance | Spectral correlation against a chance reference | – | standard |
| M13 Device and cost | Offline; headline uses about 100 ms future context | Clinical monitoring, offline | – | not reported |

## Where the claims outrun the evidence

- "Well above chance levels" (Abstract): chance shuffles neural samples, while each sentence keeps 500 ms of silence at both ends and is correlated whole (§2.1.2.3, §2.6.4.2); tracking speech onset and offset alone would likely clear it.
- The best delay is read as decoding "speech intent more than auditory and sensory feedback" (§4), yet it raises the median only from 0.46 to 0.47 (§3.2, Fig. 3C, 3D), and temporal electrodes match frontal ones for acoustics, though frontal ones lead for articulatory trajectories (0.24 against 0.20, §3.4).
- Text and Figure 5 captions disagree: direct 0.40/0.41/0.46 against 0.39/0.40/0.45, indirect 0.36/0.38/0.40 against 0.38/0.38/0.41 (frontal/temporal/all, §3.4); the caption shows no temporal advantage for the indirect route.
- PCA size, PLS components, delay and context are chosen on the reported folds (§3.1, §3.2), so 0.47 is a test-set maximum.
- The headline setting looks 10 frames (about 100 ms) ahead (§3.1), yet §4 calls all methods real-time compatible.

## What the field needs next

- M06: linear variants scored on speech frames only.
- M06: direct versus articulatory routes with the decoder family held fixed and references inferred from the participant's own audio.
- M13: measured closed-loop latency of PLS decoding with MLSA synthesis.

## Questions for the authors

- Were the read and repeated productions of one sentence kept in the same fold?
- What is the median correlation on speech frames only?
- Which Figure 5 values are correct, captions or text?

## Appendix: literature search

Population for both topics: human decoders that reconstruct continuous speech acoustics from intracranial recordings (ECoG, sEEG, intracortical arrays) during speech production, drawn from the 180-study keyword pool of the intracranial-synthesis decoder table plus the decoders the target cites; heard-speech reconstruction, text or phoneme decoders, classifiers, encoding studies, reviews and non-intracranial signals excluded; versions merged; every candidate has an include or exclude decision in the topic files. Prior means first public before 2022-12; [concurrent] 2022-12 to 2023-12 (target first public 2023-06, the article date; the first author's 2022 thesis is a separate work, not a version of the article). Result: 17 prior studies and 5 [concurrent], all 5 deep networks. Works the target cites outside the population: heard-speech reconstruction (Pasley 2012, Akbari 2019), encoding studies (Bouchard 2013, Chartier 2018), classification or text decoding (Kellis 2010, Tankus 2012, Mugler 2014, Herff 2015, Ibayashi 2018, Moses 2019 and 2021, Makin 2020, Metzger 2022), synthesis from articulography by the same group (Bocquelet 2014, 2016) and an articulator-kinematics decoder without acoustic output [[4]](#ref-4).

- M06, intracranial-synthesis-decoder-architecture (topic table, appended). Inclusion rule: the population above, classified by the regression model run (deep network; linear, including Kalman filter and LDA on quantized spectral bins; unit selection) and, for linear decoders, whether PLS is run. Counts: 7,345 unique studies slot-filled for M06; 180 unique studies pattern match. Prior designs: linear 7 of 17 (linear regression on continuous targets 4, Kalman filter 1, LDA on bins 2), deep network 7, unit selection 3; PLS 0 of 17 (not named in the 15 with text; Herff 2016 and Angrick 2019 in Neurocomputing labelled from citing papers); [concurrent] deep network 5 of 5 (keyword pool, designs labelled per study). Read: [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7); state of the art [[3]](#ref-3). Known-item recall 0.75 (3 of 4 target-cited decoders in the collection; Martin 2014 lies outside the keyword pool and was added from the reference list); the topic table's earlier seed set gave 1.0.
- M06, articulatory-intermediate (topic table, appended). Inclusion rule: pathways that first decode an explicit articulatory representation from a non-acoustic signal and then convert it to acoustics or symbols, read at the target's date, with the source of the articulatory reference and the first-stage decoder recorded. Counts: 7,345 unique studies slot-filled for M06; 12 unique studies pattern match; 4 confirmed unique studies over all years. Prior designs: 2 (ECoG to audio-inferred trajectories with a recurrent decoder [[2]](#ref-2); imagined-speech scalp EEG to phonological categories); intracranial 1 of the 17 synthesizers above; none with a linear first stage or a reference borrowed from another speaker. Read: [[2]](#ref-2), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Le Godais, G., Roussel, P., Bocquelet, F., Aubert, M., Kahane, P., Chabardès, S., et al. “Overt speech decoding from cortical activity: a comparison of different linear methods.” *Frontiers in Human Neuroscience*, 2023, 17, 1124065. doi:[10.3389/fnhum.2023.1124065](https://doi.org/10.3389/fnhum.2023.1124065). Target. Version of record, published 23 June 2023. [wiki: doi-10.3389-fnhum.2023.1124065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1124065/article.md) [wiki: pmc-10326283-lineardecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10326283-lineardecode/article.md) [wiki: pmc-10326283-overtdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10326283-overtdec/article.md)
2. <a id="ref-2"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493–498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior (bioRxiv 2018-11); cited by the target; two-stage bLSTM through audio-inferred articulatory trajectories. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
3. <a id="ref-3"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Subject-agnostic transformer-based neural speech decoding from surface and depth electrode signals.” *bioRxiv*, 2024. doi:[10.1101/2024.03.11.584533](https://doi.org/10.1101/2024.03.11.584533). Later; published as "Transformer-based neural speech decoding from surface and depth electrode signals", Journal of Neural Engineering (2025), doi:10.1088/1741-2552/adab21. [later] [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md) [wiki: doi-10.1088-1741-2552-adab21](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adab21/article.md)
4. <a id="ref-4"></a>Conant, D. F., Bouchard, K. E., Leonard, M. K., Chang, E. F. “Human sensorimotor cortex control of directly measured vocal tract movements during vowel production.” *The Journal of Neuroscience*, 2018, 38(12), 2955–2966. doi:[10.1523/JNEUROSCI.2382-17.2018](https://doi.org/10.1523/JNEUROSCI.2382-17.2018). Prior; cited by the target; L1-regularized linear decoding of measured articulator kinematics from vSMC during vowels. [wiki: pmc-5864145-vsmcvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5864145-vsmcvowel/article.md)
5. <a id="ref-5"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9, 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Prior (bioRxiv 2022-04); sEEG dataset with a linear-regression spectrogram baseline. [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)
6. <a id="ref-6"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; cited by the target; linear spectrogram decoding of overt speech from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
7. <a id="ref-7"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior (bioRxiv 2018-11); ECoG DenseNet to log-mel spectrograms, six participants, single words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)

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
- [`components/M06/articulatory-intermediate.csv`](../../components/M06/articulatory-intermediate.csv): M06 topic "articulatory-intermediate", every candidate paper with its decision (7345 slot-filled, 12 pattern match, usual design in 2, 44 read in full)
- [`components/M06/intracranial-synthesis-decoder-architecture.csv`](../../components/M06/intracranial-synthesis-decoder-architecture.csv): M06 topic "intracranial-synthesis-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 180 pattern match, usual design in 79, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
