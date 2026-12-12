# Improving Speaker-Independent Lipreading with Domain-Adversarial Training

Wand, M., Schmidhuber, J. · Interspeech 2017 · 2017 · [doi:10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421) · [arXiv:1708.01565](https://arxiv.org/abs/1708.01565)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID read sentences | Read corpus speech |  | ● Standard (Existing corpus.) |
| M02 Teacher signal | Word labels; speaker labels | Text labels |  | ● Standard (Speaker labels reviewed under M03.) |
| M03 Train / calibrate | Reversed-gradient speaker classifier, untranscribed target video | Per-speaker normalisation named, of 161 | 35 of 161 | ▲ Ahead (First reversed-gradient speaker removal in visual speech; paired-test gain over 10 evaluation speakers.) |
| M04 Use-time act | Offline word clips | Offline clips |  | ● Standard (Unchanged.) |
| M05 Sensing | 40x40 grayscale mouth crops | Mouth RoI |  | ● Standard (As in the 2016 lipreader.) |
| M06 Decoding | FC with dropout + LSTM, last-frame softmax | Published backbones |  | ● Standard (As in the 2016 lipreader.) |
| M07 Runtime aids | None; closed 51-word softmax | Closed vocabulary |  | ● Standard (No LM needed for isolated words.) |
| M08 Output | 51 word classes | Words |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID word annotations | Corpus annotations |  | ● Standard (Unchanged.) |
| M12 Evaluation | Development/evaluation speakers, paired t-tests | Speaker-independent test named, of 161 | 69 of 161 | ● Standard (Split and paired tests of the 2016 lipreader; six tests uncorrected.) |
| M13 Hardware & limits | Offline; per-speaker joint retraining | Offline |  | – Not applicable (Offline study; retraining cost raised under claims.) |

</details>

## Verdict

At publication the headline had no shared measure: on 51 GRID words with one source speaker and 50 untranscribed target sequences, accuracy on held-out speakers rose from 18.7% to 24.1% over the same network without the adversary [[1]](#ref-1); the one earlier lipreader adapted to a held-out speaker used fMLLR on RM sentences [[2]](#ref-2), and today's unseen-speaker GRID results are sentence error rates with 29 training speakers, 6.99% WER with unlabelled adaptation [[3]](#ref-3) and 6.23 with no target data [[4]](#ref-4), so no number carries over. Speaker adaptation (M03) is ahead by design as the first reversed-gradient speaker removal in visual speech (Appendix): the closest earlier designs are fMLLR adaptation of a lipreader to the held-out speaker [[2]](#ref-2), the group's unsupervised MLLR for EMG sessions [[5]](#ref-5) and acoustic recognizers trained against labelled noise conditions [[6]](#ref-6), [[7]](#ref-7), and it carries gradient reversal [[8]](#ref-8) to visual speech. The headline overreaches: "around 40%" with 15 to 20 seconds is a development figure (40.0%, Table 3; 28.9% on evaluation speakers, Table 4), and with four or eight source speakers the 50-sequence gains are 5.3% and 1.1% relative and not significant, as the authors concede (Sec. 5.4). Both arms z-normalise each speaker over its own training set (Sec. 3), and the paper neither runs nor cites fMLLR or speaker adaptive training [[2]](#ref-2), the established adaptation for lipreading, so the adversary is shown to add to normalisation, not to beat established adaptation.

## Against the field, component by component

### M03 Training and adaptation: adversarial speaker removal from untranscribed target video

**Usual approach:** Earlier lip-reading decoders met speaker variation with per-speaker normalisation (named by 35 of 161) or MLLR or MAP (9 of 161) (Appendix), as in MAP then MLLR adaptation of audio-visual HMMs [[9]](#ref-9) and per-speaker MLLR [[10]](#ref-10); the nearest earlier design, fMLLR applied to the held-out speaker's video, is outside that count [[2]](#ref-2), and a [concurrent] study takes it to 24.57% from 19.56% speaker-independent word accuracy on TCD-TIMIT [[11]](#ref-11). The paper keeps normalisation and adds a reversed-gradient speaker branch at the second feedforward layer (Sec. 4).

**State of the art:** On unseen GRID speakers (LipNet split), [later] LSHUC (2023) goes from 9.59% to 6.99% sentence WER with unsupervised adaptation and to 3.59% with about 5 minutes of labelled data [[3]](#ref-3); [later] SIFLip (2025) reports 6.23 with a gradient-reversal speaker branch and no target data [[4]](#ref-4). The paper's best, 49.3% word accuracy on isolated words with eight source speakers (Table 4), shares no unit or split with them.

Of 15 studies across all signals besides the target, the 3 earlier ones use no identity adversary; all 12 that do are [later], and 8 of them name gradient reversal, including the authors' EMG version [[12]](#ref-12) and lip-to-speech [[13]](#ref-13) (Appendix). Acoustic recognition had it first, with labelled noise domains [[6]](#ref-6), [[7]](#ref-7); an unlabelled-target version is [concurrent] [[14]](#ref-14). Within non-acoustic decoders the design is new, and its gain is significant in a paired test over ten evaluation speakers (p = 0.0030, Table 4) and appears in eight of nine development pairs (Sec. 5.3): ahead. What stays unshown is the mechanism: no speaker accuracy of the shared layer is reported (Secs. 4-6), so speaker removal is not separated from the regularising effect of extra target frames.

### M12 Evaluation: six uncorrected significance tests

**Usual approach:** 5 of 161 earlier lip-reading decoders name a paired test and 1, the authors' 2016 lipreader [[15]](#ref-15), separates development from evaluation speakers (Appendix); the paper keeps both (Sec. 3, Sec. 5.4).

**State of the art:** [Later] LSHUC (2023) holds out four GRID speakers and reports per-speaker WER without a test [[3]](#ref-3); the paper has more speakers and tests but no per-speaker values (Table 4), so neither dominates.

This undoes one conclusion: the authors report significant gains for every full-target-data condition (Sec. 5.4), but six one-tailed tests run uncorrected, and at 0.05/6 (Bonferroni; Holm gives the same) the four- and eight-speaker results (p = 0.0261 and 0.0266) no longer pass<!--calc-->. Only the one-source-speaker gains (p = 0.0030 and 0.0045) survive the correction<!--calc-->. Verdict standard: the split and paired tests beat the field's habit; the correction is missing.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Read corpus speech | – | standard |
| M02 Training-only supervision | Word labels; speaker labels | Text labels | – | standard |
| M03 Training and adaptation | Reversed-gradient speaker classifier, untranscribed target video | Per-speaker normalisation named, of 161 (35) | – | ahead |
| M04 Use-time action | Offline word clips | Offline clips | – | standard |
| M05 Sensors | 40x40 grayscale mouth crops | Mouth RoI | – | standard |
| M06 Processing and decoding | FC with dropout + LSTM, last-frame softmax | Published backbones | – | standard |
| M07 Lexicon and LM | None; closed 51-word softmax | Closed vocabulary | – | standard |
| M08 Output | 51 word classes | Words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | GRID word annotations | Corpus annotations | – | standard |
| M12 Evaluation | Development/evaluation speakers, paired t-tests | Speaker-independent test named, of 161 (69) | – | standard |
| M13 Device and cost | Offline; per-speaker joint retraining | Offline | – | not applicable |

## Where the claims outrun the evidence

- "smaller but still substantial" (Abstract) for multi-speaker training holds only with all 5,490 target sequences; with 50 sequences the evaluation gains are 5.3% (p = 0.1367) and 1.1% (p = 0.3555) relative (Table 4).
- The 15 to 20 seconds probably understate the target data: normalisation statistics come from each speaker's training set (Sec. 3), and the reduced condition is not said to use only the 50 sequences.

## What the field needs next

- M03: adversarial removal against labelled fine-tuning and fMLLR adaptation at matched target amounts (15 s, 1 min, 5 min) on the LipNet unseen-speaker split [[3]](#ref-3), [[4]](#ref-4).
- M12: per-speaker results with multiple-comparison control, and partitions that keep the words of one sentence together.

## Questions for the authors

- How were the 50 target sequences chosen, and were the target's normalisation statistics computed from them or from all its training data?
- How many runs and seeds stand behind each Table 4 mean?
- Can words of one sentence fall into both training and test?
- How long does retraining take per target speaker?

## Appendix: literature search

- M03, topic adversarial-speaker-removal-from-signal-encoder. Inclusion rule: non-acoustic speech decoders whose encoder is trained against a speaker, subject or session classifier (gradient reversal, confusion or entropy loss, mutual-information penalty, identity/content split); generated-audio discriminators, plain multi-speaker training, talking-face generation and evaluation-only speaker classifiers excluded; dated against 2017-08. Counts: 1,526 slot-filled unique studies; 17 unique studies by keyword matches, the target included: 3 prior (no identity adversary), 0 [concurrent], 12 [later] (8 naming gradient reversal or domain-adversarial training), plus the target and one excluded talking-face study. Keyword matches for the design phrases over all signals: 123 records (91 unique studies), 0 prior. Read: [[2]](#ref-2) (prior, lip reading), [[5]](#ref-5) (prior), [[6]](#ref-6) (prior, acoustic), [[4]](#ref-4) (state of the art); also in the table: [[13]](#ref-13). Reference-list priors: [[16]](#ref-16), [[17]](#ref-17) (normalisation, Sec. 2), [[18]](#ref-18), [[19]](#ref-19), [[20]](#ref-20) (credited origin of the adversarial objective, Sec. 4). Known-item recall 1.0.
- M03, topic visual-speech-speaker-adaptation. Inclusion rule: one filtered lip-reading decoder population dated against 2017-08 (161 prior, 31 [concurrent], 661 [later], 13 date unresolved), classified by the adaptation design its main text names; mention counts, upper bounds. Prior: normalisation 35, speaker adaptation named 16, MLLR or MAP 9, embeddings or adaptors 2, fine-tuning on target speaker 0, adaptation from unlabelled target data 0 in the collection and 1 outside it [[2]](#ref-2), adversarial removal 0; GRID named 18. [Concurrent]: adversarial removal 0; speaker adaptive training with fMLLR [[11]](#ref-11). [Later]: adversarial removal 21, adaptors 70. Counts: 1,526 slot-filled; 76 unique studies by keyword matches. Read: [[3]](#ref-3) (state of the art); also in the table: [[9]](#ref-9), [[10]](#ref-10), [[21]](#ref-21), [[22]](#ref-22). Known-item recall 1.0.
- M12, topic lipreading-speaker-dependence-protocol. Inclusion rule: the same population, classified by partition, variability or significance, paired tests, development speakers and chance level. Prior: speaker-independent 69, speaker-dependent 54, variability or significance 55, paired test 5, development speakers 1, chance level 9. Counts: 6,960 slot-filled; 975 unique studies by keyword matches. Read: [[15]](#ref-15) (prior), [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md)
2. <a id="ref-2"></a>Almajai, I., Cox, S., Harvey, R., Lan, Y. “Improved Speaker Independent Lip Reading Using Speaker Adaptive Training and Deep Neural Networks.” *Proc. IEEE ICASSP 2016*, 2016, 2722-2726. doi:[10.1109/ICASSP.2016.7472172](https://doi.org/10.1109/ICASSP.2016.7472172). Speaker adaptive training with per-speaker fMLLR applied to the held-out test speaker; visual-only RM sentences, 12-fold leave-one-speaker-out.
3. <a id="ref-3"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). GRID unseen speakers, LipNet split; unsupervised and labelled adaptation. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
4. <a id="ref-4"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Gradient-reversal speaker branch plus visual-text alignment on GRID unseen speakers, no target data. [later] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
5. <a id="ref-5"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). Same group; unsupervised MLLR session adaptation of an EMG recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
6. <a id="ref-6"></a>Shinohara, Y. “Adversarial Multi-Task Learning of Deep Neural Networks for Robust Speech Recognition.” *Proc. Interspeech 2016*, 2016, 2369-2372. doi:[10.21437/Interspeech.2016-879](https://doi.org/10.21437/Interspeech.2016-879). Acoustic DNN trained against a 17-class noise-condition classifier; labelled domains, no target data.
7. <a id="ref-7"></a>Serdyuk, D., Audhkhasi, K., Brakel, P., Ramabhadran, B., Thomas, S., Bengio, Y. “Invariant Representations for Noisy Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1612.01928](https://arxiv.org/abs/1612.01928). Adversarial invariance to labelled noise conditions in acoustic recognition.
8. <a id="ref-8"></a>Ganin, Y., Lempitsky, V. “Unsupervised Domain Adaptation by Backpropagation.” *Proc. ICML 2015*, 2015, 1180-1189. arXiv:[1409.7495](https://arxiv.org/abs/1409.7495). Gradient reversal against a domain classifier; the method the target applies (its ref. [12]).
9. <a id="ref-9"></a>Potamianos, G., Neti, C. “Automatic Speechreading of Impaired Speech.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> MAP then MLLR adaptation of speaker-independent audio-visual HMMs to one subject. [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md) [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md)
10. <a id="ref-10"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Per-speaker MLLR of visual HMMs. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
11. <a id="ref-11"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Speaker-independent TCD-TIMIT lipreading with SAT/fMLLR. [concurrent] [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md)
12. <a id="ref-12"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). Same group; the design carried to EMG recording sessions. [later] [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
13. <a id="ref-13"></a>Oneata, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *Proc. 29th European Signal Processing Conference (EUSIPCO 2021)*, 2021, 46-50. doi:[10.23919/EUSIPCO54536.2021.9616266](https://doi.org/10.23919/EUSIPCO54536.2021.9616266). arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Gradient-reversal speaker loss on a GRID lip encoder for synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
14. <a id="ref-14"></a>Sun, S., Zhang, B., Xie, L., Zhang, Y. “An unsupervised deep domain adaptation approach for robust speech recognition.” *Neurocomputing*, 2017, 257, 79-87. doi:[10.1016/j.neucom.2016.11.063](https://doi.org/10.1016/j.neucom.2016.11.063). Gradient-reversed domain classifier with unlabelled target-domain audio. [concurrent]
15. <a id="ref-15"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *Proc. IEEE ICASSP 2016*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Same group; the lipreader and the development/evaluation speaker protocol the target reuses. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
16. <a id="ref-16"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The Challenge of Multispeaker Lip-reading.” *Proc. AVSP 2008*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> The target's ref. [28]. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
17. <a id="ref-17"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. AVSP 2010*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> The target's ref. [29]. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
18. <a id="ref-18"></a>Wang, J., Hahm, S. “Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training.” *Proc. Interspeech 2015*, 2015, 2415-2419. doi:[10.21437/Interspeech.2015-522](https://doi.org/10.21437/Interspeech.2015-522). EMA silent speech; Procrustes matching and speaker adaptive training; the target's ref. [18]. [wiki: isca-wang15g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g_interspeech/article.md) [wiki: isca-wang15g-spkindep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g-spkindep/article.md)
19. <a id="ref-19"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. BIOSIGNALS 2011*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). Same group; the target's ref. [41]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
20. <a id="ref-20"></a>Schmidhuber, J. “Learning Factorial Codes by Predictability Minimization.” *Neural Computation*, 1992, 4(6), 863-879. doi:[10.1162/neco.1992.4.6.863](https://doi.org/10.1162/neco.1992.4.6.863). Credited by the target as the origin of the adversarial objective (ref. [39]).
21. <a id="ref-21"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-Reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors fed to the hidden layers; GRID speakers 1, 2, 20, 22 held out. [later] [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
22. <a id="ref-22"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC speaker adaptive training in an audio-visual recognizer. [later] [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation-2026-12-11.md`](evaluation-2026-12-11.md): independent evaluation by a second reviewer
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/adversarial-speaker-removal-from-signal-encoder.csv`](../../components/M03/adversarial-speaker-removal-from-signal-encoder.csv): M03 topic "adversarial-speaker-removal-from-signal-encoder", every candidate paper with its decision (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- [`components/M03/visual-speech-speaker-adaptation.csv`](../../components/M03/visual-speech-speaker-adaptation.csv): M03 topic "visual-speech-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/) (2017). No shared benchmark: 23% word recognition on its own Spanish split. Its automatic viseme vocabulary repeats a 2015 confusion-merging method, and the word scores have no stated lexicon.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [End-To-End Visual Speech Recognition With LSTMs](../end-to-end-visual-speech-recognition-with-lstms/) (2017). Top result on the standard CUAVE speaker split (78.6% vs 68.7%) and first on the OuluVS2 12-speaker split; the large gain from its difference-image stream rests on one run per setting.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
