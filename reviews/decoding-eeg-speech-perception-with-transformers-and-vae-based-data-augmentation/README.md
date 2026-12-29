# Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation

Terrance Yu-Hao Chen, Yulin Chen, Pontus Soederhaell, Sadrishya Agrawal, Kateryna Shapovalenko. arXiv preprint, 2025. [arXiv:2501.04359](https://arxiv.org/abs/2501.04359)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening to an audiobook chapter | Listening datasets |  | ● Standard (Brennan and Hale data.) |
| M02 Teacher signal | Word labels and character transcripts | Text labels |  | ● Standard (Audio targets of the EMG lineage dropped.) |
| M03 Train / calibrate | VAE-generated EEG replacing 50-90% of classifier inputs; masking | Generative model transforms or represents EEG, no added samples, of 3 | 3 of 8,995 | ● Standard (No gain at either ratio (Sec. 7.3).) |
| M04 Use-time act | Perception only | Perception only |  | ● Standard (No imagined or attempted speech.) |
| M05 Sensing | 61-channel laboratory EEG | Scalp EEG or MEG |  | ● Standard (Cost not measured.) |
| M06 Decoding | EMG transducer encoder; 601-way classifier and CTC sentence decoder | Closed-set classifier, of 24 | 11 of 8,995 | ● Standard (Speech-recognition architectures on listening EEG are prior.) |
| M07 Runtime aids | Closed 601-word set; CTC beam search, no language model | Closed sets, no language model |  | ● Standard (No language model.) |
| M08 Output | Word labels; character strings | Labels or text |  | ● Standard (Character-level output.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Public data; random 8:1:1 split | Public datasets |  | ● Standard (Every sentence in both training and validation sets (v1).) |
| M12 Evaluation | Validation only; no chance, frequency baseline or brain-free control | No brain-free control, of 24 | 18 of 8,995 | ▼ Behind (5 of 24 earlier decoders run one; two conclusions rest on the gap.) |
| M13 Hardware & limits | Offline laboratory | Laboratory |  | – Not applicable (Offline.) |

</details>

## Verdict

On the Brennan listening EEG the paper's 26.82% top-10 over 601 word classes, on a validation split sharing sentences with training [[1]](#ref-1), has no matched earlier result: the nearest is word-level top-10 of 35.9% for seen and 9.7% for unseen words (148-word test vocabulary, sentence-disjoint splits) beside 25.7 ± 2.9% top-10 among 190 segments [[2]](#ref-2), and a [later] controlled re-run is near chance [[3]](#ref-3); the 26.82% also matches, within a point, always guessing the chapter's ten most frequent words, about 26.6%<!--calc-->. Both changed components are standard: an EMG-derived encoder with a closed-set classifier and a CTC sentence decoder (11 and 9 of 24 earlier studies, Appendix), and VAE-generated EEG that changed nothing at 50% or 90% replacement (Sec. 7.3). The evaluation is behind: 5 of 24 earlier perception decoders tested a brain-free or null input (Appendix) [[4]](#ref-4), while this paper gives validation values with no chance level, frequency baseline or test result. That gap undoes the agreement with "Meta's benchmark" (Sec. 7.2) and the inference that "a meaningful signal exists in the data" (Sec. 10).

## Against the field, component by component

### M06 Processing and decoding: an EMG transducer as EEG encoder

**Usual approach:** of 24 earlier decoders of perceived words, segments or sentences from scalp EEG or MEG, 11 fit a closed-set classifier and 9 a text-generating sequence decoder (Appendix). The paper runs both heads on the convolutional transformer of the EMG model of Gaddy and Klein [[5]](#ref-5), without its audio targets and vocoder (Sec. 4.1-4.2).

**State of the art:** on these data, 25.7 ± 2.9% top-10 among 190 segments, 33 listeners, three runs (2023) [[2]](#ref-2); a [later] re-run with fixed-length windows reaches R@10 7.21% against 2.58% chance among 388 candidates (2026) [[3]](#ref-3).

Krishna et al. trained end-to-end CTC and attention recognizers on EEG recorded "while the subjects were listening" [[6]](#ref-6), so a CTC decoder on listening EEG was not new (Appendix); the EMG origin changes the lineage, not the design, and no ablation tests that encoder against an EEG-native one. The authors conclude the classifier "exploited word distribution priors rather than learning EEG-specific features" (Sec. 7.2). Its 4.1% top-1 matches the share of "the" in the chapter, about 4.2%<!--calc-->. Verdict: standard.

### M03 Training data: VAE-generated EEG

**Usual approach:** the 3 earlier neural speech decoders with a generative model of EEG use it to transform or represent the signal, not to add samples (Appendix): GAN and VAE feature generators [[7]](#ref-7), [[8]](#ref-8) and a diffusion encoder [[9]](#ref-9); replacement EEG decoded from per-word latents (Sec. 4.3) is the departure.

**State of the art:** no earlier neural speech decoder adds generated samples (Appendix); a [later] listening-EEG attention decoder reports a significant gain from diffusion-generated EEG (2026) [[10]](#ref-10), for attention, not speech content.

Replacing 50% or 90% of inputs gave no gain (Sec. 7.3); the authors blame insufficient "diversity or informativeness". A classifier sitting at the frequency prior is unlikely to gain from samples drawn around per-word means, which leave the label distribution unchanged. The VAE never reached the overfitting sentence decoder (Table 3). Verdict: standard.

### M12 Evaluation: no floor, shared sentences

**Usual approach:** of the 24 earlier perception decoders, 18 test no brain-free input, 5 do, 1 is unclassified (Appendix); Jo et al. found that "many EEG-to-text models perform similarly or even better on noise" [[4]](#ref-4).

**State of the art:** on these data, top-10 beside a 5.3% random model, three runs (2023) [[2]](#ref-2).

An 8:1:1 split exists (v1, Sec. 9.1.2), yet only validation values appear, without chance level or run spread. The split was built so that "all sentences appeared in both the training and validation sets, though with data from different subjects" (v1); v2 calls the step a fix for "data leakage" (Sec. 7.2). With all 84 sentences in training, the 2.91% training WER is consistent with memorized transcripts, and 93.23% validation WER on sentences seen in training gives no evidence of signal, so Sec. 10 does not follow. Verdict: behind, though most earlier decoders also omit a brain-free input, because only a null-input or most-frequent-word baseline separates the 26.82% from the frequency prior; best read prior [[4]](#ref-4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to an audiobook chapter | Listening datasets | – | standard |
| M02 Training-only supervision | Word labels and character transcripts | Text labels | – | standard |
| M03 Training and adaptation | VAE-generated EEG replacing 50-90% of classifier inputs; masking | Generative model transforms or represents EEG, no added samples, of 3 (3) | – | standard |
| M04 Use-time action | Perception only | Perception only | – | standard |
| M05 Sensors | 61-channel laboratory EEG | Scalp EEG or MEG | – | standard |
| M06 Processing and decoding | EMG transducer encoder; 601-way classifier and CTC sentence decoder | Closed-set classifier, of 24 (11) | – | standard |
| M07 Lexicon and LM | Closed 601-word set; CTC beam search, no language model | Closed sets, no language model | – | standard |
| M08 Output | Word labels; character strings | Labels or text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Public data; random 8:1:1 split | Public datasets | – | standard |
| M12 Evaluation | Validation only; no chance, frequency baseline or brain-free control | No brain-free control, of 24 (18) | – | behind |
| M13 Device and cost | Offline laboratory | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- **"Consistent with Meta's benchmark"** (Sec. 7.2): 601 words, validation split, 10 listeners (v1, Sec. 9.1.1) against 190 segments, 33 listeners [[2]](#ref-2); the closeness reflects the frequency prior<!--calc-->. Sec. 4.2's 601 classes "consistent with Meta's formulation" face a 148-word test vocabulary there (Table 1).
- **Sec. 1** claims augmentation and transformers "improve generalization and accuracy"; Sec. 7.3 reports no gain.
- **Citation** (Sec. 2.2): "a recent ECoG-based decoder" with 94% whole-word accuracy is cited to a reference entry that lists Willett et al. as authors of the EEG inner-speech dataset of Nieto et al. [[11]](#ref-11).

## What the field needs next

- M12: report Brennan word decoders beside a most-frequent-words baseline and a brain-free input, on a test split, with seeds.
- M11: sentence-disjoint splits for sentence decoders on an 84-sentence story.

## Questions for the authors

- What do the classifier and the ten-most-frequent-words guess score on the test split?
- Does "data leakage" in v2 refer to the v1 split with every sentence in both sets?
- Which study backs the 94% figure in Sec. 2.2?

## Appendix: literature search

Window: prior = first public before 2024-07-08; [concurrent] 2024-07-08 to 2025-07-08; target first public 2025-01-08 (arXiv v1).

M06 noninvasive-perceived-word-decoder-architecture (one population, also used for M12). Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language (listening or reading), any decoder type; production-only tasks, reviews, datasets without a decoder, neurophysiology without a language decoder and acoustic or envelope reconstruction excluded; versions once.

- Counts: 7,345 slot filled studies; 503 unique studies with keyword matches, every study first public up to 2025-06 screened on title and record text, unclassified 0. Prior: 24 unique studies; [concurrent]: 10 (one, BrainECHO, without a record in the collection).
- Designs among the 24 (pattern match, unique studies): closed-set classifier 11; sequence decoder generating text 9; match/mismatch 2; contrastive retrieval 2. Usual design: closed-set classifier, 11 of 24. CTC or attention recognizer from acoustic speech recognition on listening EEG: 1 [[6]](#ref-6).
- Works the target cites: [[2]](#ref-2) included; imagined-speech, overt-speech, EMG, dataset, representation-learning and tool references excluded. Not cited: [[6]](#ref-6), [[4]](#ref-4), [[12]](#ref-12), [[13]](#ref-13).
- Read at the matching passage: [[2]](#ref-2) (Tables 1-2, Appendix A.7), [[3]](#ref-3) [later] (Table 24), [[5]](#ref-5) (Sec. 2), [[6]](#ref-6) (Abstract), [[4]](#ref-4) (Abstract), [[12]](#ref-12) (Sec. 3.3), [[13]](#ref-13) (Sec. 4.3).
- Known-item recall: 1.0 (1 of 1, the perception decoder the target cites).

M12 noninvasive-perceived-word-evaluation. Inclusion rule: same population as above; design compared: a brain-free or null input control.

- Counts: 6,960 slot filled studies; 503 unique studies with keyword matches; same 24 prior studies.
- Designs (pattern match, unique studies, classified at the passage that reports the control): brain-free or null control 5 (noise input in training and test, Gaussian-noise input twice, shuffled input, language-model-only null); none 18; unclassified 1 (no source text). Usual design: no brain-free control, 18 of 24.
- Known-item recall: as for M06.

M03 synthetic-biosignal-training-data. Inclusion rule: speech or language decoders from neural signals (scalp EEG, MEG, ECoG, sEEG, intracortical) first public before 2024-07-08 that use a generative model (VAE, GAN, diffusion) of the neural signal, to add generated samples to training or to transform or represent the signal; generators of the speech output, signal-level augmentation, non-neural signals, neurophysiology and reviews excluded; versions once.

- Counts: 1,526 slot filled studies for the training slot; 13 unique studies with keyword matches in the topic table. Whole-collection search for a generative-model term with a generation or augmentation term and a neural-signal term: 102 identifiers, each decided: 3 included, 2 target versions, 75 excluded, 22 first public in 2025 or later.
- Designs among the 3 (pattern match, unique studies): generative model turns raw EEG features into decoder input 2 [[7]](#ref-7), [[8]](#ref-8); diffusion representation learning 1 [[9]](#ref-9); generated samples added to training 0.
- Read at the matching passage: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9) (Abstracts); [[10]](#ref-10) [later] (Abstract), a 2026 auditory-attention decoder dated but not counted as prior.
- Known items: none; the target cites generative augmentation only outside neural signals (its references 14-15).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, T. Y., Chen, Y., Soederhaell, P., Agrawal, S., Shapovalenko, K. “Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation.” *arXiv*, 2025. doi:[10.48550/arXiv.2501.04359](https://doi.org/10.48550/arXiv.2501.04359). arXiv:[2501.04359](https://arxiv.org/abs/2501.04359). Target. arXiv v1 8 Jan 2025; v2 29 Dec 2025 (same reported values). [wiki: arxiv-2501-04359-augvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-04359-augvae/article.md) [wiki: arxiv-2501.04359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04359/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior. arXiv v1 25 Aug 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.24524](https://doi.org/10.48550/arXiv.2605.24524). arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). Later; controlled re-run on the Brennan EEG. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/what-are-we-actually-decoding-source-attribution-for-non-invasive-brain-to-language-retrieval) [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md) [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md)
4. <a id="ref-4"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior. arXiv v1 10 May 2024 titled "Are EEG-to-Text Models Working?". [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
5. <a id="ref-5"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *ACL-IJCNLP 2021 (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; the convolutional-transformer EMG model the target adapts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
6. <a id="ref-6"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv*, 2019. doi:[10.48550/arXiv.1908.05743](https://doi.org/10.48550/arXiv.1908.05743). arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
7. <a id="ref-7"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Improving EEG based continuous speech recognition using GAN.” *arXiv*, 2020. doi:[10.48550/arXiv.2006.01260](https://doi.org/10.48550/arXiv.2006.01260). arXiv:[2006.01260](https://arxiv.org/abs/2006.01260). Prior. [wiki: arxiv-2006.01260-eeggan](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01260-eeggan/article.md)
8. <a id="ref-8"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2006.02902](https://doi.org/10.48550/arXiv.2006.02902). arXiv:[2006.02902](https://arxiv.org/abs/2006.02902). Prior. [wiki: arxiv-2006.02902-eegvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.02902-eegvae/article.md)
9. <a id="ref-9"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
10. <a id="ref-10"></a>Rannaleet, D., Gunnarsson, V., Bernhardsson, B., Skoglund, M. A., Alickovic, E. “Addressing Limited Data in Auditory Attention Decoding with Diffusion Generative Models.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.18345](https://doi.org/10.48550/arXiv.2607.18345). arXiv:[2607.18345](https://arxiv.org/abs/2607.18345). Later; listening-EEG attention decoder with diffusion-generated training EEG. [later] [wiki: arxiv-2607.18345-dpmaad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.18345-dpmaad/article.md)
11. <a id="ref-11"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; the target's reference [17] lists this dataset under other authors. [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md)
12. <a id="ref-12"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
13. <a id="ref-13"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)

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
- [`components/M03/synthetic-biosignal-training-data.csv`](../../components/M03/synthetic-biosignal-training-data.csv): M03 topic "synthetic-biosignal-training-data", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)
- [`components/M06/noninvasive-perceived-word-decoder-architecture.csv`](../../components/M06/noninvasive-perceived-word-decoder-architecture.csv): M06 topic "noninvasive-perceived-word-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 503 pattern match, usual design in 11, 7 read in full)
- [`components/M12/noninvasive-perceived-word-evaluation.csv`](../../components/M12/noninvasive-perceived-word-evaluation.csv): M12 topic "noninvasive-perceived-word-evaluation", every candidate paper with its decision (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
