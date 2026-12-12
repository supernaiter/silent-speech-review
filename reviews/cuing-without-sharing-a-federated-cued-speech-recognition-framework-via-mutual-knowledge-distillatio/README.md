# Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation

Yuxuan Zhang, Lei Liu, Li Liu. ACM Multimedia (MM '23), 2023 (arXiv preprint August 2023). [doi:10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134) · [arXiv:2308.03432](https://arxiv.org/abs/2308.03432)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Recorded cuers | Recorded cuers |  | ● Standard (Four hearing cuers each cue the same 1,000 sentences.) |
| M02 Teacher signal | Sentence labels; server text model on training transcripts | Sentence-level labels |  | ● Standard (The server's text model is trained on the clients' training sentences.) |
| M03 Train / calibrate | Federated, one client per cuer, two-way distillation with a text model | Pooled training at one site | 12 of 12 | ▲ Ahead (New for cued and visual speech (federated audio recognition dates from 2020); 0.6 to 3.0 points over federated baselines, no repeated runs.) |
| M04 Use-time act | Mandarin, four cuers; held-out cuer | Mandarin multi-cuer set of the same group |  | ● Standard (Same corpus as the earlier same-group recogniser.) |
| M05 Sensing | RGB video | RGB video |  | ● Standard (Lip and hand regions plus hand coordinates.) |
| M06 Decoding | Earlier same-group model plus hand coordinates | Earlier same-group model |  | ● Standard (Adds hand coordinates through a two-layer MLP; the earlier model takes hand images only.) |
| M07 Runtime aids | None at decoding | None |  | ● Standard (Greedy CTC decoding; the text model is used only in training.) |
| M08 Output | Phoneme sequence | Phoneme sequence |  | ● Standard (CER over 40 phonemes; WER over syllable-level units.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcriptions | Corpus transcriptions |  | ● Standard (Sentence transcriptions of the corpus.) |
| M12 Evaluation | Sentence-disjoint 80/20 per cuer; held-out cuer; copied centralized rows | 4:1 sentence split, overlap not stated | 1 of 1 | ● Standard (Held-out-cuer test first on this set; no centralized run on the same split, no repeated runs.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No privacy-leakage, traffic or client-cost measurement.) |

</details>

## Verdict

On the Mandarin four-cuer cued speech set, the paper's 14.8% phoneme-level character error rate (CER) [[1]](#ref-1) was the lowest reported when it appeared, against 24.5% for the only earlier system [[2]](#ref-2); it has since been superseded by 3.50% on the same set with four-fold video splits [[3]](#ref-3) and by 8.35% on a six-cuer extension with a sentence-disjoint split [[4]](#ref-4). Its own federated-averaging baseline already reaches 17.8% (Table 2), so 6.7 of the 9.7 points do not come from the proposed distillation<!--calc-->. The change is in training (M03): federated training, new for cued speech (0 of 12 earlier recognisers, Appendix) though not for audio speech recognition [[5]](#ref-5), plus two-way distillation with a server-side text model, worth 1.0 of 2.7 points at three local epochs (Table 4)<!--calc-->. Against the strongest federated baseline the gain is 0.6 to 2.4 points (Table 2) and 2.0 points on held-out cuers (Table 5), with no repeated runs reported. The claim to beat centralized training by 9.7 points is not shown (M12, Table 1): the five centralized rows equal the published values of [[2]](#ref-2), trained with another schedule and without this model's hand-coordinate stream. Privacy is asserted rather than measured: the server keeps every training transcript and collects every client's test videos (Sec. 5.1).

## Against the field, component by component

### M03 Training: federated training across cuers

**Usual approach:** All 12 earlier cued speech recognisers train one model on pooled data (Appendix), as the authors note (Sec. 1); the closest training-side prior distils from an audio teacher, still pooled [[6]](#ref-6). Federated audio speech recognition dates from 2020 [[5]](#ref-5), with heterogeneous clients by 2021 [[7]](#ref-7), and the paper cites federated video recognition (Sec. 2.2); its firstness claim (Sec. 1) holds for cued and visual speech.

**State of the art:** no other federated cued speech recogniser has appeared (Appendix). On the same set the concurrent same-group centralized transformer reports 22.2% CER (2024) [[8]](#ref-8), against 14.8% here.

Every Table 2 row uses this paper's variant of the model of [[2]](#ref-2). Against federated averaging the method lowers CER by 3.0, 2.7 and 2.5 points at one, three and five local epochs<!--calc-->. In Table 4 an extra CTC term on the text model's output alone gives 18.3% against 20.0%, and both distillation terms bring it to 17.3%; the authors report that one-direction distillation does "not bring improvements" (Sec. 5.7.2). Verdict: ahead by design for cued and visual speech, 0 of 12 earlier recognisers (Appendix), with the ranking repeated over three local-epoch settings and four held-out cuers; without repeated runs, the 0.6-point lead over FedBN at three epochs is not established.

### M12 Evaluation: the centralized comparison

**Usual approach:** The one earlier system on this set split sentences 4:1, not stating whether a sentence's four recordings stay together, and tested no held-out cuer [[2]](#ref-2) (Appendix). This paper states a sentence-disjoint 80/20 split per cuer and adds a leave-one-cuer-out test (Table 5).

**State of the art:** on a held-out cuer, 28.63% phoneme error (2025) [[3]](#ref-3), against this paper's 32.6% average; on the same set, 3.50% with four-fold splits of videos whose sentence overlap is not stated, in a table that lists this paper's 14.8% beside it [[3]](#ref-3); on the six-cuer extension, 8.35% CER (2025) with a sentence-disjoint split and externally pretrained models [[4]](#ref-4).

Table 1's five centralized rows equal the multi-cuer column of Table 2 in [[2]](#ref-2) digit for digit (61.4, 41.9, 68.2, 38.8, 24.5 CER), trained there for 50 epochs under a 4:1 sentence split. This paper's model also adds hand coordinates through a two-layer MLP (Sec. 5.3), where [[2]](#ref-2) takes only hand images. So "the same model and parameter setting are applied for all comparisons" (Sec. 5.4) does not describe Table 1. Federated averaging of this model beats the centralized row by 6.7 points<!--calc-->; as pooled training faces no client drift, the gap more likely reflects input or schedule than federation. Verdict: standard; the split is stated more fully than in the one prior, but no centralized run of this model on this split is reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Recorded cuers | Recorded cuers | – | standard |
| M02 Training-only supervision | Sentence labels; server text model on training transcripts | Sentence-level labels | – | standard |
| M03 Training and adaptation | Federated, one client per cuer, two-way distillation with a text model | Pooled training at one site (12) | – | ahead |
| M04 Use-time action | Mandarin, four cuers; held-out cuer | Mandarin multi-cuer set of the same group | – | standard |
| M05 Sensors | RGB video | RGB video | – | standard |
| M06 Processing and decoding | Earlier same-group model plus hand coordinates | Earlier same-group model | – | standard |
| M07 Lexicon and LM | None at decoding | None | – | standard |
| M08 Output | Phoneme sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | Sentence-disjoint 80/20 per cuer; held-out cuer; copied centralized rows | 4:1 sentence split, overlap not stated (1) | 28.63% PER, held-out cuer, same set [[3]](#ref-3) | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Without sharing private information" (Abstract): the server holds the training sentences and "collects the rest 20% data from each client as the global test set" (Sec. 5.1); no leakage test, traffic or client cost is reported.
- "achieving 9.7% performance improvement for character error rate" (Abstract) is an absolute difference (40% relative<!--calc-->) against a Table 1 row from another schedule and input set; the matched gain over federated averaging is 3.0 points.
- Algorithm 1 has clients upload text-model parameters; Sec. 4.3 says visual-model gradients.
- Only training and test sets are defined (Sec. 5.1), yet loss weights and local epochs, including the 14.8% headline setting, are chosen on the test set; the ablation setting gives 17.3% (Tables 2-4).

## What the field needs next

- M12: train the same model centrally on the same per-cuer split, with repeated runs, to separate the cost of federation from input and schedule.
- M13: measure what uploaded updates reveal about a cuer's face and hands, report traffic per round, and keep test videos on the clients.
- M03: federated training tested on unseen sentences and unseen cuers together, with more than four cuers.

## Questions for the authors

- Were the centralized rows of Table 1 retrained with your hand-coordinate stream and split, or taken from the earlier paper?
- How many communication rounds and runs underlie Tables 2-5?

## Appendix: literature search

**M03 / cued-speech-federated-training.** Inclusion rule: automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables, characters or words) first public before 2023-02, classified by where training happens: one model trained on data pooled at one site, or federated training with one client per data owner and only parameters or gradients exchanged; cue synthesis, perception and neuroimaging studies, segmentation without recognition and system definitions excluded; versions count once; first public within six months of 2023-08 is concurrent. Every work in the collection whose main text matches federated or decentralised was also decided. Counts: slot-filled 1,526 unique studies; keyword matches 44 unique studies on cued speech (main text) plus 152 further entries matching cued speech, federated or decentralised; 214 candidates, each with an include or exclude decision. Usual design (confirmed): pooled training 12 of 12 prior systems, 3 of them without source text (Heracleous et al. 2010 and 2012, Papadimitriou and Potamianos 2021, pooled per the target's Sec. 1); federated 0 of 12; concurrent [[8]](#ref-8) and two others, and five later systems including [[4]](#ref-4), all pooled. Liu et al. 2019 is a version of a counted system; Liu et al. 2018 recognises hand positions only. Within this collection, of the 214 decided candidates only this paper trains a decoder across clients: the federated matches are outlook statements, references or venue names; one concurrent review recommends federated storage without an experiment. Outside the collection: federated audio speech recognition [[5]](#ref-5), [[7]](#ref-7). Read: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0 (6 of 6 cited recognisers found); recall sample 30 of 30 checked, none federated.

**M12 / cued-speech-mandarin-split-protocol.** Inclusion rule (topic table): systems evaluated on the Mandarin four-cuer corpus (1,000 sentences, 4,000 videos), classified by whether the split keeps sentences disjoint and whether a held-out-cuer test is reported; population as above with the table's own date bounds. Counts: slot-filled 6,960 unique studies; keyword matches 44 unique studies (main text). At this paper's date: 1 prior system on the corpus [[2]](#ref-2), sentence-disjoint split not stated, no held-out-cuer test; concurrent [[8]](#ref-8), 4:1 without repeated sentences; later [[3]](#ref-3), four-fold video splits with sentence overlap not stated, and a held-out-cuer split; later on the six-cuer extension [[4]](#ref-4), sentence-disjoint 4:1. Read: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
2. <a id="ref-2"></a>Liu, L., Liu, L. “Cross-Modal Mutual Learning for Cued Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271). arXiv:[2212.01083](https://arxiv.org/abs/2212.01083). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-mutual-learning-for-cued-speech-recognition) [wiki: arxiv-2212.01083-cmlcsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.01083-cmlcsr/article.md)
3. <a id="ref-3"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition) [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)
4. <a id="ref-4"></a>Huang, G., Tsang, D. H. K., Liu, L. “Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication.” *arXiv preprint*, 2025. arXiv:[2503.21785](https://arxiv.org/abs/2503.21785). [later] [wiki: arxiv-2503.21785](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21785/article.md)
5. <a id="ref-5"></a>Dimitriadis, D., Kumatani, K., Gmyr, R., Gaur, Y., Eskimez, S. E. “A Federated Approach in Training Acoustic Models.” *Interspeech 2020*, 2020, 981-985. doi:[10.21437/Interspeech.2020-1791](https://doi.org/10.21437/Interspeech.2020-1791).
6. <a id="ref-6"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition) [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
7. <a id="ref-7"></a>Gao, Y., Parcollet, T., Zaiem, S., Fernandez-Marques, J., de Gusmao, P. P. B., Beutel, D. J., et al. “End-to-End Speech Recognition from Federated Acoustic Models.” *arXiv preprint*, 2021. arXiv:[2104.14297](https://arxiv.org/abs/2104.14297).
8. <a id="ref-8"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [concurrent] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)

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
- [`components/M03/cued-speech-federated-training.csv`](../../components/M03/cued-speech-federated-training.csv): M03 topic "cued-speech-federated-training", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/cued-speech-mandarin-split-protocol.csv`](../../components/M12/cued-speech-mandarin-split-protocol.csv): M12 topic "cued-speech-mandarin-split-protocol", every candidate paper with its decision (6960 slot-filled, 44 pattern match, usual design in 3, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.
- [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/) (2023). Deep decoder, pooled training with fine-tuning, and unseen-subject and second-corpus tests are all standard; nonlinearity helps at equal span, but the block gain mixes depth with a longer EEG span.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
