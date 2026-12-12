# How Many Bytes Can You Take Out Of Brain-To-Text Decoding?

Antonello RJ, Sarma N, Tang J, Song J, Huth AG. arXiv preprint, 2024. [arXiv:2405.14055](https://arxiv.org/abs/2405.14055)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive story listening | Perceived speech |  | ● Standard (LeBel et al. recordings.) |
| M02 Teacher signal | Transcripts only | None |  | ● Standard (–) |
| M03 Train / calibrate | Per subject, about 20 h | Per-subject training |  | ● Standard (Members drop one story each.) |
| M04 Use-time act | Passive listening | Passive listening |  | ● Standard (First test repeat.) |
| M05 Sensing | 3T BOLD, 2.6 mm | fMRI BOLD |  | ● Standard (–) |
| M06 Decoding | 50 leave-one-out encoding models, consensus search; Llama-2 features | One fitted brain model | 3 of 3 | ▲ Ahead (Ensemble +3.6 SD, matched language model and labels.) |
| M07 Runtime aids | Fine-tuned GPT-1 | Pretrained neural language model |  | ● Standard (Same in every arm.) |
| M08 Output | Word sequences | Word sequences |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Story transcript | Stimulus transcript |  | ● Standard (–) |
| M12 Evaluation | BERTScore z, unensembled null; LogRank bits | Brain-free language-model null | 1 of 1 | ● Standard (Null not ensembled.) |
| M13 Hardware & limits | About 500 A100-hours per scan | Not counted |  | ● Standard (Cost stated; authors' caveat.) |

</details>

## Verdict

When it appeared, the decoder [[1]](#ref-1) set a new best on the Tang et al. story-level measure for its three listeners: BERTScore 23.0 standard deviations above a brain-free null on average (21.4, 21.4, 26.1), against 16.0 (14.6, 14.6, 18.7) for the Tang et al. decoder [[2]](#ref-2) re-run on the same story (Table 1); no later decoder reports a matched value, and the [concurrent] MapGuide gains about 31% over its own re-run of Tang et al. where this paper gains 44% [[3]](#ref-3)<!--calc-->. The decoding component (M06) is ahead: none of the earlier fMRI language decoders with text combines several fitted decoders (Appendix), and the minimum-Bayes-risk ensemble alone adds 3.6 standard deviations with the same language model, data and labels<!--calc-->. The swap from GPT-1 to Llama-2 encoding features is standard and confounded with longer context and extra test-data detrending (Sec. 2.3.2). Evaluation (M12) is standard and holds the main gap: the brain-free null is not passed through the ensemble and the paper's bit measure is not applied to it (Sec. 2.2, Fig. 2c), so the brain share of the ensemble gain is untested. The 2.7-bit headroom uses a different encoding model than the headline decoder (Fig. 3).

## Against the field, component by component

### M06 Decoding: ensemble of leave-one-out encoding models with consensus search

**Usual approach:** None of the 3 earlier fMRI language decoders with available text combines several fitted decoders (Appendix); Tang et al. score beam candidates with one encoding model, beam width 200 [[2]](#ref-2). The paper decodes with up to 50 leave-one-out encoding models and picks the sequence closest to all outputs by BERTScore (Sec. 2.3.1).

**State of the art:** Other decoders of these recordings use other normalisations or metrics. MapGuide (2024) reaches 13.81, 12.36 and 16.57 where its re-run of Tang et al. gives 9.53, 7.79 and 15.21, against 14.6, 14.6 and 18.7 in this paper's re-run [[3]](#ref-3), so absolute values do not transfer; BrainLLM (2025 version) reports METEOR 0.2180 for S3 [[4]](#ref-4), a metric this paper lacks.

Intracranial decoders had averaged closed-set classifiers before [[5]](#ref-5), [[6]](#ref-6), none combining open-vocabulary sentence outputs; the [concurrent] LISA passes the sentences of 10 decoders through a language model [[7]](#ref-7). The other 15 studies that mention minimum Bayes risk use it as a training criterion or a synthesis method name (Appendix). The comparison is label-matched: one GPT-1 language model proposes words in every arm (Sec. 2.3.2). With GPT-1 features the 20-member ensemble moves the average from 16.0 to 19.6, and every subject gains (+3.0, +3.2, +4.8)<!--calc-->. Non-monotone steps inside Table 1 (S01 22.1 to 21.4 from 20 to 50 members) put the visible spread near 0.5 to 0.7, far below that gain<!--calc-->. Llama-2 features alone add 1.5 (16.0 to 17.5)<!--calc-->, which the authors present as following earlier encoding-model scaling results (Sec. 4). The authors themselves call the cost, about 500 A100-hours per 15-minute scan, impractical outside research (Sec. 3.1). Verdict: ahead, carried by the ensemble.

### M12 Evaluation: unensembled null and borrowed headroom

**Usual approach:** The one earlier decoder of these recordings scores against 200 brain-free language-model sequences and identifies time points by percentile rank (0.85-0.91) [[2]](#ref-2). The paper keeps the null and adds LogRank, the log2 rank of the true stimulus's encoding likelihood among more than 140,000 distractors (Sec. 2.2, 3.1).

**State of the art:** The brain-free language-model null of Tang et al. (2023) [[2]](#ref-2) remains the reference for these recordings; LogRank has no comparator.

Tang et al. built the null to be "as similar as possible to the actual decoder without using any brain data" [[2]](#ref-2); the consensus step breaks that match, since the null is single brain-free generations (Sec. 2.2). How much of the ensemble gain is brain information, and so what the attribution to MBR over scaling (Sec. 3.1) means, is untested. LogRank, introduced because BERTScore values are "somewhat arbitrary" (Sec. 2.2), is computed only for the encoding models, 11.1 against 13.9 bits per TR for S3 (Sec. 3.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive story listening | Perceived speech | – | standard |
| M02 Training-only supervision | Transcripts only | None | – | standard |
| M03 Training and adaptation | Per subject, about 20 h | Per-subject training | – | standard |
| M04 Use-time action | Passive listening | Passive listening | – | standard |
| M05 Sensors | 3T BOLD, 2.6 mm | fMRI BOLD | – | standard |
| M06 Processing and decoding | 50 leave-one-out encoding models, consensus search; Llama-2 features | One fitted brain model (3) | – | ahead |
| M07 Lexicon and LM | Fine-tuned GPT-1 | Pretrained neural language model | – | standard |
| M08 Output | Word sequences | Word sequences | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Story transcript | Stimulus transcript | – | standard |
| M12 Evaluation | BERTScore z, unensembled null; LogRank bits | Brain-free language-model null (1) | – | standard |
| M13 Device and cost | About 500 A100-hours per scan | Not counted | – | standard |

## Where the claims outrun the evidence

- Sec. 3.1 gives the 20-member gain as 2.1 standard deviations for GPT-1 and 5.3 for Llama-2. Table 1 gives 16.0 to 19.6, a gain of 3.6; 2.1 equals 19.6 minus the Llama-2 value 17.5, which suggests the wrong baseline was subtracted, and the "second-order effect" shrinks from 3.2 to 1.7<!--calc-->.
- The Llama-2 arm also uses longer context windows and onset functions regressed out of the test fMRI data (Sec. 2.3.2), with windows "selected based on coordinate descent" on unstated data; its 1.5-point gain is not scale alone<!--calc-->.
- The 2.7 bits "over the current state-of-the-art encoding model" (Fig. 3b) use a Llama-3 model with 8 billion parameters, not the 13-billion Llama-2 of Table 1 (Sec. 2.3.2), and omit S1 (Fig. 3). The authors call these lower bounds (Sec. 2.5).

## What the field needs next

- M12: score a minimum-Bayes-risk consensus of brain-free generations against the same null, and report LogRank for the ensemble output.
- M06: compare the ensemble with a larger beam at equal compute; separate context length from model size.
- M12: decode the two other test stories and repeat decoding runs, so that a 1.7-point interaction can be judged against its spread<!--calc-->.

## Questions for the authors

- On which data were the context windows chosen: training stories, a calibration story or the test story?
- Is the 2.1 in Sec. 3.1 a difference from the Llama-2 model rather than the GPT-1 model?

## Appendix: literature search

**M06, fmri-language-decoder-ensembling.** Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined words, sentences or stories) whose output is multi-word language, labelled by whether the test-time output combines several independently fitted decoders or comes from one; image- or video-evoked caption decoders and non-fMRI decoders are excluded, ensembles in other recording types are counterexamples. Window: prior before 2023-11; [concurrent] 2023-11 to 2024-11. Counts: 7345 unique studies slot filled for M06; 47 unique studies match the fMRI language-decoding pattern. Population: 6 prior unique studies (Wehbe et al. 2014, Pereira et al. 2018, Sun et al. 2019, Brain2Word 2020, Tang et al. 2022, UniCoRN 2023), 6 [concurrent], 5 [later]. Design: one fitted decoder 3 of 3 prior studies with text, ensemble 0 of 3; the 3 prior studies outside the collection are described below as one fitted model each, so ensemble 0 of 6. Keyword matches for minimum Bayes risk over the whole collection: 16 studies, 15 besides the target, none combining decoder outputs (training criterion or synthesis method name). Read: [[2]](#ref-2) (prior), [[6]](#ref-6) (prior, ECoG counterexample), [[3]](#ref-3) and [[4]](#ref-4) (state of the art, [concurrent]), [[5]](#ref-5) and [[7]](#ref-7) (counterexamples, prior and [concurrent]). The three prior studies outside the collection are a ridge decoder with sentence retrieval (Pereira et al.), sentence-representation regression (Sun et al.) and one fMRI encoder feeding a language model (UniCoRN), each described as one fitted model. Recall sample: 26 studies with fMRI and an ensemble keyword within 30 words, none an fMRI decoder of language stimuli. Known-item recall 0.67 (2 of 3 fMRI language decoders in the collection; Wehbe et al. 2014 entered through the topic table).

**M12, fmri-language-decoder-brain-free-control.** Inclusion rule: the topic table's population at the target's first public date (prior before 2023-11), labelled by the reference the scores are compared against. Counts: 6960 unique studies slot filled for M12; 47 unique studies match the fMRI language-decoding pattern. Prior decoders of the same recordings: 1, with a brain-free language-model null and percentile-rank identification [[2]](#ref-2). Read: [[2]](#ref-2) (prior). Known-item recall 1.0 (2 of 2 fMRI language decoders cited by the target and in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Antonello, R. J., Sarma, N., Tang, J., Song, J., Huth, A. G. “How Many Bytes Can You Take Out Of Brain-To-Text Decoding?.” *arXiv preprint*, 2024. arXiv:[2405.14055](https://arxiv.org/abs/2405.14055). arXiv v1 2024-05-22 [wiki: arxiv-2405.14055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.14055/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
3. <a id="ref-3"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *arXiv preprint*, 2024. arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). [concurrent] [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
4. <a id="ref-4"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8, 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). BrainLLM; arXiv v1 2023-11-16; full-story values on the Tang et al. test story first in later versions [concurrent] [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
5. <a id="ref-5"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217–227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
6. <a id="ref-6"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md) [wiki: pmc-9643551-bravospelling](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospelling/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)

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
- [`components/M06/fmri-language-decoder-ensembling.csv`](../../components/M06/fmri-language-decoder-ensembling.csv): M06 topic "fmri-language-decoder-ensembling", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/fmri-language-decoder-brain-free-control.csv`](../../components/M12/fmri-language-decoder-brain-free-control.csv): M12 topic "fmri-language-decoder-brain-free-control", every candidate paper with its decision (6960 slot-filled, 47 pattern match, usual design in 8, 10 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
