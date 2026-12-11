# Integrating Language Models into Listened and Imagined Speech Decoding from MEG

Maryam Maghsoudi, Sai Samrat Kankanala, Shihab A. Shamma, Sriram Ganapathy · arXiv preprint (cs.LG), 2026 · [arXiv:2609.31997](https://arxiv.org/abs/2609.31997)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening; decoder trained on listened trials | Cued listening or production |  | ● Standard (–) |
| M02 Teacher signal | wav2vec 2.0 frame and GPT-2 word targets | One frozen representation as target |  | ● Standard (No single-target ablation.) |
| M03 Train / calibrate | Leave-one-subject-out, mapping included | Per-participant or shared model |  | ● Standard (Seeds not reported.) |
| M04 Use-time act | Listen or imagine the poems (imagery mapped) | Listening or cued production |  | ● Standard (–) |
| M05 Sensing | MEG; spatial conv + causal TCN | Whole-head MEG or EEG |  | ● Standard (Preprocessing not described.) |
| M06 Decoding | Contrastive scoring over poem positions | Contrastive retrieval or classification |  | ● Standard (Rerun baseline 1.44%; concurrent paper reports 9.1% on 76 words.) |
| M07 Runtime aids | GPT-2 fusion on MEG top-k, α swept | LM beam search or weighted fusion |  | ● Standard (Unseen-text control missing.) |
| M08 Output | Top-1 word sequence, closed vocabulary | Text or word label |  | ● Standard (Vocabulary size not stated.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (–) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (–) |
| M11 Eval reference | 13 musicians, two 27-s excerpts (dataset of 2025) | Per-study heard or read language |  | ● Standard (–) |
| M12 Evaluation | LOSO, mean ± SEM, four controls | Held-out test with chance control |  | ● Standard (Test procedure not named.) |
| M13 Hardware & limits | Laboratory MEG, offline | Laboratory, offline |  | ● Standard (–) |

</details>

## Verdict

On the paired listened-imagined poem MEG set the decoder [[1]](#ref-1) reaches 14.17% (listened) and 7.05% (mapped imagined) top-1 (Table 1); no earlier study decodes words from this set, introduced without word decoding by the same group [[2]](#ref-2) (Appendix), and the authors' rerun of the group's [concurrent] decoder gives 1.44% and 1.26%, while that paper reports 9.1% listened top-1 on its own 76-word set [[3]](#ref-3)<!--calc-->. Only the paper's own controls are matched: over its shuffled-pairing control (4.12% and 3.93%) the margin is about 10 and 3 points<!--calc-->. Both changed components are standard: acoustic plus language targets (M02) were combined before [[4]](#ref-4), and score fusion with a language model (M07) goes back to closed-vocabulary speech neuroprostheses [[5]](#ref-5). The headline finding, that mapped imagined MEG wants a larger language-model weight and gains more, restates reliability weighting from audio-visual recognition [[6]](#ref-6), and its size is open: the stimulus is A Visit from St. Nicholas (1823) [[2]](#ref-2), which GPT-2 has plausibly seen, and no unseen-text test is reported (Sec. 4).

## Against the field, component by component

### M07 Lexicon and language model: neural-gated fusion with GPT-2

**Usual approach:** speech neuroprostheses fused closed-vocabulary word probabilities with a natural-language model in a Viterbi decoder [[5]](#ref-5); non-invasive decoders let a language model propose beam continuations scored by an encoding model [[7]](#ref-7) or add its probabilities to decoder logits with a grid-searched weight of 5 on a character-level model [[8]](#ref-8). The paper z-scores each score set across the vocabulary at every position and interpolates them with weight α inside the MEG top-k set (Sec. 2.3); precedents count across signals, since among earlier non-invasive studies weighted fusion is rare (Appendix).

**State of the art:** no other language-model-assisted result exists on these data (Appendix); the nearest for imagined speech is intracortical inner speech at 14-33% word error rate on 50 words in real time (2025, prior) [[9]](#ref-9), another recording and metric.

A larger optimal weight for mapped imagined MEG (α 0.75 against 0.42 at B = 3, k = 10; Fig. 2B-C) follows the rule that fusion should lean on the more reliable source, tuned per noise level in audio-visual recognition [[6]](#ref-6). GPT-2 may partly know the text: the beam example "when out on" (Fig. 1) opens a line of the 1823 poem, and participants rehearsed reciting it [[2]](#ref-2). The paper's GPT-2-only beam search stays below listened MEG at every α (Sec. 3), which limits how much recall explains. The gain is also relative to MEG-only accuracy (Sec. 2.4): with mapped imagined accuracy about half the listened (Sec. 3), equal absolute gains already double the relative gain<!--calc-->. Verdict: standard.

### M02 Training-only supervision: speech and contextual language targets

**Usual approach:** contrastive M/EEG decoders of perceived speech align to wav2vec 2.0 features [[10]](#ref-10) or pretrained word embeddings at known onsets [[11]](#ref-11); MEG had already been aligned to acoustic and semantic features together [[4]](#ref-4), and the [concurrent] decoder concatenated BERT and Wav2Vec2 targets [[3]](#ref-3). The paper trains two losses, frame-level wav2vec 2.0 (layer 6) and word-pooled GPT-2 (layer 8), weighted 0.8 to 0.2 over 15 epochs (Sec. 2.2).

**State of the art:** on these data, the paper's 14.17% and 7.05% top-1 (2026, Table 1); the [concurrent] 9.1% uses another vocabulary and windowing.

Encoder, losses, positives and scoring all change at once (Sec. 2.2-2.3), and no audio-only or language-only accuracy is reported. Each GPT-2 target is tied to a position and each word scores its best match over the two poems (Sec. 2.3), so the decoder in effect locates a position in a fixed 54-second text<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening; decoder trained on listened trials | Cued listening or production | – | standard |
| M02 Training-only supervision | wav2vec 2.0 frame and GPT-2 word targets | One frozen representation as target | – | standard |
| M03 Training and adaptation | Leave-one-subject-out, mapping included | Per-participant or shared model | – | standard |
| M04 Use-time action | Listen or imagine the poems (imagery mapped) | Listening or cued production | – | standard |
| M05 Sensors | MEG; spatial conv + causal TCN | Whole-head MEG or EEG | – | standard |
| M06 Processing and decoding | Contrastive scoring over poem positions | Contrastive retrieval or classification | – | standard |
| M07 Lexicon and LM | GPT-2 fusion on MEG top-k, α swept | LM beam search or weighted fusion | – | standard |
| M08 Output | Top-1 word sequence, closed vocabulary | Text or word label | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | 13 musicians, two 27-s excerpts (dataset of 2025) | Per-study heard or read language | – | standard |
| M12 Evaluation | LOSO, mean ± SEM, four controls | Held-out test with chance control | – | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory, offline | – | standard |

## Where the claims outrun the evidence

- "Substantially improves decoding accuracy" (Sec. 1): the 1.44% baseline is a rerun, while the [concurrent] paper reports 9.1% top-1 and 35.1% top-5 on 76 words with 1-s windows [[3]](#ref-3); the matched margin is over the shuffled-pairing control, 10.05 and 3.12 points at top-1<!--calc-->, 28.55 and 12.45 at top-5<!--calc-->.
- "Language priors become increasingly valuable as neural evidence becomes less reliable" (Sec. 1) rests on two conditions that also differ in imagery and a cross-participant mapping (Sec. 2.1).
- The authors limit the evaluation to two poems, a closed vocabulary, 13 trained musicians and known word boundaries (Sec. 4); possible stimulus knowledge in GPT-2 bears on the size of the gain and on whether it transfers to unseen text. The SmolLM replication (Sec. 4) has no numbers.

## What the field needs next

- M07: repeat the fusion sweep on text the language model has not seen.
- M07: degrade listened MEG in steps and plot optimal α and absolute gain against MEG-only accuracy.
- M02: report audio-only, language-only and joint targets under the same folds and vocabulary.
- M06: decode raw imagined MEG with the same decoder, without the mapping; the imagined results here are mapped (Sec. 2.1).

## Questions for the authors

- What is the vocabulary size and numeric chance, and was the earlier decoder rerun on that vocabulary and the same word boundaries?
- Which data inside each fold selected α and the two hidden layers?
- How many test trials per held-out participant enter each mean, and how many training seeds were run?
- Which paired test was used, and were comparisons corrected for multiple testing?

## Appendix: literature search

Topic M07, noninvasive-language-decoding-lm-prior. Inclusion rule: language, text or semantic decoding studies with a non-invasive recording (fMRI, fNIRS, MEG or scalp EEG); the design compared is the use-time language prior. Index matches: 335 unique studies (pattern match tier; slot filled 119). Before 2026-03: 235 unique studies, 61 date unresolved, 97 without source text; main-text keyword matches (upper bound, not design labels): pretrained neural language model 34, n-gram model 17, beam search 11, weighted fusion of decoder and language-model scores 1 [[8]](#ref-8), imagined, inner or covert speech together with weighted fusion 0. Read at the matching passage: [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6). Known-item recall: 1.0 (4 of 4 non-invasive language decoders in the target's reference list).

Topic M02, noninvasive-perceived-word-training-target. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language; production-only tasks, reviews, datasets without a decoder, sub-word units and other signals are excluded. Index matches: 503 unique studies (pattern match tier; slot filled 31). Before 2026-03 and not excluded: 131 unique studies, 88 date unresolved, 56 without source text; main-text keyword matches (upper bound, not design labels): contrastive objective 20, speech-model features 16, language-model or word embeddings 22, all three 7. Read at the matching passage: [[10]](#ref-10), [[4]](#ref-4), [[11]](#ref-11), [[3]](#ref-3) ([concurrent]). Known-item recall: 1.0 (2 of 2 EEG or MEG perceived-word decoders in the target's reference list).

Standing: the paired poem MEG set was introduced by [[2]](#ref-2) (condition classification and mapping, no word decoding); the [concurrent] decoder's own figures are in Table 3 of [[3]](#ref-3); the rerun figures are Table 1 of [[1]](#ref-1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Maghsoudi, M., Kankanala, S. S., Shamma, S. A., Ganapathy, S. “Integrating Language Models into Listened and Imagined Speech Decoding from MEG.” *arXiv preprint (cs.LG)*, 2026. doi:[10.48550/arXiv.2609.31997](https://doi.org/10.48550/arXiv.2609.31997). arXiv:[2609.31997](https://arxiv.org/abs/2609.31997). Target. arXiv v1, 25 Sep 2026. [wiki: arxiv-2609-31997-meglm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-31997-meglm/article.md) [wiki: arxiv-2609.31997](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31997/article.md) [wiki: arxiv-2609.31997-lmfmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31997-lmfmeg/article.md)
2. <a id="ref-2"></a>Maghsoudi, M., Rezaeizadeh, M., Shamma, S. “A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses.” *2025 59th Asilomar Conference on Signals, Systems, and Computers*, 2025, 1582–1586. doi:[10.1109/IEEECONF67917.2025.11443775](https://doi.org/10.1109/IEEECONF67917.2025.11443775). arXiv:[2512.03458](https://arxiv.org/abs/2512.03458). Prior; same group; introduced the paired imagined/listened MEG dataset, no word decoding (target ref. 5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses) [wiki: arxiv-2512.03458](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.03458/article.md) [wiki: arxiv-2512.03458-imaud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.03458-imaud/article.md)
3. <a id="ref-3"></a>Maghsoudi, M., Shamma, S. “Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.08075](https://doi.org/10.48550/arXiv.2605.08075). arXiv:[2605.08075](https://arxiv.org/abs/2605.08075). Concurrent; same group; source of the dataset, the mappings and the earlier decoder (target ref. 11). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping) [wiki: arxiv-2605.08075](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.08075/article.md) [wiki: arxiv-2605-08075-zeromeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-08075-zeromeg/article.md) [wiki: arxiv-2605.08075-i2lmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.08075-i2lmeg/article.md)
4. <a id="ref-4"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2406.01512](https://doi.org/10.48550/arXiv.2406.01512). arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; MEG aligned to acoustic and semantic speech features (M02). [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
5. <a id="ref-5"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for decoding speech in a paralyzed person with anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217–227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; closed-vocabulary word classifier fused with a natural-language model (M07; target ref. 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
6. <a id="ref-6"></a>Yoshida, T., Nakadai, K. “Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition for Robots.” *Proc. Interspeech 2010*, 2010, 2702–2705. doi:[10.21437/Interspeech.2010-716](https://doi.org/10.21437/Interspeech.2010-716). Prior; reliability-dependent stream weights in audio-visual recognition (M07). [wiki: isca-yoshida10-twolayer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshida10-twolayer/article.md)
7. <a id="ref-7"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26, 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; bioRxiv 29 Sep 2022; language-model beam search scored by an encoding model (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
8. <a id="ref-8"></a>Lévy, J., Zhang, M., Pinet, S., Rapin, J., Banville, H., d'Ascoli, S., et al. “Noninvasive decoding of typed sentences from human brain activity.” *Nature Neuroscience*, 2026, 29(10), 2438–2444. doi:[10.1038/s41593-026-02303-2](https://doi.org/10.1038/s41593-026-02303-2). arXiv:[2502.17480](https://arxiv.org/abs/2502.17480). Prior; preprint arXiv:2502.17480 (Feb 2025), "Brain-to-Text Decoding: A Non-invasive Approach via Typing"; weighted fusion of decoder logits and a character language model (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing) [wiki: arxiv-2502.17480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17480/article.md) [wiki: doi-10.1038-s41593-026-02303-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02303-2/article.md) [wiki: pmc-13633113-b2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-b2qwerty/article.md) [wiki: pmc-13633113-brain2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-brain2qwerty/article.md)
9. <a id="ref-9"></a>Kunz, E. M., Krasa, B. A., Kamdar, F., Avansino, D., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658–4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Prior; language-model-assisted inner-speech decoding, intracortical (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
10. <a id="ref-10"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; contrastive target of frozen speech-model features (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
11. <a id="ref-11"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; arXiv v1 Dec 2024; pretrained word-embedding target at known word onsets (M02). Preprint title "Decoding individual words from non-invasive brain recordings across 723 participants". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)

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
- [`components/M02/noninvasive-perceived-word-training-target.csv`](../../components/M02/noninvasive-perceived-word-training-target.csv): M02 topic "noninvasive-perceived-word-training-target", every candidate paper with its decision (31 slot-filled, 503 pattern match, usual design in 11, 4 read in full)
- [`components/M07/noninvasive-language-decoding-lm-prior.csv`](../../components/M07/noninvasive-language-decoding-lm-prior.csv): M07 topic "noninvasive-language-decoding-lm-prior", every candidate paper with its decision (119 slot-filled, 335 pattern match, usual design in 112, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
