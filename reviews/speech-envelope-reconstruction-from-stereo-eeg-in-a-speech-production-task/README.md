# Speech Envelope Reconstruction From Stereo EEG in a Speech Production Task

Ivucic, Bayer, Ivucic, Ries, Shih, Krusienski, Schultz · 2025 47th Annual International Conference of the IEEE EMBC · 2025 · [doi:10.1109/EMBC58623.2025.11253269](https://doi.org/10.1109/EMBC58623.2025.11253269)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt repetition of 50 heard sentences | Overt speech |  | ● Standard (Heard, then spoken from memory.) |
| M02 Teacher signal | Envelope of own recorded audio | Paired-audio target |  | ● Standard (Maximum-contour envelope.) |
| M03 Train / calibrate | Per participant, trial-wise 10-fold | Per participant |  | ● Standard (No pooling across participants.) |
| M04 Use-time act | Overt only, offline | Overt speech |  | ● Standard (Mouthed and imagined trials unused.) |
| M05 Sensing | Clinical sEEG, 8 patients | Surface ECoG (of 30 prior) | 20 of 30 | ● Standard (70 to 246 electrodes each.) |
| M06 Decoding | Linear regression to the envelope | Spectral or vocoder target (of 30 prior) | 23 of 30 | ● Standard (2 earlier envelope decoders, uncited; one causal, 0.32-0.68.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Envelope trajectory, no audio | Synthesized audio or spectrogram |  | – Not applicable (No audible output is produced.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Simultaneous microphone audio | Recorded audio |  | ● Standard (Audio recorded with the neural data.) |
| M12 Evaluation | Per-trial r vs shuffled null | Neither control (of 28 prior) | 14 of 28 | ▼ Behind (No contamination test or speech-only score.) |
| M13 Hardware & limits | Clinical epilepsy monitoring, offline | Clinical monitoring, offline |  | ● Standard (Clinical implants only.) |

</details>

## Verdict

On the correlation between decoded and spoken envelope during overt speech, the paper [[1]](#ref-1) stood below the best prior result at publication and still does: per-participant medians of 0.15 to 0.49 from clinical sEEG against r > 0.6 per sentence from high-density ECoG for all speakers but one [[2]](#ref-2), with electrode type, decoder and segmentation differing. Its one changed component, the envelope as decoding target (M06), is standard: 2 of 30 earlier intracranial acoustic decoders had decoded and scored the envelope, among them a causal linear ECoG model from a co-author's laboratory that reached 0.32 to 0.68 per participant on speech periods [[3]](#ref-3), and the paper cites neither (Appendix). Depth sEEG (M05) is standard, used by 6 of the 30. The evaluation (M12) is behind the best comparable work: 8 of 28 classifiable earlier decoders tested their recordings for acoustic contamination, including the same-feature sEEG dataset the paper cites [[4]](#ref-4), while this paper neither tests nor scores speech frames alone and leaves its recorded mouthed and imagined trials unanalysed. Its correlations are thus not separated from speech-versus-silence timing, beyond the authors' own caveat that the results are non-causal and depend on auditory perception.

## Against the field, component by component

### M06 Processing and decoding: the speech envelope as the target

**Usual approach:** Of 30 intracranial acoustic decoders first public before 2025-01, 23 regress spectral, vocoder, unit or formant targets, as the earlier sEEG decoders do [[5]](#ref-5), [[6]](#ref-6); 4 carry loudness or an envelope inside a richer feature set [[7]](#ref-7), [[8]](#ref-8), 1 predicts envelope bands [[9]](#ref-9), and 2 decode and score the time-domain envelope [[3]](#ref-3), [[2]](#ref-2) (Appendix). The paper joins the last group with a linear model on 70-170 Hz power with 200 ms of past and future context.

**State of the art:** Anumanchipalli et al. (2019) decoded the envelope at r > 0.6 per sentence for all participants but P5 (high-density ECoG, five participants, overt sentences, recurrent decoder) [[2]](#ref-2); no later decoder reports an envelope correlation, so the paper is below it then and today.

Chakrabarti's dissertation, directed by co-author Krusienski, used the same recipe, linear regression on high-gamma power at -200 to 0 ms lags in eight ECoG participants, silence removed; on gamma sub-bands it reached 0.32 to 0.68 (mean 0.48<!--calc-->; Table 6), with no future context and another split, and neural networks did not help [[3]](#ref-3), as the target reports. None of the 6 earlier sEEG decoders scores an envelope (Appendix); the paper adds sEEG values for a target that richer sEEG decoders already contain [[8]](#ref-8). Verdict: standard.

### M05 Sensors: clinical sEEG in eight patients

**Usual approach:** 20 of the 30 earlier decoders use surface ECoG and 6 depth sEEG (Appendix), among them a ten-participant linear baseline on the same features [[4]](#ref-4).

**State of the art:** Chen et al. (2024) report a spectrogram PCC of 0.798 for nine sEEG-only participants (offline, 50 English words) [[8]](#ref-8); no sEEG envelope value exists to compare.

The single-channel maps (Fig. 4) repeat a 15-participant sEEG study placing acoustic features around the Sylvian fissure [[10]](#ref-10) and the group's 2024 analysis [[11]](#ref-11). Verdict: standard.

### M12 Evaluation: no control for sound in the neural features

**Usual approach:** Of 28 classifiable earlier decoders, 14 have neither an audio-neural contamination test nor a decoded silent condition, 6 decode a silent condition, and 8 run a test, among them [[6]](#ref-6), [[7]](#ref-7), [[12]](#ref-12) (Appendix). The paper has neither.

**State of the art:** Verwoert et al. (2022) test all ten sEEG participants of their same-feature linear decoder for contamination and find none [[4]](#ref-4).

High-gamma features overlap the voice's fundamental frequency, and contamination inflated linear acoustic decoding in an ECoG recording [[13]](#ref-13), but every sEEG production test in the population was negative, in all three studies that ran one [[4]](#ref-4), [[6]](#ref-6), [[10]](#ref-10); leakage is untested here, not shown. The stronger confound is timing: with the same features and linear regression on sEEG, the cited dataset paper found its correlations "mostly driven by the accurate reconstruction of speech versus silence" [[4]](#ref-4); here the scored segment is not defined beyond a 4 s response window and its share of silence is not given (Sec. II-B), while the co-author's 2015 laboratory work already scored the envelope with silence removed [[3]](#ref-3). Verdict: behind the best comparable work: the claim that the correlations show envelope tracking rather than speech-versus-silence timing is untested.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt repetition of 50 heard sentences | Overt speech | – | standard |
| M02 Training-only supervision | Envelope of own recorded audio | Paired-audio target | – | standard |
| M03 Training and adaptation | Per participant, trial-wise 10-fold | Per participant | – | standard |
| M04 Use-time action | Overt only, offline | Overt speech | – | standard |
| M05 Sensors | Clinical sEEG, 8 patients | Surface ECoG (of 30 prior) (20) | [[8]](#ref-8) (2024): spectrogram PCC 0.798, nine sEEG-only participants | standard |
| M06 Processing and decoding | Linear regression to the envelope | Spectral or vocoder target (of 30 prior) (23) | [[2]](#ref-2) (2019): envelope r > 0.6 per sentence, ECoG | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Envelope trajectory, no audio | Synthesized audio or spectrogram | – | not applicable |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Simultaneous microphone audio | Recorded audio | – | standard |
| M12 Evaluation | Per-trial r vs shuffled null | Neither control (of 28 prior) (14) | [[4]](#ref-4) (2022): contamination test, ten sEEG participants, none contaminated | behind |
| M13 Device and cost | Clinical epilepsy monitoring, offline | Clinical monitoring, offline | – | standard |

## Where the claims outrun the evidence

- "Prior work has achieved limited success in decoding speech from sEEG" (Sec. I of [[1]](#ref-1)): the cited sEEG decoders reconstructed spectrograms above chance in all 10 participants of [[4]](#ref-4) and at 0.62 ± 0.15 spectral-bin correlation in one participant [[5]](#ref-5); the paper does not say what "limited" means.

## What the field needs next

- M12: a contamination test per participant and correlations on speech frames only.
- M04: train on overt trials, test on the recorded mouthed and imagined trials (Sec. II-B).
- M06: envelope and mel spectrogram decoded from the same features and folds.

## Questions for the authors

- Where does each scored segment start and end, and what share is silence?
- Was any recording tested for acoustic contamination?
- What do the models reach on mouthed and imagined trials?

## Appendix: literature search

Prior means first public before 2025-01; [concurrent] 2025-01 to 2026-01 (target EMBC 2025, first public 2025-07). One population serves all three topics: 30 human decoders that regress or synthesize speech acoustics from intracranial recordings during produced, attempted, mimed or imagined speech, first public before 2025-01. It is the 29-decoder population of the intracranial-synthesis topic table (keyword matches over the index, filtered at the matching passages; cutoff 2025-06) minus one decoder first public 2025-03, plus two envelope decoders found by a whole-collection keyword search for envelope, intracranial and production terms in the main text (125 studies; production decoders among them read at the matching passage). Design labels assigned per study; versions merged. Works the target cites that fall outside: text decoders (Herff 2015, Willett 2023, Card 2024), speech activity detection (Soroush 2021), analyses without a decoder (Brumberg 2016, Soroush 2023, Kurteff 2024, [[11]](#ref-11), [[10]](#ref-10)), listening only (Kubanek 2013), a review (Herff 2020). [Concurrent] decoders: Littlejohn 2025 (ECoG), MiSTR (sEEG). Known-item recall 1.0 (5 of 5 decoders the target cites that are in the collection), the same for each topic.

- M06, intracranial-speech-envelope-reconstruction. Inclusion rule: population members classified by the acoustic quantity decoded: time-domain envelope decoded and scored; spectral bands of the envelope; loudness or envelope inside a richer set, not scored separately; other targets. An envelope used only to segment speech does not count. Counts: 7,345 unique studies slot-filled for M06; 120 unique studies keyword matches (candidate source). Over the 30: other targets 23, loudness inside a richer set 4, envelope bands 1, time-domain envelope 2 (keyword matches as candidate source, labels per study). Read: [[2]](#ref-2) (state of the art), [[3]](#ref-3), [[9]](#ref-9), [[7]](#ref-7).
- M05, intracranial-synthesis-electrode-type. Inclusion rule: population members classified by the electrode type feeding the decoder; mixed implants count under the type the decoder uses. Counts: 7,329 unique studies slot-filled for M05; 180 unique studies keyword matches. Over the 30: surface ECoG 20, depth sEEG 6, intracortical 3, surface and depth in one decoder 1. Read: [[8]](#ref-8) (state of the art), [[5]](#ref-5), [[10]](#ref-10).
- M12, intracranial-overt-speech-acoustic-contamination-control. Inclusion rule: population members classified by the control showing the decoded overt-speech signal is not carried by sound: contamination test or removal; decoded condition without vocal output; neither. Contamination named only in related work does not count. Counts: 6,960 unique studies slot-filled for M12; 618 unique studies keyword matches. Over the 30: test 8, silent condition only 6, neither 14, unclassified 2 (no text in the collection); the table counts are these design counts over 28 classifiable decoders, not the 618 keyword matches. Read: [[4]](#ref-4) (state of the art), [[10]](#ref-10), [[13]](#ref-13), [[6]](#ref-6), [[12]](#ref-12). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ivucic, D., Bayer, T., Ivucic, G., Ries, S., Shih, J., Krusienski, D. J., et al. “Speech Envelope Reconstruction From Stereo EEG in a Speech Production Task.” *2025 47th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2025, 1-5. doi:[10.1109/EMBC58623.2025.11253269](https://doi.org/10.1109/EMBC58623.2025.11253269). Target. IEEE EMBC 2025, Copenhagen, held 2025-07-14 to 2025-07-18; author manuscript in the NSF Public Access Repository. [wiki: doi-10.1109-embc58623.2025.11253269](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc58623.2025.11253269/article.md)
2. <a id="ref-2"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior (bioRxiv 2018-11); high-density ECoG, five participants, overt sentences; decoded speech envelope scored per sentence; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
3. <a id="ref-3"></a>Chakrabarti, S. “Characterization and Decoding of Speech Representations From the Electrocorticogram.” *Old Dominion University, Electrical & Computer Engineering (PhD dissertation)*, 2015. doi:[10.25777/he41-jj63](https://doi.org/10.25777/he41-jj63). Prior, dissertation directed by D. J. Krusienski (target co-author), dated Summer 2015; causal linear ECoG decoding of the speech power envelope with silence removed, eight participants (r 0.32 to 0.68 on gamma sub-bands); not cited by the target. [wiki: doi-10.25777-he41-jj63](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.25777-he41-jj63/article.md)
4. <a id="ref-4"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9, 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Prior (bioRxiv 2022-04); sEEG dataset, ten participants, linear baseline on 70-170 Hz features, contamination test negative; cited by the target. [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)
5. <a id="ref-5"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior, same group (bioRxiv 2020-12); sEEG speech synthesis; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
6. <a id="ref-6"></a>Kohler, J., Ottenhoff, M. C., Goulis, S., Angrick, M., Colon, A. J., Wagner, L., et al. “Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework.” *Neurons, Behavior, Data analysis, and Theory*, 2022, 6(1). doi:[10.51628/001c.57524](https://doi.org/10.51628/001c.57524). arXiv:[2111.01457](https://arxiv.org/abs/2111.01457). Prior (arXiv 2021-11); sEEG recurrent encoder-decoder with contamination test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework) [wiki: arxiv-2111.01457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01457/article.md)
7. <a id="ref-7"></a>Wang, R., Chen, X., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “Distributed feedforward and feedback cortical processing supports human speech production.” *Proceedings of the National Academy of Sciences*, 2023, 120(42), e2300255120. doi:[10.1073/pnas.2300255120](https://doi.org/10.1073/pnas.2300255120). Prior (bioRxiv 2021-12); ECoG decoder of 18 synthesizer parameters including loudness; contamination ruled out. [wiki: pmc-10589651-ffwd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10589651-ffwd/article.md)
8. <a id="ref-8"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Transformer-based neural speech decoding from surface and depth electrode signals.” *Journal of Neural Engineering*, 2025, 22(1), 016017. doi:[10.1088/1741-2552/adab21](https://doi.org/10.1088/1741-2552/adab21). Prior (bioRxiv 2024-03); nine sEEG-only participants, spectrogram PCC 0.798. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals) [wiki: doi-10.1088-1741-2552-adab21](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adab21/article.md) [wiki: pmc-11773629-swintw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-swintw/article.md) [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md)
9. <a id="ref-9"></a>Baker, H. “Characterization of Language Cortex Activity During Speech Production and Perception.” *Old Dominion University, Electrical & Computer Engineering (MS thesis)*, 2018. doi:[10.25777/yhb9-vq36](https://doi.org/10.25777/yhb9-vq36). Prior, thesis directed by D. Krusienski, dated Winter 2018; ECoG decoder of spectral bands of the speech envelope during production. [wiki: doi-10.25777-yhb9-vq36](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.25777-yhb9-vq36/article.md)
10. <a id="ref-10"></a>Verwoert, M., Amigó-Vega, J., Gao, Y., Ottenhoff, M. C., Kubben, P. L., Herff, C. “Whole-brain dynamics of articulatory, acoustic and semantic speech representations.” *Communications Biology*, 2025, 8, 432. doi:[10.1038/s42003-025-07862-x](https://doi.org/10.1038/s42003-025-07862-x). Prior (bioRxiv 2024-08, cited by the target in that version); sEEG, 15 participants, channel-wise correlations, contamination test. [wiki: doi-10.1038-s42003-025-07862-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-025-07862-x/article.md) [wiki: pmc-11906857-wholedyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11906857-wholedyn/article.md)
11. <a id="ref-11"></a>Ivucic, D., Dexheimer, M., Soroush, P. Z., Ries, S., Shih, J., Krusienski, D. J., et al. “Speech Sensitivity Analysis of Spatially Distributed Brain Areas Using Stereotactic EEG.” *2024 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2024, 1-4. doi:[10.1109/EMBC53108.2024.10782208](https://doi.org/10.1109/EMBC53108.2024.10782208). Prior, same group; channel-wise spectro-temporal correlation analysis of five sEEG patients on the same task battery; cited by the target.
12. <a id="ref-12"></a>Wilson, G. H., Stavisky, S. D., Willett, F. R., Avansino, D. T., Kelemen, J. N., Hochberg, L. R., et al. “Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus.” *Journal of Neural Engineering*, 2020, 17(6), 066007. doi:[10.1088/1741-2552/abbfef](https://doi.org/10.1088/1741-2552/abbfef). Prior; intracortical arrays; acoustic contamination analysed and removed. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus) [wiki: doi-10.1088-1741-2552-abbfef](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abbfef/article.md) [wiki: pmc-8293867-dorsal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8293867-dorsal/article.md)
13. <a id="ref-13"></a>Roussel, P., Le Godais, G., Bocquelet, F., Palma, M., Hongjie, J., Zhang, S., et al. “Observation and assessment of acoustic contamination of electrophysiological brain signals during speech production and sound perception.” *Journal of Neural Engineering*, 2020, 17(5), 056028. doi:[10.1088/1741-2552/abb25e](https://doi.org/10.1088/1741-2552/abb25e). Prior (bioRxiv 2019-08); contamination assessment across five centres, including depth electrodes. [wiki: jne-17-abb25e-acoustic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/jne-17-abb25e-acoustic/article.md)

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
- [`components/M05/intracranial-synthesis-electrode-type.csv`](../../components/M05/intracranial-synthesis-electrode-type.csv): M05 topic "intracranial-synthesis-electrode-type", every candidate paper with its decision (7329 slot-filled, 180 pattern match, usual design in 10, 6 read in full)
- [`components/M06/intracranial-speech-envelope-reconstruction.csv`](../../components/M06/intracranial-speech-envelope-reconstruction.csv): M06 topic "intracranial-speech-envelope-reconstruction", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/intracranial-overt-speech-acoustic-contamination-control.csv`](../../components/M12/intracranial-overt-speech-acoustic-contamination-control.csv): M12 topic "intracranial-overt-speech-acoustic-contamination-control", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 20, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
