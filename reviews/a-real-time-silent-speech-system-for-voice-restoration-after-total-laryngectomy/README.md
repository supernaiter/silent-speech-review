# A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy

Jose A. Gonzalez, Phil D. Green. Revista de Logopedia, Foniatría y Audiología 38(4): 148-154, 2018. [doi:10.1016/j.rlfa.2018.07.004](https://doi.org/10.1016/j.rlfa.2018.07.004)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read Arctic sentences, parallel audio | Overt speech with parallel audio |  | ● Standard (Six healthy British speakers.) |
| M02 Teacher signal | Paired-audio regression | Paired-audio regression |  | ● Standard (STRAIGHT feature targets.) |
| M03 Train / calibrate | Speaker-dependent training | Speaker-dependent training |  | ● Standard (Parallel data needed; authors propose miming (Discussion).) |
| M04 Use-time act | Overt articulation only | Overt articulation |  | ● Standard (No silent or laryngectomee use tested.) |
| M05 Sensing | PMA headset, 6 magnets, 4 tri-axial sensors | EMA coils |  | ● Standard (Same device as the 2017 papers.) |
| M06 Decoding | RNN (fixed-lag in the 2017 papers), PCA input features | Statistical mapping to vocoder features |  | ● Standard (Taken from the 2017 papers [@gonzalez2017direct].) |
| M07 Runtime aids | None | None |  | ● Standard (No language model or lexicon.) |
| M08 Output | STRAIGHT vocoder; excitation of the scored samples unstated | Excitation copied from the recording (9 of 20 earlier studies) |  | ✕ Not reported (Methods describe predicted F0; Table 2 matches the 2017 whispered rows.) |
| M09 Confirmation | None | None |  | – Not applicable (No interactive use evaluated.) |
| M10 Correction | None | None |  | – Not applicable (No interactive use evaluated.) |
| M11 Eval reference | Parallel audio; listener transcription | Parallel audio as reference |  | ● Standard (Original recordings as reference.) |
| M12 Evaluation | MCD per phone class; 21 raters, 9 samples each | Listener transcription |  | ● Standard (Same listening test as 2017 [@gonzalez2017direct].) |
| M13 Hardware & limits | Android app over Bluetooth, delay stated below 50 ms | No real-time playback (17 of 20 earlier studies) |  | ✕ Not reported (Phone runtime claimed: 50 ms bound only, no device or app-output score.) |

</details>

## Verdict

The headline of [[1]](#ref-1), 74.81% words correct over six speakers and 92.00% for speaker M4 (Table 2), is no new result: it repeats digit for digit the group's listening test of an RNN with whispered excitation published about ten months earlier [[2]](#ref-2) (Tables II-III)<!--calc-->, so it restates the best prior magnet-sensor result, which still stands: the later magnet-sensor study scores distortion only [[3]](#ref-3), and the best later articulography figure, 18.5% listener word error for one EMA speaker [[4]](#ref-4) [later], uses another sensor, corpus and metric. The one new component, conversion on an Android phone (M13), is not reported: no earlier study in this setting ran synthesis on a phone (Appendix), but the paper gives only an upper bound of 50 ms, with no per-step timings, device or listener score for app output, whereas the closest prior recorded and scored its live output [[5]](#ref-5). The output (M08) is not reported either: the methods describe voiced output from predicted F0, while Table 2 holds the whispered figures, which the 2017 listeners ranked among the less natural, yet the abstract promises natural speech resembling the speaker's own voice. Use after laryngectomy is untested, as the authors concede (Discussion).

## Against the field, component by component

### M13 Runtime: phone-based real-time conversion

**Usual approach:** Of 20 earlier synthesizers driven by measured EMA or PMA, 3 ran in real time with playback to the speaker [[6]](#ref-6) [[7]](#ref-7) [[5]](#ref-5); the two that name a platform use Max/MSP, and none of the 20 runs on a phone (Appendix). The paper moves conversion to an Android app fed over Bluetooth (section Real-time speech synthesis).

**State of the art:** For articulography, the 2016 closed loop of [[5]](#ref-5): a stated delay below 30 ms, silent articulation driving a reference speaker's synthesizer on a PC, and live output recorded and scored at 86% vowel and 49% VCV identification over 4 speakers. Across signals, a 2025 intracortical synthesizer runs within 10 ms at a median listener word error of 43.75% [[8]](#ref-8) [later].

The 50 ms bound is not new: the 2017 journal paper estimated 25-50 ms for the same network [[2]](#ref-2), and an intracortical formant synthesizer averaged 50 ms on a desktop computer [[9]](#ref-9). Delay bounds are stated, not measured, on both sides (section Real-time speech synthesis) [[5]](#ref-5); the gap is that the 2016 system's live audio was scored by listeners, while no result in this paper comes from the app. Verdict: not reported. The phone runtime is a design none of the 20 earlier studies has (Appendix), claimed without the timings, device or output evaluation needed to credit it.

### M08 Output: which excitation produced 92%

**Usual approach:** Of the 20 earlier studies, 9 take the excitation from the recorded speech and 3 predict F0 and voicing, the group's 2017 work among them (Appendix); an EMA test with the original pitch, offline, reached 96% of words on 30 French sentences [[5]](#ref-5). The paper describes a predicted-F0 pipeline (section Speech generation procedure) and reports Table 2 without naming its excitation.

**State of the art:** On PMA, the 2017 values: 74.81% words correct with whispered excitation against 67.69% with predicted F0 and voicing over six speakers, 92.00% against 87.53% for M4 [[2]](#ref-2); the later 10-speaker PMA study ran no listening test [[3]](#ref-3).

Table 2 matches the 2017 whispered rows, so the 92% is the noise-excited result, a variant the methods never mention; the voiced output the methods describe scored 67.69% and 87.53% in 2017 [[2]](#ref-2), 7.12 points lower on average<!--calc-->. Verdict: not reported: the paper needed to state the excitation behind its only intelligibility figure.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read Arctic sentences, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Paired-audio regression | Paired-audio regression | – | standard |
| M03 Training and adaptation | Speaker-dependent training | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt articulation only | Overt articulation | – | standard |
| M05 Sensors | PMA headset, 6 magnets, 4 tri-axial sensors | EMA coils | – | standard |
| M06 Processing and decoding | RNN (fixed-lag in the 2017 papers), PCA input features | Statistical mapping to vocoder features | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | STRAIGHT vocoder; excitation of the scored samples unstated | Excitation copied from the recording (9 of 20 earlier studies) | 74.81% whispered vs 67.69% voiced, PMA [[2]](#ref-2) | not reported |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Parallel audio; listener transcription | Parallel audio as reference | – | standard |
| M12 Evaluation | MCD per phone class; 21 raters, 9 samples each | Listener transcription | – | standard |
| M13 Device and cost | Android app over Bluetooth, delay stated below 50 ms | No real-time playback (17 of 20 earlier studies) | Live output scored by listeners, EMA, stated delay below 30 ms [[5]](#ref-5) | not reported |

## Where the claims outrun the evidence

- Table 2 is presented as this study's result but equals Tables II and III of [[2]](#ref-2), which the text cites only for architecture (section Speech generation procedure).
- The abstract's "sounds natural, resembles the subject's own voice and is fairly intelligible" joins two excitations: the 92% belongs to whispered output [[2]](#ref-2). Its "phonetically-rich corpus" was filtered in 2017 to avoid proper names and unusual words [[2]](#ref-2).
- The 92% is one speaker, M4, singled out in 2017 for the best objective results [[2]](#ref-2), who also recorded the most data, 519 sentences (Table 1); the 2017 authors state that differences between systems were not statistically significant [[2]](#ref-2).
- "Results for healthy subjects demonstrate the feasibility" (section Conclusions) rests on overt reading by six healthy speakers (Table 1); silent articulation, the condition of a laryngectomee, was not tested.

## What the field needs next

1. M13: end-to-end latency measured on a named phone, per step and as a distribution.
2. M13 with M12: listener transcription of app output during live, silent articulation, as done on a computer for EMA [[5]](#ref-5).
3. M08: intelligibility and naturalness reported per excitation on the same samples.
4. M04: a test with laryngectomy patients, including the authors' proposal of miming to another voice (Discussion).

## Questions for the authors

- Which excitation generated the samples behind Table 2, and are they the samples of the 2017 journal test?
- Which phone ran the app, and what were the measured times per processing step?
- Was any audio generated by the app evaluated by listeners or by distortion measures?
- Were the test sentences filtered as in the 2017 test?

## Appendix: literature search

Setting for both topics: decoders that synthesize speech audio, or acoustic synthesis parameters, from measured point-tracking articulography (EMA or PMA); reviews, inversion, talking heads, text-to-speech, recognisers and model-only synthesizers excluded; versions and reports of the same recordings merged. Prior = first public before 2018-03 (target first public 2018-09, DOI record created 2018-09-14); [concurrent] 2018-03 to 2019-03; [later] after 2019-03. Dated population: 20 prior unique studies, the 19 dated at the same cut-off in the articulography topic table plus [[5]](#ref-5); the group's Interspeech 2017 paper and [[2]](#ref-2) share recordings and models and count as one. Every in-setting work the target cites ([[10]](#ref-10), the Interspeech 2017 paper, [[2]](#ref-2)) is inside it; its other references are recognisers, sensing hardware, clinical background and signal processing.

- **M13 / causal-closed-loop-speech-synthesis.** Inclusion rule: topic table rule (speech acoustics synthesized online from a non-acoustic signal and played back to the user), applied to the 20-study setting and classified by platform. Counts: 87 unique studies by keyword, all years; a generation step slot-filled in 24 of 84 unique studies. At target time, each of the 20 checked in its main text: real-time playback 3 of 20; stated delay 2 of 20; live output scored by listeners 1 of 20; synthesis on a phone 0 of 20 (keyword matches for smartphone, Android, mobile phone or tablet: 1 of 20, [[10]](#ref-10), naming a tablet PC only as a possible processing unit). Whole collection up to 2018: 3,909 studies with text, 63 with smartphone or Android plus synthesis terms in the main text; none synthesizes speech from a non-acoustic signal on a phone before the target (recall sample: Janke and Diener 2017 records with a phone microphone, Wang et al. 2014 names phones as future work). Cross-signal prior: [[9]](#ref-9). Read: [[5]](#ref-5), [[7]](#ref-7), [[9]](#ref-9), [[2]](#ref-2), [[8]](#ref-8). Known-item recall 1.0 (3 of 3 seeds).
- **M06 / articulography-to-speech-synthesis** (used for the standing and for M08). Inclusion rule: topic table rule (speech synthesized from measured EMA, PMA or magnetic tracking; inversion, talking heads and model-only synthesizers excluded). Counts: 69 unique studies by keyword, all years; usual design parametric vocoder features, 40 of 69 (keyword matches). At target time: excitation taken from the recorded speech 9 of 20, predicted F0 and voicing 3 of 20, fixed or whispered 6 of 20, unclassified 2 of 20; listener word transcription of synthesized sentences 2 of 20 ([[2]](#ref-2), [[5]](#ref-5)); [concurrent]: Taguchi and Kaburagi 2018 (EMA, listener word error 30.1%); [later]: [[3]](#ref-3), [[4]](#ref-4). Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3). Known-item recall 1.0 (2 of 2 in-setting works cited by the target and held in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gonzalez, J. A., Green, P. D. “A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy.” *Revista de Logopedia, Foniatría y Audiología*, 2018, 38(4), 148-154. doi:[10.1016/j.rlfa.2018.07.004](https://doi.org/10.1016/j.rlfa.2018.07.004). Target. Author accepted manuscript. [wiki: doi-10.1016-j.rlfa.2018.07.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.rlfa.2018.07.004/article.md)
2. <a id="ref-2"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
3. <a id="ref-3"></a>Cao, B., Sebkhi, N., Mau, T., Inan, O. T., Wang, J. “Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface.” *Proc. Eighth Workshop on Speech and Language Processing for Assistive Technologies*, 2019, 17-23. doi:[10.18653/v1/W19-1703](https://doi.org/10.18653/v1/W19-1703). [later] [wiki: doi-10.18653-v1-w19-1703](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w19-1703/article.md)
4. <a id="ref-4"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
5. <a id="ref-5"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces) [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)
6. <a id="ref-6"></a>Berry, J., Kolb, A., North, C., Johnson, M. T. “Acoustic and Kinematic Characteristics of Vowel Production through a Virtual Vocal Tract in Dysarthria.” *Proc. Interspeech 2014*, 2014, 1588-1592. doi:[10.21437/Interspeech.2014-378](https://doi.org/10.21437/Interspeech.2014-378). [wiki: isca-berry14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berry14_interspeech/article.md)
7. <a id="ref-7"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md) [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md)
8. <a id="ref-8"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644, 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
9. <a id="ref-9"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md)
10. <a id="ref-10"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis.” *Computer Speech & Language*, 2016, 39, 67-87. doi:[10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis) [wiki: doi-10.1016-j.csl.2016.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2016.02.002/article.md)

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
- [`components/M06/articulography-to-speech-synthesis.csv`](../../components/M06/articulography-to-speech-synthesis.csv): M06 topic "articulography-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)
- [`components/M13/causal-closed-loop-speech-synthesis.csv`](../../components/M13/causal-closed-loop-speech-synthesis.csv): M06 topic "causal-closed-loop-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 87 pattern match, usual design in 24, 3 read in full)


## More reviews in Other sensors

- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface](../permanent-magnetic-articulograph-pma-vs-electromagnetic-articulograph-ema-in-articulation-to-speech/) (2019). First test of a wireless magnet tongue tracker against a commercial coil tracker for speech synthesis; the ranking is confounded by different speakers, labs and audio rates.
- [Towards an Intraoral-Based Silent Speech Restoration System for Post-laryngectomy Voice Replacement](../towards-an-intraoral-based-silent-speech-restoration-system-for-post-laryngectomy-voice-replacement/) (2017). Below the best at publication (about 85.5% vs 92.5% word accuracy on digits for the group's headset, same speaker), yet the best figure with magnets in the mouth; one speaker.
- ["Notic My Speech" - Blending Speech Patterns With Multimedia](../notic-my-speech-blending-speech-patterns-with-multimedia/) (2020). No shared measure at publication: 13.70% viseme error on five-view OuluVS2; a later table puts the architecture at 87.0% phrase accuracy, below 96.8%. Its 4.99-point gain is over its own baseline.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/) (2020). Below the 97.3% on ten silent digits of 2005 at publication (90%, ten classes); first image-pretrained features for speech EMG, but never tested against training from scratch.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
