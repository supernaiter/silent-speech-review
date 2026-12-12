# Disentangling Homophemes in Lip Reading using Perplexity Analysis

Souheil Fenghour, Daqing Chen, Perry Xiao, Kun Guo. arXiv preprint, 2020. [arXiv:2012.07528](https://arxiv.org/abs/2012.07528)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Broadcast sentences (LRS2) and ten OuluVS phrases | Benchmark corpus speech |  | – Not applicable (No training: the language model is used as released.) |
| M02 Teacher signal | None; no model is trained | Transcript labels |  | – Not applicable (No training step.) |
| M03 Train / calibrate | Pre-trained GPT used as released, no adaptation to LRS2 | Supervised training on the corpus |  | – Not applicable (No training step.) |
| M04 Use-time act | Offline; visemes from transcripts, no video | Offline video decoding |  | ● Standard (Perfect-input test of the word stage, as in Howell et al. 2016.) |
| M05 Sensing | None; no sensor input | Mouth-region video |  | – Not applicable (No video processed.) |
| M06 Decoding | Recursive lexicon segmentation, beam of 50 on sentence perplexity | Joint Viterbi or transducer search over a word network, 13 earlier unit-to-word decoders |  | ● Standard (Beam width called arbitrary; no other width reported.) |
| M07 Runtime aids | CMU dictionary candidates ranked by pre-trained GPT perplexity; COCA rank for one-word sentences | n-gram word model trained on corpus transcripts, 14 earlier unit-to-word decoders | 11 of 14 | ▲ Ahead (No earlier unit-to-word lip-reading decoder used a pre-trained language model; no n-gram baseline run.) |
| M08 Output | 13 Lee–Yook visemes plus silence | Viseme classes |  | ● Standard (Same unit set as the group's other work.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2 test, 1,243 sentences; references from transcripts | Official test split |  | ● Standard (Out-of-dictionary rate not reported.) |
| M12 Evaluation | One WER per scenario, no baseline converter | One run per system |  | ● Standard (No control converter on the same input.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (Run time of the search not given.) |

</details>

## Verdict

At first public (2020-11) the paper's 18.0% WER for turning the known visemes of the 1,243 LRS2 test sentences into words, boundaries given [[1]](#ref-1), had no earlier result on the same input and corpus ([concurrent]: 37% for a converter trained on LRS2 text [[2]](#ref-2)); the closest earlier perfect-input test, a word bigram on the constrained RM corpus, reached about 98% word accuracy [[3]](#ref-3), and today the same group's attention GRU reaches 9.9% mean WER on known LRS2 visemes against 19.1% for this GPT search on the same folds [[4]](#ref-4). Scoring dictionary candidates with a pre-trained GPT (M07) is ahead by design: none of the 14 earlier lip-reading decoders with a separate unit-to-word stage used a pre-trained language model (Appendix); the beam search over lexicon segmentations (M06) is standard. The strongest overreach is the input: no video is decoded, the visemes come from the transcripts (Sec. 3.1), yet the conclusion says "the speech of an individual can be successfully predicted" (Sec. 5); with 3.1% viseme errors the same search rises from 18.0% to 35.7% WER [[4]](#ref-4). With no bigram run on the same input, the abstract's "solution to the one-to-many mapping problem" is a demonstration, not a comparison.

## Against the field, component by component

### M07 Lexicon and language model: dictionary candidates ranked by GPT perplexity

**Usual approach:** Of 14 earlier lip-reading decoders that recover words from viseme or phoneme units in a separate stage, 11 use an HMM word network, bigram lattice or transducer with an n-gram trained on the corpus's own transcripts [[3]](#ref-3), [[5]](#ref-5), 1, the group's own uncited 2019 LSTM [[6]](#ref-6), learns the mapping from known visemes, and 2 do not name the word model; none uses a pre-trained language model (Appendix). End-to-end character decoders already used recurrent LMs on corpus text [[7]](#ref-7), [[8]](#ref-8). The paper swaps the in-domain n-gram for a GPT not trained on LRS2, with words proposed by the CMU Pronouncing Dictionary (Sec. 3.2).

**State of the art:** An attention GRU trained on LRS2 sentences (2021) [[4]](#ref-4) reaches 9.9 ± 0.7% WER from correct visemes with boundaries given, over five random 80/20 folds, where the GPT search scores 19.1 ± 0.9% (Table 4), about twice the GRU error<!--calc-->.

Testing a word stage on perfect viseme input is not new: on synthetic perfect features a word bigram trained on 5,000 in-domain RM sentences lifted word accuracy from 92% to about 98% with segmentation and homophenes resolved together (Sec. 8) [[3]](#ref-3); RM is a constrained task, so this does not rank the models. What is new is a general-domain pre-trained LM choosing among homophenous dictionary words; it appeared publicly days earlier inside the same group's [concurrent] system [[9]](#ref-9), which does not take the design away. Verdict: ahead by design. Its gain over the usual bigram is unknown, since no n-gram runs on the LRS2 input, and the later GRU trained on in-domain sentences beats the untrained GPT search by 9.2 points on matched input<!--calc-->.

The claim that visemes need no "pre-trained lexicons" (Sec. 1) sits beside a CMU lookup that supplies every output word (Sec. 3.2).

### M06 Processing: beam search over lexicon segmentations

**Usual approach:** The 11 statistical decoders above segment and disambiguate jointly by Viterbi or transducer search [[3]](#ref-3), [[5]](#ref-5). The paper segments by lexicon recursion, then keeps the 50 lowest-perplexity partial sentences (Sec. 3.5).

**State of the art:** The 2021 GRU takes a space token between words [[4]](#ref-4); for boundary-free conversion of LRS2 visemes the paper's 48.3% WER (Table 4) is the figure on record.

Dropping the boundaries takes WER from 18.0% to 48.3%, 2.7 times the error<!--calc-->. The authors show the beam dropping the correct bigram "stick to" (Sec. 4.2) and call its width "arbitrary" (Sec. 3.2); Table 4 holds width 50 alone. Verdict: standard, the usual two-stage layout.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Broadcast sentences (LRS2) and ten OuluVS phrases | Benchmark corpus speech | – | not applicable |
| M02 Training-only supervision | None; no model is trained | Transcript labels | – | not applicable |
| M03 Training and adaptation | Pre-trained GPT used as released, no adaptation to LRS2 | Supervised training on the corpus | – | not applicable |
| M04 Use-time action | Offline; visemes from transcripts, no video | Offline video decoding | – | standard |
| M05 Sensors | None; no sensor input | Mouth-region video | – | not applicable |
| M06 Processing and decoding | Recursive lexicon segmentation, beam of 50 on sentence perplexity | Joint Viterbi or transducer search over a word network, 13 earlier unit-to-word decoders | – | standard |
| M07 Lexicon and LM | CMU dictionary candidates ranked by pre-trained GPT perplexity; COCA rank for one-word sentences | n-gram word model trained on corpus transcripts, 14 earlier unit-to-word decoders (11) | 9.9% WER, attention GRU [[4]](#ref-4) | ahead |
| M08 Output | 13 Lee–Yook visemes plus silence | Viseme classes | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS2 test, 1,243 sentences; references from transcripts | Official test split | – | standard |
| M12 Evaluation | One WER per scenario, no baseline converter | One run per system | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- Lip reading without lips: visemes are produced from transcripts (Sec. 3.1), so 18.0% is a bound for a perfect viseme classifier. The authors say the model "should be adapted to deal with circumstances when visemes are misclassified" (Sec. 5). With 3.1% viseme errors the search reaches 35.7% WER (Table 7 of [[4]](#ref-4)); the [concurrent] full system with 4.6% viseme error reports 35.4% [[9]](#ref-9). A video-only model now reaches 12.6% LRS2 WER [[10]](#ref-10), below this converter on perfect visemes.
- GPT is credited without a control: Tables 4 and 5 hold only GPT runs; a bigram as in [[3]](#ref-3) on the same 1,243 sentences is the missing baseline.
- The OuluVS result is ten fixed phrases (Table 4), which says nothing about homophene disambiguation.

## What the field needs next

- M07: decode the same known LRS2 visemes with an in-domain n-gram transducer and with GPT, sharing lexicon and beam.
- M06: report WER against beam width without boundaries.
- M12: report WER against the viseme error rate of a real classifier.
- M11: report the out-of-dictionary rate of the LRS2 test vocabulary.

## Questions for the authors

- Which GPT weights and size were used?
- How are LRS2 test words missing from the CMU dictionary handled, and how many of the 6,660 word instances are affected?
- Was the beam width chosen while looking at LRS2 test results?
- Why is the 2019 LSTM converter neither cited nor run on the same LRS2 visemes?
- Should Sec. 1 call Scenario 1's boundaries known?

## Appendix: literature search

- M07 use-time-language-model-visual-speech. Inclusion rule (this review): lip-reading decoders, visual-only or audio-visual, first public before 2020-05, drawn from the viseme and homophene population of the lip-reading topic tables (41 records first public before 2021-08) and re-dated to this target, versions merged by real title, each labelled by how word sequences are recovered from unit sequences. Topic table counts: 119 unique studies slot-filled, 633 unique studies keyword matches in the main text (pattern match, upper bound) for sentence-level lip reading. This review: 41 records, 6 not prior (4 [concurrent], 1 [later], the target), 2 version pairs merged, 33 studies; 6 excluded as non-decoders (perception, analysis, preprocessing or overview); 27 decoders: 6 output units only, 8 output word or phrase classes or characters end to end, 13 recover words from units in a separate stage; one same-group prior outside the topic tables, cited in the [concurrent] system's references, is added [[6]](#ref-6), giving 14. Of the 14: HMM word network, bigram lattice or transducer with an n-gram model 11, recurrent network trained on the task's text 1, word model not named 2, pre-trained language model 0; perfect-input test of the word stage 2 [[3]](#ref-3), [[6]](#ref-6). Keyword check of the main texts for GPT, BERT or "pre-trained language model": 145 sentence-level lip-reading studies match, one of them first public before 2020-05, where the match is an author's given name; a recall sample of 30 keyword matches outside that population was drawn. Read in full: the target, [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10). Earlier reads of this topic table: [[11]](#ref-11), [[7]](#ref-7), [[12]](#ref-12), [[8]](#ref-8), [[13]](#ref-13), [[14]](#ref-14) (prior); [[2]](#ref-2) ([concurrent]); [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), [[18]](#ref-18), [[19]](#ref-19) ([later] lip-reading studies); [[20]](#ref-20) (a brain-to-text decoder outside this population). Known-item recall 0.86 (6 of 7 lip-reading decoders the target cites; the missed one is a word-level LRW study).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fenghour, S., Chen, D., Xiao, P., Guo, K. “Disentangling Homophemes in Lip Reading using Perplexity Analysis.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2012.07528](https://doi.org/10.48550/arXiv.2012.07528). arXiv:[2012.07528](https://arxiv.org/abs/2012.07528). Target. [wiki: arxiv-2012.07528](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.07528/article.md)
2. <a id="ref-2"></a>Peymanfard, J., Reza Mohammadi, M., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022, 1-5. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Concurrent; GRU viseme-to-character converter, 37% WER on known LRS2 visemes (M07). [concurrent] [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
3. <a id="ref-3"></a>Howell, D., Cox, S., Theobald, B. “Visual Units and Confusion Modelling for Automatic Lip-reading.” *Image and Vision Computing*, 2016, 51, 1-12. doi:[10.1016/j.imavis.2016.03.003](https://doi.org/10.1016/j.imavis.2016.03.003). Prior; word bigram resolving segmentation and homophenes from perfect viseme features on RM (M07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-units-and-confusion-modelling-for-automatic-lip-reading) [wiki: doi-10.1016-j.imavis.2016.03.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imavis.2016.03.003/article.md) [wiki: imavis-58310-visunits](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/imavis-58310-visunits/article.md)
4. <a id="ref-4"></a>Fenghour, S., Chen, D., Guo, K., Li, B., Xiao, P. “An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading.” *Sensors*, 2021, 21(23), 7890. doi:[10.3390/s21237890](https://doi.org/10.3390/s21237890). Same group; attention GRU converter against the GPT-based iterator on known LRS2 visemes (M07, M12). [later] [wiki: doi-10.3390-s21237890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21237890/article.md) [wiki: pmc-8659639-vis2word](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8659639-vis2word/article.md) [wiki: pmc-8659639-viseme2word](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8659639-viseme2word/article.md) [wiki: pmc-8659639-visemeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8659639-visemeword/article.md)
5. <a id="ref-5"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior; viseme and phoneme DNN-HMM with lexicon and bigram lattice rescoring (M07). [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md)
6. <a id="ref-6"></a>Fenghour, S., Chen, D., Xiao, P. “Decoder-Encoder LSTM for Lip Reading.” *Proceedings of the 8th International Conference on Software and Information Engineering (ICSIE)*, 2019, 162-166. doi:[10.1145/3328833.3328845](https://doi.org/10.1145/3328833.3328845). Same group, prior; encoder-decoder LSTM mapping known visemes to words (M07).
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018. arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Earlier read of the language-model topic table. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md) [wiki: isca-afouras18b-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [wiki: isca-afouras18b_deeplipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [wiki: isca-afouras18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md)
8. <a id="ref-8"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Earlier read of the language-model topic table. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
9. <a id="ref-9"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Same group; the converter applied to classified visemes on LRS2 (M12). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues) [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md) [wiki: ieee-9272286-vislrs2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9272286-vislrs2/article.md)
10. <a id="ref-10"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). LRS2 visual-only WER from video (M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
11. <a id="ref-11"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Earlier read of the language-model topic table. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
12. <a id="ref-12"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Earlier read of the language-model topic table. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
13. <a id="ref-13"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Earlier read of the language-model topic table. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
14. <a id="ref-14"></a>Gergen, S., Zeiler, S., Abdelaziz, A. H., Nickel, R., Kolossa, D. “Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR.” *Interspeech 2016*, 2016, 2135-2139. doi:[10.21437/Interspeech.2016-166](https://doi.org/10.21437/Interspeech.2016-166). Earlier read of the language-model topic table. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr) [wiki: isca-gergen16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gergen16_interspeech/article.md) [wiki: isca-gergen16-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gergen16-streamw/article.md)
15. <a id="ref-15"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Earlier read of the language-model topic table. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
16. <a id="ref-16"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Earlier read of the language-model topic table. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
17. <a id="ref-17"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech 2024*, 2024, 1920-1924. doi:[10.21437/Interspeech.2024-1918](https://doi.org/10.21437/Interspeech.2024-1918). arXiv:[2406.04432](https://arxiv.org/abs/2406.04432). Earlier read of the language-model topic table. [later] [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
18. <a id="ref-18"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction.” *arXiv preprint*, 2025. arXiv:[2507.18863](https://arxiv.org/abs/2507.18863). Earlier read of the language-model topic table. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction) [wiki: arxiv-2507.18863](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.18863/article.md)
19. <a id="ref-19"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *arXiv preprint*, 2025. arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). Earlier read of the language-model topic table. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/two-heads-are-better-than-one-audio-visual-speech-error-correction-with-dual-hypotheses) [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md) [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md)
20. <a id="ref-20"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). Earlier read of the language-model topic table (brain-to-text decoder). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models) [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M07/use-time-language-model-visual-speech.csv`](../../components/M07/use-time-language-model-visual-speech.csv): M07 topic "use-time-language-model-visual-speech", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 143, 4 read in full)


## More reviews in Lip & face video

- [A Silent Password Recognition Framework Based on Lip Analysis](../a-silent-password-recognition-framework-based-on-lip-analysis/) (2020). No shared measure: 96.2% on ten Arabic digits from its own 20-speaker corpus; it claims security against spoofing and onlookers but never tests an impostor or replayed video.
- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
