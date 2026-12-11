# Speech Reception Threshold Estimation via EEG-Based Continuous Speech Envelope Reconstruction

Borges HB, Zaar J, Alickovic E, Christensen CB, Kidmose P. European Journal of Neuroscience, 2025 (bioRxiv 2024). [doi:10.1111/ejn.70083](https://doi.org/10.1111/ejn.70083)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Clean audiobook, 16 one-minute trials per listener | Per-listener recordings of clean speech |  | ● Standard |
| M02 Teacher signal | Stimulus envelope, 1-8 Hz | Stimulus envelope as target |  | ● Standard |
| M03 Train / calibrate | Per-listener linear decoder on clean trials | Per-listener decoder trained on clean speech |  | ● Standard |
| M04 Use-time act | Audiobook at five noise levels centred on each behavioral threshold | Test sentences as EEG material, of 6 prior | 4 of 6 | ● Standard |
| M05 Sensing | 64-channel scalp EEG | Scalp EEG, 64 channels |  | ● Standard |
| M06 Decoding | Linear backward decoder | Linear backward decoder |  | ● Standard |
| M07 Runtime aids | None | None |  | – Not applicable |
| M08 Output | Sigmoid midpoint of accuracy versus noise level | Sigmoid midpoint |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Danish HINT adaptive threshold | Behavioral threshold from a speech test |  | ● Standard |
| M12 Evaluation | Shares within 2 and 3 dB; no correlation | Share within a dB limit or mean deviation, of 3 prior | 2 of 3 | ● Standard (No constant-estimate baseline (0 of 3 prior).) |
| M13 Hardware & limits | Laboratory | Laboratory |  | ● Standard |

</details>

## Verdict

At first public, this paper's 15 of 20 listeners within 2 dB of the behavioral speech reception threshold, and all 20 within 3 dB [[1]](#ref-1), was level with the best earlier result under the same design, an envelope model scored by sigmoid midpoint that placed about 15 of 19 listeners within 2 dB [[2]](#ref-2)<!--calc-->; that study's best, 89%, added phonetic features and was chosen among band-by-feature variants on the same listeners. Today the only newer result is the same group's, on the same protocol: all older listeners within 3 dB, SD 1.2 dB [[3]](#ref-3). The decoder reconstructs the acoustic envelope of heard speech as an objective hearing test; it decodes no linguistic content. The one changed component is the EEG material (M04), continuous speech instead of the test sentences that 4 of 6 earlier studies used (Appendix), and it is standard: story tracking was already shown to follow intelligibility in noise [[4]](#ref-4), and the threshold method is Vanthornhout's [[5]](#ref-5). The decisive confound is in evaluation (M12): noise levels are centred on each listener's behavioral threshold, and those thresholds span only 2.72 dB (Sec. 4.1), so a constant estimate at the group mean is within 2.07 dB of every listener with a difference SD of at most 1.19 dB, below the 1.40 dB reported at first public (1.45 dB in the journal)<!--calc-->. The group-level agreement holds; an individual estimate is not yet shown.

## Against the field, component by component

### M04 Use-time action: continuous speech as the EEG material

**Usual approach:** 4 of 6 earlier EEG studies relating neural tracking in noise to measured intelligibility used test sentences as the EEG material, including all 3 that estimated a per-listener threshold (Appendix) [[2]](#ref-2), [[6]](#ref-6). Here one-minute audiobook excerpts are played at five noise levels around each listener's behavioral threshold, plus clean speech (Sec. 2.2.4).

**State of the art:** Under the same scoring, the best earlier result is the theta-band envelope model with matrix sentences, 88% within 2 dB of the listeners with a valid estimate (2019) [[2]](#ref-2). The only later result uses this protocol: all older listeners within 3 dB, SD 1.2 dB (2025, [later]) [[3]](#ref-3).

Verschueren et al. had used a natural story in noise and concluded natural speech is feasible for the objective measure [[4]](#ref-4); Van Hirtum et al. used a continuous story at -8 to 8 dB SNR with preschoolers [[7]](#ref-7). The new step is a per-listener threshold on continuous speech, which none of the 3 earlier per-listener studies took (Appendix). Its gain over sentences is unmeasured, since behavioral test, language and noise grid all differ from the comparison study, as the authors list (Sec. 4.1); they also note the approach presumes a behavioral threshold (Sec. 4.1), which excludes the non-responsive listeners that motivate it (Sec. 1). Verdict: standard.

### M12 Evaluation: what agreement within 3 dB can show

**Usual approach:** 2 of the 3 earlier per-listener threshold studies report agreement as a share within a dB limit or a mean deviation, as this paper does (Sec. 3.1); 1 reports an across-listener correlation, r = 0.69 [[5]](#ref-5); none compares with a constant estimate (Appendix).

**State of the art:** The later same-protocol study (2025) again reports the within-3-dB share and a 1.2 dB difference SD, in older listeners whose behavioral thresholds span -5.4 to -4.0 dB [[3]](#ref-3).

The five noise levels are centred on each listener's behavioral threshold (Sec. 2.2.4), so the sigmoid midpoint is fitted on a grid whose centre is the answer. The confound predates this paper: Muncke et al. also centred the levels on each threshold and reported a mean deviation of 1.2 dB against a behavioral SD of 0.9 dB [[6]](#ref-6). The authors tested the grid by a shift simulation for one representative participant (p = 0.20, Sec. 4.1) and note the narrow threshold range of young listeners (Sec. 4.1, 4.3). Verdict: standard. It still undoes the reading of "within 3 dB of the behavioral SRT for all participants" (Abstract; Sec. 5) as individual accuracy.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Clean audiobook, 16 one-minute trials per listener | Per-listener recordings of clean speech | – | standard |
| M02 Training-only supervision | Stimulus envelope, 1-8 Hz | Stimulus envelope as target | – | standard |
| M03 Training and adaptation | Per-listener linear decoder on clean trials | Per-listener decoder trained on clean speech | – | standard |
| M04 Use-time action | Audiobook at five noise levels centred on each behavioral threshold | Test sentences as EEG material, of 6 prior (4) | Same protocol [later]: all older listeners within 3 dB [[3]](#ref-3) | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG, 64 channels | – | standard |
| M06 Processing and decoding | Linear backward decoder | Linear backward decoder | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Sigmoid midpoint of accuracy versus noise level | Sigmoid midpoint | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Danish HINT adaptive threshold | Behavioral threshold from a speech test | – | standard |
| M12 Evaluation | Shares within 2 and 3 dB; no correlation | Share within a dB limit or mean deviation, of 3 prior (2) | Same protocol [later]: SD of difference 1.2 dB [[3]](#ref-3) | standard |
| M13 Device and cost | Laboratory | Laboratory | – | standard |

## Where the claims outrun the evidence

- "Within 3 dB ... for all participants" (Abstract) is met by a constant estimate under the same spread<!--calc-->; the authors ask for tests with a wider threshold range (Sec. 4.3).
- A grid centred on each behavioral threshold would by itself pull the midpoint toward it; the shift simulation (p = 0.20, Sec. 4.1) covers one participant, and the authors call the small bias possibly "coincidental" (Sec. 4.1).
- The comparison with Lesenfants et al. (8 of 19 within 2 dB, Sec. 4.1) uses their delta-band envelope model; their theta-band envelope model with the same scoring reached about 15 of 19 [[2]](#ref-2)<!--calc-->. The authors credit the gain from phonetic and spectral features to that study (Sec. 4.3).

## What the field needs next

- M12: listeners with hearing loss and a wide spread of behavioral thresholds, with the across-listener correlation and a constant-estimate baseline.
- M04: noise levels fixed across listeners or set without the behavioral threshold, as the no-response use case requires; matrix sentences and audiobook speech in the same listeners.

## Questions for the authors

- What is the across-listener correlation between EEG and behavioral thresholds?
- Is each listener's EEG estimate closer to their own behavioral threshold than to the group mean?
- Does the grid-shift result hold for participants other than the representative one?

## Appendix: literature search

Population for both topics: EEG or MEG studies relating neural tracking of speech at several noise levels to behaviorally measured intelligibility, first public before 2023-12 (target first public 2024-06, bioRxiv v1; [concurrent] 2023-12 to 2024-12). Keyword matches in EEG and MEG records (title and component text, plus main text): 60 unique studies (78 records), all decided; works on the topic in the target's reference list were added and decided. 6 prior studies included: 2 in the collection [[5]](#ref-5), [[8]](#ref-8) and 4 from the reference list [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7).

- M04 eeg-intelligibility-threshold-speech-material. Inclusion rule: the population above; design compared is the speech material during EEG. Counts: slot-filled 1,553 unique EEG or MEG studies (M04); keyword matches 60 unique studies. Among the 6 prior (confirmed): test sentences only 4, sentences and a story 1 [[4]](#ref-4), continuous story only 1 [[7]](#ref-7); per-listener threshold estimated 3, all with test sentences; Verschueren et al. model tracking against intelligibility and noise level with mixed-effect models, without a per-listener threshold. Read: [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2) (bioRxiv version, Methods, Results, Table 1), [[6]](#ref-6), [[4]](#ref-4) (prior), [[3]](#ref-3) (state of the art); [[7]](#ref-7) at the abstract.
- M12 eeg-intelligibility-threshold-agreement-reporting. Inclusion rule: the 3 prior per-listener threshold studies of the population above; design compared is how agreement with the behavioral threshold is reported. Counts: slot-filled 1,590 unique EEG or MEG studies (M12); keyword matches 60 unique studies. Among the 3 (confirmed): share within a dB limit or mean deviation 2 [[2]](#ref-2), [[6]](#ref-6), across-listener correlation 1 [[5]](#ref-5); noise levels fixed across listeners 2, centred on each listener's threshold 1 [[6]](#ref-6); comparison with a constant estimate 0. Read: as above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Borges, H. B., Zaar, J., Alickovic, E., Christensen, C. B., Kidmose, P. “Speech Reception Threshold Estimation via EEG-Based Continuous Speech Envelope Reconstruction.” *European Journal of Neuroscience*, 2025, 61(6), e70083. doi:[10.1111/ejn.70083](https://doi.org/10.1111/ejn.70083). Target; bioRxiv 10.1101/2024.06.26.600765 (v1 2024-06-27). [wiki: doi-10.1111-ejn.70083](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1111-ejn.70083/article.md) [wiki: pmc-11948451-srtest](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11948451-srtest/article.md)
2. <a id="ref-2"></a>Lesenfants, D., Vanthornhout, J., Verschueren, E., Decruy, L., Francart, T. “Predicting individual speech intelligibility from the cortical tracking of acoustic- and phonetic-level speech representations.” *Hearing Research*, 2019, 380, 1-9. doi:[10.1016/j.heares.2019.05.006](https://doi.org/10.1016/j.heares.2019.05.006). Prior; best earlier per-listener threshold result.
3. <a id="ref-3"></a>Borges, H. B., Alickovic, E., Christensen, C. B., Kidmose, P., Zaar, J. “Age-Related Differences in EEG-Based Speech Reception Threshold Estimation Using Scalp and Ear-EEG.” *Trends in Hearing*, 2025, 29, 23312165251372462. doi:[10.1177/23312165251372462](https://doi.org/10.1177/23312165251372462). Later; same group and protocol. [later] [wiki: pmc-12378310-agesrt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12378310-agesrt/article.md)
4. <a id="ref-4"></a>Verschueren, E., Vanthornhout, J., Francart, T. “The Effect of Stimulus Choice on an EEG-Based Objective Measure of Speech Intelligibility.” *Ear and Hearing*, 2020, 41(6), 1586-1597. doi:[10.1097/AUD.0000000000000875](https://doi.org/10.1097/AUD.0000000000000875). Prior; story and matrix sentences in noise.
5. <a id="ref-5"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Prior; origin of the sigmoid-midpoint threshold. [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
6. <a id="ref-6"></a>Muncke, J., Kuruvila, I., Hoppe, U. “Prediction of Speech Intelligibility by Means of EEG Responses to Sentences in Noise.” *Frontiers in Neuroscience*, 2022, 16, 876421. doi:[10.3389/fnins.2022.876421](https://doi.org/10.3389/fnins.2022.876421). Prior; TRF-shape threshold.
7. <a id="ref-7"></a>Van Hirtum, T., Somers, B., Verschueren, E., Dieudonné, B., Francart, T. “Delta-band neural envelope tracking predicts speech intelligibility in noise in preschoolers.” *Hearing Research*, 2023, 434, 108785. doi:[10.1016/j.heares.2023.108785](https://doi.org/10.1016/j.heares.2023.108785). Prior; continuous story in noise, children.
8. <a id="ref-8"></a>Vanthornhout, J., Decruy, L., Francart, T. “Effect of Task and Attention on Neural Tracking of Speech.” *Frontiers in Neuroscience*, 2019, 13, 977. doi:[10.3389/fnins.2019.00977](https://doi.org/10.3389/fnins.2019.00977). Prior; same laboratory, group-level threshold. [wiki: pmc-6756133-taskatt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6756133-taskatt/article.md)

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
- [`components/M04/eeg-intelligibility-threshold-speech-material.csv`](../../components/M04/eeg-intelligibility-threshold-speech-material.csv): M04 topic "eeg-intelligibility-threshold-speech-material", every candidate paper with its decision (1553 slot-filled, 60 pattern match, usual design in 4, 7 read in full)
- [`components/M12/eeg-intelligibility-threshold-agreement-reporting.csv`](../../components/M12/eeg-intelligibility-threshold-agreement-reporting.csv): M12 topic "eeg-intelligibility-threshold-agreement-reporting", every candidate paper with its decision (1590 slot-filled, 60 pattern match, usual design in 2, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer](../decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer/) (2025). On the 2020 BCI Competition imagined-word set, 54.8% trails earlier per-subject results (66.93%, 82.6%); the brain-region grouping is not shown to help; the word cue is uncontrolled.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
