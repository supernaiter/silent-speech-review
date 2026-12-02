# Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification

Zhenhailong Wang, Heng Ji. AAAI 2022 (first public December 2021). DOI: [10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472); arXiv: [2112.02690](https://arxiv.org/abs/2112.02690)

## Verdict

The paper changed the decoder (M06), a pretrained BART fed by a learned EEG projection, and the output set (M08), BART's 50,265 tokens; both are standard, because the evidence for both is teacher-forced (Tables 3 to 6) [[1]](#ref-1). Its evaluation (M12) is behind: test text was scored with the reference tokens fed to the decoder, unlike the free-running, noise-controlled test of Makin et al. [[2]](#ref-2). Without teacher forcing, the same model on the paper's best task combination scores BLEU-1 11.6 with EEG and 11.8 with random numbers [[3]](#ref-3), against the reported 40.1 (Table 3). The headline BLEU, the entity matching and the sentiment F1 of 55.6 therefore measure BART continuing the true prefix, not EEG decoding. The sentence-disjoint split (Sec. 4.1) is a real strength; the first-open-vocabulary claim fails against character and GPT-2 decoders in the Appendix population.

## Against the field, component by component

### M06 Decoding: pretrained language model as the decoder

**Usual approach:** Before 2021-06, 15 of 22 prior brain-signal text decoders used a CTC decoder (8, seven from one EEG group [[4]](#ref-4)) or a closed-set classifier (7), all trained only on brain data (Appendix). The paper fine-tunes BART behind a Transformer encoder on EEG features (Sec. 3.1).

**State of the art:** On ZuCo without teacher forcing, SemKey (2026) [later] reaches 29.56% 10-way sentence retrieval (chance 10%), while its BLEU-1 of 21.30 is below the 22.01 of a model with chance retrieval [[5]](#ref-5): BLEU-1 no longer separates decoding from language priors.

None of the 22 prior studies fine-tunes a pretrained language model as its decoder (Appendix); Brain2Word only re-weighted GPT-2's next-token scores toward decoded fMRI words [[6]](#ref-6). The design is new, but its benefit is not shown on EEG: the ablation (40.1 against 24.7 BLEU-1 without pretrained weights; Table 3) is teacher-forced, and a rerun gives 41.2 with teacher forcing, 11.6 without, 11.8 on random input (Table 2) [[3]](#ref-3). One seed (Appendix A). Standard.

### M08 Output: open-vocabulary token set

**Usual approach:** 11 of 22 priors emit a closed set (utterance classes 7, phones 2, training-lexicon words 2), such as Makin's 50 sentences with about 250 unique words [[2]](#ref-2); 4 read priors already had open sets: characters [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8) and GPT-2's 50,257 tokens [[6]](#ref-6) (Appendix).

**State of the art:** SemKey (2026) [later] generates open-vocabulary ZuCo text without teacher forcing and passes a noise test (content recall 2.71% with EEG, 0.04% with noise) [[5]](#ref-5).

The claim "this is the first work using open vocabulary setting on brain-to-text decoding" (Section 1) fails against the Appendix: Brain2Char decoded characters on sentences absent from training (word error rates 25% to 120%) [[7]](#ref-7). The open-output examples (Tables 4, 5) are teacher-forced; Jo et al.'s teacher-forced output for the movie-review sentence is the same for EEG and random input (Table 3) [[3]](#ref-3), close to the paper's Table 4 (5). The sentiment pipeline classifies the argmax text of a forward pass given the reference ids (code, model_sentiment.py:132-133). Standard.

### M12 Evaluation: teacher forcing and input controls

**Usual approach:** All 22 priors produce test output without reference tokens (Appendix); Makin et al. fed back the previous predicted word and retrained on Gaussian noise [[2]](#ref-2), and Krishna et al. trained with teacher forcing but decoded by beam search [[4]](#ref-4), [[9]](#ref-9).

**State of the art:** ZuCo evaluation now runs free-running with a noise test and several seeds: SemKey (2026) [later] falls from 2.71% to 0.04% content recall under noise, an earlier model stays at 2.04% on both [[5]](#ref-5).

The text does not state how test output is generated (Section 3.1, 4.2, Appendix A); the released forward pass passes the reference ids as labels (model_decoding.py:78-79), and the authors added that "There is an unintentional bug in the original evaluation code" (p. 1). Behind (Appendix): 4 earlier autoregressive decoders, all read, decoded from their own predictions, and Makin et al. added a noise control. The sentence-disjoint split is matched by 1 of 22 priors (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading (ZuCo) | Reading or listening | – | standard |
| M02 Training-only supervision | Sentence text; external SST labels | Stimulus text labels | – | standard |
| M03 Training and adaptation | Pooled 30 subjects; one seed | Per-subject or pooled | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo EEG bands, gaze-segmented | Research EEG | – | standard |
| M06 Processing and decoding | Fine-tuned pretrained BART | Brain-only decoder (confirmed 15) | 29.56% 10-way, no TF, 2026 [[5]](#ref-5) | standard |
| M07 Lexicon and LM | No external LM | Lexicon or n-gram LM | – | standard |
| M08 Output | 50,265 BART tokens | Closed output set (confirmed 11) | 2.71% vs 0.04% noise, 2026 [[5]](#ref-5) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read sentences; SR labels | Stimulus text | – | standard |
| M12 Evaluation | Teacher-forced; no noise control | Output without reference (confirmed 22) | Noise test, no TF, 2026 [[5]](#ref-5) | behind |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- Headline: the rerun falls from 41.2 to 11.6 BLEU-1 without teacher forcing, a 72% relative drop, with random input 0.2 points above EEG (inference) [[3]](#ref-3).
- Data diversity (BLEU-1 33.5 to 37.3 against 34.5; Sec. 4.2): each row has its own test sentences, all teacher-forced.
- "The model can handle data from various subjects and materials" (Sec. 4.2): test subjects are also in training (Sec. 4.1).
- Sentiment: "more robust to noisy data" (Sec. 4.3), yet 54.4% of predictions are neutral against 30.0% true (Table 7); with a random decoder recall is 33.3 (Table 6), chance for three classes (inference).
- Word boundaries come from eye-tracking fixations (Appendix B), an unstated use-time requirement.
- The authors concede that most fine-grained entities are not reconstructed (Sec. 4.2).

## What the field needs next

- M12: free-running outputs with random, shuffled-EEG and text-only floors over several seeds.
- M06: credit a pretrained decoder only by its gain over the noise floor, as in [[5]](#ref-5).
- M08: score test words and entities absent from training separately.
- M03 and M05: subject-held-out tests without gaze-defined word boundaries.

## Questions for the authors

- Which decoding produced Tables 3 to 7: teacher-forced argmax, greedy or beam search?
- What do the decoder and pipeline score on random or shuffled EEG?
- How many test tokens and entities are absent from training?
- What is the variance over seeds other than 312?
- What are the scores for held-out subjects?

## Appendix: literature search

Prior means first public before 2021-06; [concurrent] 2021-06 to 2022-06 (target first public 2021-12, arXiv v1); [later] after 2022-06. All three topics use one population and one setting: brain-signal language decoders from any recording modality (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical), whether the language was read, heard, produced, attempted or imagined. Population: 863 folders, 688 unique studies pattern match. Screened: every folder first public up to 2022-06: included 24 (22 prior; 2 [concurrent]: Moses et al. 2021, ECoG word classifier with n-gram Viterbi search, and a dual-channel fMRI image-caption decoder in Human Brain Mapping 2021); 251 excluded (no language-output decoder 168, review or perspective 38, isolated units 22, selection-based spelling 8, acoustic reconstruction 5, dataset or toolkit 5, non-brain signal 4, EEG as auxiliary input to text classifiers 1); 28 folders merged as versions or further reports; the target; 559 folders [later]; unclassified 0. Of the 22 prior studies, 8 come from Krishna et al. and 5 from the Chang laboratory; the wiki holds no earlier decoder by the target's authors. One prior study lies outside the ledger pattern (Suppes et al. 1999, EEG closed-set sentence classification). Target's reference list: Makin et al., Herff et al. 2015 and Willett et al. are in the population; Sun et al. 2019 (fMRI, pairwise matching on unseen sentences) is outside the wiki [[10]](#ref-10); Brain2Char, Brain2Word and the Krishna et al. series are not cited.

- M06, pretrained-language-model-brain-text-decoder. Inclusion rule: the population above; design compared: the decoding search. Ledger: 7,345 unique studies slot-filled; 688 unique studies pattern match. Prior designs (of 22): CTC sequence decoder 8, closed-set classification 7, phone or phoneme models with Viterbi search 3, attention encoder-decoder trained from scratch 3 (confirmed), recurrent character classifier 1, pretrained language model steered by decoded words 1 [[6]](#ref-6), pretrained language model fine-tuned as the decoder 0 (confirmed in the 6 sequence decoders read; pattern match for pretrained-language-model terms 3, none a fine-tuned decoder). Usual design: decoder trained only on brain data, 15 of 22. Full-text scan (pretrained-language-model terms within 200 characters of brain-signal terms, whole wiki, reference lists removed): 6 hits up to 2022 (Brain2Word, the target, 4 encoding or denoising studies without a text decoder); 59 full-text-only folders in all years. Read: [[2]](#ref-2), [[4]](#ref-4), [[9]](#ref-9), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8); state of the art [[5]](#ref-5). Known-item recall 0.89 (missed: Suppes et al. 1999).
- M08, brain-text-output-vocabulary. Inclusion rule: the population above; design compared: the output set and whether it can emit words absent from training. Ledger: 3,268 unique studies slot-filled; 688 unique studies pattern match. Prior output sets (of 22): closed utterance classes 7, Krishna et al. characters or words 8 (characters confirmed in 1 read, pattern match in 3 more), phones 2, words from a training lexicon 2, characters from intracranial signals 2, pretrained subword vocabulary 1. Usual design: closed output set, 11 of 22. Open output set confirmed in 4 read priors. Read: [[2]](#ref-2), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6); state of the art [[5]](#ref-5). Known-item recall 0.89.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: how test outputs are produced and controlled. Ledger: 6,960 unique studies slot-filled; 688 unique studies pattern match. Prior (of 22): test output without reference tokens 22 (by decoder class; 4 autoregressive decoders confirmed), teacher-forced test output 0, noise-input control 1 (confirmed), permutation or shuffle null 2 (pattern match), chance level stated 11 (pattern match), test on sentences absent from training 1 (confirmed). Usual design: test output without reference tokens, 22 of 22. Behind: 4 comparable autoregressive priors meet the condition, best comparable work read [[2]](#ref-2). All years, pattern match in the population: teacher forcing 26, noise-input control 20, sentence-disjoint test 18, permutation or shuffle 225. Read: [[2]](#ref-2), [[4]](#ref-4), [[9]](#ref-9), [[7]](#ref-7); state of the art [[5]](#ref-5); [later] reproduction [[3]](#ref-3). Known-item recall 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification.bib](open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification.bib).

1. <a id="ref-1"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Target. Read as arXiv v3 (2024-01-08), which adds a note on an evaluation-code bug; released code read. [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
2. <a id="ref-2"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior; free-running encoder-decoder with a noise-input control. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
3. <a id="ref-3"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Later; reproduction of the target with and without teacher forcing and with random inputs. [later] [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
4. <a id="ref-4"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; EEG character CTC and attention models, beam search at inference. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
5. <a id="ref-5"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; state of the art on ZuCo without teacher forcing, with a noise-input test. [later] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
6. <a id="ref-6"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). Prior; GPT-2 generation steered by decoded fMRI words. [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
7. <a id="ref-7"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). Prior; character output, unseen-sentence test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
8. <a id="ref-8"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior; intracortical character decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; EEG Transformer encoder-decoder with beam search and an external 4-gram LM. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
10. <a id="ref-10"></a>Sun, J., Wang, S., Zhang, J., Zong, C. “Towards Sentence-Level Brain Decoding with Distributed Representations.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33, 7047-7054. doi:[10.1609/aaai.v33i01.33017047](https://doi.org/10.1609/aaai.v33i01.33017047). Prior; outside the wiki; described through the target citation.
