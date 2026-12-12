# Brain2Word: Decoding Brain Activity for Language Generation

Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. arXiv preprint, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765)

## Verdict

The headline, 5.22% Top-1 and 13.59% Top-5 over 180 words for fMRI scans of subjects never seen in training [[1]](#ref-1), had no matched predecessor in September 2020: the closest earlier cross-participant result is a rank accuracy of .720 over 60 nouns [[2]](#ref-2), another metric and vocabulary, and today the authors' own later paper reports 2.62% Top-1 and 9.76% Top-5 for unseen subjects [[3]](#ref-3), with no later work above the preprint under the same condition (Appendix). Steering GPT-2 with decoded words is ahead as a first demonstration: none of the 9 earlier fMRI language decoders in the Appendix generates text with a pretrained language model. Training on other subjects only is standard, and the abstract's "Unlike existing work" fails against [[2]](#ref-2), which the paper cites. Direct classification is standard by design, and its gain over a plain MLP is confounded with 4,530 unlabelled sentence scans that only the proposed model receives. The generation test shows that anchor words appear in the text, not that brain information steers it.

## Against the field, component by component

### M03 Training: other subjects only

**Usual approach:** 8 of the 9 earlier fMRI decoders of words, sentences or passages train and test within one subject (Appendix) [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7). The paper trains on the other subjects and tests on the left-out one.

**State of the art:** no later result under the same 180-word unseen-subject condition exceeds the preprint; the authors' 2022 follow-up reports 2.62% Top-1, 4.22% with test-subject fine-tuning [[3]](#ref-3).

[[2]](#ref-2) trained on 10 participants and identified which of 60 nouns the 11th was viewing, at rank accuracy .720 against .724 within participant. The target cites it only as a decoder that "helped them draw conclusions" (Related Work) and concedes that "most", not all, earlier work trains on the evaluated subject. The paper adds scale (180 classes, a neural network), not the design. Standard.

### M06 Decoder: direct classification over 180 words

**Usual approach:** regression to a semantic vector scored by pairwise, rank or nearest-neighbour matching in 8 of 9 earlier decoders (Appendix) [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10); a classifier over the word set in 1 [[2]](#ref-2). The paper uses a 180-way softmax over region-wise layers with an autoencoder branch and a cross-subject mean regularizer.

**State of the art:** on pairwise accuracy for the same 180 words (2018), the within-subject ridge decoder scored 0.77 on images averaged over paradigms and 0.64 to 0.73 per paradigm [[6]](#ref-6); the proposed model's test mean is near 0.76 (Fig. 2), level under a harder condition.

The Top-1 lead, 5.22% against 2.97% for the big MLP (Fig. 3), is credited to the architecture, yet only the proposed model is pretrained on the sentence scans, and pretraining is the largest step in Table 1. The paper itself finds the big MLP "on par" in pairwise accuracy. Standard.

### M07 Language model: GPT-2 anchored by the Top-5 words

**Usual approach:** no language model at decoding time in all 9 earlier decoders (Appendix); passages, sentences or words are identified against a fixed set [[11]](#ref-11), [[6]](#ref-6).

**State of the art:** later fMRI decoders (2022-2024) feed brain representations into GPT-type models to reconstruct continuous language [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), a different task; none reports word anchoring on these data.

Ahead as a first demonstration: no earlier decoder of any signal in the Appendix keyword run uses a pretrained neural language model at decoding time; the one other match is a [concurrent] lip-reading system [[16]](#ref-16). The authors call it a proof of concept with "a long path" ahead (Introduction).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of single words | Reading or listening | – | standard |
| M02 Training-only supervision | Word labels; unlabelled sentence scans | Semantic vectors | – | standard |
| M03 Training and adaptation | Other subjects only; sentence-scan pretraining | Per-subject training (8 of 9 earlier) | – | standard |
| M04 Use-time action | Perceived words | Perceived language | – | standard |
| M05 Sensors | fMRI, 333 atlas regions | fMRI, per-subject voxel selection | – | standard |
| M06 Processing and decoding | 180-way softmax, region-wise layers, autoencoder | Regression to semantic vectors (8 of 9 earlier) | – | standard |
| M07 Lexicon and LM | GPT-2 small steered by Top-5 words | No language model (9 of 9 earlier) | – | ahead |
| M08 Output | Word; 30-token text | Word or vector | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Presented word | Presented stimulus | – | standard |
| M12 Evaluation | Leave-one-subject-out, 14 test subjects | Within-subject cross-validation | – | standard |
| M13 Device and cost | Research fMRI | Research fMRI | – | standard |

## Where the claims outrun the evidence

- The ablation (Table 1) uses one validation subject that also chose every hyperparameter. If Top-1 is scored over its 540 scans, one scan is 0.19 points: the ROI step (+0.18) is one scan, the others three or four<!--calc-->. "All four extensions monotonically improve" (Ablation Study) and the GloVe conclusion from a 0.40-point drop are not supported at that resolution<!--calc-->.
- "Significantly outperforming" (Abstract) comes with no test, seed or repeated run (Fig. 3).
- "Clearly outperform classical models trained on the target subject" (Sec. Pairwise Classification) holds against the authors' per-paradigm ridge re-run (near 0.69, Fig. 2), not against the 0.77 of [[6]](#ref-6).
- Generation used 40 scans whose Top-5 already held the correct word, compared with unconditioned GPT-2 only (Table 2); a target-word count of 0.52 per 30 tokens follows from any anchor set holding that word.
- Top-1 chance is 0.06% under Evaluation Tasks (p. 3) and 0.6% under Direct Classification (p. 6); 1/180 is 0.56%<!--calc-->.

## What the field needs next

- M03: unseen-subject accuracy beside a within-subject decoder on the same scans and paradigm.
- M06: the same sentence-scan pretraining for every baseline.
- M07: generation scored on all test scans, with mismatched-scan anchors as control.
- M12: the ablation repeated over the 14 test subjects and several seeds.

## Questions for the authors

- Is Top-1 scored per scan over all three paradigms, or on averaged images?
- What lowers unseen-subject Top-1 from 5.22% here to 2.62% in the 2022 paper?
- How many runs and seeds lie behind Figs. 3 and 4?
- How many subjects contribute to the 40 generation scans, and how were they chosen?

## Appendix: literature search

**Population, all three topics.** Inclusion rule for this review: fMRI decoders of linguistic content (read or heard words, sentences or passages) whose output is an identified stimulus, a semantic vector or text, first public before 2021-03; prior before 2020-03, [concurrent] 2020-03 to 2021-03. Excluded: encoding-only and neuroscience analyses, non-linguistic stimuli, other signals, simulations, vocal-tract MRI and reviews. Keyword run over the collection's fMRI entries up to 2021 (82 candidates, each decided) plus the 18 works the target cites. Included prior: 9 [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[11]](#ref-11), [[10]](#ref-10), [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9); included [concurrent]: 0 besides the target. Known-item recall: 1.0 (2 of 2 in the collection). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[11]](#ref-11) (prior); [[3]](#ref-3) abstract ([later]).

**M03, cross-subject-pooled-training.** Inclusion rule: the population above. Topic table: 1526 slot-filled, 370 keyword matches (unique studies); its known-item recall 1.0. Design counts among the 9 prior, one label per study: per-subject training only 8; cross-participant with no test-subject data 1.

**M06, fmri-language-decoder-training-objective.** Inclusion rule: the population above. Topic table: 95 keyword matches (unique studies). Design counts among the 9 prior: regression to semantic vectors 8; classifier over the word set 1.

**M07, fmri-language-decoder-use-time-language-model.** Inclusion rule: the population above. Topic table: 119 slot-filled, 47 keyword matches (unique studies); its known-item recall 1.0; earlier entries [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15). Design counts among the 9 prior: no language model at decoding time 9; pretrained neural language model 0. Keyword run (GPT, GPT-2, BERT, pretrained or transformer language model) over the main text of the 3363 collection papers dated 2020 or earlier: 5 matches; besides the target, one uses a pretrained GPT at decoding time [[16]](#ref-16) ([concurrent], lip reading).

## References

Numbered by first citation. BibTeX in the same order and keys: [brain2word-decoding-brain-activity-for-language-generation.bib](brain2word-decoding-brain-activity-for-language-generation.bib).

1. <a id="ref-1"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). Target. arXiv v1 posted 2020-09-10; v3 2020-11-11. [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
2. <a id="ref-2"></a>Just, M. A., Cherkassky, V. L., Aryal, S., Mitchell, T. M. “A neurosemantic theory of concrete noun representation based on the underlying brain codes.” *PLoS ONE*, 2010, 5(1), e8622. doi:[10.1371/journal.pone.0008622](https://doi.org/10.1371/journal.pone.0008622). Cited by the target.
3. <a id="ref-3"></a>Pascual, D., Egressy, B., Affolter, N., Cai, Y., Richter, O., Wattenhofer, R. “Improving Brain Decoding Methods and Evaluation.” *ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2022, 1476-1480. doi:[10.1109/ICASSP43922.2022.9747137](https://doi.org/10.1109/ICASSP43922.2022.9747137). Same group; later. [later]
4. <a id="ref-4"></a>Mitchell, T. M., Shinkareva, S. V., Carlson, A., Chang, K., Malave, V. L., Mason, R. A., et al. “Predicting human brain activity associated with the meanings of nouns.” *Science*, 2008, 320(5880), 1191-1195. doi:[10.1126/science.1152876](https://doi.org/10.1126/science.1152876). Cited by the target.
5. <a id="ref-5"></a>Palatucci, M., Pomerleau, D., Hinton, G. E., Mitchell, T. M. “Zero-shot learning with semantic output codes.” *Advances in Neural Information Processing Systems 22*, 2009, 1410-1418. <https://papers.nips.cc/paper/3650-zero-shot-learning-with-semantic-output-codes> Cited by the target.
6. <a id="ref-6"></a>Pereira, F., Lou, B., Pritchett, B., Ritter, S., Gershman, S. J., Kanwisher, N., et al. “Toward a universal decoder of linguistic meaning from brain activation.” *Nature Communications*, 2018, 9, 963. doi:[10.1038/s41467-018-03068-4](https://doi.org/10.1038/s41467-018-03068-4). Cited by the target; source of the data.
7. <a id="ref-7"></a>Sun, J., Wang, S., Zhang, J., Zong, C. “Towards sentence-level brain decoding with distributed representations.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33, 7047-7054. doi:[10.1609/aaai.v33i01.33017047](https://doi.org/10.1609/aaai.v33i01.33017047). Cited by the target.
8. <a id="ref-8"></a>Gauthier, J., Ivanova, A. “Does the brain represent words? An evaluation of brain decoding studies of language understanding.” *arXiv preprint*, 2018. arXiv:[1806.00591](https://arxiv.org/abs/1806.00591). Cited by the target.
9. <a id="ref-9"></a>Gauthier, J., Levy, R. “Linking artificial and human neural representations of language.” *Proceedings of EMNLP-IJCNLP 2019*, 2019, 529-539. doi:[10.18653/v1/D19-1050](https://doi.org/10.18653/v1/D19-1050). Cited by the target.
10. <a id="ref-10"></a>Bulat, L., Clark, S., Shutova, E. “Speaking, seeing, understanding: Correlating semantic models with conceptual representation in the brain.” *Proceedings of the 2017 Conference on Empirical Methods in Natural Language Processing*, 2017, 1081-1091. doi:[10.18653/v1/D17-1113](https://doi.org/10.18653/v1/D17-1113). Cited by the target.
11. <a id="ref-11"></a>Wehbe, L., Murphy, B., Talukdar, P., Fyshe, A., Ramdas, A., Mitchell, T. “Simultaneously uncovering the patterns of brain regions involved in different story reading subprocesses.” *PLoS ONE*, 2014, 9(11), e112575. doi:[10.1371/journal.pone.0112575](https://doi.org/10.1371/journal.pone.0112575). Cited by the target. [wiki: pmc-4245107-storyfmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4245107-storyfmri/article.md)
12. <a id="ref-12"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv preprint 2022-09. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
13. <a id="ref-13"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “BrainLLM: Generative Language Decoding from Brain Recordings.” *arXiv preprint*, 2023. arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). [later] [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
14. <a id="ref-14"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *arXiv preprint*, 2024. arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). [later] [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
15. <a id="ref-15"></a>Chen, X., Du, C., Liu, C., Wang, Y., He, H. “Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM.” *arXiv preprint*, 2024. arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). [later] [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
16. <a id="ref-16"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues) [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md)
