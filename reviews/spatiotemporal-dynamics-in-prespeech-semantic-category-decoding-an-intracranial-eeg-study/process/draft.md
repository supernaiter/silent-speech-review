# Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study

Park, Kwon, Lee, Meng, Chung. eNeuro 13(4):ENEURO.0254-25.2026, 2026. [doi:10.1523/ENEURO.0254-25.2026](https://doi.org/10.1523/ENEURO.0254-25.2026)

## Verdict

There is no shared benchmark: the headline peak accuracy of 0.682 for body-part versus non-body-part words (left dorsolateral prefrontal cortex, 50 ms) [[1]](#ref-1) sits below the nearest earlier intracranial binary result, 73.1% for abstract versus concrete words per participant [[2]](#ref-2), and no later intracranial study reports a matched number (Appendix). The output (M08) is standard: 3 of 4 earlier intracranial semantic decoders also decode while the item is in view, and animacy was already traced over time in ECoG before naming [[3]](#ref-3) (Appendix). The training unit (M03) is behind: all 4 earlier decoders hold out trials or words within each participant; this paper pools channels across 19 subjects<!--calc-->. The strongest overreach is "intention-level" representations before articulation (Discussion): the window is the first 500 ms of a word shown for 3 s, cue-evoked reading, which inflates semantic decoding [[4]](#ref-4); the interregional prediction claims (peak R2 0.71) rest on code that pairs regression samples by list position.

## Against the field, component by component

### M08 Output: semantic category in the prespeech window

**Usual approach:** decoding while the cue is present: 3 of 4 earlier intracranial semantic decoders work during picture naming [[3]](#ref-3) [[5]](#ref-5) or silent judgment of a displayed word [[2]](#ref-2); one decodes before self-initiated words in conversation [[6]](#ref-6) (Appendix). The paper's 0-500 ms window lies inside the 3 s the word stays on screen.

**State of the art:** the best earlier matched figure is 73.1% (2022) for abstract versus concrete words, per participant, leave-one-out over 80 trials [[2]](#ref-2); the paper's 0.682 is lower and is a peak over 10 windows and many areas<!--calc-->. The [concurrent] vATL study (2026) gives no matched number [[7]](#ref-7) (Appendix).

The paper compares itself only with acoustic and articulatory decoders (Introduction). Yet animacy was decoded in 50-ms ECoG windows from about 200 ms after picture onset, well before naming [[3]](#ref-3), and scalp EEG had used the first 500 ms before overt naming to classify response categories [[8]](#ref-8). The addition is coverage (686 left, 630 right electrodes) and a map of where decoding peaks, not a better decoder. The authors set 68% against 50-60% from scalp EEG and MEG studies (Discussion); the intracranial comparator is higher. Verdict: standard.

### M03 Training: pooling channels across participants

**Usual approach:** all 4 earlier intracranial semantic decoders hold out trials or words within each participant [[2]](#ref-2) [[3]](#ref-3) [[5]](#ref-5) [[6]](#ref-6) (Appendix); the paper aggregates channels per Brodmann area across subjects (Methods).

**State of the art:** per-participant leave-one-out reaches 73.1% (2022) on a binary semantic split [[2]](#ref-2); no earlier semantic decoder pools across subjects (Appendix).

The text says retained channels were "concatenated" (Fig. 4); the released code stacks every held-out trial of every selected channel as a separate sample and draws folds over these channel-trials (analysis script, lines 171-189). A word read by one subject is then seen through neighbouring channels in training and test folds, so folds are not independent, and with 30% of 34 trials per channel, about 10<!--calc-->, the sample size comes from channels, not words. Nagata et al., Rogers et al. and Pescatore et al. hold out trials or words within one participant. Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of 34 words, once each | Cued words, repeated | – | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | Channels pooled across 19 subjects per area | Per participant, held-out trials or words (4) | Per participant, 73.1% binary [[2]](#ref-2) | behind |
| M04 Use-time action | Overt reading; 0-500 ms, word on screen | Cue on screen during decoding | – | standard |
| M05 Sensors | Clinical subdural grids and strips | Clinical ECoG or sEEG | – | standard |
| M06 Processing and decoding | High-gamma windows; linear SVM; cross-temporal regression | Linear classifiers on high-gamma | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Body-part vs non-body-part | Semantic category while cue present (3) | 73.1% abstract vs concrete [[2]](#ref-2) | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Labels from the word list | Labels from the stimulus list | – | standard |
| M12 Evaluation | Fivefold CV; permutation with FDR as stated | Cross-validation with a chance test | – | standard |
| M13 Device and cost | Offline, clinical recordings | Offline analysis | – | not applicable |

## Where the claims outrun the evidence

- **Intention versus reading.** The window is the first 500 ms of a word displayed for 3 s; mean speech onset is 881 ms (Results). Semantic categories were decodable during cue presentation (up to 71.3%) but not during the mental task [[4]](#ref-4); intent is not tested.
- **Category versus concreteness.** The authors concede that body-part words were more concrete (Cohen's d 1.32, Extended Data Fig. 2-3) and that some electrodes overlap the extrastriate body area (Discussion); the number-word control (Extended Data Fig. 5-3) does not separate category from concreteness.
- **Interregional prediction (Fig. 7, Fig. 8).** In the released code, R2 is in-sample, the null fits and scores on different label shuffles, and source and target samples are paired by list position after pooling each area's channel-trials (lines 410, 576-581), so a pair need not share subject or trial. This undoes the claims that left dlPFC predicts supramarginal responses (peak R2 0.39) and right temporal pole predicts angular gyrus (0.71). The code predates revision.
- **Significance of the peaks (Fig. 4).** The text states 2,000 label-shuffle permutations; the released code draws the peak p value from simulated normal values around the peak accuracy (line 368).
- **Inconsistency (Fig. 8).** The Abstract's peak R2 of about 0.70 is 0.71 (non-body) or 0.61 (pooled) in the Results.

## What the field needs next

- **M04:** decode after the word is removed, or before self-initiated words [[6]](#ref-6).
- **M03:** per-participant decoding with words held out, before any pooling.
- **M11:** categories matched for concreteness and visual body content.

## Questions for the authors

- Does the published decoding stack channel-trials, as in the released code, or concatenate channels per word? Does accuracy survive folds that hold out whole words?
- How are regression trials paired when the two areas come from different subjects?
- What is each subject's accuracy in left dorsolateral prefrontal cortex at 50 ms?

## Appendix: literature search

**M08 intracranial-semantic-category-decoding.** Inclusion rule: decoders that output the semantic category, class or feature vector of single words or objects from human intracranial recordings (ECoG, sEEG, depth or microelectrode arrays), any task; encoding models, activation contrasts without a decoder, phonetic or word-identity classifiers, non-human recordings, reviews and datasets excluded; versions merged by title; first-public dates from the earliest version. Counts: slot-filled 3,268 unique studies (output slot, all topics); pattern match 17 unique studies on the structured records plus 543 further records on main-text keyword matches; 564 candidate records screened, each with an include or exclude decision. Prior population (before 2025-10): 4 unique studies [[3]](#ref-3) [[2]](#ref-2) [[5]](#ref-5) [[6]](#ref-6); [concurrent] 2 ([[7]](#ref-7) and one sEEG/EEG semantic-unit decoder), [later] 1. Design labels (confirmed, 4 classified, 0 unclassified): cue present 3, no cue 1. State of the art: [[2]](#ref-2), 73.1%. Known-item recall 1.0 (5 of 5). Read at the deciding passage: [[3]](#ref-3) [[2]](#ref-2) [[5]](#ref-5) [[6]](#ref-6); scalp EEG, outside this population: [[8]](#ref-8) [[4]](#ref-4).

**M03 intracranial-semantic-decoder-training-unit.** Inclusion rule: same population, counts and include or exclude decisions as the M08 topic above; design compared is whether the decoder is trained and tested within each participant with held-out trials or words, or pools samples across participants. Counts: slot-filled 3,268 and pattern match 17 unique studies, as above. Design labels (confirmed, 4 classified, 0 unclassified): within each participant 4, pooled across participants 0. Behind rule: 3 earlier works read that hold out trials or words within one participant [[2]](#ref-2) [[3]](#ref-3) [[6]](#ref-6); best comparable 73.1% [[2]](#ref-2). Recall sample: 30 random main-text keyword matches, none an intracranial semantic decoder. Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [spatiotemporal-dynamics-in-prespeech-semantic-category-decoding-an-intracranial-eeg-study.bib](spatiotemporal-dynamics-in-prespeech-semantic-category-decoding-an-intracranial-eeg-study.bib).

1. <a id="ref-1"></a>Park, Y. J., Kwon, J., Lee, G., Meng, K., Chung, C. K. “Spatiotemporal Dynamics in Prespeech Semantic Category Decoding: An Intracranial EEG Study.” *eNeuro*, 2026, 13(4), ENEURO.0254-25.2026. doi:[10.1523/ENEURO.0254-25.2026](https://doi.org/10.1523/ENEURO.0254-25.2026). Target. Prepublished 9 April 2026; received 1 July 2025, revised 18 March 2026. [wiki: doi-10.1523-eneuro.0254-25.2026](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1523-eneuro.0254-25.2026/article.md) [wiki: pmc-13116012-presem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13116012-presem/article.md) [wiki: pmc-13116012-semcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13116012-semcat/article.md)
2. <a id="ref-2"></a>Nagata, K., Kunii, N., Shimada, S., Fujitani, S., Takasago, M., Saito, N. “Spatiotemporal target selection for intracranial neural decoding of abstract and concrete semantics.” *Cerebral Cortex*, 2022, 32(24), 5544-5554. doi:[10.1093/cercor/bhac034](https://doi.org/10.1093/cercor/bhac034). Prior; published online 15 February 2022. [wiki: doi-10.1093-cercor-bhac034](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1093-cercor-bhac034/article.md) [wiki: pmc-9753048-abstract](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-abstract/article.md) [wiki: pmc-9753048-intracranial-semantic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-intracranial-semantic/article.md) [wiki: pmc-9753048-semantics](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9753048-semantics/article.md)
3. <a id="ref-3"></a>Rogers, T. T., Cox, C. R., Lu, Q., Shimotake, A., Kikuchi, T., Kunieda, T., et al. “Evidence for a deep, distributed and dynamic code for animacy in human ventral anterior temporal cortex.” *eLife*, 2021, 10, e66276. doi:[10.7554/eLife.66276](https://doi.org/10.7554/eLife.66276). Prior. [wiki: pmc-8550752-animacycode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8550752-animacycode/article.md)
4. <a id="ref-4"></a>Rybář, M., Poli, R., Daly, I. “Using data from cue presentations results in grossly overestimating semantic BCI performance.” *Scientific Reports*, 2024, 14, 28003. doi:[10.1038/s41598-024-79309-y](https://doi.org/10.1038/s41598-024-79309-y). Prior. [wiki: doi-10.1038-s41598-024-79309-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-79309-y/article.md) [wiki: pmc-11564751-cue-inflation](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-cue-inflation/article.md) [wiki: pmc-11564751-semover](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-semover/article.md)
5. <a id="ref-5"></a>Cox, C. R., Rogers, T. T., Shimotake, A., Kikuchi, T., Kunieda, T., Miyamoto, S., et al. “Representational similarity learning reveals a graded multidimensional semantic space in the human anterior temporal cortex.” *Imaging Neuroscience*, 2024, 2, imag-2-00093. doi:[10.1162/imag_a_00093](https://doi.org/10.1162/imag_a_00093). Prior. [wiki: pmc-12224414-semspace](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12224414-semspace/article.md)
6. <a id="ref-6"></a>Pescatore, C. R. C., Zhang, H., Hadjinicolaou, A. E., Paulk, A. C., Rolston, J. D., Richardson, R. M., et al. “Decoding semantics from natural speech using human intracranial EEG.” *bioRxiv*, 2025. doi:[10.1101/2025.02.10.637051](https://doi.org/10.1101/2025.02.10.637051). Prior; bioRxiv preprint posted 11 February 2025. [wiki: pmc-11844374-semieeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11844374-semieeg/article.md)
7. <a id="ref-7"></a>Frisby, S. L., Halai, A. D., Cox, C. R., Clarke, A., Shimotake, A., Kikuchi, T., et al. “All spectral frequencies of neural activity reveal semantic representation in the human anterior ventral temporal cortex.” *Imaging Neuroscience*, 2026, 4, IMAG.a.1201. doi:[10.1162/IMAG.a.1201](https://doi.org/10.1162/IMAG.a.1201). Concurrent; published 17 April 2026. [concurrent] [wiki: doi-10.1162-imag.a.1201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1162-imag.a.1201/article.md) [wiki: pmc-13094022-animacyatl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13094022-animacyatl/article.md)
8. <a id="ref-8"></a>Wilmskoetter, J., Roth, R., McDowell, K., Munsell, B., Fontenot, S., Andrews, K., et al. “Semantic Categorization of Naming Responses Based on Prearticulatory Electrical Brain Activity.” *Journal of Clinical Neurophysiology*, 2023, 40(7), 608-615. doi:[10.1097/WNP.0000000000000933](https://doi.org/10.1097/WNP.0000000000000933). Prior; published online 2 March 2022. [wiki: pmc-10628367-semcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10628367-semcat/article.md)
