# Unlocking Non-Invasive Brain-to-Text

Jayalath D, Landau G, Parker Jones O. arXiv preprint, 2025. [arXiv:2505.13446](https://arxiv.org/abs/2505.13446)

## Verdict

On the one matched comparison (listening MEG, Gwilliams data, NeuGPT splits) the paper's [[1]](#ref-1) BLEU-1 of .18 and CER of .71 beat the best earlier values (.13, NeuGPT; CER .77, NeuSpeech), while its BERTScore (.79–.80) stays below theirs (.83–.84) [[2]](#ref-2); today the same group reports 65.6% WER with one observation per word on a narrower 92-word clinical benchmark [[3]](#ref-3) [later]. Dataset pooling (M03) is ahead: earlier cross-scanner pooling lost 5–7 BLEU-1 points or gained 1.2 top-10 points (Appendix)<!--calc-->, while selective pooling here multiplies word accuracy on two weak datasets by 2.1–2.3. The language-model stage (M07) is standard: a language-model beam search over word-aligned listening MEG appeared in 2023 [[4]](#ref-4), and in Table 3 rescoring and in-filling raise BLEU-1 by .06 on real MEG but by .08 on noise input<!--calc-->. The headline +.18 BLEU-1 is over random word selection; over the same pipeline fed noise it is .10<!--calc-->. The decoder jointly encodes overlapping word windows, which a brain-free synthetic signal can exploit (22.0% against 22.3%) [[3]](#ref-3); the noise control does not state whether that overlap is kept.

## Against the field, component by component

### M03 Training: selective pooling across datasets and scanners

**Usual approach:** 18 of 26 earlier perception decoders from scalp EEG or MEG train each model on one dataset; 2 pool corpora from one recording setup, 1 pools only for self-supervised pre-training, and 2 pool recordings from different scanners (Appendix). The paper pools three MEG scanners with EEG, adding sources by standalone accuracy.

**State of the art:** Before the paper (2024), joint training on two MEG datasets cost NeuSpeech 5–7 BLEU-1 points [[5]](#ref-5), and harmonised pooling raised segment matching on Gwilliams from 69.8% to 71.0% top-10 [[6]](#ref-6). [later] In 2026, pre-training on pooled MEG reaches 47–57% balanced top-10 among 50 words with 13% of the labels, against 20% random [[7]](#ref-7).

A 2.1–2.3-fold gain (Fig. 3; five seeds; Gwilliams MEG and Broderick EEG as targets) dwarfs those effects<!--calc-->, and source quality predicts the gain (r = .95, p = .048, Sec. 4.2), while the harmonisation layer does not matter (.119 to .127 top-10, Table 4). Verdict: ahead, as the first demonstration that supervised pooling multiplies word accuracy on a weaker dataset (Appendix). The authors concede they "have not shown the ability to improve overall performance across all datasets" (App. J).

### M07 Language model: rescoring and in-filling

**Usual approach:** Of 26 earlier perception decoders, 16 use no language model, 8 generate text with a pretrained language model as decoder, and 2 score brain evidence with a separate language model at inference, on listening EEG [[8]](#ref-8) and listening MEG [[4]](#ref-4) (Appendix). The paper rescores word-class probabilities with a 1B-parameter language model and fills out-of-vocabulary words from it.

**State of the art:** [later] In 2026, decoding words independently, the same group reaches 65.6% WER with one observation per word and 36.6% with five (100 clinical sentences, 92 words, word positions known), against 73.8% for the language model alone [[3]](#ref-3); with jointly decoded words, as here, rescoring was "close to or worse than the LM-only baseline" (Sec. 3.4).

The deciding prior, uncited by the paper, has listening MEG, word alignment, a language-model beam and a language-model-only null (BERTScore 0.816 against 0.812) [[4]](#ref-4). From greedy to beam with fill, BLEU-1 rises from .19 to .25 on real MEG and from .07 to .15 on noise (Table 3): the language model adds fluency, not brain information<!--calc-->. Verdict: standard.

### M12 Evaluation: no-brain controls

**Usual approach:** 5 of 26 earlier perception decoders ran a no-brain control (Appendix), among them noise inputs in NeuSpeech, MAD and Jo et al. [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10). The paper adds random word selection.

**State of the art:** [later] In 2026, for the joint-window decoder this paper extends [[11]](#ref-11) [concurrent], a brain-free synthetic signal with the same window overlap gives 22.0% balanced accuracy against 22.3% for real MEG [[3]](#ref-3).

Noise of "the same mean and standard deviation as true samples" (Table 3), if drawn per window, removes the overlap and cannot rule out that shortcut<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks and stories | Listening or reading | – | standard |
| M02 Training-only supervision | Contrastive alignment of word windows to T5 word embeddings | d'Ascoli lineage | – | standard |
| M03 Training and adaptation | Selective pooling of MEG and EEG datasets | One dataset per model (of 26) (18) | 47-57% top-10 among 50 words with 13% of labels, 2026 [[7]](#ref-7) | ahead |
| M04 Use-time action | Perception only | Perception | – | standard |
| M05 Sensors | MEG (three scanners) and EEG | MEG or EEG | – | standard |
| M06 Processing and decoding | Joint transformer over overlapping word-onset windows | d'Ascoli lineage | – | standard |
| M07 Lexicon and LM | Language-model rescoring and in-filling | No language model | 65.6% WER, one observation, 92 words, 2026 [[3]](#ref-3) | standard |
| M08 Output | Word sequence of known length at known onsets | Text or class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus transcripts with word onsets | Transcripts | – | standard |
| M12 Evaluation | Five seeds; random-selection and noise-input controls | No no-brain control (of 26) (20) | 22.0% vs 22.3% no-brain control, 2026 [[3]](#ref-3) | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "The first non-invasive B2T result that significantly exceeds these critical baselines" (Abstract) holds only for all metrics together: an earlier MEG decoder beat a language-model-only null on BERTScore [[4]](#ref-4).
- "Current evaluations lack noise baselines" (Sec. 2): NeuSpeech and MAD report Gaussian-noise inputs [[5]](#ref-5), [[9]](#ref-9).
- Pooling "for the first time" (Sec. 4.2): the cited harmonisation study gained 1.2 points in segment matching (Appendix) [[6]](#ref-6).
- Table 1 "Ours (best)" takes each metric from a different configuration (WER .88 from greedy, CER .68 from beam with fill), beside fMRI and reading-EEG results under other protocols (Sec. 4.1).

## What the field needs next

- M12: an overlap-preserving synthetic control and independent-window decoding through the full pipeline [[3]](#ref-3).
- M07: language-model-only and noise-input rows in every sequence table, including Table 2.
- M03: sources ranked on validation data only, with the effect on the sources reported.

## Questions for the authors

- Is the noise one continuous signal cut at the real word onsets, or drawn per window?
- Which partition ranks datasets by standalone quality in Fig. 3?

## Appendix: literature search

- M03 noninvasive-cross-dataset-pooled-training. Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during language perception (listening or reading); production-only tasks, reviews, datasets without a decoder, neurophysiology, acoustic or envelope reconstruction, attention decoding, sub-word units or speech detection only, captioning, spellers and other signals excluded; versions merged; works the target cites that are absent from the collection added. Prior = first public before 2024-11; [concurrent] 2024-11 to 2025-11; [later] after. Design compared: training pool. Slot-filled 1,526 unique studies; keyword matches 20 unique studies, screened with the shared perception population. Decisions: include 26, [concurrent] 8, target 1, excluded 15, [later] 5. Among the 26 prior: one dataset 18; two corpora from one recording setup 2; recordings from different scanners 2 (NeuSpeech, −5 to −7 BLEU-1 points; Ridge and Parker Jones, 69.8% to 71.0% top-10); self-supervised cross-dataset pre-training only 1; unclassified 3. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7). Known-item recall 1.0.
- M12 noninvasive-perceived-word-evaluation. Inclusion rule: the same population and window as M03. Keyword matches 503 unique studies. Decisions by study: include 26, [concurrent] 8, target 1, merged 11, excluded 540, [later] 111; each of the 46 references of the target decided (8 included, 1 [concurrent], 37 excluded). Among the 26 prior: no-brain control 5, none 20, unclassified 1. Language model at inference (M07): none 16, pretrained language model as text generator 8, separate language model scoring brain evidence 2. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[9]](#ref-9), [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 1.0 (7 of 7 perception decoders the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [unlocking-non-invasive-brain-to-text.bib](unlocking-non-invasive-brain-to-text.bib).

1. <a id="ref-1"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Target; v1 (2025-05-19), the only version. [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
2. <a id="ref-2"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Prior; Gwilliams comparison quoted by the target. [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
3. <a id="ref-3"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Later; same group; timing-shortcut control and independent-window decoding. [later] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md) [wiki: arxiv-2609-40359-timingshort](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-timingshort/article.md) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)
4. <a id="ref-4"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior; language-model beam search over listening MEG with a language-model-only null; not cited by the target. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
5. <a id="ref-5"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior; Gaussian-noise control and joint training across two MEG datasets. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
6. <a id="ref-6"></a>Ridge, J., Parker Jones, O. “Resolving Domain Shift For Representations Of Speech In Non-Invasive Brain Recordings.” *arXiv preprint*, 2024. arXiv:[2410.19986](https://arxiv.org/abs/2410.19986). Prior; same group as the target; cited by the target as [17].
7. <a id="ref-7"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *arXiv preprint*, 2026. arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Later; same group; pre-training on pooled MEG for word decoding. [later] [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
8. <a id="ref-8"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). Prior; CTC recognition from listening EEG with an external language model. [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
9. <a id="ref-9"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior; Gaussian-noise bounds. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
10. <a id="ref-10"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior (arXiv 2024-05; cited by the target as an IJCAI 2024 workshop paper); noise-input controls for EEG-to-text. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
11. <a id="ref-11"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Concurrent; joint-window word decoder the target builds on; arXiv v1 2024-12 as "Decoding individual words from non-invasive brain recordings across 723 participants". [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
