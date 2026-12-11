# Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning

Heo, J.-H., Wisniewska, A., Lee, S.-H., Lee, S.-W. · arXiv preprint · 2026 · [arXiv:2607.19394](https://arxiv.org/abs/2607.19394)

## Verdict

None of the 55 earlier held-out-participant decoders (Appendix) reports word decoding on the podcast ECoG data, so the headline AUC-ROC of 0.662 on held-out subjects (0.671 on source subjects) [[1]](#ref-1) has no matched predecessor; the nearest earlier figure on the same recordings and embedding target is 0.74, with electrodes pooled across participants and no participant held out [[2]](#ref-2), and no later matched result exists today. The paper changes two components, and both are standard. Transfer by fitting only a participant-specific projection into a fixed shared space is the design of 3 of those 55 decoders (Appendix), including the same shared response model on the same podcast recordings [[3]](#ref-3) and on a heard-story decoder for a new fNIRS listener [[4]](#ref-4). The other change, one shared space per 200-ms bin, is not compared with the time-averaged version it is meant to improve (§II-B.1, Tables I–II). The ranking SRM > PCA with hyperalignment > PCA on held-out subjects holds; "stable" generalization rests on a non-significant test whose p-values imply eight subjects and on a drop comparison the paper does not test.

## Against the field, component by component

### M03 Training: held-out-subject transfer through a fixed shared space

**Usual approach:** of 55 earlier brain-signal decoders that test or transfer to a new participant (Appendix), 47 apply a pooled decoder zero-shot, 4 train or fine-tune with the new participant's labels, 1 trains only a participant-specific input layer under a frozen shared core [[5]](#ref-5), and 3 fit only an alignment from responses to a shared stimulus with the decoder frozen, as here.

**State of the art:** no held-out-participant result on this task exists; the best same-data decoder, Goldstein et al. (2022), reaches AUC 0.74 with electrodes pooled across participants and words repeated at least five times [[2]](#ref-2), against 0.662 here.

On the same recordings, Bhattacharjee et al. rotate a left-out participant into a shared space estimated from the others, using its training segments [[3]](#ref-3), exactly as §II-B.2 does. Liu and Ayaz fit per-subject SRM or generalized-CCA filters on training segments and identify which story segment a new listener heard [[4]](#ref-4); Tang and Huth transfer semantic decoders between three fMRI participants by functional alignment [[6]](#ref-6). What is new is pairing SRM transfer with an embedding decoder instead of an encoding model, the departure the authors themselves claim (§I, §V). Verdict: standard.

### M06 Processing: one shared space per time bin

**Usual approach:** the SRM studies read average each window or segment before estimating the shared space [[3]](#ref-3), [[4]](#ref-4); the authors call this conventional and note that it removes temporal information (§II-B.1).

**State of the art:** the convolutional embedding decoder of Goldstein et al. (2022) [[2]](#ref-2), kept unchanged (§II-B.3).

All three methods in Tables I and II use the ten-bin input, so the effect of binning is not measured. Ten independent SRM fits give ten unrelated rotations per subject, with nothing tying a latent dimension across bins<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to a 30-minute podcast, clinical ECoG patients | Podcast listening task of the source dataset | – | standard |
| M02 Training-only supervision | GPT-2 layer-24 contextual embeddings, PCA to 50 dimensions | Contextual language-model embeddings as targets | – | standard |
| M03 Training and adaptation | Decoder trained on source subjects; new subject fits only an SRM projection from its own training split | Zero-shot decoder on an unseen participant (47) | – | standard |
| M04 Use-time action | Perceived speech | Perceived speech | – | standard |
| M05 Sensors | ECoG high-gamma 70–200 Hz, 183-electrode benchmark list | Language-selective ECoG electrodes of the source study | – | standard |
| M06 Processing and decoding | One SRM per 200-ms bin (10 bins), CNN to embedding | One SRM on time-averaged responses | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Predicted embedding ranked against test-set word classes | Embedding retrieval or classification | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Dataset transcript with word onsets | Transcript word timings | – | standard |
| M12 Evaluation | Five sequential folds; Wilcoxon tests, p < 0.01 | Contiguous-segment cross-validation | – | standard |
| M13 Device and cost | New participant must hear the same stimulus as the source subjects | Offline research system | – | standard |

## Where the claims outrun the evidence

- "Stable generalization" (§III-B) rests on p = 0.84375 for source versus held-out. The exact p-values (0.00781, 0.54688, 0.84375) sit on the grid of a signed-rank test with eight pairs, matching the eight participants of the prior study [[3]](#ref-3), not the nine of §II-A<!--calc-->. With eight pairs and p < 0.01, only a unanimous difference is significant, so non-significance cannot show stability<!--calc-->.
- The "reduced performance drop" holds against PCA (0.084 versus 0.009 AUC, 13.2% versus 1.3% relative)<!--calc-->. Against PCA with hyperalignment the drops are 0.016 and 0.009 (2.4% and 1.3%)<!--calc-->; the authors report this baseline's own drop as not significant (p = 0.54688, §III-B), and the two drops are not tested against each other (§III-B).
- On held-out subjects SRM beats PCA with hyperalignment, 0.662 against 0.640, p = 0.00781 (§III-B): a 0.022 lead, smaller than the across-subject spread (± 0.044 and ± 0.040, Table II) but consistent across subjects<!--calc-->.
- "Without any retraining" still needs the new subject's responses to four of five folds of the same podcast, aligned word by word to the source subjects (§II-B.2, §II-C.2), roughly 24 minutes<!--calc-->. The authors limit the claim to perceived speech (§IV-B).
- The 183-electrode list (§II-A) descends from a selection by encoding significance [[3]](#ref-3); the decoding study followed here reselected electrodes in each fold from the remaining 80% of the data [[2]](#ref-2). Without reselection, absolute AUCs carry any selection advantage, shared by all three methods<!--calc-->.

## What the field needs next

- M06: one SRM on the 625-ms average and one over concatenated bins, on the same folds.
- M03: held-out AUC against minutes of alignment data, and alignment from another stimulus, as done with movies [[6]](#ref-6).
- M03 and M12: zero-shot and fine-tuned decoders on the same folds (Appendix designs).

## Questions for the authors

- How many participants enter each Wilcoxon test, and which serve as held-out subjects?
- How are held-out projections fitted for the PCA and hyperalignment baselines?
- What are the chance levels for Top-10 and Top-50, and how many word classes does each fold contain?
- Which data select the early-stopping epoch and the 0.7/0.3 loss weights?

## Appendix: literature search

M03, held-out-participant transfer by shared-space alignment. Inclusion rule: speech or language decoders from brain recordings (ECoG, sEEG, intracortical, EEG, MEG, fMRI, fNIRS) scored on a participant whose labelled data did not train the shared decoder, or that transfer a decoder to a new participant, first public before 2026-01; encoding-only studies count only when they also identify stimulus segments in the held-out participant; models with participant-specific layers trained on every test participant, reviews, theses whose experiments appear in a journal version and dataset papers are excluded; versions of one study count once. Candidates: keyword matches in the study records for held-out, cross-subject, subject-independent and alignment terms (339 unique studies) plus main-text keyword matches for SRM, hyperalignment and functional alignment (33 further records); slot-filled M03 records across the collection: 1,526 unique studies. Every candidate received a decision: 55 included prior studies, 26 merged versions, 206 excluded, 159 [concurrent] or later, 2 target records. Designs among the 55 prior studies (pattern match, unique studies): zero-shot 47; trained or fine-tuned with the new participant's labels 4; frozen shared core with a participant-specific input layer 1; alignment only from responses to a shared stimulus with the decoder frozen 3 (Liu and Ayaz 2018, Bhattacharjee et al. 2024, Tang and Huth 2025). Read in full at the deciding passages: [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5). Known-item recall: 0.8 (4 of 5 seed studies found); the miss is the same-data decoding study [[2]](#ref-2), which tests no held-out participant and is outside the population.

M06, per-bin shared space: no separate tally; the usual practice is taken from the two SRM studies read above.

## References

Numbered by first citation. BibTeX in the same order and keys: [cross-subject-semantic-decoding-with-shared-space-alignment-for-generalized-neural-representation-le.bib](cross-subject-semantic-decoding-with-shared-space-alignment-for-generalized-neural-representation-le.bib).

1. <a id="ref-1"></a>Heo, J., Wisniewska, A., Lee, S., Lee, S. “Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.19394](https://doi.org/10.48550/arXiv.2607.19394). arXiv:[2607.19394](https://arxiv.org/abs/2607.19394). Target, arXiv v1. [wiki: arxiv-2607-19394-xsubsemd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-19394-xsubsemd/article.md) [wiki: arxiv-2607.19394-xsubj](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.19394-xsubj/article.md)
2. <a id="ref-2"></a>Goldstein, A., Zada, Z., Buchnik, E., Schain, M. “Shared computational principles for language processing in humans and deep language models.” *Nature Neuroscience*, 2022, 25(3), 369-380. doi:[10.1038/s41593-022-01026-4](https://doi.org/10.1038/s41593-022-01026-4). Prior; same podcast ECoG data and decoder design. [wiki: pmc-8904253-humanlm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8904253-humanlm/article.md)
3. <a id="ref-3"></a>Bhattacharjee, A., Zada, Z., Wang, H., Aubrey, B. “Aligning brains into a shared space improves their alignment with large language models.” *Nature Computational Science*, 2025, 6(2), 169-178. doi:[10.1038/s43588-025-00900-y](https://doi.org/10.1038/s43588-025-00900-y). Prior; bioRxiv 10.1101/2024.06.04.597448 (2024-06). Deciding prior for M03. [wiki: pmc-13456310-sharedspace](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13456310-sharedspace/article.md)
4. <a id="ref-4"></a>Liu, Y., Ayaz, H. “Speech Recognition via fNIRS Based Brain Signals.” *Frontiers in Neuroscience*, 2018, 12, 695. doi:[10.3389/fnins.2018.00695](https://doi.org/10.3389/fnins.2018.00695). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-via-fnirs-based-brain-signals) [wiki: pmc-6189799-fnirsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirsspeech/article.md) [wiki: pmc-6189799-fnirs-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirs-speech/article.md) [wiki: doi-10.3389-fnins.2018.00695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2018.00695/article.md)
5. <a id="ref-5"></a>Singh, A., Thomas, T., Li, J., Hickok, G. “Transfer learning via distributed brain recordings enables reliable speech decoding.” *Nature Communications*, 2025, 16, 8749. doi:[10.1038/s41467-025-63825-0](https://doi.org/10.1038/s41467-025-63825-0). Prior; held-out-subject transfer with a frozen shared layer. [wiki: pmc-12488916-transfersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-transfersp/article.md) [wiki: pmc-12488916-distdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-distdec/article.md) [wiki: pmc-12488916-distdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-distdecode/article.md) [wiki: pmc-12488916-tlseeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12488916-tlseeg/article.md) [wiki: doi-10.1038-s41467-025-63825-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-63825-0/article.md)
6. <a id="ref-6"></a>Tang, J., Huth, A. G. “Semantic language decoding across participants and stimulus modalities.” *Current Biology*, 2025, 35(5), 1023-1032.e6. doi:[10.1016/j.cub.2025.01.024](https://doi.org/10.1016/j.cub.2025.01.024). Prior; deciding prior for M03. [wiki: pmc-11903136-crosssemdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-crosssemdec/article.md) [wiki: pmc-11903136-cub](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-cub/article.md) [wiki: pmc-pmc11903136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11903136/article.md)
7. <a id="ref-7"></a>Spalding, Z., Duraivel, S., Rahimpour, S., Wang, C. “Shared latent representations of speech production for cross-patient speech decoding.” *bioRxiv*, 2025. doi:[10.1101/2025.08.21.671516](https://doi.org/10.1101/2025.08.21.671516). Prior; ECoG cross-patient alignment. [wiki: doi-10.1101-2025.08.21.671516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.21.671516/article.md) [wiki: pmc-12393509-crosspatient-cca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12393509-crosspatient-cca/article.md)
