# Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition

Jianrong Wang, Ziyue Tang, Xuewei Li, Mei Yu, Qiang Fang, Li Liu. Interspeech 2021, pp. 2986-2990. [doi:10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432) · [arXiv:2106.13686](https://arxiv.org/abs/2106.13686)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | French one-cuer corpus; British one-cuer and new five-cuer sets | Recorded cued sentences |  | ● Standard (Five-cuer British set (390 recordings) is new.) |
| M02 Teacher signal | Phoneme sequences, plus the cuer's audio through a speech-recognition teacher at training only | Phoneme labels |  | ● Standard (Audio-teacher distillation already existed in lip reading [@afouras2020asr].) |
| M03 Train / calibrate | BiLSTM student trained with CE or CTC plus a KL or cosine teacher term | HMM training (4 of 6) or segment classifiers | 4 of 6 | ● Standard (First neural sequence recogniser and first audio teacher among 6 earlier cued speech systems, but the design transfers lip-reading distillation; the CTC student alone gives 77%.) |
| M04 Use-time act | Recorded cuers producing sentences | Recorded cuers |  | ● Standard (No held-out-cuer test on the five-cuer set.) |
| M05 Sensing | RGB video at 25 fps; audio for the teacher | RGB video |  | ● Standard (No extra sensor.) |
| M06 Decoding | 2018 CNN lip and hand-shape features plus hand position, concatenated | Segmented hand and lip regions |  | ● Standard (Front-ends taken unchanged from the tandem CNN-HMM system.) |
| M07 Runtime aids | No lexicon or language model | No lexicon or language model |  | ● Standard (Authors name a language model as future work against insertions.) |
| M08 Output | Phoneme sequence | Phoneme sequence |  | ● Standard (No word output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline recognition study.) |
| M10 Correction | None | None |  | – Not applicable (Offline recognition study.) |
| M11 Eval reference | Teacher transcripts converted by LIA_PHON (French) and eSpeak (English); student references from the corpus transcriptions | Corpus transcriptions |  | ● Standard (Automatic phonetisation for the teacher data only.) |
| M12 Evaluation | One 80/10/10 split; repeated-sentence handling and run spread not stated | Ten sentence-disjoint splits |  | ✕ Not reported (The 2-point teacher gain is inside an estimated ±2.3-point interval.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No training or inference cost for the 350-hour (French) and 1,118-hour (English) teachers.) |

</details>

## Verdict

On the one-cuer French corpus the paper [[1]](#ref-1) reports 79% phoneme accuracy with CTC plus a cosine teacher term and 74.2% with frame-level distillation, against 61.5% for the best earlier system averaged over ten sentence-disjoint splits [[2]](#ref-2), but on one split whose handling of repeated sentences is not stated, so there is no shared measure; the best later French figure, 24.8% character error [[3]](#ref-3), is on another protocol and the 79% was never rerun. The training change is standard: it is the first neural sequence recogniser and the first audio teacher among the 6 earlier cued speech systems (Appendix), but it transfers the [prior] lip-reading design [[4]](#ref-4), [[5]](#ref-5), which the paper does not cite. The gain comes from the CTC-trained student (77% without any teacher, Table 2): the cosine term adds 2 to 3 points on the two single-cuer sets and loses 1.1 on the five-cuer set, and the KL term loses on all three. The strongest confound is the split: shuffling repeated sentences adds 8 to 12 points on this corpus [[6]](#ref-6), below the 17.5-point sequence-level lead but close to the 12.7-point frame-level lead <!--calc-->.

## Against the field, component by component

### M03 Training: sequence training with an audio-teacher term

**Usual approach:** Of the 6 earlier cued speech systems (Appendix), 4 were trained as HMMs [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8) and 2 were Gaussian vowel classifiers; the paper keeps the 2018 visual front-ends (Sec. 2.2), replaces the HMM with a BiLSTM student trained by cross entropy or CTC, and adds a KL or cosine term towards an audio speech-recognition teacher.

**State of the art:** The best later French figure is 24.8% character (phoneme) error (2024) on the 238 distinct sentences split 4:1 [[3]](#ref-3), another protocol, in a table that copies this paper's frame-level rows. [later] successors dropped the audio teacher for a second CTC on a linguistic codebook [[9]](#ref-9), visual-linguistic distillation [[10]](#ref-10) or CTC alone [[11]](#ref-11).

CTC alone reaches 77% on French, 15.5 points above the HMM system's 61.5% on its different split <!--calc-->; the cosine term adds 2 points (79%) and the KL term loses 2 (75%) (Table 2). On the five-cuer British set both teacher terms fall below CTC alone (77.5% and 75.2% against 78.6%). Rerun on the Mandarin multi-cuer set, the cosine-plus-CTC variant reaches 68.2% character error against 41.9% for plain CTC [[9]](#ref-9). The frame-level gain (64.4% to 74.2%, Table 1) starts from a cross-entropy student 12.6 points below the CTC student <!--calc-->: the teacher repairs a weak objective.

Verdict: standard. The audio-teacher term transfers the lip-reading designs that distilled ASR teachers with CTC plus KL to the teacher posteriors [[4]](#ref-4) and at sequence, context and frame levels [[5]](#ref-5); the teacher term helps on 2 of 3 data sets with cosine and on none with KL (Table 2),. The "first attempt" claim (Sec. 1) is correct for cued speech, but the sequence-level strategy it presents as its own (Sec. 2.3) omits both precedents.

### M12 Evaluation: one split on a corpus of repeated sentences

**Usual approach:** Both earlier recognisers on this corpus kept each sentence and its repetition on one side of the split and averaged ten partitions [[2]](#ref-2), [[8]](#ref-8); the paper uses one 80/10/10 partition whose parts "do not overlap" (Sec. 3.2), with no repeated runs.

**State of the art:** [later] work fixes a 4:1 split without repeated sentences (2024) [[3]](#ref-3) and shows that shuffling repeated sentences inflates accuracy on this corpus by more than 8 points [[6]](#ref-6).

Sankar et al. list this paper as unshuffled and above their own system on the original corpus (64.9% vs 74.2%) [[6]](#ref-6); the paper itself does not state how the two recordings of each sentence were split (Sec. 3.2). This leaves the sequence-level teacher gain (+2 points, Table 2) within the test-set uncertainty of one 10% split, about ±2.3 points for one system on about 1,180 test phonemes of the corpus of about 11,770 [[2]](#ref-2) <!--calc-->; the frame-level gain (9.8 points) stands, but against a cross-entropy student 12.6 points below the CTC student <!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | French one-cuer corpus; British one-cuer and new five-cuer sets | Recorded cued sentences | – | standard |
| M02 Training-only supervision | Phoneme sequences, plus the cuer's audio through a speech-recognition teacher at training only | Phoneme labels | – | standard |
| M03 Training and adaptation | BiLSTM student trained with CE or CTC plus a KL or cosine teacher term | HMM training (4 of 6) or segment classifiers (4) | 24.8% character (phoneme) error on another protocol (238 distinct sentences, 4:1) [[3]](#ref-3) | standard |
| M04 Use-time action | Recorded cuers producing sentences | Recorded cuers | – | standard |
| M05 Sensors | RGB video at 25 fps; audio for the teacher | RGB video | – | standard |
| M06 Processing and decoding | 2018 CNN lip and hand-shape features plus hand position, concatenated | Segmented hand and lip regions | – | standard |
| M07 Lexicon and LM | No lexicon or language model | No lexicon or language model | – | standard |
| M08 Output | Phoneme sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Teacher transcripts converted by LIA_PHON (French) and eSpeak (English); student references from the corpus transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | One 80/10/10 split; repeated-sentence handling and run spread not stated | Ten sentence-disjoint splits | – | not reported |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "By a large margin" over the state of the art (Abstract; 8.12 points at sequence level, Sec. 1): Fully Conv [[12]](#ref-12) is [concurrent] and, according to [[6]](#ref-6), probably used a shuffled split.
- "New SOTA ... in the multi-speaker scenario" (Sec. 4) is the first result on a new set, and "good generalization performance for different speakers" (Sec. 3.3.2) is untested: the split pools the five cuers.
- On French, later tables carry this paper only at its frame-level rows (25.8% error) [[9]](#ref-9), [[3]](#ref-3); the 79% was not rerun under a sentence-disjoint split.

## What the field needs next

- M03: the teacher term on a CTC student under ten sentence-disjoint splits, with spread.
- M02: a dialect-matched teacher, with the teacher gain traced against training size.
- M12: a held-out-cuer test on the five-cuer British set.

## Questions for the authors

- Was the second recording of each French test sentence excluded from training and validation?
- Which data selected the temperature, α and the balance coefficient, which were tuned "manually" (Sec. 2.3.1)?
- How is phoneme error computed for the frame-level students, and are insertions counted?
- What is the run-to-run spread of the 77% and 79% results?

## Appendix: literature search

**Population.** Automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables or words), as in the topic table: 165 candidates (keyword matches in 44 unique studies, main text, plus 103 further entries naming cued speech in the main text), each given an include or exclude decision. For this paper, prior means first public before 2020-12: 6 unique systems [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8) and three studies from 2006-2008 (one HMM recogniser, two vowel classifiers). Concurrent: [[12]](#ref-12) (2021-01, no source text, excluded from the count) and the same group's contrastive hand-shape system (2021-06). References of the target without source text, excluded from the count: Heracleous et al. 2010 and 2012, both HMM recognisers. Known-item recall 1.0 (2 of 2 cited recognisers with source text found).

**M03 / cued-speech-auxiliary-alignment-losses.** Inclusion rule: the prior systems classified by training objective: HMM training; one sequence loss on the final layer; final-layer CTC plus distillation from an audio teacher; extra CTC or distillation terms on non-output representations; segment classifiers. Counts: slot-filled 1,526 unique studies; keyword matches 44 unique studies (main text). Usual design at the paper's date (confirmed): HMM training 4 of 6, segment-level vowel classifiers 2 of 6 (Aboutabit et al. 2006 and 2008); neural sequence loss 0 of 6; audio-teacher distillation 0 of 6. Over the whole topic population (15 unique systems before 2025-02): HMM training 6 as the topic table classes them (including the two Aboutabit vowel classifiers), single final-layer sequence loss 4, audio-teacher distillation 1 (this paper), extra CTC or distillation on non-output representations 2. Outside cued speech, read as the two earliest lip-only audio-teacher designs: [[4]](#ref-4), [[5]](#ref-5). Read: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3), [[6]](#ref-6), [[11]](#ref-11), [[9]](#ref-9), [[10]](#ref-10). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
2. <a id="ref-2"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
3. <a id="ref-3"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2020)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
5. <a id="ref-5"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence 34(04)*, 2020, 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
6. <a id="ref-6"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
7. <a id="ref-7"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
8. <a id="ref-8"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). First version: EUSIPCO 2019, doi:10.23919/EUSIPCO.2019.8903053. [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
9. <a id="ref-9"></a>Liu, L., Liu, L. “Cross-Modal Mutual Learning for Cued Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271). arXiv:[2212.01083](https://arxiv.org/abs/2212.01083). [later] [wiki: arxiv-2212.01083-cmlcsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.01083-cmlcsr/article.md)
10. <a id="ref-10"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [later] [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
11. <a id="ref-11"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech 2023*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [later] [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md) [wiki: isca-sankar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23_interspeech/article.md)
12. <a id="ref-12"></a>Papadimitriou, K., Potamianos, G. “A Fully Convolutional Sequence Learning Approach for Cued Speech Recognition from Videos.” *28th European Signal Processing Conference (EUSIPCO 2020)*, 2021, 326-330. doi:[10.23919/EUSIPCO47968.2020.9287365](https://doi.org/10.23919/EUSIPCO47968.2020.9287365). [concurrent]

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
- [`components/M03/cued-speech-auxiliary-alignment-losses.csv`](../../components/M03/cued-speech-auxiliary-alignment-losses.csv): M03 topic "cued-speech-auxiliary-alignment-losses", every candidate paper with its decision (1526 slot-filled, 44 pattern match, usual design in 13, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder and word addition are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
