# Word classification across speech modes from low-density electrocorticography signals

Aurélie de Borman, Bob Van Dyck, Kato Van Rooy, Evelien Carrette, Alfred Meurs, Dirk Van Roost, Marc M. Van Hulle. Journal of Neural Engineering 23(1):016016, 2026. [doi:10.1088/1741-2552/ae3a1b](https://doi.org/10.1088/1741-2552/ae3a1b)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued word repetition in mode blocks | Cued task trials |  | ● Standard (Each trial follows its own cue of the same word (§2.2).) |
| M02 Teacher signal | None | None |  | – Not applicable (Audio only used to reject trials (§2.2).) |
| M03 Train / calibrate | Transfer and augmentation from three modes into imagined speech | Imagined trials only, of 45 | 24 of 24 | ● Standard (Both routes have precedents [@wandelt2024representation].) |
| M04 Use-time act | Five speech modes, five words, offline | Cued overt or imagined trials, offline |  | ● Standard (Recordings of [@deborman2025speech].) |
| M05 Sensing | Low-density clinical ECoG, ten participants | Clinical ECoG grids |  | ● Standard (Little sensorimotor coverage (§4).) |
| M06 Decoding | ANOVA selection and shrinkage LDA on band envelopes | Per-participant linear classifiers on band power |  | ● Standard (Authors defer advanced decoders (§4).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed five-word set.) |
| M08 Output | One of five words | Closed-set word identity |  | ● Standard (Best imagined pair 70.58% vs 88.3%.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-timed labels, audio-checked | Cue- or audio-timed trial labels |  | ● Standard (Fixed window after the cue (§2.3).) |
| M12 Evaluation | 50 x 10-fold CV, shuffled-label null | Within-participant cross-validation |  | ● Standard (Transfer z-scores the whole target set (§2.4).) |
| M13 Hardware & limits | Offline; data on request | Offline |  | – Not applicable (Data not public (Data availability).) |

</details>

## Verdict

On the one measure shared with earlier clinical ECoG work, binary word classification, the paper stood below the best at publication: its best imagined pair reaches 70.58% against 88.3% for the best pair of Martin et al. (2016), whose imagined mean was 58%, and its best overt and perceived pairs (84.94%, 83.22%) sit under that study's means of 86% and 89% [[1]](#ref-1), [[2]](#ref-2); the strongest imagined-speech decoding now rests on other conditions (intracortical arrays, participants with dysarthria, a language model, 14% to 33% word error on 50 words [[3]](#ref-3)), so Martin et al. remain the matched reference. The changed component, training the imagined-speech classifier on or with other speech modes, is standard: 20 of 45 earlier imagined-speech decoders with an overt condition already do so (Appendix)<!--calc-->, an overt-trained model matched a covert-trained one in 16 clinical ECoG participants [[4]](#ref-4), and listening-phase word classifiers were already tested on internal speech [[5]](#ref-5). New is a per-participant comparison of transfer and augmentation from three modes, four participants decoding imagined words above chance only with other-mode data (Abstract). The strongest confound: every listening epoch is the cue of an execution trial with the same word about 2.5 s later (§2.2, §2.3), so the listening-to-imagined gain is not separated from cue carry-over<!--calc-->. The claim that imagined speech is closer to performed than to perceived speech rests on an untested 2.48-point difference between means of above-chance models only (§3.3, §4)<!--calc-->.

## Against the field, component by component

### M03 Training: transfer and augmentation across speech modes

**Usual approach:** Of 45 earlier imagined-speech decoders that also record an overt or attempted condition, 24 train on imagined trials only, 8 apply a model trained on another mode and 12 add other-mode data to training (Appendix). The paper does both, with speaking, listening and mouthing as sources (§2.4).

**State of the art:** On clinical ECoG, an overt-trained Transformer gave 46.3% token error on covert speech against 46.6% when covert-trained, in 16 participants [[4]](#ref-4). With intracortical arrays, three participants with dysarthria and a language model, Kunz et al. (2024) pooled about 1 hour of inner speech with attempted-speech data for 24%, 14% and 33% word error online on 50 words [[3]](#ref-3). The paper's best transfer result is 34.32% on five words against 29.13% without, for P25 (§3.3).

The paper credits overt-to-imagined transfer to earlier work (§1). Listening as a source is not new either: in one participant with intracortical recordings, Wandelt et al. trained word classifiers on the auditory-cue phase and tested them on internal speech, and a model trained on internal speech performed significantly worse on the auditory-cue phase [[5]](#ref-5); the target cites that study as a decoder and for its trial design (§1, §2.2), not for this test. Soroush et al.'s overt-trained speech-activity detectors also transferred above chance to imagined speech in all but one participant [[6]](#ref-6); only Proix et al. expected such transfer to be difficult [[7]](#ref-7). The group had transferred detectors between modes [[8]](#ref-8); the dataset is that of [[9]](#ref-9) (§2.2). Verdict: standard; neither route is new (Appendix), and the gain is not always present (§4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued word repetition in mode blocks | Cued task trials | – | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | Transfer and augmentation from three modes into imagined speech | Imagined trials only, of 45 (24) | [[4]](#ref-4): overt-trained 46.3% vs covert-trained 46.6% token error, clinical ECoG, 16 participants | standard |
| M04 Use-time action | Five speech modes, five words, offline | Cued overt or imagined trials, offline | – | standard |
| M05 Sensors | Low-density clinical ECoG, ten participants | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | ANOVA selection and shrinkage LDA on band envelopes | Per-participant linear classifiers on band power | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of five words | Closed-set word identity | [[2]](#ref-2): 88.3% best imagined word pair, clinical ECoG | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue-timed labels, audio-checked | Cue- or audio-timed trial labels | – | standard |
| M12 Evaluation | 50 x 10-fold CV, shuffled-label null | Within-participant cross-validation | – | standard |
| M13 Device and cost | Offline; data on request | Offline | – | not applicable |

## Where the claims outrun the evidence

- Cue carry-over: listening and reading are the instruction phases of every block (§2.2), so the listening set used as a source holds each imagined trial's own cue, with the same word, about 2.5 s before its execution window<!--calc-->. Delta is among the bands carrying perceived and imagined classification (§4), and zero-phase band-pass filtering before epoching (§2.3) spreads 0.5 Hz activity across neighbouring epochs<!--calc-->. No control uses listening data from other blocks; the authors concede only anticipatory activity from the missing jitter (§2.2).
- Augmentation draws other-mode trials at random (§2.4); nothing keeps a held-out imagined trial's own cue epoch out of training.
- Transfer adapts to the whole imagined set's statistics without labels, which the within-mode baseline does not (§2.4), so the comparison is not matched for normalisation.
- Significance is tested across repeated cross-validation runs of the same trials (§2.5), and transfer has one train/test split (§2.4), so "improved in seven participants" (Abstract) has no stated unit of replication, pools two sources and two schemes, and is not corrected (Fig. 7 caption).
- Against the best imagined result without transfer, 30.88% for P21 (§3.1), the top transfer result gains 3.44 points, not the 5.19 points of the within-participant comparison (§3.3)<!--calc-->.

The authors concede accuracies too low for use (Abstract) and the need for more participants and decoders (§4).

## What the field needs next

- M03: listening-to-imagined transfer with listening data from blocks sharing no trial with the test set, split by spoken and written cue.
- M03: augmentation at equal training size, with equal normalisation and a corrected test across participants and sources.
- M05: the same comparison on high-density sensorimotor grids [[4]](#ref-4).

## Questions for the authors

- Can a held-out imagined trial's own cue epoch enter training during augmentation or transfer?
- Does listening-to-imagined transfer differ between imagined trials with a spoken and a written cue?
- What is the unit of replication behind the Fig. 7 tests, and were they corrected?

## Appendix: literature search

M03 overt-to-imagined-neural-transfer. Inclusion rule: decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt, attempted or mouthed condition; design compared: how data from another speech mode enter the imagined decoder (none; a model trained on another mode applied to imagined trials; other-mode data used in imagined training, including pooled or joint training). Reviews, datasets without an imagined-speech decoder, perception-only and speech-mode classification studies, speaker identification and studies without a neural overt or attempted condition are excluded; attempted speech by participants with dysarthria counts as the overt condition; versions counted once; prior = first public before 2025-08-02, [concurrent] 2025-08-02 to 2026-08-02.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic (main text). The topic table's 2025-02 population of 40 unique studies was extended by a screen of every candidate in the table dated 2025-02-17 to 2025-08-01 and of the works the target cites: 5 included (Kunz et al. 2024 among them), the others excluded (reviews, datasets without a decoder, studies without an imagined or overt condition, the same group's speech-mode classifier) or [concurrent].
- Prior population: 45 unique studies (42 with records plus three works counted by citation); 6 further records date unresolved.
- Designs (pattern match tier, unique studies): imagined trials only 24; model trained on another mode applied to imagined trials 8 (one by citation); other-mode data in imagined training 12 (two by citation); other cross-condition decoding 1. Listening as the source of a word classifier tested on internal speech: [[5]](#ref-5).
- Usual design: imagined trials only, 24 of 45 (pattern match).
- Read at the matching passage: [[2]](#ref-2) (Abstract, Results), [[5]](#ref-5) (Results, Fig. 6), [[4]](#ref-4) (Abstract), [[3]](#ref-3) (Results, Fig. 3), [[6]](#ref-6) (Results, Fig. 10), [[7]](#ref-7) (Discussion).
- Known-item recall: 1.0 (7 of 7 works the target cites on decoding or detecting imagined speech with another speech mode that have records).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>de Borman, A., Van Dyck, B., Van Rooy, K., Carrette, E., Meurs, A., Van Roost, D., et al. “Word classification across speech modes from low-density electrocorticography signals.” *Journal of Neural Engineering*, 2026, 23(1), 016016. doi:[10.1088/1741-2552/ae3a1b](https://doi.org/10.1088/1741-2552/ae3a1b). Target. Received 15 September 2025, published 2 February 2026; open access. [wiki: doi-10.1088-1741-2552-ae3a1b](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae3a1b/article.md)
2. <a id="ref-2"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6(1), 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Prior; cited by the target; best earlier binary word classification from clinical ECoG in imagined, overt and listening conditions. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md) [wiki: pmc-4863149-ecog-word-pairs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-ecog-word-pairs/article.md) [wiki: pmc-4863149-wordpair](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-wordpair/article.md) [wiki: pmc-pmc4863149](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc4863149/article.md)
3. <a id="ref-3"></a>Kunz, E. M., Meschede-Krasa, B., Kamdar, F., Avansino, D., Nason-Tomaszewski, S. R., Card, N. S., et al. “Representation of verbal thought in motor cortex and implications for speech neuroprostheses.” *bioRxiv (published as 'Inner speech in motor cortex and implications for speech neuroprostheses', Cell 188:4658-4673.e17, 2025, doi:10.1016/j.cell.2025.06.015)*, 2024. doi:[10.1101/2024.10.04.616375](https://doi.org/10.1101/2024.10.04.616375). Prior; cited by the target as Kunz et al. 2025 (Cell); intracortical arrays, participants with dysarthria, language model; numbers from the 2024 preprint. [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
4. <a id="ref-4"></a>Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., Shinoda, K., et al. “Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech.” *Scientific Reports*, 2024, 14, 11491. doi:[10.1038/s41598-024-62230-9](https://doi.org/10.1038/s41598-024-62230-9). Prior; cited by the target; deciding prior for M03 (overt-trained model applied to covert speech, 16 clinical intracranial participants); bioRxiv doi:10.1101/2024.02.05.578911. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech) [wiki: doi-10.1101-2024.02.05.578911](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.02.05.578911/article.md) [wiki: doi-10.1038-s41598-024-62230-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-62230-9/article.md) [wiki: doi-10.21203-rs.3.rs-3927907-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-3927907-v1/article.md) [wiki: pmc-11106343-covert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-covert/article.md) [wiki: pmc-11106343-coverttransf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-coverttransf/article.md) [wiki: pmc-11106343-ecogtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11106343-ecogtransformer/article.md)
5. <a id="ref-5"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Prior; cited by the target as an imagined-speech decoder and for its trial design; deciding prior for M03 (cross-phase word classification from the auditory cue to internal speech, one participant); medRxiv doi:10.1101/2022.11.02.22281775. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
6. <a id="ref-6"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv (published in NeuroImage 269:119913, 2023, doi:10.1016/j.neuroimage.2023.119913)*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; cited by the target as Soroush et al. 2023 for speech-event detection; overt-trained multi-channel detectors transferred above chance to mouthed and imagined speech except in one participant. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
7. <a id="ref-7"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13(1), 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Prior; cited by the target; bioRxiv doi:10.1101/2021.01.26.428315. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md)
8. <a id="ref-8"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). Prior, same group; cited by the target; detector transfer between speech modes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and) [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: pmc-11226700-imagineddetect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-imagineddetect/article.md)
9. <a id="ref-9"></a>de Borman, A., Wittevrongel, B., Van Dyck, B., Van Rooy, K., Carrette, E., Meurs, A., et al. “Speech mode classification from electrocorticography: transfer between electrodes and participants.” *Journal of Neural Engineering*, 2025, 22(4), 046033. doi:[10.1088/1741-2552/adf2de](https://doi.org/10.1088/1741-2552/adf2de). Prior, same group; cited by the target; the same recordings, used for speech-mode classification. [wiki: lirias-90c2-ecogmode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lirias-90c2-ecogmode/article.md) [wiki: doi-10.1088-1741-2552-adf2de](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adf2de/article.md) [wiki: rs-40695313-ecogmode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-40695313-ecogmode/article.md)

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
- [`components/M03/overt-to-imagined-neural-transfer.csv`](../../components/M03/overt-to-imagined-neural-transfer.csv): M03 topic "overt-to-imagined-neural-transfer", every candidate paper with its decision (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
