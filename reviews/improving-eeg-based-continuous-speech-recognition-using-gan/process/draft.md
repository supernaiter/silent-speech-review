# Improving EEG based continuous speech recognition using GAN

Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. · arXiv preprint · 2020 · [arXiv:2006.01260](https://arxiv.org/abs/2006.01260)

## Verdict

At full vocabulary (30 distinct sentences) the GAN-derived EEG features give 85.01% WER on data set A and 84.35% on data set B [[1]](#ref-1), level with the 87.7% and 84.9% of the same group's encoder pre-trained on acoustic and articulatory targets six months earlier, the only earlier result on these data [[2]](#ref-2) [concurrent]; over all 12 test sets they are lower on 5 and higher on 7, and no later work reports on these data<!--calc-->. The changed component, recognizer input taken from the generator of a GAN trained on two sentences, is ahead by design: none of 11 earlier neural sentence decoders takes its input from a separately trained network (Appendix). The claim that these features improve recognition does not hold as shown: the baseline column is copied from [[2]](#ref-2) rather than rerun, the GAN saw every recording of its two sentences with no stated exclusion of the test split (Sec. 4), and the full-vocabulary margins of 0.55 and 2.69 points rest on one run each<!--calc-->. "No additional sensor information" is the field's default rather than an advance: 10 of the 11 earlier decoders use no training-only speech target (Appendix). No run in the paper (Sec. 2-7) separates the adversarial objective from plain two-sentence pre-training or from the two extra feature dimensions.

## Against the field, component by component

### M06 Processing: recognizer input features

**Usual approach:** fixed signal-processing features with every trainable layer driven by the recognition target, 10 of 11 earlier neural sentence or unit-sequence decoders (Appendix), from band-power phone models on ECoG [[3]](#ref-3) [[4]](#ref-4) to the group's own KPCA-reduced EEG statistics fed to end-to-end recognizers [[5]](#ref-5). The paper instead feeds the recognizer the TCN output of a generator trained adversarially on two sentences (Sec. 2, Sec. 4).

**State of the art:** no later work reports on these data sets; the best value on them is the group's [concurrent] VAE features (2020), 84.22% WER on data set B at 180 test sentences [[6]](#ref-6), 0.13 points below this paper's 84.35%<!--calc-->.

The one earlier departure from the usual design, Brain2Char (arXiv, September 2019), shapes its encoder with acoustic and articulatory losses that are "only used at training time" [[7]](#ref-7). The group's own earlier paper trains GAN and WGAN models on EEG, but to regress MFCC, not to feed a recognizer [[5]](#ref-5). None of the 11 prior decoders takes recognizer features from an adversarially trained network (Appendix), so the design is new; three [concurrent] decoders then tried regression, VAE and image-pretrained front ends (Appendix), and the [concurrent] Makin et al. adopted a training-only MFCC target [[8]](#ref-8). Verdict: ahead, by design.

The gain is a separate question. Against the [concurrent] comparator the GAN features lose by up to 3.34 points (data set A, 105 test sentences: 80.88% against 77.54%), and against its variant with two extra frozen recurrent layers, 85.33% at 30 distinct sentences on data set A [[2]](#ref-2), the full-vocabulary lead shrinks to 0.32 points<!--calc-->. The generator is a two-class classifier (Sec. 4) whose features are fitted to two of the thirty test sentences. The authors themselves note that GANs are "extremely difficult to train" (Sec. 2) and plan to add a CTC loss to the generator (Sec. 8).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | First 30 USC-TIMIT sentences read aloud, data sets A and B | Prompted sentences | – | standard |
| M02 Training-only supervision | Sentence labels; two-sentence labels for the GAN | Text labels only | – | standard |
| M03 Training and adaptation | Per data set, recordings pooled over subjects | Per-subject or pooled training | – | standard |
| M04 Use-time action | Overt reading aloud | Overt speech | – | standard |
| M05 Sensors | 31 wet EEG channels, five statistics each, KPCA to 30 | Scalp EEG montage | – | standard |
| M06 Processing and decoding | 32-dim TCN output of a GAN generator trained on two sentences, then CTC | Fixed features, recognition target only (10) | 84.22% WER, data set B, 180 sentences, VAE features (2020) [[6]](#ref-6) [concurrent] | ahead |
| M07 Lexicon and LM | External LM as in the comparator; corpus and weight not given | Word-level LM | – | not reported |
| M08 Output | Characters, then words | Words or characters | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompted text | – | standard |
| M12 Evaluation | Random 80/20 split; copied baseline; one run each | Random split by recording | – | not reported |
| M13 Device and cost | Offline analysis | Offline lab study | – | not applicable |

## Where the claims outrun the evidence

- The claim of superior performance over the baseline in every case (Sec. 7) rests on numbers that equal, in all 12 rows, the random-initialization column of the comparator paper (Tables 1 and 2 here; Tables I and II of [[2]](#ref-2)). The baseline is another paper's run; the text says the splitting method matches (Sec. 4), not the split or the seed.
- The GAN was trained on all 102 recordings of the first two sentences of both data sets (Sec. 4). The paper does not say these were limited to the training split; with a random 80/20 split, about a fifth of them would be test recordings whose EEG shaped the features<!--calc-->.
- The same two-sentence pool is 102 recordings here (Sec. 4) and 108 in the [concurrent] VAE paper by the same authors [[6]](#ref-6).
- Every test sentence also occurs in training: the data sets repeat 30 prompts ([[2]](#ref-2), section IV) and the split is by recording (Sec. 4). Removing the language model raised error rates by about 5 to 10 points in the comparator paper [[2]](#ref-2), so WER mixes EEG information with the language prior.

## What the field needs next

- M06: the generator retrained with cross-entropy and with the adversarial loss on training-split recordings only, at matched 32 dimensions, with several seeds, against a rerun baseline on the same split.
- M02: the same comparison against an encoder shaped jointly by a training-only acoustic target on these data, the design of [[7]](#ref-7).
- M12: a sentence-disjoint test and decoding without the language model, so that a feature gain can be read as EEG information.

## Questions for the authors

- Were the 102 GAN-training recordings restricted to the training split of each data set?
- Were the baseline values rerun, or taken from the earlier paper, and is the random split the same one?
- Why does the same two-sentence pool count 102 recordings here and 108 in the VAE paper?
- What text trained the external language model, and with what weight?
- How many runs underlie each table cell, and what is their spread?

## Appendix: literature search

**M06, topic neural-sentence-recognizer-learned-input-features (recognizer input features in neural sentence decoders).** Inclusion rule: decoders that map neural recordings (scalp EEG, MEG, ECoG, intracortical) to a sequence of linguistic units or to the identity of a spoken, heard or imagined sentence or phrase, plus every such decoder the target cites; the design compared is how the recognizer's input is formed: (a) fixed features with all trainable layers driven by the recognition target, (b) an encoder shaped by a training-only speech target, (c) features from a separately trained network with another objective. Synthesis judged only by listeners, isolated-unit classification, attention or envelope decoding, analyses, reviews, corpora and tools are excluded; versions count once; prior = first public before 2019-11, [concurrent] 2019-11 to 2020-11.

- Counts: slot-filled 7,345 unique studies; keyword matches 429 unique studies (535 records); every record received an include or exclude decision, plus Makin et al. and two decoders from the target's reference list. Included: 11 prior and 9 [concurrent] studies after merging versions; one prior study, the group's EUSIPCO 2019 recognizer, has no record and is labelled from the comparator paper's account.
- Usual design at the target date: (a) in 10 of 11 prior studies (confirmed); (b) in 1, Brain2Char [[7]](#ref-7); (c) in 0, and none with an adversarial objective. Among the 9 [concurrent] studies: (b) in 2 [[2]](#ref-2) [[8]](#ref-8); (c) in 3, including [[6]](#ref-6); (a) in 4.
- Read in full: the target and [[2]](#ref-2); read at the design or result passage: [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8).
- State of the art on the target's data: 84.22% WER, data set B, 180 test sentences [[6]](#ref-6) [concurrent]; no later result on these data sets.
- Known-item recall: 3 of 3 (the two decoders the target cites that have a record, and the same group's VAE paper).

## References

Numbered by first citation. BibTeX in the same order and keys: [improving-eeg-based-continuous-speech-recognition-using-gan.bib](improving-eeg-based-continuous-speech-recognition-using-gan.bib).

1. <a id="ref-1"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Improving EEG based continuous speech recognition using GAN.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2006.01260](https://doi.org/10.48550/arXiv.2006.01260). arXiv:[2006.01260](https://arxiv.org/abs/2006.01260). Target; arXiv v1 2020-05-29. [wiki: arxiv-2006.01260-eeggan](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01260-eeggan/article.md)
2. <a id="ref-2"></a>Krishna, G., Tran, C., Carnahan, M., Han, Y., Tewfik, A. H. “Improving EEG based Continuous Speech Recognition.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1911.11610](https://doi.org/10.48550/arXiv.1911.11610). arXiv:[1911.11610](https://arxiv.org/abs/1911.11610). Concurrent; the target's comparator and source of its data sets (ref. [1]). [concurrent] [wiki: arxiv-1911.11610-impeegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11610-impeegasr/article.md)
3. <a id="ref-3"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). Prior; fixed band-power features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: pmc-4464168-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md)
4. <a id="ref-4"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; fixed high-gamma features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)
5. <a id="ref-5"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1908.05743](https://doi.org/10.48550/arXiv.1908.05743). arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; same group, ref. [8] of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg) [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2006.02902](https://doi.org/10.48550/arXiv.2006.02902). arXiv:[2006.02902](https://arxiv.org/abs/2006.02902). Concurrent; same group, VAE features on data set B. [concurrent] [wiki: arxiv-2006.02902-eegvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.02902-eegvae/article.md)
7. <a id="ref-7"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). Prior; arXiv:1909.01401 (2019-09); encoder shaped by training-only acoustic and articulatory losses. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
8. <a id="ref-8"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Concurrent; auxiliary MFCC loss on the encoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
