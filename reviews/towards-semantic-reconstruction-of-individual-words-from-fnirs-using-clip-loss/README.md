# Towards Semantic Reconstruction of Individual Words from fNIRS Using CLIP Loss

S. Posso-Murillo, N. Palladino, B. Pyykkonen, D.-Y. Han, L. G. Sanchez-Giraldo, J. Bae. arXiv preprint, 2026. [arXiv:2610.07120](https://arxiv.org/abs/2610.07120)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Perceived word: object image with its spoken name | Perceived or imagined words |  | ● Standard (Shared paradigm, three datasets.) |
| M02 Teacher signal | GloVe-50 or context-free T5 word embeddings as targets | Class labels or GloVe targets |  | ● Standard (T5 targets as in [@dascoli2024words].) |
| M03 Train / calibrate | Per-subject training; validation selects the configuration | Per-subject training |  | ● Standard (Selection scope not stated.) |
| M04 Use-time act | Word perception, offline | Offline decoding |  | ● Standard (As in training.) |
| M05 Sensing | Public fNIRS sets, 22 to 44 channels; HbO, 1 s window | HbO or HbO and HbR features |  | ● Standard (HbR dropped to match the Cao data.) |
| M06 Decoding | Bi-LSTM trained with a CLIP loss instead of squared error | Of 12 prior: classification into fixed classes | 7 of 8,995 | ● Standard (New to fNIRS, carried over from EEG/MEG; retrieval lead 0.01 to 0.11.) |
| M07 Runtime aids | None at use time; task vocabulary supplied | None |  | – Not applicable (Candidate list given.) |
| M08 Output | Embedding ranked against the task vocabulary | Class label |  | ● Standard (Retrieval over training words.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Presented word and its pretrained embedding | Presented stimulus |  | ● Standard (As in earlier work.) |
| M12 Evaluation | Single-trial retrieval over training words; held-out words only when averaged | Of 12 prior: closed class set | 9 of 8,995 | ● Standard (Single-trial held-out categories at chance.) |
| M13 Hardware & limits | Offline; healthy adults, 5 to 20 per dataset | Offline, healthy participants |  | ● Standard (Authors note clinical limits.) |

</details>

## Verdict

The headline, single-trial top-5 retrieval of 0.15 over the 50 Cao words against 0.10 chance [[1]](#ref-1), is the first such fNIRS result, still unmatched; on the averaged-trial matching test shared with earlier work (chance 0.50), Cao et al. report means of 0.51 within-category, 0.55 between-category and 0.52 on held-out categories [[2]](#ref-2)<!--calc-->, and the paper's 0.59 means come from its ridge baseline with T5 targets (within, between) and, at p = 0.055, from the contrastive decoder on held-out categories. The contrastive decoder's 0.55 within and between does not exceed Cao's between-category value. The changed component, the training objective (M06), is standard: the CLIP loss comes from EEG and MEG decoders [[3]](#ref-3), [[4]](#ref-4), and although none of 12 earlier fNIRS language decoders trains contrastively (Appendix), its retrieval lead over squared error ranges from 0.01 to 0.11 and is not significant on the 20-subject Zinszer data<!--calc-->. The main overreach is in evaluation (M12): every single-trial test word was also a training word, so the gain is shown where the task reduces to classification over the training vocabulary. "Most robust" rests on one split per subject, which the authors call split-sensitive (Sec. 3.3).

## Against the field, component by component

### M06 Decoding: training objective

**Usual approach:** 7 of 12 earlier fNIRS language decoders classify into fixed classes [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), and 4 of 12 regress onto a pretrained embedding with ridge or squared error, including both earlier decoders on the Cao data [[2]](#ref-2), [[10]](#ref-10) and two sentence-embedding decoders [[11]](#ref-11), [[12]](#ref-12) (Appendix). The paper puts a CLIP loss on its own earlier recurrent decoder (Sec. 2.5).

**State of the art:** none of the 12 earlier decoders reports single-trial retrieval (Appendix); this paper's 0.15 top-5 on Cao (2026, Table 1) is the only value. On EEG and MEG the same objective reaches up to 37% top-10 over 250 words (2024) [[3]](#ref-3), a different signal and vocabulary.

Both losses share trials and grid search (Sec. 2.7). On seen-word single-trial matching on Cao the contrastive decoder scores 0.59 and 0.63 within- and between-category with GloVe-50, against 0.49 for squared error, and 0.62 and 0.63 against 0.52 with T5 (Fig. 2). On averaged held-out categories it scores 0.59 against 0.57 for the paper's run of the 2025 recurrent decoder (Fig. 1). Retrieval margins are smaller: 0.15 against 0.12 top-5 on Cao (Table 1), 0.49 against 0.38 top-2 on Nathan (Table 2), and 0.28 against 0.27 on Zinszer, where only squared error is significant, at p = 0.028 (Table 3). Verdict: standard; the design existed across signals (credited in Sec. 1) and the lead is not shown beyond run spread. With 6 or 8 words, a batch holds several trials of one word, so true matches become negatives, which d'Ascoli et al. call ill-posed [[3]](#ref-3); no batch size is given.

### M12 Evaluation: test vocabulary

**Usual approach:** 9 of 12 earlier fNIRS language decoders test on a closed class set; 2 of 12, the two earlier decoders on the Cao data (one by the same group) [[2]](#ref-2), [[10]](#ref-10), hold out the scored words, and Cao et al. also hold out whole categories (Appendix). Its single-trial split is word-stratified 80/10/10 (Sec. 2.7), so every test word was trained on.

**State of the art:** for held-out categories on these data the highest reported mean is the paper's own 0.59 with averaged trials (2026, Sec. 3.1, p = 0.055), against 0.52 for Cao et al. [[2]](#ref-2); the 2025 recurrent decoders give per-subject results only [[10]](#ref-10); single trials fall to chance (Sec. 3.2).

This undoes a named conclusion: the abstract promises meaning "instead of selecting it from a fixed vocabulary". The retrieval called open-vocabulary (Sec. 2.4.2) ranks only the 50, 6 or 8 task words, all seen in training; on unseen words the contrastive gain is marginal or absent. Verdict: standard (usual practice); the wording outruns it.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Perceived word: object image with its spoken name | Perceived or imagined words | – | standard |
| M02 Training-only supervision | GloVe-50 or context-free T5 word embeddings as targets | Class labels or GloVe targets | – | standard |
| M03 Training and adaptation | Per-subject training; validation selects the configuration | Per-subject training | – | standard |
| M04 Use-time action | Word perception, offline | Offline decoding | – | standard |
| M05 Sensors | Public fNIRS sets, 22 to 44 channels; HbO, 1 s window | HbO or HbO and HbR features | – | standard |
| M06 Processing and decoding | Bi-LSTM trained with a CLIP loss instead of squared error | Of 12 prior: classification into fixed classes (7) | 0.15 top-5 over 50 words, single trial, Cao (this paper, 2026) | standard |
| M07 Lexicon and LM | None at use time; task vocabulary supplied | None | – | not applicable |
| M08 Output | Embedding ranked against the task vocabulary | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Presented word and its pretrained embedding | Presented stimulus | – | standard |
| M12 Evaluation | Single-trial retrieval over training words; held-out words only when averaged | Of 12 prior: closed class set (9) | 0.59 matching, held-out categories, averaged trials, p = 0.055, Cao (this paper, 2026) | standard |
| M13 Device and cost | Offline; healthy adults, 5 to 20 per dataset | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- "Bi-LSTM (CLIP) is the most robust decoder" (Conclusion): it is not significant on Zinszer (Table 3), and under averaging the configuration significant on both within- and between-category tests is ridge with T5 (Sec. 3.1). With one split and no seeds (Sec. 2.7), retrieval leads of 0.01 to 0.11 do not rank the losses<!--calc-->.
- "The best single-subject score on every dataset comes from a Bi-LSTM (CLIP) model" (Sec. 3.3): on Nathan ridge with T5 ties at 0.67 (Table 2).
- Fig. 1 plots Cao's between-category result as 0.52, but Cao et al. report 0.55 over 7 subjects and 0.58 over 5 (Tables 5, 10) [[2]](#ref-2); against the reported value the contrastive decoder (0.55) and ridge with GloVe-50 (0.54) do not exceed the original linear decoder on that test.
- Fig. 1 marks the held-out-category 0.59 as significant, while Sec. 3.1 gives p = 0.055, marginal by the paper's own rule (Sec. 2.4.3).

## What the field needs next

- M12: single-trial retrieval with words held out of training, on all three datasets.
- M06: repeated seeds and splits with paired tests, and masking of same-word negatives.

## Questions for the authors

- What is the contrastive batch size, and are same-word trials in a batch negatives?
- Are hyperparameters selected per subject or jointly (Sec. 2.7)?
- Which source gives the "Cao linear (reported)" values in Fig. 1?

## Appendix: literature search

Window: prior = first public before 2026-04; [concurrent] 2026-04 to 2027-04 (target first public 2026-10, arXiv v1); [later] after 2027-04. Both topics use one population: decoders of language content (words, sentences, speech segments, phonemes or semantic categories of words) from fNIRS or diffuse optical signals, alone or with EEG, under any task, including decoders the target cites; versions merged. Excluded: reviews, datasets without a decoder, group-level activation or connectivity studies, attention decoding, environmental-sound or movie-clip identification, motor or mental-arithmetic BCIs. Candidates: 45 unique studies by keyword match on fNIRS in the sensor field, every other collection record with an fNIRS sensor, 3 records from a main-text keyword scan for fNIRS or diffuse optical within 250 characters of contrastive, CLIP, InfoNCE, word embedding or GloVe, and the target's reference list; 128 records, each included or excluded, unclassified 0. Prior population: 12 unique studies, 7 in the collection (Chaudhary et al. 2017, Sereshkeh et al. 2019 [[5]](#ref-5), Liu and Ayaz 2018 [[6]](#ref-6), an overt and covert word fNIRS BCI 2018, MindGPT [[11]](#ref-11), MindSpeech [[12]](#ref-12), Hons et al. 2026 [[9]](#ref-9)) and 5 outside it from the target's reference list (Zinszer et al. [[13]](#ref-13), Cao et al. [[2]](#ref-2), Cooney et al. [[7]](#ref-7), Rybář et al. [[8]](#ref-8), Posso-Murillo et al. 2025 [[10]](#ref-10), same group). [Concurrent]: none. Keyword-scan recall sample: 3 records read at the matching passage, none an fNIRS contrastive decoder. Known-item recall 1.0 (4 of 4). Papers read: [[11]](#ref-11) and [[12]](#ref-12) at the decoder methods, [[3]](#ref-3) at the objective and results, [[4]](#ref-4) at the loss comparison, [[2]](#ref-2) at the methods and Tables 5 and 10, [[13]](#ref-13) at the decoding methods, [[10]](#ref-10) at the abstract.

- M06, fnirs-language-decoder-training-objective. Inclusion rule: the population above; design compared: classification into fixed classes, regression onto a pretrained embedding (ridge or MSE), similarity matching without a trained regressor, or contrastive alignment to embeddings. Slot-filled: 7,345 unique studies; keyword match: 45 unique studies. Prior designs (of 12, screened study by study): classification 7; regression onto an embedding 4; representational similarity matching 1; contrastive 0. State of the art: the target (single-trial top-5 retrieval, Cao); across signals [[3]](#ref-3).
- M12, fnirs-language-decoder-test-vocabulary. Inclusion rule: the population above; design compared: test items seen in training (closed class set or retrieval over training words) or held out. Slot-filled: 7,345 unique studies; keyword match: 45 unique studies. Prior designs (of 12, screened study by study): closed class set 9 (including [[13]](#ref-13), held-out participants on the same 8 words); held-out words 2 ([[2]](#ref-2), leave-two-out and leave-one-category; [[10]](#ref-10), leave-two-out); held-out trials with text generation 1 ([[12]](#ref-12)). State of the art for held-out categories: the target, averaged trials, p = 0.055.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Posso-Murillo, S., Palladino, N., Pyykkonen, B., Han, D., Sanchez-Giraldo, L. G., Bae, J. “Towards semantic reconstruction of individual words from fNIRS using CLIP loss.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.07120](https://doi.org/10.48550/arXiv.2610.07120). arXiv:[2610.07120](https://arxiv.org/abs/2610.07120). Target. arXiv v1, 5 October 2026 (paper dated 7 October 2026). [wiki: arxiv-2610-07120-fnirsclip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610-07120-fnirsclip/article.md)
2. <a id="ref-2"></a>Cao, L., Huang, D., Zhang, Y., Jiang, X., Chen, Y. “Brain decoding using fNIRS.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2021, 35, 12602-12611. doi:[10.1609/aaai.v35i14.17493](https://doi.org/10.1609/aaai.v35i14.17493). Prior; ridge regression from fNIRS to GloVe, leave-two-words-out matching; source of the Cao dataset.
3. <a id="ref-3"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; contrastive alignment of EEG/MEG to language-model word embeddings. arXiv title: "Decoding individual words from non-invasive brain recordings across 723 participants". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md)
4. <a id="ref-4"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; CLIP loss replacing regression for MEG/EEG speech perception. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
5. <a id="ref-5"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16(1), 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). Prior; online imagined yes/no classification; online 2018-11, issue 2019. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals) [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md) [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
6. <a id="ref-6"></a>Liu, Y., Ayaz, H. “Speech recognition via fNIRS based brain signals.” *Frontiers in Neuroscience*, 2018, 12, 695. doi:[10.3389/fnins.2018.00695](https://doi.org/10.3389/fnins.2018.00695). Prior; story-segment classification. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-via-fnirs-based-brain-signals) [wiki: doi-10.3389-fnins.2018.00695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2018.00695/article.md) [wiki: pmc-6189799-fnirs-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirs-speech/article.md) [wiki: pmc-6189799-fnirsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirsspeech/article.md)
7. <a id="ref-7"></a>Cooney, C., Folli, R., Coyle, D. “A bimodal deep learning architecture for EEG-fNIRS decoding of overt and imagined speech.” *IEEE Transactions on Biomedical Engineering*, 2022, 69(6), 1983-1994. doi:[10.1109/TBME.2021.3132861](https://doi.org/10.1109/TBME.2021.3132861). Prior; EEG-fNIRS word classification.
8. <a id="ref-8"></a>Rybář, M., Poli, R., Daly, I. “Decoding of semantic categories of imagined concepts of animals and tools in fNIRS.” *Journal of Neural Engineering*, 2021, 18(4), 046035. doi:[10.1088/1741-2552/abf2e5](https://doi.org/10.1088/1741-2552/abf2e5). Prior; two-category fNIRS classification.
9. <a id="ref-9"></a>Hons, M., Kober, S. E., Wriessnegger, S. C., Wood, G. “Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech.” *Frontiers in Neuroergonomics*, 2026, 7, 1696865. doi:[10.3389/fnrgo.2026.1696865](https://doi.org/10.3389/fnrgo.2026.1696865). Prior; hybrid phoneme classification. [wiki: doi-10.3389-fnrgo.2026.1696865](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2026.1696865/article.md) [wiki: pmc-12929534-fnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-fnirs/article.md) [wiki: pmc-12929534-hybrideegfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-hybrideegfnirs/article.md)
10. <a id="ref-10"></a>Posso-Murillo, S., Sanchez-Giraldo, L. G., Bae, J. “Semantic reconstruction from fNIRS using recurrent neural networks.” *2025 IEEE 22nd International Symposium on Biomedical Imaging (ISBI)*, 2025, 1-5. doi:[10.1109/ISBI60581.2025.10981123](https://doi.org/10.1109/ISBI60581.2025.10981123). Prior, same group; recurrent decoders regressing onto GloVe with squared error.
11. <a id="ref-11"></a>Zhang, S., Alam, E., Baber, J., Bianco, F., Turner, E., Chamanzar, M., et al. “MindGPT: Advancing human-AI interaction with non-invasive fNIRS-based imagined speech decoding.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2408.05361](https://doi.org/10.48550/arXiv.2408.05361). arXiv:[2408.05361](https://arxiv.org/abs/2408.05361). Prior; ridge regression from fNIRS to sentence embeddings. [wiki: arxiv-2408.05361](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.05361/article.md)
12. <a id="ref-12"></a>Zhang, S., Alam, E., Baber, J., Bianco, F., Turner, E., Chamanzar, M., et al. “MindSpeech: Continuous imagined speech decoding using high-density fNIRS and prompt tuning for advanced human-AI interaction.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2408.05362](https://doi.org/10.48550/arXiv.2408.05362). arXiv:[2408.05362](https://arxiv.org/abs/2408.05362). Prior; MSE regression to language-model embeddings, then prompt tuning. [wiki: arxiv-2408.05362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.05362/article.md)
13. <a id="ref-13"></a>Zinszer, B. D., Bayet, L., Emberson, L. L., Raizada, R. D. S., Aslin, R. N. “Decoding semantic representations from functional near-infrared spectroscopy signals.” *Neurophotonics*, 2018, 5(1), 011003. doi:[10.1117/1.NPh.5.1.011003](https://doi.org/10.1117/1.NPh.5.1.011003). Prior; source of the Zinszer dataset; representational similarity analysis.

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
- [`components/M06/fnirs-language-decoder-training-objective.csv`](../../components/M06/fnirs-language-decoder-training-objective.csv): M06 topic "fnirs-language-decoder-training-objective", every candidate paper with its decision (7345 slot-filled, 45 pattern match, usual design in 7, 5 read in full)
- [`components/M12/fnirs-language-decoder-test-vocabulary.csv`](../../components/M12/fnirs-language-decoder-test-vocabulary.csv): M12 topic "fnirs-language-decoder-test-vocabulary", every candidate paper with its decision (7345 slot-filled, 45 pattern match, usual design in 8, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
