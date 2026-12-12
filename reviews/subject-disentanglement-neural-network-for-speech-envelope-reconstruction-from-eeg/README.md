# Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG

Zhang L, Liu J, Xie L. 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM), pp. 4002-4005, 2024 (arXiv preprint 2025, listing Zhang and Liu). [doi:10.1109/BIBM62325.2024.10821973](https://doi.org/10.1109/BIBM62325.2024.10821973) · [arXiv:2501.08693](https://arxiv.org/abs/2501.08693)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to speech | Listening |  | ● Standard (Perception task.) |
| M02 Teacher signal | Stimulus envelope; subject labels for the classifier | Speech envelope |  | ● Standard (Pearson loss.) |
| M03 Train / calibrate | Pooled model; frozen subject classifier with MI penalty | No identity removal (of 13) | 8 of 13 | ● Standard (Same freeze-then-vCLUB scheme as Wu et al. 2024.) |
| M04 Use-time act | Listening only | Listening |  | ● Standard (Perception task.) |
| M05 Sensing | 64-channel scalp EEG | Scalp EEG |  | ● Standard (Subject count not stated.) |
| M06 Decoding | Pooling encoder, up-sampling decoder (MLA-Codec) | Convolutional or fully connected, no encoder-decoder (of 7) | 6 of 7 | ● Standard (Plotted 9% over the authors' VLAAI run.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon.) |
| M08 Output | Speech envelope | Speech envelope |  | ● Standard (Continuous output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus envelope, Pearson r | Stimulus envelope |  | ● Standard (Per-subject means plotted.) |
| M12 Evaluation | Inner/cross-subject, split not stated | Unseen-subject test (of 7) | 3 of 7 | ✕ Not reported (Fig. 3 and Fig. 4 disagree.) |
| M13 Hardware & limits | Offline GPU study | Laboratory |  | – Not applicable (No device.) |

</details>

## Verdict

At first public (December 2024) SDN-Net [[1]](#ref-1) shared no measure with the best earlier results: its only envelope scores are plotted, on an unstated split of an uncited "Auditory EEG Decoding Dataset" (cross-subject median about 0.169, Fig. 4), while the 2023 challenge winner scored 0.1895 for seen and 0.0976 for held-out subjects on the official test sets [[2]](#ref-2), and the best result there today is 0.1992 and 0.1301 [[3]](#ref-3). The subject-identity penalty (M03) is standard: freezing an identity module and minimising a vCLUB mutual-information bound is the scheme Wu et al. used for cross-speaker lip reading eight months earlier [[4]](#ref-4), and 5 of 13 earlier keyword-selected decoders that address identity remove it (Appendix). The decoder (M06) is standard: a pooling encoder with an up-sampling decoder, where the 7 earlier network envelope decoders use convolutional, fully connected or transformer stacks (Appendix), for a plotted 9% gain over the authors' VLAAI run<!--calc-->. The cross-subject claim is unsupported (Figs. 3-4): Fig. 4's MLA-Codec range and floor (0.100 to 0.200) match its inner-subject violin in Fig. 3 (0.101 to 0.199), not its cross-subject one (0.081 to 0.125). Evaluation (M12) is not reported: subject counts, split and repeated runs are absent (§III).

## Against the field, component by component

### M03 Training: subject identity removed by a mutual-information penalty

**Usual approach:** Of 13 earlier non-acoustic decoders that address speaker or subject identity (keyword-selected, Appendix), 5 remove it, by an adversarial classifier [[5]](#ref-5), [[6]](#ref-6), a variational split or a mutual-information penalty [[4]](#ref-4); the 2023 envelope challenge winner instead feeds subject identity in as a conditioner [[2]](#ref-2).

**State of the art:** 0.1301 on held-out subjects of the 2023 challenge (2025) [[3]](#ref-3); no envelope regressor reports a matched result with and without identity removal.

SDN-Net pre-trains a subject classifier, then fixes "its parameters to serve as a subject representation extractor" and penalises the reconstructed envelope (§II-C). Wu et al. train their identity module jointly in a first stage, then "freeze the weights of the well-trained speaker identification module" (§2.4) and penalise latent content features [[4]](#ref-4); removing both their MI terms (vCLUB minimisation and JSD maximisation) raised unseen-speaker WER from 10.21% to 11.13%. The target does not cite them (References). Its plotted gain is median 0.169 against 0.157 for MLA-Codec alone (Fig. 4), 8% relative<!--calc-->, with no spread across runs, and no probe shows the penalty removes identity, which is easy to read from EEG (99.8%, Table I). Verdict: standard; the scheme transfers from lip reading and is shown once.

### M06 Decoding: pooling encoder with up-sampling decoder

**Usual approach:** Of 7 earlier network envelope decoders, 6 are convolutional or fully connected stacks [[7]](#ref-7), [[8]](#ref-8) and 1 a transformer with pre-convolution [[2]](#ref-2); none down-samples and up-samples in an encoder-decoder (Appendix). FESDE [concurrent] already pairs an EEG encoder with an up-sampling speech decoder [[9]](#ref-9).

**State of the art:** 0.1992 for seen subjects on the official 2023 challenge test set (2025) [[3]](#ref-3) [concurrent].

Fig. 2 puts MLA-Codec's mean at about 0.155 against 0.142 for the authors' VLAAI run, "consistently outperformed" (§III-A) without a test or training details. On the challenge data a VLAAI run reached 0.1614 [[2]](#ref-2), so the baseline here looks weak (splits differ). Verdict: standard; a generic encoder-decoder, shown once without a capacity-matched comparison.

### M12 Evaluation: inner- and cross-subject tests

**Usual approach:** 3 of the 7 earlier network envelope decoders test subjects unseen in training (Appendix), among them VLAAI [[8]](#ref-8).

**State of the art:** 0.1301 on the held-out-subjects set of the 2023 challenge (2025), against 0.0976 for the winner [[2]](#ref-2), [[3]](#ref-3).

MLA-Codec's inner-to-cross drop, 0.155 to 0.106 (Fig. 3), is 32%<!--calc-->, close to the 35% of the best challenge model<!--calc-->, so the motivating gap (§III-A) is plausible. The conflict is Fig. 4, a box plot of medians against Fig. 3's means: if it shows cross-subject data, MLA-Codec's score rose by about half between figures<!--calc-->; if not, SDN-Net's lead is not cross-subject. DAT, DAN and WGAN also bottom out at 0.100 in Fig. 4, the floor of every inner-subject distribution in Figs. 2-3. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to speech | Listening | – | standard |
| M02 Training-only supervision | Stimulus envelope; subject labels for the classifier | Speech envelope | – | standard |
| M03 Training and adaptation | Pooled model; frozen subject classifier with MI penalty | No identity removal (of 13) (8) | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | Pooling encoder, up-sampling decoder (MLA-Codec) | Convolutional or fully connected, no encoder-decoder (of 7) (6) | 0.1992 r seen subjects, official challenge set, 2025 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech envelope | Speech envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope, Pearson r | Stimulus envelope | – | standard |
| M12 Evaluation | Inner/cross-subject, split not stated | Unseen-subject test (of 7) (3) | 0.1301 r held-out subjects, official challenge set, 2025 [[3]](#ref-3) | not reported |
| M13 Device and cost | Offline GPU study | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "surpasses recent methods ... for both inner- and cross-subject test sets" (§IV): no inner-subject score of SDN-Net is shown, and Fig. 4 conflicts with Fig. 3.
- No envelope result appears as a number (Figs. 2-4, §III), and no repeated runs or tests are given.
- Table I (§III-B) gives "Accuracy" 99.8% and "Mean" 97.2% for CTA-MTDNN, neither defined; the DAT, DAN and WGAN baselines (§III-C) carry no citation.

## What the field needs next

- M12: numeric scores on the official 2023 held-out-subjects set with repeated runs, against 0.1301 [[3]](#ref-3).
- M03: MLA-Codec with and without the penalty on one split, plus a subject probe on the reconstruction, as Wu et al. ablate theirs [[4]](#ref-4).
- M06: MLA-Codec against VLAAI at matched capacity.

## Questions for the authors

- How many subjects are in each training and test set, and is the dataset the 2023 challenge corpus?
- Is the MLA-Codec box in Fig. 4 the same model and test set as MLA-Codec (C) in Fig. 3?
- Why does every inner-subject distribution in Figs. 2 and 3 end at 0.10, although the Fig. 3 axis runs to about 0.07?
- What lambda was used, and how many runs lie behind each figure?

## Appendix: literature search

- Window: prior = before 2024-06; [concurrent] 2024-06 to 2025-06; [later] after. Target first public 2024-12: BIBM 2024, presented 3-6 December 2024; IEEE Xplore record 2025-01-10; arXiv 2501.08693v1 2025-01-15.
- M03 adversarial-speaker-removal-from-signal-encoder. Inclusion rule: non-acoustic speech decoders, selected by speaker-, subject- or session-identity keywords, that train on several speakers and address identity (removal by adversary, gradient reversal, mutual-information penalty or variational split; conditioning or adaptation); talking-face generation and EEG attention classifiers excluded; the envelope challenge winner [[2]](#ref-2), which conditions on subject identity, added; versions merged. Keyword matches: 18 unique studies (main text; 1526 slot-filled). Dated recount: 13 prior, 2 [concurrent], 2 [later] studies plus the target. Prior designs: identity removal 5 of 13 (adversary or gradient reversal 3, variational split 1, mutual-information minimisation with a frozen identity module 1); conditioning or adaptation 2 of 13; neither 6 of 13. Excluded from the count: [[10]](#ref-10) ([concurrent], EEG attention detection with an MI disentanglement loss). Read in full: [[4]](#ref-4). Read at the matching passage: [[6]](#ref-6), [[5]](#ref-5), [[2]](#ref-2).
- M06 eeg-speech-envelope-decoder-architecture. Inclusion rule: neural networks that regress the speech envelope or another continuous speech representation from scalp EEG during listening; linear decoders, CCA, match/mismatch and attention classifiers, encoding models, imagined or produced speech, MEG, fMRI, intracranial recordings, reviews and neurophysiology excluded; versions merged; known earlier decoders without source text in the collection counted from their descriptions. Keyword matches: 165 unique studies (main text; 7345 slot-filled) over the wider envelope-decoder keyword set, every candidate decided: 4 prior studies in the collection plus 3 without source text (de Taillez et al. 2017, Thornton et al. 2022 as described by [[8]](#ref-8), [[2]](#ref-2)), 5 [concurrent], 5 [later]. Prior designs: convolutional or fully connected stacks 6 of 7; transformer 1 of 7; encoder-decoder with pooling and up-sampling 0 of 7; subject-identity removal 0 of 7; test on unseen subjects 3 of 7 (2 not classified). [Concurrent] encoder-decoder with up-sampling: [[9]](#ref-9). Cited by the target and absent from the collection: Thornton et al. 2022 (counted), Xu et al. 2022 and Monesi et al. 2020 (its ADD-transformer and LSTM baselines; outside the rule or not classified). Read at the matching passage: [[8]](#ref-8), [[3]](#ref-3), [[9]](#ref-9), [[2]](#ref-2). Known-item recall 1.0 (1 of 1).
- M12: the M06 population and window; unseen-subject test 3 of 7 prior studies.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, L., Liu, J., Xie, L. “Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG.” *2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)*, 2024, 4002-4005. doi:[10.1109/BIBM62325.2024.10821973](https://doi.org/10.1109/BIBM62325.2024.10821973). arXiv:[2501.08693](https://arxiv.org/abs/2501.08693). Target. BIBM 2024 proceedings (presented 3-6 December 2024; IEEE Xplore record 2025-01-10); arXiv 2501.08693v1 (2025-01-15) lists Zhang and Liu only. [wiki: arxiv-2501.08693-sdnnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.08693-sdnnet/article.md)
2. <a id="ref-2"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; winner of the 2023 challenge regression task; not cited by the target.
3. <a id="ref-3"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Concurrent; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10); scores the official ICASSP 2023 challenge test sets. [concurrent] [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md)
4. <a id="ref-4"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). Prior; not cited by the target. [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
5. <a id="ref-5"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
6. <a id="ref-6"></a>Oneață, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *arXiv preprint*, 2021. arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
7. <a id="ref-7"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9, 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; not cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
8. <a id="ref-8"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target and re-implemented as its baseline; first public as bioRxiv preprint 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
9. <a id="ref-9"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *arXiv preprint*, 2024. arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Concurrent; EEG encoder with an up-sampling HiFi-GAN speech decoder. [concurrent] [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md)
10. <a id="ref-10"></a>Niu, Y., Chen, N., Zhu, H., Zhu, Z., Li, G., Chen, Y. “Auditory Spatial Attention Detection Based on Feature Disentanglement and Brain Connectivity-Informed Graph Neural Networks.” *Interspeech 2024*, 2024, 887-891. doi:[10.21437/Interspeech.2024-1940](https://doi.org/10.21437/Interspeech.2024-1940). Concurrent; excluded from the count (EEG attention detection). [concurrent] [wiki: isca-niu24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-niu24c_interspeech/article.md)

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
- [`components/M03/adversarial-speaker-removal-from-signal-encoder.csv`](../../components/M03/adversarial-speaker-removal-from-signal-encoder.csv): M03 topic "adversarial-speaker-removal-from-signal-encoder", every candidate paper with its decision (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- [`components/M06/eeg-speech-envelope-decoder-architecture.csv`](../../components/M06/eeg-speech-envelope-decoder-architecture.csv): M06 topic "eeg-speech-envelope-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
