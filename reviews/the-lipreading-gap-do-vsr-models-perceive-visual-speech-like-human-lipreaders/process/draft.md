# The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?

Jain, R., Harte, N. · Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-2498](https://doi.org/10.21437/Interspeech.2026-2498) · [arXiv:2606.07435](https://arxiv.org/abs/2606.07435)

## Verdict

The paper [[1]](#ref-1) is the first to measure word-by-word agreement between VSR models and human lipreaders on the same items (Appendix), so there is no earlier or later number to beat: on 2,189 MaFI words Auto-AVSR-Large has WER 0.65 against 0.83 for humans, yet its rank agreement with them is 0.37 against a human split-half ceiling of 0.74 (Table 6); the closest earlier same-item test, on 60 words, put a machine below humans on words (3.75% against 18.42%) and far above them on visemes [[2]](#ref-2). Only evaluation (M12) changes, and it is ahead by design: none of the six earlier same-item comparisons ranks items or sets a human ceiling (Appendix). The measurements are sound; the causal claim, "VSR systems rely primarily on language cues" (Abstract), is not: it rests on a baseline handed the first ground-truth phonemes (§4.1) and on a frequency-against-MaFI contrast (0.35 against 0.22, §4.2) between related predictors [[3]](#ref-3), with no partial correlation or interval. The model-against-human MaFI gap (0.27-0.29 against 0.83-0.88, §6) is inflated, because MaFI and the human scores come from the same guesses [[3]](#ref-3).

## Against the field, component by component

### M12 Evaluation: humans and machines on the same items

**Usual approach:** all six earlier studies that test machines and human lipreaders on the same items compare aggregate accuracy (Appendix): letters and words [[2]](#ref-2), nonsense consonants [[4]](#ref-4), and sentences, where humans decoded 44% of words against 20% for the system at near-level phoneme rates, 52.20% against 51.25% [[5]](#ref-5). The paper instead correlates human and model accuracy word by word against a split-half human ceiling.

**State of the art:** the paper's own value, 0.37 against the 0.74 ceiling (2026), is the reference, since no earlier or later study in the Appendix reports item-level agreement. The largest earlier same-item comparison, from 2018, is aggregate: professional lipreaders at 86.4% or 92.9% WER against 40.9% for the model [[6]](#ref-6). The same group had correlated MaFI with AVSR errors on 593 LRS2 words, without human responses [[7]](#ref-7).

An aggregate gap cannot show whether a model fails where people fail; the agreement score can, and its answer holds across systems: all four checkpoints lie between 0.17 and 0.37 (Table 6), at most half the ceiling<!--calc-->. Multi-level scoring is older, as the authors acknowledge (§1): a machine with no word list scored 80.27% on phonemes and 91.6% on visemes against 31.6% and 35.4% for humans on the same words [[2]](#ref-2).

Verdict: ahead by design, against six prior same-item comparisons with the three closest examined [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4); none computes item-level agreement.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Released checkpoints | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Objectives as released | Text labels | – | standard |
| M03 Training and adaptation | Released checkpoints, no adaptation | Supervised or self-supervised training | – | standard |
| M04 Use-time action | Muted videos of voiced isolated words | Produced speech | – | standard |
| M05 Sensors | Face video, 96 x 96 at 25 fps | Camera | – | standard |
| M06 Processing and decoding | Four released checkpoints of three systems | Released decoders | – | standard |
| M07 Lexicon and LM | Not stated per system; phoneme n-gram only as a control | Decoder LM | – | not reported |
| M08 Output | WER, CER, phoneme and viseme scores (22-class map) | Word transcript | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | 2,189 MaFI isolated words, two speakers, MaFI participants' guesses | Corpus test sets | – | standard |
| M12 Evaluation | Word-level human alignment with a split-half human ceiling; no intervals | Aggregate accuracy on the same items, 6 of 6 prior (6) | – | ahead |
| M13 Device and cost | Offline analysis | Offline study | – | not applicable |

## Where the claims outrun the evidence

- The "text-only" baseline receives the first K ground-truth phonemes and picks among LRS3 words with that prefix (§4.1), so its 41% at K=3 against 17% for humans (Table 5) measures how fast English words are identified from three correct phonemes. Humans with a viseme score of 0.53 (Table 3) seldom hold three correct phonemes<!--calc-->; the comparison says nothing about what VSR models use.
- "MaFI (out-of-domain vocabulary)" (§4.1): the 2-gram, which outputs only LRS3 training words, is right on 94% of MaFI words given all phonemes (Table 5), so at least 94% are in LRS3 training text<!--calc-->. The shift is in speakers, two actresses [[3]](#ref-3), and in presentation.
- Frequency against MaFI (§4.2): mean |ρ| 0.35 against 0.22 is called a 59% relative difference, with no test between two dependent correlations, although MaFI is itself predicted by word frequency [[3]](#ref-3). The authors concede the magnitudes are moderate (§4.2); "consistently better explained" (Abstract) needs a partial correlation and a bootstrap over words.
- §5.3 infers linguistic compensation for the viseme gains from the frequency result (cited as §4.1; it is §4.2), but word-error correlations say nothing about viseme accuracy, and a machine with no lexicon already outscored humans on visemes [[2]](#ref-2).
- Circularity (§6): the authors raise it and answer that MaFI measures visual properties via edit distance. But MaFI is the mean phonological distance of the same guesses [[3]](#ref-3) whose averages are the human PS and VS (§3), so ρ 0.83-0.88 largely restates one quantity; the "3× weaker" model value should be set against a held-out half of the panel<!--calc-->.
- "VSR models trained on larger datasets show greater divergence" (§7) conflicts with Table 6: HAS rises from Auto-AVSR-Small (0.30) to Large (0.37), the only pair differing in data alone (1,759 against 3,291 hours, §2.3).
- Models decode free text for one-word clips (VSP-LLM WER 1.98, Table 3) while humans typed one guess, so WER mixes insertions with recognition.

## What the field needs next

- M12: MaFI correlations on a held-out half of the panel, bootstrap intervals for HAS and the frequency contrast, and partial correlations controlling frequency, word length and vocabulary membership.
- M07: one-word decoding from the MaFI list, with and without the external language model.
- M11: item-level agreement on sentence clips read by lipreaders, as in [[6]](#ref-6).

## Questions for the authors

- How many MaFI words are absent from the LRS3 training text, and how do the results change without them?
- Which beam size and language model did each system use?
- Were the human-MaFI correlations computed on the responses that define MaFI?
- How did HAS treat repeated viewings of a word?

## Appendix: literature search

- M12, topic human-lipreader-baseline. Inclusion rule: studies that report machine lipreading and human lipreaders on the same test items with the same measure; listening tests of reconstructed speech, human-only studies, literature human values and audio-visual listening in noise excluded; versions merged. Counts (topic table): slot-filled 6,960 unique studies; pattern match 64 unique studies; 222 candidates decided, 7 included. Usual panel design: hearing-impaired or deaf participants, 40 of 62 (pattern match).
- This review, dated against 2026-06 (prior before 2025-12, [concurrent] 2025-12 to 2026-12): 6 prior same-item comparisons (isca-hilder09_avsp, isca-ma09_avcon, arxiv-1611.01599, arxiv-1611.05358, arxiv-1704.08028, arxiv-1807.05162), 0 [concurrent] besides the four versions of the target, 0 [later]. Design counts among the 6 prior (confirmed): aggregate accuracy 6; phoneme or viseme rates for both sides 2; isolated or nonsense words 2; item-level human-machine correlation 0; human split-half ceiling 0.
- Works the target cites: 33 lip-reading or AVSR works in the collection; 3 included (arxiv-1611.05358, arxiv-1704.08028, isca-hilder09_avsp); isca-potamianos01_eurospeech excluded (audio-visual listening in noise); 29 excluded with no human panel on the same items (0 keyword matches each in the main text).
- Keyword matches, main text, whole collection: 267 files mention human, professional or hearing-impaired lipreading; 6 also pair a correlation with humans and a machine: 4 versions of the target and 2 versions of one lipreading study without a machine. Alignment terms (split-half, error consistency, human alignment, Spearman-Brown) with a lipreading term: 15 files, 4 of them versions of the target; of the other 11, one VSR decoder cites error consistency as background and none compares a machine with human lipreaders item by item.
- Known-item recall: 0.8 for the topic table's search (4 of 5 seeds); 3 of 3 for the same-item comparisons the target cites.
- Papers read in full: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3), [[7]](#ref-7); state of the art at the matching passage: [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [the-lipreading-gap-do-vsr-models-perceive-visual-speech-like-human-lipreaders.bib](the-lipreading-gap-do-vsr-models-perceive-visual-speech-like-human-lipreaders.bib).

1. <a id="ref-1"></a>Jain, R., Harte, N. “The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2498](https://doi.org/10.21437/Interspeech.2026-2498). arXiv:[2606.07435](https://arxiv.org/abs/2606.07435). Target. [wiki: arxiv-2606-07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07435-lipgap/article.md) [wiki: arxiv-2606.07435](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435/article.md) [wiki: arxiv-2606.07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435-lipgap/article.md) [wiki: isca-jain26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jain26_interspeech/article.md)
2. <a id="ref-2"></a>Hilder, S., Harvey, R., Theobald, B. “Comparison of human and machine-based lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 86-89. <https://www.isca-archive.org/avsp_2009/hilder09_avsp.html> Prior, cited by the target; HMM lipreader and 19 human viewers on the same monosyllabic words at word, phoneme and viseme level (M12). [wiki: isca-hilder09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder09_avsp/article.md)
3. <a id="ref-3"></a>Krason, A., Zhang, Y., Man, H., Vigliocco, G. “Mouth and Facial Informativeness Norms for 2276 English Words.” *Behavior Research Methods*, 2024, 56(5), 4786-4801. doi:[10.3758/s13428-023-02216-z](https://doi.org/10.3758/s13428-023-02216-z). Prior, cited by the target; the MaFI norms and videos (M11, M12). [wiki: doi-10.3758-s13428-023-02216-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3758-s13428-023-02216-z/article.md) [wiki: pmc-11289175-maf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-maf/article.md) [wiki: pmc-11289175-mafi-norms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mafi-norms/article.md) [wiki: pmc-11289175-mouthnorms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11289175-mouthnorms/article.md)
4. <a id="ref-4"></a>Ma, Z., Leijon, A. “Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models.” *Interspeech 2009*, 2009, 812-815. doi:[10.21437/Interspeech.2009-60](https://doi.org/10.21437/Interspeech.2009-60). Prior; visual-only HMMs against 10 listeners on the same VCV consonants (M12). [wiki: isca-ma09_avcon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma09_avcon/article.md)
5. <a id="ref-5"></a>Fernandez-Lopez, A., Martinez, O., Sukno, F. M. “Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database.” *12th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2017)*, 2017, 208-215. doi:[10.1109/FG.2017.34](https://doi.org/10.1109/FG.2017.34). arXiv:[1704.08028](https://arxiv.org/abs/1704.08028). Prior, cited by the target; 24 human lipreaders against a visual-only system on the same sentences, word and phoneme rates (M12). [wiki: arxiv-1704.08028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08028/article.md)
6. <a id="ref-6"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2019, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; professional lipreaders against the model on the same held-out sentences (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md)
7. <a id="ref-7"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). Prior, same group, cited by the target; MaFI scores against AVSR word errors on LRS2 (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition) [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
