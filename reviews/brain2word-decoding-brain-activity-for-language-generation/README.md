# Brain2Word: Decoding Brain Activity for Language Generation

Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. arXiv preprint, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading of single words | Reading or listening |  | ● Standard |
| M02 Teacher signal | Word labels; unlabelled sentence scans | Semantic vectors |  | ● Standard |
| M03 Train / calibrate | Other subjects' word scans; sentence-scan pretraining | Per-subject training (9 of 11 earlier) |  | ● Standard |
| M04 Use-time act | Perceived words | Perceived language |  | ● Standard |
| M05 Sensing | fMRI, 333 atlas regions | fMRI, per-subject voxel selection |  | ● Standard |
| M06 Decoding | 180-way softmax, region-wise layers, autoencoder | Regression to semantic vectors (9 of 11 earlier) |  | ● Standard |
| M07 Runtime aids | GPT-2 small steered by Top-5 words | No text generation from a language model (10 of 11 earlier) |  | ▲ Ahead |
| M08 Output | Word; 30-token text | Word or vector |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Presented word | Presented stimulus |  | ● Standard |
| M12 Evaluation | Leave-one-subject-out, 14 test subjects | Within-subject cross-validation |  | ● Standard |
| M13 Hardware & limits | Research fMRI | Research fMRI |  | ● Standard |

</details>

## Verdict

