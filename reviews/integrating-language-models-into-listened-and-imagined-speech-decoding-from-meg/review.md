# Integrating Language Models into Listened and Imagined Speech Decoding from MEG

Maryam Maghsoudi, Sai Samrat Kankanala, Shihab A. Shamma, Sriram Ganapathy · arXiv preprint (cs.LG), 2026 · [arXiv:2609.31997](https://arxiv.org/abs/2609.31997)

## Verdict

The decoder [[1]](#ref-1) reaches 14.17% (listened) and 7.05% (mapped imagined) top-1 on the paired listened-imagined poem MEG set (Table 1), against 1.44% and 1.26% for the only other result on it, the same group's [concurrent] decoder [[2]](#ref-2); no earlier study decodes words from this set (Appendix), and these remain the best matched figures today. That decoder sits below this paper's own shuffled-pairing control (4.12% and 3.93%), so the gain over that floor is about 10 and 3 points<!--calc-->. Both changed components are standard: the training targets (M02) combine two frozen-representation targets the field uses one at a time [[3]](#ref-3), [[4]](#ref-4), and the language model (M07) is weighted score fusion as in non-invasive typing decoders [[5]](#ref-5). The headline finding, that mapped imagined MEG wants a larger language-model weight and gains more, restates reliability weighting from audio-visual recognition [[6]](#ref-6) and is confounded: the stimuli are excerpts of A Visit from St. Nicholas (1823) [[2]](#ref-2), a text GPT-2 likely predicts from memory<!--calc-->, untested on unseen text (Sec. 4).

## Against the field, component by component

### M07 Lexicon and language model: neural-gated fusion with GPT-2

**Usual approach:** non-invasive decoders that use a language model at inference let it propose beam continuations scored by an encoding model [[7]](#ref-7) or add its probabilities to decoder logits with a grid-searched weight (5, character model) [[5]](#ref-5); intracortical inner-speech decoders use an n-gram model [[8]](#ref-8). The paper z-scores MEG and GPT-2 scores over the MEG top-k words and interpolates them with weight α (Sec. 2.3): the same fusion behind a neural candidate gate.

**State of the art:** no other language-model-assisted result exists on these data (Appendix); the nearest for imagined speech is intracortical inner speech at 14-33% word error rate on 50 words in real time (2025, prior) [[8]](#ref-8), another recording and metric, so there is no like-for-like gap.

A larger optimal weight for mapped imagined MEG (α 0.75 against 0.42 at B = 3, k = 10; Fig. 2B-C) is the rule that fusion should lean on the more reliable source, which audio-visual recognition tuned per noise level in 2010 [[6]](#ref-6).  The language model probably knows the text: the beam example "when out on" (Fig. 1) opens a line of the 1823 poem, and teacher-forced accuracy rises until α is close to 1 (optima 0.94 and 0.95, Fig. 2A), as recall of the poem would give<!--calc-->. And the gain is relative to MEG-only accuracy (Sec. 2.4): with mapped imagined accuracy about half the listened (Sec. 3), equal absolute gains already double the relative gain<!--calc-->. Verdict: standard.

### M02 Training-only supervision: speech and contextual language targets

**Usual approach:** contrastive M/EEG decoders of perceived speech align to one frozen representation, wav2vec 2.0 features [[3]](#ref-3) or pretrained word embeddings at known onsets [[4]](#ref-4); the [concurrent] decoder on these data concatenated BERT and Wav2Vec2 word targets [[2]](#ref-2). The paper trains two losses, frame-level wav2vec 2.0 (layer 6) and word-pooled GPT-2 (layer 8), weighted 0.8 to 0.2 over 15 epochs (Sec. 2.2).

**State of the art:** on these data, the paper's 14.17% and 7.05% top-1 (2026, Table 1); larger perceived-speech sets use other vocabularies.

Encoder, losses, positives and scoring all change at once against the [concurrent] decoder (Sec. 2.2-2.3), and no audio-only or language-only accuracy is reported; the one ablation is qualitative (Sec. 3). Each GPT-2 target is tied to a position and each word scores its best match over the two poems (Sec. 2.3), so the decoder in effect locates a position in a fixed 54-second text<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening; decoder trained on listened trials | Cued listening or production | – | standard |
| M02 Training-only supervision | wav2vec 2.0 frame and GPT-2 word targets | One frozen representation as target | – | standard |
| M03 Training and adaptation | Leave-one-subject-out, mapping included | Per-participant or shared model | – | standard |
| M04 Use-time action | Listen or imagine the poems (imagery mapped) | Listening or cued production | – | standard |
| M05 Sensors | MEG; spatial conv + causal TCN | Whole-head MEG or EEG | – | standard |
| M06 Processing and decoding | Contrastive scoring over poem positions | Contrastive retrieval or classification | 14.17% (this paper) vs 1.44% [[2]](#ref-2), same data | standard |
| M07 Lexicon and LM | GPT-2 fusion on MEG top-k, α swept | LM beam search or weighted fusion | – | standard |
| M08 Output | Top-1 word sequence, closed vocabulary | Text or word label | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | 13 musicians, two 27-s excerpts | Per-study heard or read language | – | standard |
| M12 Evaluation | LOSO, mean ± SEM, four controls | Held-out test with chance control | – | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory, offline | – | standard |

## Where the claims outrun the evidence

- "Substantially improves decoding accuracy" (Sec. 1): over the shuffled-pairing floor (Table 1) the margin is 10.05 points listened and 3.12 mapped imagined at top-1<!--calc-->, and 28.55 and 12.45 at top-5<!--calc-->. On its own 76-word set the earlier decoder's chance is about 1.32% [[2]](#ref-2)<!--calc-->; whether it was rerun on the new vocabulary is not stated.
- "Language priors become increasingly valuable as neural evidence becomes less reliable" (Sec. 1) rests on two conditions that also differ in imagery and a cross-participant mapping (Sec. 2.1).
- The authors limit the evaluation to two poems, a closed vocabulary, 13 trained musicians and known word boundaries (Sec. 4); the memorisation confound goes further, because it bears on the direction of the main result.
- The SmolLM replication (Sec. 4) has no numbers.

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

Topic M07, noninvasive-language-decoding-lm-prior. Inclusion rule: language, text or semantic decoding studies with a non-invasive recording (fMRI, fNIRS, MEG or scalp EEG); the design compared is the use-time language prior. Index matches: 335 unique studies (pattern match tier; slot filled 119). Before 2026-03: 235 unique studies, 61 date unresolved, 97 without source text; main-text keyword matches (upper bound, not design labels): pretrained neural language model 34, n-gram model 17, beam search 11, weighted fusion of decoder and language-model scores 1 [[5]](#ref-5), imagined, inner or covert speech together with weighted fusion 0. Read at the matching passage: [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6). Known-item recall: 1.0 (4 of 4 non-invasive language decoders in the target's reference list).

Topic M02, noninvasive-perceived-word-training-target. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG recorded while participants perceive language; production-only tasks, reviews, datasets without a decoder, sub-word units and other signals are excluded. Index matches: 503 unique studies (pattern match tier; slot filled 31). Before 2026-03 and not excluded: 131 unique studies, 88 date unresolved, 56 without source text; main-text keyword matches (upper bound, not design labels): contrastive objective 20, speech-model features 16, language-model or word embeddings 22, all three 7. Read at the matching passage: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2) ([concurrent]). Known-item recall: 1.0 (2 of 2 EEG or MEG perceived-word decoders in the target's reference list).

Standing: the paired poem MEG set was introduced by [[2]](#ref-2) (target Sec. 1); the matched figures are Table 1 of [[1]](#ref-1), which also reports the earlier decoder.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Maghsoudi, M., Kankanala, S. S., Shamma, S. A., Ganapathy, S. “Integrating Language Models into Listened and Imagined Speech Decoding from MEG.” *arXiv preprint (cs.LG)*, 2026. doi:[10.48550/arXiv.2609.31997](https://doi.org/10.48550/arXiv.2609.31997). arXiv:[2609.31997](https://arxiv.org/abs/2609.31997). Target. arXiv v1, 25 Sep 2026. [wiki: arxiv-2609-31997-meglm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-31997-meglm/article.md) [wiki: arxiv-2609.31997](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31997/article.md) [wiki: arxiv-2609.31997-lmfmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31997-lmfmeg/article.md)
2. <a id="ref-2"></a>Maghsoudi, M., Shamma, S. “Zero-Shot Imagined Speech Decoding via Imagined-to-Listened MEG Mapping.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.08075](https://doi.org/10.48550/arXiv.2605.08075). arXiv:[2605.08075](https://arxiv.org/abs/2605.08075). Concurrent; same group; source of the dataset, the mappings and the earlier decoder (target ref. 11). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-shot-imagined-speech-decoding-via-imagined-to-listened-meg-mapping) [wiki: arxiv-2605.08075](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.08075/article.md) [wiki: arxiv-2605-08075-zeromeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-08075-zeromeg/article.md) [wiki: arxiv-2605.08075-i2lmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.08075-i2lmeg/article.md)
3. <a id="ref-3"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; contrastive target of frozen speech-model features (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
4. <a id="ref-4"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; arXiv v1 Dec 2024; pretrained word-embedding target at known word onsets (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
5. <a id="ref-5"></a>Lévy, J., Zhang, M., Pinet, S., Rapin, J., Banville, H., d'Ascoli, S., et al. “Noninvasive decoding of typed sentences from human brain activity.” *Nature Neuroscience*, 2026, 29(10), 2438–2444. doi:[10.1038/s41593-026-02303-2](https://doi.org/10.1038/s41593-026-02303-2). arXiv:[2502.17480](https://arxiv.org/abs/2502.17480). Prior; preprint arXiv:2502.17480 (Feb 2025), "Brain-to-Text Decoding: A Non-invasive Approach via Typing"; weighted fusion of decoder logits and a character language model (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing) [wiki: arxiv-2502.17480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17480/article.md) [wiki: doi-10.1038-s41593-026-02303-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02303-2/article.md) [wiki: pmc-13633113-b2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-b2qwerty/article.md) [wiki: pmc-13633113-brain2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-brain2qwerty/article.md)
6. <a id="ref-6"></a>Yoshida, T., Nakadai, K. “Two-Layered Audio-Visual Integration in Voice Activity Detection and Automatic Speech Recognition for Robots.” *Proc. Interspeech 2010*, 2010, 2702–2705. doi:[10.21437/Interspeech.2010-716](https://doi.org/10.21437/Interspeech.2010-716). Prior; reliability-dependent stream weights in audio-visual recognition (M07). [wiki: isca-yoshida10-twolayer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshida10-twolayer/article.md)
7. <a id="ref-7"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26, 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; bioRxiv 29 Sep 2022; language-model beam search scored by an encoding model (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
8. <a id="ref-8"></a>Kunz, E. M., Krasa, B. A., Kamdar, F., Avansino, D., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658–4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Prior; language-model-assisted inner-speech decoding, intracortical (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
