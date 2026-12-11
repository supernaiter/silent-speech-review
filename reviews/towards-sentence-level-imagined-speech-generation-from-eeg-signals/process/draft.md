# Towards Sentence Level Imagined Speech Generation from EEG signals

Sparsh Rastogi, Harsh Dadwal, Khushboo Modi, Jatin Bedi, Jasmeet Singh. Proc. Interspeech 2025, pp. 5558-5562. 2025. [doi:10.21437/Interspeech.2025-2752](https://doi.org/10.21437/Interspeech.2025-2752)

## Verdict

At first public (August 2025) the headline, 48.92% accuracy [[1]](#ref-1), is the training column of Table 2 (27.27% for validation) on a masked-token measure no earlier sentence decoder reports, so it shares no measure with the closest earlier covert-sentence result, 83.34% WER on held-out trials of 30 English sentences read in the mind [[2]](#ref-2), or with the best result today, 31.35% phoneme accuracy on imagined sentences absent from training for one representative subject [[3]](#ref-3). The decoder change, token generation with a pretrained Spanish BERT instead of classification, is standard: 7 of 9 earlier decoders of covert sentence material from scalp EEG or MEG already generated tokens, among them an uncited 30-sentence covert-speech system (Appendix). The evaluation is behind: no generated sentence, word error or BLEU is reported, the split is 80:20 over trials of the same 30 sentences (Sec. 3.2), and the headline comes from training data. The strongest confound is the 5 s listening period inside each trial, which the input appears to include. The claims of a first demonstration and of generalisation to unseen subjects and sentences (Sec. 1, Sec. 5) are untested.

## Against the field, component by component

### M06 Decoding: token generation from covert-speech EEG

**Usual approach:** of 9 earlier decoders of covert sentence or phrase material from scalp EEG or MEG, 7 generate tokens with CTC or a pretrained sequence-to-sequence model and 2 classify into closed sets [[4]](#ref-4), [[5]](#ref-5) (Appendix). The paper's contrast with "the conventional classification based approach" (Sec. 1) fits the word and vowel studies it cites, not Krishna et al., who decoded 30 sentences read in the mind to text with CTC and a 4-gram language model [[2]](#ref-2). A pretrained language model as generator dates from Wang and Ji [[6]](#ref-6), whose EEG features pass through a transformer into pretrained BART [[7]](#ref-7).

**State of the art:** Kim et al. (2025) [[3]](#ref-3) [concurrent] score imagined-speech EEG on 30 sentences absent from 444 training sentences, 31.35% phoneme accuracy for one representative subject. With no generated output in the paper (Secs. 4.1-4.2), its distance to this or to Krishna et al. is unknown.

The masked EEG modelling stage is skipped at inference (Sec. 2.1) and no run without it is reported. Verdict: standard, since token generation from covert-speech EEG predates the paper (Appendix) and no result shows this variant doing better.

### M12 Evaluation: what the headline measures

**Usual approach:** 6 of 9 earlier decoders state that their headline is measured on held-out data and 3 test on sentences absent from training [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9); Jo et al. find many EEG-to-text models score as well on noise input [[10]](#ref-10) (Appendix).

**State of the art:** a sentence-disjoint test on imagined-speech EEG with 30 unseen sentences (2025) [[3]](#ref-3) [concurrent].

The abstract's 48.92% is the Table 2 column "Masked Accuracy", beside "Validation Masked Accuracy" of 27.27%, a relative drop of 44%<!--calc-->. Masked accuracy is the share of masked tokens the fine-tuned BERT predicts (Sec. 4.2), a score of the pretraining stage, not of generated sentences. The 80:20 split runs within subject clusters over trials of the same 30 sentences (Sec. 3.2), so every validation sentence and subject is also in training. Verdict: behind the best comparable work: Krishna et al. (held-out trials), the three sentence-disjoint studies and Jo et al. (noise input) each meet a condition the paper lacks, and the closest pretrained-model generator, Wang and Ji [[6]](#ref-6), tests on unseen sentences. The missing test undoes the conclusion that the model "generalizes well to new subjects as well as unseen words and sentences" (Sec. 1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listen, then imagine; 56 healthy adults | Cued trials | – | standard |
| M02 Training-only supervision | Sentence text labels | Text labels | – | standard |
| M03 Training and adaptation | Masked EEG pretraining, then fine-tuning; pooled subjects | Pretraining then fine-tuning | – | standard |
| M04 Use-time action | Imagined sentence after hearing it | Imagined sentences | – | not reported |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | EfficientNet encoder, masked EEG stage, BERT token generation | Token generation, of 9 (7) | [[3]](#ref-3) (2025): 31.35% phoneme accuracy, unseen imagined sentences | standard |
| M07 Lexicon and LM | Pretrained Spanish BERT as generator | Pretrained language model | – | standard |
| M08 Output | Text tokens (called speech) | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Large Spanish Speech EEG, 30 sentences | Public dataset | – | standard |
| M12 Evaluation | Training-set masked-token accuracy; no test set | Headline on held-out data, of 9 (6) | [[3]](#ref-3) (2025): 30 unseen test sentences | behind |
| M13 Device and cost | Not reported | Latency | – | not applicable |

## Where the claims outrun the evidence

- Trials hold 5 s of listening, 1 s of preparation and 5 s of imagery (Sec. 3.1) and are stretched whole to 11 s (Sec. 3.2), with no imagery window named. Auditory responses to the heard sentence can carry its identity, so the decoder may read perception, not imagined speech.
- In each ablation the other hyperparameters sit at their worst values (Sec. 4.2), so the headline belongs to a configuration with pooling, heads and mask ratio at their worst (pooling 4 alone gives 43.52% and 25.27%, Table 1); the selected configuration has no reported score.
- With 30 sentences, no chance level, sentence-classifier baseline or noise-input control [[10]](#ref-10) is given.
- The first-demonstration claim (Sec. 1) is contradicted by Krishna et al. [[2]](#ref-2) for covert sentences decoded to text and by Chisco [[5]](#ref-5) for imagined-sentence classification from scalp EEG; neither is cited.
- The authors themselves note that the approach is limited to Spanish (Sec. 5).

## What the field needs next

- M12: on the same dataset, a split holding out sentences and subjects, word error on freely generated sentences without teacher forcing, and a noise-input baseline [[10]](#ref-10).
- M04: decoding the imagery window alone against the listening window.
- M06: a 30-way sentence classifier on the same split as the floor a generator must beat, and the final configuration with and without the masked stage, over several seeds.

## Questions for the authors

- Which samples of each 11 s trial enter the encoder?
- When masks fall on EEG patches, which tokens does BERT predict for masked accuracy, against which labels?
- What does the selected configuration (mask ratio 0.8, pooling 4, embedding 256, 8 heads) score, over how many runs?

## Appendix: literature search

Population (both topics): decoders of scalp EEG or MEG recorded during covert language production at sentence or phrase level (imagined or inner speech of sentences or phrases of three or more words, or silent reading of sentences) whose output is text, tokens or a sentence class. Single words, syllables, vowels, two-word phrases, overt or mouthed speech, simulated EEG, datasets without a sentence decoder, reviews and theses are excluded; versions count once. Prior = first public before 2025-02; [concurrent] 2025-02 to 2026-02.

- M06 covert-speech-noninvasive-sentence-text-generation. Inclusion rule: the population above; design compared is token generation versus closed-set classification. Ledger counts: 7,345 unique studies slot-filled for M06; 531 unique studies by keyword matches over the ledger, 794 candidate records screened, each given a decision; 9 prior decoders included. Usual design: token generation, 7 of 9 (confirmed); closed-set classification 2 of 9; among the 3 imagined-speech priors, 1 generates and 2 classify. Papers read at the deciding passages: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5) (prior), [[3]](#ref-3) (state of the art, [concurrent]). Known-item recall 0.8 (4 of 5 seeds).
- M12 covert-speech-noninvasive-sentence-decoder-test. Inclusion rule: the same population; design compared is what the headline is measured on. Ledger counts: 6,960 unique studies slot-filled for M12; 531 by keyword matches over the ledger; same 794 records and 9 priors. Usual design: headline on held-out data, 6 of 9 (confirmed); 3 of 9 test on sentences absent from training; 1 of 9 adds a noise-input baseline; 3 of 9 do not specify the partition. Papers read at the deciding passages: the four above plus [[10]](#ref-10), [[8]](#ref-8), [[9]](#ref-9) (prior). Known-item recall 0.8 (4 of 5 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-sentence-level-imagined-speech-generation-from-eeg-signals.bib](towards-sentence-level-imagined-speech-generation-from-eeg-signals.bib).

1. <a id="ref-1"></a>Rastogi, S., Dadwal, H., Modi, K., Bedi, J., Singh, J. “Towards Sentence Level Imagined Speech Generation from EEG signals.” *Proc. Interspeech 2025*, 2025, 5558-5562. doi:[10.21437/Interspeech.2025-2752](https://doi.org/10.21437/Interspeech.2025-2752). Target. [wiki: isca-rastogi25-imagsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25-imagsent/article.md) [wiki: isca-rastogi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25_interspeech/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Continuous Silent Speech Recognition using EEG.” *arXiv preprint*, 2020. arXiv:[2002.03851](https://arxiv.org/abs/2002.03851). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-silent-speech-recognition-using-eeg) [wiki: arxiv-2002.03851](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2002.03851/article.md)
3. <a id="ref-3"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 4338-4348. doi:[10.1109/TNSRE.2025.3625219](https://doi.org/10.1109/TNSRE.2025.3625219). arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
4. <a id="ref-4"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md)
5. <a id="ref-5"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; not cited by the target. [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
6. <a id="ref-6"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-to-Text Decoding and Zero-Shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
7. <a id="ref-7"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *arXiv preprint*, 2024. arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
8. <a id="ref-8"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
9. <a id="ref-9"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Prior. [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
10. <a id="ref-10"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025, 16. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior: first public as arXiv 2405.06459 (May 2024). [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md)
