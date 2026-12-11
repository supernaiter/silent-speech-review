# LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale

Mantegna, Jayalath, Elvers, Kim, Ballyk, Fung, Cho, Kwon, Kurth, Özdogan, Landau, Somaiya, Voets, Woolrich, Parker Jones. arXiv preprint, 2026. [arXiv:2608.25204](https://arxiv.org/abs/2608.25204)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L i s t e n i n g :   a u d i o b o o k s ,   T I M I T ,   M O C H A - T I M I T ,   p o d c a s t s | Listening or reading |  | ● Standard (Wider stimulus set; no effect shown on the main test.) |
| M02 Teacher signal | W o r d   l a b e l s ;   M E G - X L   p r e - t r a i n e d   e l s e w h e r e | d'Ascoli and MEG-XL lines |  | ● Standard (Inherited from the two decoders.) |
| M03 Train / calibrate | 7 8 . 6   h   f r o m   o n e   p a r t i c i p a n t ;   3 2   x   ~ 4 4   m i n ;   j o i n t   f i n e - t u n i n g | Under 10 h per participant | 35 of 41 | ▼ Behind (No curve over subject-0 hours; extra data lowers the Sherlock score.) |
| M04 Use-time act | P a s s i v e   l i s t e n i n g | Perception |  | ● Standard (Not the BCI paradigm, as the authors say.) |
| M05 Sensing | 3 0 6 - s e n s o r   M E G ,   2 5 0   H z | MEG or EEG |  | ● Standard (Same system as LibriBrain.) |
| M06 Decoding | F i n e - t u n e d   M E G - X L ;   s u p e r v i s e d   d ' A s c o l i   d e c o d e r | d'Ascoli line |  | ● Standard (Existing decoders; windowing not stated.) |
| M07 Runtime aids | N o n e ;   f i x e d   5 0   w o r d s | None |  | ● Standard (Closed vocabulary.) |
| M08 Output | O n e   o f   5 0   d e s i g n e d   w o r d s | Closed-set word retrieval |  | ● Standard (Vocabulary differs from earlier 50-word sets.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline.) |
| M11 Eval reference | W o r d - o n s e t   l a b e l s ;   s e s s i o n - h e l d - o u t   s p l i t s | Dataset labels |  | ● Standard (Session 12 test is stricter than sentence splits.) |
| M12 Evaluation | C h a n c e   a n d   M a n n - W h i t n e y   t e s t s ;   n o   b r a i n - f r e e   c o n t r o l | No no-brain control | 35 of 41 | ▼ Behind (Overlap shortcut shown on this dataset [@jayalath2026shortcuts].) |
| M13 Hardware & limits | O f f l i n e   G P U   f i n e - t u n i n g ,   ~ 2 0   h   p e r   r u n | Offline |  | ● Standard (No device constraints reported.) |

</details>

## Verdict

LibriBrain100 [[1]](#ref-1) reports 73.9% top-10 balanced accuracy over 50 words on its deep participant with the supervised decoder of d'Ascoli et al. [[2]](#ref-2) and 58.5% with fine-tuned MEG-XL (Fig. 14), against about 74% and 63.0% for the same decoders on the 52-hour LibriBrain [[3]](#ref-3) under an 80:10:10 split of 50-word sequences by stimulus [[4]](#ref-4); split and vocabulary differ, so the abstract's "state-of-the-art" has no shared measure, and no later result is higher. The changed component, training data (M03), is behind: about 27 added hours<!--calc--> are never shown to help, while 3 of 41 earlier decoders, all from this group, plotted accuracy against training hours (Appendix). The evaluation (M12) is behind: 6 of 41 earlier decoders fed their model brain-free input (Appendix), though a [concurrent] study on this dataset gets 22.0% top-1 from the d'Ascoli decoder on a brain-free signal with the same window overlap against 22.3% on MEG [[5]](#ref-5), so the score cannot validate "the quality of the recordings" (Abstract).

## Against the field, component by component

### M03 Training data: one deep participant plus 32 shallow ones

**Usual approach:** 35 of 41 earlier perception decoders train on under 10 hours per participant; the 6 deep ones use Armeni (10.0 hours) or LibriBrain (52.3 hours) (Appendix). LibriBrain100 trains on 78.6 hours from subject 0 (Table 1), about 1.5 times the 51.57-hour LibriBrain split [[3]](#ref-3)<!--calc-->, plus about 44 minutes from each of 32 others.

**State of the art:** On this participant (top-10 over 50 words, chance 0.2), 73.23% for the supervised decoder in the [concurrent] competition (2026), on its own split [[6]](#ref-6).

The paper expects that "more data should yield even bigger gains" (Sec. 1) but plots no curve over subject-0 hours, as LibriBrain [[3]](#ref-3), MEG-XL [[4]](#ref-4) and a keyword spotter [[7]](#ref-7) did. Its one depth comparison runs the other way: on Sherlock, MEG-XL trained on subject-0 Sherlock data alone scores 0.585, adding 11.4 hours of TIMIT, MOCHA-TIMIT and podcast data gives 0.519, and adding subjects 1-32 gives 0.492<!--calc--> (Fig. 2).

Depth transfers: adding subject 0's data when fine-tuning the 32 shallow participants gives 0.478 against 0.329 without (Fig. 3). Cross-participant training dates to Défossez et al. [[8]](#ref-8); only the donor's size is new. The depth is a record for listening (78.6 against 52.3 hours, Appendix) but not for speech decoding, where 175 hours from one participant came earlier [[9]](#ref-9). Verdict: behind, against the best comparable work, LibriBrain, which ran the depth curve; 3 of 41 earlier decoders meet that condition (Appendix).

### M12 Evaluation: no control without brain signal

**Usual approach:** 35 of 41 earlier perception decoders run no brain-free input control; 6 feed the trained model brain-free input, among them this group's LibriBrain decoder [[10]](#ref-10) (Appendix). LibriBrain100 reports chance (0.2) and Mann-Whitney tests only.

**State of the art:** On subject 0 of LibriBrain100, the [concurrent] timing study (2026) by two of the authors gets 22.0% balanced top-1 from the d'Ascoli decoder on a brain-free signal with the same window overlap, against 22.3% on MEG [[5]](#ref-5).

As published, both decoders read word-locked windows jointly [[2]](#ref-2), MEG-XL as 3-second windows from 0.5 s before each onset [[4]](#ref-4), so close words share samples<!--calc-->. Its windowing is given only as a 0.2-0.6 s loader example in Sec. 3.3. Without an overlap-preserving brain-free control, neither 0.739 on subject 0 nor the transfer gain of Fig. 3, which a cross-participant timing cue would inflate [[5]](#ref-5), can be credited to the MEG. The session-held-out test (Sec. 3.2) is stricter than MEG-XL's 80:10:10 split, likely part of the drop from 63.0% to 58.5%<!--calc-->. Verdict: behind; the best comparable earlier work ran the control [[10]](#ref-10).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening: audiobooks, TIMIT, MOCHA-TIMIT, podcasts | Listening or reading | – | standard |
| M02 Training-only supervision | Word labels; MEG-XL pre-trained elsewhere | d'Ascoli and MEG-XL lines | – | standard |
| M03 Training and adaptation | 78.6 h from one participant; 32 x ~44 min; joint fine-tuning | Under 10 h per participant (35) | 73.23% [concurrent] competition, same participant, own split [[6]](#ref-6) | behind |
| M04 Use-time action | Passive listening | Perception | – | standard |
| M05 Sensors | 306-sensor MEG, 250 Hz | MEG or EEG | – | standard |
| M06 Processing and decoding | Fine-tuned MEG-XL; supervised d'Ascoli decoder | d'Ascoli line | – | standard |
| M07 Lexicon and LM | None; fixed 50 words | None | – | standard |
| M08 Output | One of 50 designed words | Closed-set word retrieval | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Word-onset labels; session-held-out splits | Dataset labels | – | standard |
| M12 Evaluation | Chance and Mann-Whitney tests; no brain-free control | No no-brain control (35) | Overlap-preserving brain-free control [[5]](#ref-5) [concurrent] | behind |
| M13 Device and cost | Offline GPU fine-tuning, ~20 h per run | Offline | – | standard |

## Where the claims outrun the evidence

- "the largest within-subject speech decoding dataset to date" (Sec. 1) holds for listening MEG (Table 2), not for speech decoding: 175 hours of EEG from one participant came earlier [[9]](#ref-9).
- On Sherlock, training without subjects 1-32 beats training with them by 2.7 points<!--calc-->, "only marginally" (Sec. 4.1), and the Sherlock-only model leads by 6.6 to 9.3<!--calc--> (Fig. 2); the caption notes this, but the general claim that other participants' data "appears to improve downstream performance" on subject 0 fails on Sherlock (Fig. 2).
- The main-text backbone, MEG-XL, trails the appendix's supervised decoder by 15.4 points<!--calc--> on subject 0 (Fig. 14).
- Fig. 4 gives 100%, 50% and 25% of the fine-tuning data to different participant groups (Sec. 4.3), confounding data amount with participant; fractions should be crossed within participants.
- The authors themselves note that listening "is not the paradigm that ultimately matters for BCIs" (Sec. 5).

## What the field needs next

- M03: a subject-0 depth curve on the session-12 test (for example 10, 25 and 52 hours), with and without the non-Sherlock corpora.
- M12: an overlap-preserving brain-free control for every number.
- M04: the same design for attempted or imagined speech, which the authors are recording (Sec. 5).

## Questions for the authors

- Which test and training data underlie Fig. 14 (its MEG-XL value equals Fig. 2's Sherlock-only bar)?
- How many runs stand behind each bar, and over what samples are the Mann-Whitney tests computed?
- What window length, overlap and decoding mode were used in the experiments?
- Beyond "high-frequency content and function words" (Appendix F.2), what selected the 50 words, and why not the 50 most frequent used by MEG-XL?

## Appendix: literature search

- Shared population. Decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading), any decoder type; production tasks (including reading aloud), reviews, datasets without a decoder, neurophysiology without a language decoder, acoustic reconstruction, speech detection and sub-word units only, spellers and other signals excluded; versions merged; every word decoder the target cites included. Prior = first public before 2026-02-25; [concurrent] 2026-02-25 to 2027-02-25; [later] after. Built from the 36 decoders first public before 2025-08 in the topic table, minus the 175-hour read-aloud EEG study (a production task, named in the text as a counterexample), plus the five decoders first public 2025-08 to 2026-02-24 that the table includes (among them MEG-XL) and the LibriBrain keyword spotter the target cites: 41 prior. Three without source text in the collection (DeWave, a MEG domain-shift study, CET-MAE) are counted from their published descriptions.
- M03 noninvasive-language-decoder-training-data-scale. Inclusion rule: the shared population; designs compared are the deepest per-participant training data (deep = 10 hours or more from one participant) and whether decoding is analysed against training amount within the same participants. Slot-filled 1,526 unique studies; keyword matches 131 unique studies. Among the 41 prior: deep corpus 6 (Armeni or LibriBrain; deepest 52.3 hours), under 10 hours per participant 35; accuracy plotted against training amount within the same participant 3 (LibriBrain, MEG-XL, the keyword spotter, all by the target's group), across datasets or pooled data 2 (d'Ascoli et al., Jayalath et al. 2025), none 36. Read at the matching passage: [[3]](#ref-3), [[9]](#ref-9), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8). Known-item recall 1.0 (6 of 6 word decoders the target cites).
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the shared population; design compared is a no-brain input control (noise, synthetic or shuffled brain input to the trained decoder) and whether it preserves window overlap. Slot-filled 6,960 unique studies; keyword matches 503 unique studies. Among the 41 prior: generic no-brain input control 6, overlap-preserving 0, none 35 (the keyword spotter's label-permutation null counted here). Read at the matching passage: [[10]](#ref-10), [[5]](#ref-5), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Mantegna, F., Jayalath, D., Elvers, G., Kim, T., Ballyk, B., Fung, A., et al. “LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.25204](https://doi.org/10.48550/arXiv.2608.25204). arXiv:[2608.25204](https://arxiv.org/abs/2608.25204). Target; arXiv v1 (2026-08-25) read. [wiki: arxiv-2608-25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-25204-libribrain100/article.md) [wiki: arxiv-2608.25204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204/article.md) [wiki: arxiv-2608.25204-libribrain100](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.25204-libribrain100/article.md)
2. <a id="ref-2"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
3. <a id="ref-3"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
4. <a id="ref-4"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *International Conference on Machine Learning (ICML)*, 2026. doi:[10.48550/arXiv.2602.02494](https://doi.org/10.48550/arXiv.2602.02494). arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
5. <a id="ref-5"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
6. <a id="ref-6"></a>Mantegna, F., Elvers, G., Jayalath, D., Landau, G., Kim, T., Özdogan, M., et al. “The 2026 PNPL Competition: Word Classification and Efficient Cross-Subject Generalisation in LibriBrain100.” *arXiv preprint*, 2026. arXiv:[2609.03231](https://arxiv.org/abs/2609.03231). [concurrent] [wiki: arxiv-2609.03231](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.03231/article.md) [wiki: arxiv-2609-03231-pnpl26](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-03231-pnpl26/article.md)
7. <a id="ref-7"></a>Elvers, G., Landau, G., Parker Jones, O. “Elementary, My Dear Watson: Non-Invasive Neural Keyword Spotting in the LibriBrain Dataset.” *NeurIPS Workshop on Data on the Brain & Mind (arXiv preprint)*, 2025. arXiv:[2510.21038](https://arxiv.org/abs/2510.21038). [wiki: arxiv-2510.21038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.21038/article.md)
8. <a id="ref-8"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
9. <a id="ref-9"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
10. <a id="ref-10"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/noninvasive-language-decoder-training-data-scale.csv`](../../components/M03/noninvasive-language-decoder-training-data-scale.csv): M03 topic "noninvasive-language-decoder-training-data-scale", every candidate paper with its decision (1526 slot-filled, 131 pattern match, usual design in 21, 7 read in full)
- [`components/M12/noninvasive-perceived-word-evaluation.csv`](../../components/M12/noninvasive-perceived-word-evaluation.csv): M12 topic "noninvasive-perceived-word-evaluation", every candidate paper with its decision (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Confidence-Ordering Reversal under Contextual Priors in Neural Decoding](../confidence-ordering-reversal-under-contextual-priors-in-neural-decoding/) (2026). Best matched top-1 with a contextual prior on MEG speech retrieval (58.8% vs 52.1%); its confidence-gated set output is new, though most of its gain comes from richer fused scores.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark confirms earlier reports that LaBraM gains nothing on speech EEG; decoders sit far below same-corpus results; test-subject early stopping.
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score; no SNN ablation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