The headline, 5.22% Top-1 and 13.59% Top-5 over 180 words for fMRI subjects whose word scans were never seen in training [[1]](#ref-1), had no matched predecessor in September 2020: the closest earlier cross-participant result is a rank accuracy of .720 over 60 nouns [[2]](#ref-2); the only later value under the same condition is the authors' own 2.62% Top-1 and 9.76% Top-5 [[3]](#ref-3), so the 5.22% has not been reproduced. Steering an autoregressive pretrained language model (GPT-2) with decoded words is ahead as a first demonstration for fMRI: the one earlier fMRI text generator outputs topic-model words [[4]](#ref-4), and four others use pretrained encoders only as the space in which stimuli are matched (Appendix). Training on other subjects is standard, and the abstract's "Unlike existing work" fails against [[2]](#ref-2) and [[5]](#ref-5). Direct classification is standard by design, and its gain over a plain MLP is confounded with 4,530 unlabelled sentence scans that only the proposed model receives; whether the test subject's own are among them is not stated.

## Against the field, component by component

### M03 Training: other subjects only

**Usual approach:** 9 of the 11 earlier fMRI decoders of words, sentences or passages train and test within one subject (Appendix) [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9).

**State of the art:** the only later result under the same 180-word unseen-subject condition is the authors' 2022 follow-up, 2.62% Top-1, 4.22% with test-subject fine-tuning [[3]](#ref-3).

[[2]](#ref-2) trained on 10 participants and identified which of 60 nouns the 11th was viewing, at rank accuracy .720 against .724 within participant; [[5]](#ref-5) identified the category of a viewed word from all other participants' data. The target's own related work concedes that "most", not all, earlier work trains on the evaluated subject. The paper adds scale, not the design. Standard.

### M06 Decoder: direct classification over 180 words

**Usual approach:** regression to semantic vectors or topic weights, scored by pairwise, rank or nearest-neighbour matching, in 9 of 11 earlier decoders (Appendix) [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12); a classifier over a fixed set in 2 [[2]](#ref-2), [[5]](#ref-5). The paper uses a 180-way softmax with region-wise layers, an autoencoder and a mean regularizer.

**State of the art:** on pairwise accuracy for the same 180 words (2018), the within-subject ridge decoder scored 0.77 on images averaged over paradigms and 0.64 to 0.73 per paradigm [[8]](#ref-8); the proposed model's test mean is near 0.76 (Fig. 2), level under a harder condition.

The Top-1 lead, 5.22% against 2.97% for the big MLP (Fig. 3), is credited to the architecture, yet only the proposed model is pretrained on the sentence scans; pretraining is the largest step for pairwise accuracy and Top-5 and ties for largest on Top-1 (Table 1). The big MLP is "on par" in pairwise accuracy (Fig. 2). Standard.

### M07 Language model: GPT-2 anchored by the Top-5 words

**Usual approach:** no text generation from a language model in 10 of 11 earlier fMRI decoders (Appendix); stimuli are matched in a semantic space, pretrained encoders included [[11]](#ref-11), [[9]](#ref-9), [[13]](#ref-13), and [[4]](#ref-4) lists topic-model words. In lip reading a neural language model already scored transcription hypotheses in beam search [[14]](#ref-14), a different use.

**State of the art:** later fMRI decoders (2022-2024) reconstruct continuous language with GPT-type models [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), [[18]](#ref-18), a different task.

Ahead as a first demonstration for fMRI. In other signals, the Appendix keyword run finds only a [concurrent] lip-reading system using GPT [[19]](#ref-19).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of single words | Reading or listening | – | standard |
| M02 Training-only supervision | Word labels; unlabelled sentence scans | Semantic vectors | – | standard |
| M03 Training and adaptation | Other subjects' word scans; sentence-scan pretraining | Per-subject training (9 of 11 earlier) | – | standard |
| M04 Use-time action | Perceived words | Perceived language | – | standard |
| M05 Sensors | fMRI, 333 atlas regions | fMRI, per-subject voxel selection | – | standard |
| M06 Processing and decoding | 180-way softmax, region-wise layers, autoencoder | Regression to semantic vectors (9 of 11 earlier) | – | standard |
| M07 Lexicon and LM | GPT-2 small steered by Top-5 words | No text generation from a language model (10 of 11 earlier) | – | ahead |
| M08 Output | Word; 30-token text | Word or vector | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Presented word | Presented stimulus | – | standard |
| M12 Evaluation | Leave-one-subject-out, 14 test subjects | Within-subject cross-validation | – | standard |
| M13 Device and cost | Research fMRI | Research fMRI | – | standard |

## Where the claims outrun the evidence

- The ablation (Table 1) uses one validation subject, which also chose every hyperparameter. If Top-1 is scored over its 540 scans, one scan is 0.19 points: the ROI step (+0.18) is one scan, the others three or four, and the GloVe conclusion rests on a 0.40-point drop<!--calc-->. "All four extensions monotonically improve" (Ablation Study) is not supported at that resolution.
- Pretraining uses 4,530 scans (p. 4), which equals 8 x 384 + 6 x 243, every sentence scan in the data (p. 2)<!--calc-->. The paper does not state that the left-out subject's sentence scans are removed, so for up to 8 test subjects the encoder may have reconstructed that subject's own brain data<!--calc-->.
- "Significantly outperforming" (Abstract) comes with no test, seed or repeated run (Fig. 3).
- "Clearly outperform classical models trained on the target subject" (Sec. Pairwise Classification) holds against per-paradigm ridge decoding (0.64 to 0.73 in [[8]](#ref-8), near 0.69 in the authors' re-run, Fig. 2); the gap to averaged-image decoding (0.77) is not tested.
- Generation used 40 scans whose Top-5 already held the correct word (Table 2); a target-word count of 0.52 per 30 tokens would plausibly follow from any anchor set holding that word; no mismatched-anchor control exists.
- Top-1 chance is 0.06% under Evaluation Tasks (p. 3) and 0.6% under Direct Classification (p. 6); 1/180 is 0.56%<!--calc-->.

## What the field needs next

- M03: unseen-subject accuracy with the test subject's sentence scans held out of pretraining.
- M06: the same sentence-scan pretraining for every baseline.
- M07: generation scored on all test scans, with mismatched-scan anchors as control.
- M12: the ablation over the 14 test subjects with several seeds.

## Questions for the authors

- Were the left-out subject's sentence scans removed from pretraining in each fold?
- Is Top-1 scored per scan over all three paradigms, or on averaged images?
- What lowers unseen-subject Top-1 from 5.22% here to 2.62% in the 2022 paper?
- How were the 40 generation scans chosen?

## Appendix: literature search

**Population, all three topics.** Inclusion rule for this review: fMRI decoders of linguistic content (read or heard words, sentences or passages) whose output is an identified stimulus, a semantic vector or text, first public before 2021-03; prior before 2020-03, [concurrent] 2020-03 to 2021-03. Excluded: encoding-only and neuroscience analyses, non-linguistic stimuli, other signals, simulations, vocal-tract MRI and reviews. Keyword run over the collection's fMRI entries up to 2021 (82 candidates, each decided), the 18 works the target cites, and 2 earlier decoders found by citation search. Included prior: 11 [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[13]](#ref-13), [[12]](#ref-12), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11); included [concurrent]: 0 besides the target. Known-item recall: 1.0 (2 of 2 in the collection). Read in full or at the deciding passage: [[2]](#ref-2), [[5]](#ref-5) abstract, [[4]](#ref-4), [[8]](#ref-8), [[13]](#ref-13), [[9]](#ref-9), [[11]](#ref-11), [[14]](#ref-14) (prior); [[3]](#ref-3) abstract ([later]).

**M03, cross-subject-pooled-training.** Inclusion rule: the population above. Topic table: 1526 slot-filled, 370 keyword matches (unique studies); its known-item recall 1.0. Design counts among the 11 prior, one label per study: per-subject training only 9; cross-participant with no test-subject data 2.

**M06, fmri-language-decoder-training-objective.** Inclusion rule: the population above. Topic table: 95 keyword matches (unique studies). Design counts among the 11 prior: regression to semantic vectors or topic weights 9; classifier over a fixed set 2.

**M07, fmri-language-decoder-use-time-language-model.** Inclusion rule: the population above. Topic table: 119 slot-filled, 47 keyword matches (unique studies); its known-item recall 1.0; earlier entries [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), [[18]](#ref-18). Design counts among the 11 prior: no language model or neural encoder 6; pretrained neural encoder or language model as target space only 4; topic-model word generation 1; autoregressive pretrained language model generating text 0. Keyword run (GPT, GPT-2, BERT, pretrained or transformer language model) over the main text of the 3363 collection papers dated 2020 or earlier: 5 matches; besides the target, one uses a pretrained GPT at decoding time [[19]](#ref-19) ([concurrent], lip reading). These terms do not match external or LSTM language models, as in [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). Target. arXiv v1 posted 2020-09-10; v3 2020-11-11. [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
2. <a id="ref-2"></a>Just, M. A., Cherkassky, V. L., Aryal, S., Mitchell, T. M. “A neurosemantic theory of concrete noun representation based on the underlying brain codes.” *PLoS ONE*, 2010, 5(1), e8622. doi:[10.1371/journal.pone.0008622](https://doi.org/10.1371/journal.pone.0008622). Cited by the target.
3. <a id="ref-3"></a>Pascual, D., Egressy, B., Affolter, N., Cai, Y., Richter, O., Wattenhofer, R. “Improving Brain Decoding Methods and Evaluation.” *ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2022, 1476-1480. doi:[10.1109/ICASSP43922.2022.9747137](https://doi.org/10.1109/ICASSP43922.2022.9747137). Same group; later. [later]
4. <a id="ref-4"></a>Pereira, F., Detre, G., Botvinick, M. “Generating text from functional brain images.” *Frontiers in Human Neuroscience*, 2011, 5, 72. doi:[10.3389/fnhum.2011.00072](https://doi.org/10.3389/fnhum.2011.00072).
5. <a id="ref-5"></a>Shinkareva, S. V., Malave, V. L., Mason, R. A., Mitchell, T. M., Just, M. A. “Commonality of neural representations of words and pictures.” *NeuroImage*, 2011, 54(3), 2418-2425. doi:[10.1016/j.neuroimage.2010.10.042](https://doi.org/10.1016/j.neuroimage.2010.10.042). Epub 2010-10-23.
6. <a id="ref-6"></a>Mitchell, T. M., Shinkareva, S. V., Carlson, A., Chang, K., Malave, V. L., Mason, R. A., et al. “Predicting human brain activity associated with the meanings of nouns.” *Science*, 2008, 320(5880), 1191-1195. doi:[10.1126/science.1152876](https://doi.org/10.1126/science.1152876). Cited by the target.
7. <a id="ref-7"></a>Palatucci, M., Pomerleau, D., Hinton, G. E., Mitchell, T. M. “Zero-shot learning with semantic output codes.” *Advances in Neural Information Processing Systems 22*, 2009, 1410-1418. <https://papers.nips.cc/paper/3650-zero-shot-learning-with-semantic-output-codes> Cited by the target.
8. <a id="ref-8"></a>Pereira, F., Lou, B., Pritchett, B., Ritter, S., Gershman, S. J., Kanwisher, N., et al. “Toward a universal decoder of linguistic meaning from brain activation.” *Nature Communications*, 2018, 9, 963. doi:[10.1038/s41467-018-03068-4](https://doi.org/10.1038/s41467-018-03068-4). Cited by the target; source of the data.
9. <a id="ref-9"></a>Sun, J., Wang, S., Zhang, J., Zong, C. “Towards sentence-level brain decoding with distributed representations.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33, 7047-7054. doi:[10.1609/aaai.v33i01.33017047](https://doi.org/10.1609/aaai.v33i01.33017047). Cited by the target.
10. <a id="ref-10"></a>Gauthier, J., Ivanova, A. “Does the brain represent words? An evaluation of brain decoding studies of language understanding.” *arXiv preprint*, 2018. arXiv:[1806.00591](https://arxiv.org/abs/1806.00591). Cited by the target.
11. <a id="ref-11"></a>Gauthier, J., Levy, R. “Linking artificial and human neural representations of language.” *Proceedings of EMNLP-IJCNLP 2019*, 2019, 529-539. doi:[10.18653/v1/D19-1050](https://doi.org/10.18653/v1/D19-1050). Cited by the target.
12. <a id="ref-12"></a>Bulat, L., Clark, S., Shutova, E. “Speaking, seeing, understanding: Correlating semantic models with conceptual representation in the brain.” *Proceedings of the 2017 Conference on Empirical Methods in Natural Language Processing*, 2017, 1081-1091. doi:[10.18653/v1/D17-1113](https://doi.org/10.18653/v1/D17-1113). Cited by the target.
13. <a id="ref-13"></a>Wehbe, L., Murphy, B., Talukdar, P., Fyshe, A., Ramdas, A., Mitchell, T. “Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses.” *PLoS ONE*, 2014, 9(11), e112575. doi:[10.1371/journal.pone.0112575](https://doi.org/10.1371/journal.pone.0112575). Cited by the target. [wiki: pmc-4245107-storyfmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4245107-storyfmri/article.md)
14. <a id="ref-14"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Interspeech 2018*, 2018. arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md)
15. <a id="ref-15"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv preprint 2022-09. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
16. <a id="ref-16"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “BrainLLM: Generative Language Decoding from Brain Recordings.” *arXiv preprint*, 2023. arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). [later] [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
17. <a id="ref-17"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *arXiv preprint*, 2024. arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). [later] [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
18. <a id="ref-18"></a>Chen, X., Du, C., Liu, C., Wang, Y., He, H. “Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM.” *arXiv preprint*, 2024. arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). [later] [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
19. <a id="ref-19"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues) [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md)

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
- [`components/M03/cross-subject-pooled-training.csv`](../../components/M03/cross-subject-pooled-training.csv): M03 topic "cross-subject-pooled-training", every candidate paper with its decision (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)
- [`components/M06/fmri-language-decoder-training-objective.csv`](../../components/M06/fmri-language-decoder-training-objective.csv): M06 topic "fmri-language-decoder-training-objective", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M07/fmri-language-decoder-use-time-language-model.csv`](../../components/M07/fmri-language-decoder-use-time-language-model.csv): M07 topic "fmri-language-decoder-use-time-language-model", every candidate paper with its decision (119 slot-filled, 47 pattern match, usual design in 11, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/) (2020). No shared benchmark: 88.1% on 36 smart-home objects after seven flash sequences on a phone. Imagined speech at each flash is new; a meaningless 'Ah' did not do significantly worse than the name.
- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Classification of Imagined Speech Using Siamese Neural Network](../classification-of-imagined-speech-using-siamese-neural-network/) (2020). Level with, not above, the best earlier six-word result on its dataset (31.4% vs a reported 33.6%); the earliest Siamese imagined-speech EEG decoder, with margins over near-chance in-house baselines.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Correlation based Multi-phasal models for improved imagined speech EEG recognition](../correlation-based-multi-phasal-models-for-improved-imagined-speech-eeg-recognition/) (2020). Best held-out-subject KARA ONE result of 2020 on five binary tasks; training with spoken EEG absent at test was new, but accuracy-only scoring on unbalanced tasks leaves the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
