# Cross-Modal Mutual Learning for Cued Speech Recognition

Lei Liu, Li Liu. ICASSP 2023 (arXiv preprint December 2022). [doi:10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271) · [arXiv:2212.01083](https://arxiv.org/abs/2212.01083)

## Verdict

On French cued speech (one cuer) the paper's 24.9% phoneme-level error [[1]](#ref-1) was not a new best: the comparator paper it quotes had already reported 21.0% with a CTC-trained student on its own split [[2]](#ref-2)<!--calc-->, and no later system in the Appendix reports lower; on its new Mandarin single-cuer set the 9.7% character error rate (CER) was the first result of its kind and has since fallen to 1.82% [[3]](#ref-3) [later]. The lasting contribution is the Mandarin task and corpus (M04), ahead as a first demonstration: all 9 earlier recognisers were tested on French, three also on British English (Appendix). The fusion design (M06), cross-attention that re-aligns lip and hand streams to a shared linguistic codebook, is ahead by design, used by none of the 6 earlier lip-plus-hand recognisers (Appendix), but its benefit is shown only against baselines the authors trained on the new data. The claim to beat the state of the art on French and British English does not hold (M12): Table 3 names Wang et al.'s frame-level result as the previous best and omits the same paper's lower sequence-level results.

## Against the field, component by component

### M06 Processing: aligning the lip and hand streams

**Usual approach:** Of the 6 earlier lip-plus-hand recognisers, 4 concatenate frame-level features or weight HMM streams with no alignment step [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6); one shifts the hand stream by a hand-preceding prior [[7]](#ref-7); one stacks stream-wise and joint Bi-GRUs trained with CTC [[8]](#ref-8) (Appendix).

**State of the art:** on the Mandarin single-cuer set, 1.82% CER (2025) [[3]](#ref-3), against 9.81% for this model re-run there on the same 1,000 sentences; on French, 21.0% for a concatenation system trained with CTC [[2]](#ref-2), below this paper's 24.9%<!--calc-->.

On Mandarin, self-attention alone gives 26.1% (one cuer) and 38.8% (four cuers), alignment without the codebook 14.7% and 31.6%, the full model 9.7% and 24.5% (Table 4). The codebook comes from audio-visual recognition [[9]](#ref-9), as the authors acknowledge (Sec. 2.1); using it to re-align hand and lips in time is new. Verdict: ahead by design, 0 of 6 (Appendix), with the gain repeated in both cuer settings. The benefit over the field is not shown: on corpora shared with earlier work the paper trails a concatenation system trained with CTC, 24.9% against 21.0% on French and 33.6% against 28.6% on British English [[2]](#ref-2)<!--calc-->. The Mandarin margins are against re-implemented baselines; JLF+COS+CTC degrades from 33.5% with one cuer to 68.2% with four (Table 2), while its source does better with five British cuers than one, 77.5% against 71.4% accuracy [[2]](#ref-2).

### M04 Use: Mandarin Chinese cued speech

**Usual approach:** All 9 earlier recognisers were tested on French cued speech, three also on British English [[7]](#ref-7), [[2]](#ref-2) (Appendix); the paper adds Mandarin with one cuer (1,000 sentences) and four cuers (Table 1).

**State of the art:** 1.82% CER on the single-cuer set (2025) [[3]](#ref-3); on four cuers, 14.8% CER with sentence-disjoint splits (2023) [[10]](#ref-10) [later].

The single-cuer result is reproducible: the STF-ACSR authors re-ran this model on the same set at 9.81% against 9.7% here [[3]](#ref-3), and the same group's EcoCued reached 9% and 22.2% on this split [[11]](#ref-11) [later]. Verdict: ahead as a first demonstration, 0 of 9 earlier recognisers on Mandarin (Appendix), repeated across two cuer settings and that independent re-run.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Recorded cuers | Recorded cuers | – | standard |
| M02 Training-only supervision | Sentence-level labels | Sentence-level labels | – | standard |
| M03 Training and adaptation | CTC on fused and codebook outputs | One final-layer loss | – | standard |
| M04 Use-time action | Mandarin, French, British English | French (9) | 1.82% CER [[3]](#ref-3) | ahead |
| M05 Sensors | RGB video | RGB video | – | standard |
| M06 Processing and decoding | Codebook cross-attention alignment | Concatenation, no alignment (4) | 1.82% CER [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Phoneme or character sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | Random 4:1 split; no runs; unmatched comparators | Stated split, one result | 21.0% French [[2]](#ref-2) | not reported |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Superior recognition performance to the state-of-the-art by a large margin" (Abstract) rests on Mandarin baselines the authors trained. On French and British English, Table 3 shows leads of 0.9, 1.5 and 1.1 points<!--calc--> over JLF3, Wang et al.'s frame-level distillation result; the same paper's sequence-level CTC results, 21.0%, 28.6% and 21.4%<!--calc--> [[2]](#ref-2), are all lower than this paper's 24.9%, 33.6% and 29.2%. On French, Sankar et al. report 22.9% with a shuffled split, 20.8% after correcting the transcriptions<!--calc-->, with a 95% interval of about 4 points [[8]](#ref-8), wider than any of the three leads. The comparators used an 80/10/10 split [[2]](#ref-2), the paper a random 4:1 split (Sec. 3), so no row is matched. The authors concede the gain "is small due to the small data scale" (Sec. 3.1).
- Sec. 1 claims priority for needing only "sentence-level annotations to handle asynchronous issue", yet Sankar et al. train with CTC on phonetic transcriptions and call their joint Bi-GRU "crucial to automatically learn the time lag between the hand gesture and lip movement" [[8]](#ref-8).
- Sec. 2 says the authors "experimentally demonstrate" that hand regions carry shape and position; no table reports it, and Sec. 2.1 still adds separate hand-shape and hand-position features.
- The French corpus repeats sentences, so a shuffled split shares text between training and test [[8]](#ref-8); the paper does not say how repeats were split.

## What the field needs next

- M12: re-run French and British English on the comparator's split, or ordered k-fold splits as in [[8]](#ref-8), with intervals, against the sequence-level CTC student of [[2]](#ref-2).
- M06: compare concatenation, joint recurrent layers, a hand-preceding shift [[7]](#ref-7) and codebook cross-attention with one front-end on all three languages.
- M04: a held-out-cuer test on the four-cuer Mandarin set with a sentence-disjoint split.

## Questions for the authors

- Do the four Mandarin cuers cue the same 1,000 sentences, and does the 4:1 split keep all recordings of a sentence on one side?
- Were the French and British comparator values re-run on your split or copied from Wang et al., and why are their sequence-level CTC results not listed?
- How many runs underlie Tables 2-4?
- Which experiment shows that hand regions carry position, and what input feeds the hand-position features (Sec. 2.1)?

## Appendix: literature search

**Population (both topics).** Automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables, characters or words) first public before 2022-06: 165 candidates (keyword matches in 44 unique studies, main text, plus 103 further entries naming cued speech in the main text), each given an include or exclude decision; 9 unique prior systems included, 6 of them combining lip and hand streams. Cue synthesis, perception and neuroimaging studies, segmentation without recognition and system definitions are excluded; versions count once; first public within six months of 2022-12 is concurrent. References of the target without source text, excluded from the count: Heracleous et al. 2010 and 2012 (French, marker-based concatenation), Liu et al. 2018 (French hand-position classifier), Liu et al. 2019 (earlier version of [[7]](#ref-7)), Papadimitriou and Potamianos 2021 (French and British English). Concurrent (2023-06): a Mandarin vowel recogniser and Sankar et al. 2023 on a newer French corpus. Later: [[10]](#ref-10), [[11]](#ref-11), [[3]](#ref-3) and four others; none reports a French result below 21.0% on the corpus used here. Known-item recall 1.0 (6 of 6 cited lip-plus-hand recognisers found).

**M06 / cued-speech-lip-hand-stream-fusion.** Inclusion rule: the 6 prior lip-plus-hand systems, classified by how they combine the streams: concatenation or weighted HMM streams with no alignment step; explicit re-synchronisation with a hand-preceding prior; stream-wise then joint recurrent layers trained with CTC; attention alignment of both streams to a shared learned representation. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). Usual design (confirmed): concatenation or weighted streams 4 of 6; re-synchronisation 1; stream-wise then joint recurrent layers 1; attention alignment to a shared representation 0 of 6. Closest design outside cued speech: the audio-video linguistic codebook of [[9]](#ref-9), with no temporal re-alignment. Read: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0.

**M04 / cued-speech-recognition-language.** Inclusion rule: the 9 prior systems, classified by the cued language of their test data. Counts: slot-filled 5,595 unique studies; keyword matches 44 unique studies (main text). Usual design (confirmed): French 9 of 9, also British English 3, Mandarin Chinese 0 of 9. Read: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [cross-modal-mutual-learning-for-cued-speech-recognition.bib](cross-modal-mutual-learning-for-cued-speech-recognition.bib).

1. <a id="ref-1"></a>Liu, L., Liu, L. “Cross-Modal Mutual Learning for Cued Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095271](https://doi.org/10.1109/ICASSP49357.2023.10095271). arXiv:[2212.01083](https://arxiv.org/abs/2212.01083). [wiki: arxiv-2212.01083-cmlcsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.01083-cmlcsr/article.md)
2. <a id="ref-2"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
3. <a id="ref-3"></a>Huang, G., Tsang, D. H. K., Liu, L. “Lend a Hand: Semi Training-Free Cued Speech Recognition via MLLM-Driven Hand Modeling for Barrier-free Communication.” *arXiv preprint*, 2025. arXiv:[2503.21785](https://arxiv.org/abs/2503.21785). [later] [wiki: arxiv-2503.21785](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21785/article.md)
4. <a id="ref-4"></a>Heracleous, P., Beautemps, D., Abboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
5. <a id="ref-5"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
6. <a id="ref-6"></a>Wang, J., Gu, N., Yu, M., Li, X., Fang, Q., Liu, L. “An Attention Self-Supervised Contrastive Learning Based Three-Stage Model for Hand Shape Feature Representation in Cued Speech.” *Interspeech 2021*, 2021, 626-630. doi:[10.21437/Interspeech.2021-440](https://doi.org/10.21437/Interspeech.2021-440). arXiv:[2106.14016](https://arxiv.org/abs/2106.14016). [wiki: arxiv-2106.14016](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.14016/article.md)
7. <a id="ref-7"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-Synchronization Using the Hand Preceding Model for Multi-Modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
8. <a id="ref-8"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
9. <a id="ref-9"></a>Yang, C., Fan, W., Yang, C., Wang, Y. F. “Cross-Modal Mutual Learning for Audio-Visual Speech Recognition and Manipulation.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36, 3036-3044. doi:[10.1609/aaai.v36i3.20210](https://doi.org/10.1609/aaai.v36i3.20210).
10. <a id="ref-10"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [later] [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
11. <a id="ref-11"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
