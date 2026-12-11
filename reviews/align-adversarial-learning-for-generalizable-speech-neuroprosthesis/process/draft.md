# ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis

Zhang, Li, Sabatini, Aoi, Mishne. arXiv preprint, 2026 (first public March 2026). [doi:10.48550/arXiv.2603.18299](https://doi.org/10.48550/arXiv.2603.18299) [arXiv:2603.18299](https://arxiv.org/abs/2603.18299)

## Verdict

On the first unseen test day of the authors' own 12-4-7 session split of the T12 data, ALIGN [[1]](#ref-1) decodes at 46.50% WER against 60.01% for the time-masked Transformer [[2]](#ref-2) and 65.93% for the GRU [[3]](#ref-3) (5 seeds, 3-gram model, no adaptation; Sec. 4.3), a new best on that split, untested since; the best published held-out-day result, 26.32-31.74% WER with pseudo-label adaptation [[2]](#ref-2), is on nearer days and not matched. The one changed component, training (M03), is ahead: none of the 5 earlier intracortical speech or handwriting text decoders trains a session-invariant encoder against a session classifier (Appendix), although adversarial cross-day alignment already stabilised monkey motor decoders [[4]](#ref-4). The strongest confound is that model selection and hyperparameters use labelled data from the target days (Sec. 4.3), so the "no phoneme labels" claim holds for the gradient, not for the pipeline. The ablation crediting the adversarial loss is measured on those target days, not unseen ones, and no other cross-session method is run.

## Against the field, component by component

### M03 Training and adaptation: adversarial session invariance on unlabelled target days

**Usual approach:** of 5 earlier intracortical speech or handwriting text decoders that handle new recording days, 3 adapt on language-model pseudo-labels from unlabelled new-day data [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2) and 2 rely on labelled data, from the new day or from earlier days with supervised updates [[3]](#ref-3), [[7]](#ref-7); none trains an encoder against a session classifier (Appendix). ALIGN adds one binary head per source session against all target sessions, behind gradient reversal at an intermediate layer (Sec. 3.2).
**State of the art:** pseudo-label adaptation (2025), 26.32-31.74% WER over the 8 T12 days after 12 training days (4 seeds) [[2]](#ref-2); ALIGN with the same adaptation, started on its first test day, stays at 29-33% WER (Sec. 4.3) on days up to 63 days after training (App. C). No [later] work reports these splits.

Both sides train on the same labelled source sessions; ALIGN also sees unlabelled target-day data. The 13.51-point drop from 60.01% is 22.5% relative and over nine times the baseline's seed spread of 1.44<!--calc-->, but mixes the adversarial loss and temporal stretching. Table 2 assigns 5.65 PER points to the adversarial loss and 1.40 to stretching<!--calc--> (4 seeds), but on the target days, whose unlabelled data enter the adversarial loss. The authors say results on those days "can also be interpreted as adaptation results" (App. C); the adversarial share of the gain on unseen days is not measured.

The adaptation result is stronger: with pseudo-label adaptation from the first test day the Transformer rises from 55.68% to above 90% WER from the second test day, while ALIGN stays at 32.23% overall (Sec. 4.3). Feghhi et al. saw no such collapse on nearer days [[2]](#ref-2), which fits the authors' own warning that pseudo-labels "can become systematically wrong" at high error rates (Sec. 1). ALIGN gives that adaptation a better start.

Verdict: ahead, by design within the population (Appendix) and by result against the authors' run of the best prior decoder, far beyond seed spread. The adversarial principle is not new to intracortical decoding: unsupervised adversarial alignment kept a fixed monkey decoder working across days [[4]](#ref-4), as the authors acknowledge (Sec. 1); new is making it work under sequence-level CTC supervision. Temporal stretching (1.5-5x, lengthening only because of CTC, App. D) follows the up-to-30% stretching of character segments used for handwriting [[5]](#ref-5): standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T12, T15 data) | Cued speech | – | standard |
| M02 Training-only supervision | Phoneme CTC | Text-derived labels | – | standard |
| M03 Training and adaptation | Adversarial session classifier on unlabelled target days; time stretching 1.5-5x | Language-model pseudo-labels, of 5 (3) | – | ahead |
| M04 Use-time action | Attempted speech | Cued attempted speech | – | standard |
| M05 Sensors | Four 64-channel arrays, 256 electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | Time-masked Transformer (T12); GRU (T15) | GRU or Transformer phoneme encoder | – | standard |
| M07 Lexicon and LM | 3-gram, 125,000 words, WFST beam search | n-gram LM, LLM rescoring | – | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None | Confirmation step | – | not applicable |
| M10 Correction | None | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark sentence labels | Cued sentence text | – | standard |
| M12 Evaluation | Session-level split into source, target, test days; 5 seeds (4 for ablations); tuning on labelled target-day PER | Held-out test sentences | – | standard |
| M13 Device and cost | Laboratory GPU training; retraining to add target days | Laboratory GPU and CPU | – | standard |

## Where the claims outrun the evidence

- The Discussion claims "no phoneme labels during alignment" (Sec. 5), yet all model selection and tuning use PER on labelled target-day data (Sec. 4.1, 4.3); deployment would need such labels or settings that transfer untested.
- Sec. 4.3 reports "approximately 9% validation PER" on 12-8-3; App. B gives 38.74% against 30.46%, 8.28 points<!--calc-->. The roughly 9 points belong to the test days (52.61% against 43.39%).
- T15 has 4 test sessions in Sec. 4 but 3 in Sec. 4.3 and Table 1, where ALIGN shows 45.40 ± 0.00 over 5 seeds; the unadapted T15 gain over the GRU has no number, and T15 has no Transformer baseline (Sec. 4.2).
- "Best performance among the evaluated methods" (App. B) leans on transitivity from Feghhi et al. for T15, and no cross-session method the paper cites [[6]](#ref-6), [[4]](#ref-4) is run on the same days.

## What the field needs next

1. M03: ALIGN against CORP-style retraining [[6]](#ref-6), Cycle-GAN input alignment [[4]](#ref-4) and rolling z-scoring [[3]](#ref-3) on the same unseen T12 and T15 days, with hyperparameters fixed on source days only.
2. M03: the adversarial and stretching ablations on unseen test days.
3. M03: a streaming variant that aligns each new day as it arrives; as built, adding a day means retraining.

## Questions for the authors

- Were the GRU and Transformer baselines retrained on each split and tuned on validation PER with the same budget as ALIGN?
- Which day-specific input layer does the GRU use on unseen test days?
- Which split gives the 29-33% and above-90% results with adaptation from the first test day?
- Does T15 have 3 or 4 test sessions, and why is the 71-day spread 0.00?
- Are test-day features normalised with statistics from those days?

## Appendix: literature search

**M03, intracortical-speech-cross-session-adaptation.** Inclusion rule: intracortical decoders of speech or handwriting to phoneme or character sequences in people with paralysis that state how the decoder copes with change across recording days, first public before 2025-09 (target 2026-03; [concurrent] 2025-09 to 2026-09); reviews, perspectives, ECoG, EEG and MEG, cursor or click decoders, voice synthesis, within-session or benchmark-split-only decoders, stability analyses and non-human studies excluded; versions merged. Counts: 1,526 slot-filled (unique studies); 37 keyword matches (unique studies) plus 60 records matched only in the main text; every record has an include or exclude decision. Population: 5 prior studies [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2). Usual design: language-model pseudo-labels on unlabelled new-day data, 3 of 5 (confirmed); labelled new-day or earlier-day data with supervised updates, 2 of 5; adversarial session classifier, 0 of 5; temporal stretching of training data, 1 of 5. Closest design outside the population: [[4]](#ref-4) (monkeys, continuous outputs). Read: [[2]](#ref-2) Sec. 4.1, 4.3; [[5]](#ref-5) Results, Extended Data Fig. 2; [[3]](#ref-3) Extended Data Fig.; [[6]](#ref-6) Abstract; [[7]](#ref-7) Discussion; [[4]](#ref-4) Abstract. No keyword match outside the slot records trains an adversarial session classifier in an intracortical text decoder. Known-item recall 1.0 (4 intracortical text decoders with a cross-day scheme cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [align-adversarial-learning-for-generalizable-speech-neuroprosthesis.bib](align-adversarial-learning-for-generalizable-speech-neuroprosthesis.bib).

1. <a id="ref-1"></a>Zhang, Z., Li, S., Sabatini, B. L., Aoi, M., Mishne, G. “ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.18299](https://doi.org/10.48550/arXiv.2603.18299). arXiv:[2603.18299](https://arxiv.org/abs/2603.18299). arXiv v1 (2026-03-18) [wiki: arxiv-2603-18299-align](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-18299-align/article.md) [wiki: arxiv-2603.18299-align](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.18299-align/article.md) [wiki: arxiv-2603.18299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.18299/article.md)
2. <a id="ref-2"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38, 103247-103272. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). arXiv v2 (2025-11-02); v1 (2025-07-03) gives the first-public numbers [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
3. <a id="ref-3"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
4. <a id="ref-4"></a>Ma, X., Rizzoglio, F., Bodkin, K. L., Perreault, E., Miller, L. E., Kennedy, A. “Using adversarial networks to extend brain computer interface decoding accuracy over time.” *eLife*, 2023, 12, e84296. doi:[10.7554/eLife.84296](https://doi.org/10.7554/eLife.84296). [wiki: pmc-10446822-adversarialbci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10446822-adversarialbci/article.md)
5. <a id="ref-5"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593, 249–254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
6. <a id="ref-6"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems*, 2023, 36, 42258-42270. doi:[10.52202/075280-1831](https://doi.org/10.52202/075280-1831). arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md)
7. <a id="ref-7"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
