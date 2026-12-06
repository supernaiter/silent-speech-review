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
| M02 Teacher signal | Word labels; speaker labels for the adversary | Text labels |  | ● Standard (Speaker labels reviewed under M03.) |
| M03 Train / calibrate | Gradient-reversed speaker classifier on untranscribed target video | Mean normalisation named, of 161 | 35 of 161 | ▲ Ahead (0 of 161 lip-reading priors; gain repeats over 10 evaluation speakers.) |
| M04 Use-time act | Offline word clips | Offline clips |  | ● Standard (Unchanged.) |
| M05 Sensing | 40x40 grayscale mouth crops | Mouth RoI |  | ● Standard (As in the 2016 lipreader.) |
| M06 Decoding | FC with dropout + LSTM, last-frame softmax | Published backbones |  | ● Standard (As in the 2016 lipreader.) |
| M07 Runtime aids | None; closed 51-word softmax | Closed vocabulary |  | ● Standard (No LM needed for isolated words.) |
| M08 Output | 51 word classes | Words |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID word annotations | Corpus annotations |  | ● Standard (Unchanged.) |
| M12 Evaluation | Development/evaluation speakers, paired t-tests | Speaker-independent test named, of 161 | 69 of 161 | ● Standard (Protocol of the 2016 lipreader.) |
| M13 Hardware & limits | Offline; per-speaker joint retraining | Offline |  | – Not applicable (Offline study; retraining cost raised under claims.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes speaker adaptation (M03): a GRID word lipreader is retrained against a gradient-reversed speaker classifier fed with untranscribed target-speaker video, carrying the method of Ganin and Lempitsky [[2]](#ref-2) to visual speech. M03 is ahead for non-acoustic decoders: none of the 161 prior lip-reading decoders names adversarial speaker removal and the full-text check finds no prior study with the design (Appendix), while acoustic recognition had adversarial domain removal before it [[3]](#ref-3), [[4]](#ref-4); the gain repeats over 10 held-out evaluation speakers with paired tests (Table 4). The protocol (M12) is standard, taken from the authors' 2016 lipreader [[5]](#ref-5). The headline overreaches: "around 40%" with 15 to 20 seconds is a development figure (40.0%, Table 3); on evaluation speakers it is 28.9%, 18.7% to 24.1% word accuracy (+5.4 points, inference; Table 4), and with four or eight source speakers those gains are not significant, as the authors concede (Sec. 5.4). Both arms z-normalise each speaker over its own training set (Sec. 3), so the paper shows the adversary adds to normalisation, not that it beats MLLR-style adaptation or fine-tuning on the same data.

## Against the field, component by component

### M03 Training and adaptation: adversarial speaker removal from untranscribed target video

**Usual approach:** Of 161 prior lip-reading decoders, 35 name feature or speaker mean normalisation and 9 MLLR or MAP (pattern match, Appendix), as in MAP then MLLR adaptation of audio-visual HMMs to one subject [[6]](#ref-6) and per-speaker MLLR [[7]](#ref-7); the authors cite normalisation as the prior remedy (Sec. 2) [[8]](#ref-8), [[9]](#ref-9) and articulatory speaker adaptive training [[10]](#ref-10). Normalisation uses unlabelled target frames too (Sec. 3); 0 priors name an adversary. The paper retrains the whole network with a speaker branch at the second feedforward layer (Sec. 4).

**State of the art:** [Later] LSHUC (2023) reaches 6.99% WER on GRID unseen speakers with unsupervised adaptation and 3.59% with about 5 minutes of labelled data, from 9.59% [[11]](#ref-11); [later] SIFLip (2025) reports 6.23 with a gradient-reversal branch plus visual-text alignment and no target data (Table 1 labels the column CER, the text WER) [[12]](#ref-12). The paper's best is 49.3% word accuracy on isolated words with 8 source speakers (Table 4); speakers, unit and target data differ, so no gap follows (inference).

Across signals, 16 unique studies match the identity-adversary pattern besides the target (Appendix): the 3 prior use no adversary; 12 are [later], 8 naming gradient reversal, among them the authors' EMG version [[13]](#ref-13) and lip-to-speech [[14]](#ref-14). Deciding priors: the group's unsupervised MLLR for EMG sessions, 13.5% relative WER gain from untranscribed data [[15]](#ref-15), and an acoustic recognizer trained against a 17-class labelled noise adversary [[3]](#ref-3), not cited; an unlabelled-target acoustic version is [concurrent] [[16]](#ref-16). The boundary is the published rule for non-acoustic decoders; new within it is an identity adversary fed with target-speaker video. Verdict ahead (Appendix); the mechanism is not shown, as no speaker accuracy of the shared layer is reported (Secs. 4-6).

### M12 Evaluation: development and evaluation speakers, paired tests

**Usual approach:** Of 161 prior decoders, 69 name speaker-independent and 54 speaker-dependent evaluation; 5 name a paired test and 1 development speakers, the authors' 2016 lipreader [[5]](#ref-5) (pattern match, Appendix). The paper keeps it: s1 to s9 tune, s10 to s19 are held back, one-tailed paired t-tests (Sec. 3, Sec. 5.4).

**State of the art:** [Later] LSHUC (2023) holds out four GRID speakers (LipNet split) and reports per-speaker WER but no test [[11]](#ref-11); the paper has ten evaluation speakers and paired tests but no per-speaker values or spread (Table 4). Neither dominates.

Whether words of one sentence cross the random partitions is not stated (Sec. 3). Six one-tailed tests run uncorrected; at 0.05/6 the four- and eight-speaker results with all target data (p = 0.0261, 0.0266) fail, and the ten configurations share source speakers with no seeds stated, mixing training and speaker variance (inference). Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Read corpus speech | – | standard |
| M02 Training-only supervision | Word labels; speaker labels for the adversary | Text labels | – | standard |
| M03 Training and adaptation | Gradient-reversed speaker classifier on untranscribed target video | Mean normalisation named, of 161 (pattern match 35) | [[11]](#ref-11) (2023): GRID unseen 6.99% WER, untranscribed adaptation | ahead |
| M04 Use-time action | Offline word clips | Offline clips | – | standard |
| M05 Sensors | 40x40 grayscale mouth crops | Mouth RoI | – | standard |
| M06 Processing and decoding | FC with dropout + LSTM, last-frame softmax | Published backbones | – | standard |
| M07 Lexicon and LM | None; closed 51-word softmax | Closed vocabulary | – | standard |
| M08 Output | 51 word classes | Words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | GRID word annotations | Corpus annotations | – | standard |
| M12 Evaluation | Development/evaluation speakers, paired t-tests | Speaker-independent test named, of 161 (pattern match 69) | [[11]](#ref-11) (2023): LipNet split, 4 test speakers, per-speaker WER | standard |
| M13 Device and cost | Offline; per-speaker joint retraining | Offline | – | not applicable |

## Where the claims outrun the evidence

- "around 40%, which is highly significant" (Sec. 7) joins development gains (42.0%, 40.0%, Table 3) to evaluation tests, where the gains are 35.8% and 28.9% (Table 4).
- "smaller but still substantial" (Abstract) for multi-speaker training holds only with all 5,490 target sequences; with 50 sequences the evaluation gains are 5.3% (p = 0.1367) and 1.1% (p = 0.3555) relative (Table 4).
- The 15 to 20 seconds exclude the target's normalisation statistics, computed over its training set (Sec. 3) (inference).
- Improving "continuously" in use (Sec. 5.4) means retraining the joint network per speaker; no cost is given.

## What the field needs next

- M03: adversarial removal against labelled fine-tuning and MLLR-style adaptation at matched target amounts (15 s, 1 min, 5 min) on the LipNet unseen split [[11]](#ref-11), [[12]](#ref-12).
- M03: a speaker probe on the shared layer.
- M12: per-speaker results with multiple-comparison control and partitions that keep words of one utterance together.

## Questions for the authors

- How were the 50 target sequences chosen, and were the target's normalisation statistics computed from them or from all its training data?
- How many runs and seeds stand behind each Table 4 mean?
- Can words of one sentence fall into both training and test?
- How long does retraining take per target speaker?

## Appendix: literature search

- M03, topic adversarial-speaker-removal-from-signal-encoder. Inclusion rule: non-acoustic speech decoders whose encoder is trained against a speaker, subject or session classifier (gradient reversal, confusion or entropy loss, mutual-information penalty, identity/content split); generated-audio discriminators, plain multi-speaker training, talking-face generation and evaluation-only speaker classifiers excluded; dated against 2017-08. Ledger counts: 1,526 slot-filled unique studies; 17 unique studies by pattern match, the target included: 3 prior (no identity adversary), 0 [concurrent], 12 [later] (8 naming gradient reversal or domain-adversarial training; the earlier count of 6 of 18 used a narrower phrase set), plus the target and one excluded talking-face study. Full-text pattern over all signals: 123 matching records (91 unique studies), 0 prior. Read: [[15]](#ref-15) (prior), [[3]](#ref-3) (prior, acoustic), [[12]](#ref-12) (state of the art); also in the table: [[14]](#ref-14). Reference-list priors: [[10]](#ref-10), [[17]](#ref-17), [[18]](#ref-18) (credited origin of the adversarial objective, Sec. 4). Known-item recall 1.0.
- M03, topic visual-speech-speaker-adaptation. Inclusion rule: one filtered lip-reading decoder population dated against 2017-08 (161 prior, 31 [concurrent], 661 [later], 13 date unresolved), classified by the adaptation design its text names; mention counts, upper bounds. Prior: normalisation 35, speaker adaptation named 16, MLLR or MAP 9, embeddings or adaptors 2, fine-tuning on target speaker 0, adversarial removal 0; GRID named 18. [Concurrent]: adversarial removal 0. [Later]: adversarial removal 21, adaptors 70. Ledger: 1,526 slot-filled; 76 unique studies by pattern match. Read: [[11]](#ref-11) (state of the art); also in the table: [[6]](#ref-6), [[7]](#ref-7), [[19]](#ref-19), [[20]](#ref-20). Known-item recall 1.0.
- M12, topic lipreading-speaker-dependence-protocol. Inclusion rule: the same population, classified by partition, variability or significance, paired tests, development speakers and chance level. Prior: speaker-independent 69, speaker-dependent 54, variability or significance 55, paired test 5, development speakers 1, chance level 9. Ledger: 6,960 slot-filled; 975 unique studies by pattern match. Read: [[5]](#ref-5) (prior), [[11]](#ref-11). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Target. [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md)
2. <a id="ref-2"></a>Ganin, Y., Lempitsky, V. “Unsupervised Domain Adaptation by Backpropagation.” *Proc. ICML 2015*, 2015, 1180-1189. arXiv:[1409.7495](https://arxiv.org/abs/1409.7495). Gradient reversal against a domain classifier; the method the target applies (its ref. [12]).
3. <a id="ref-3"></a>Shinohara, Y. “Adversarial Multi-Task Learning of Deep Neural Networks for Robust Speech Recognition.” *Proc. Interspeech 2016*, 2016, 2369-2372. doi:[10.21437/Interspeech.2016-879](https://doi.org/10.21437/Interspeech.2016-879). Acoustic DNN trained against a 17-class noise-condition classifier; labelled domains, no target data.
4. <a id="ref-4"></a>Serdyuk, D., Audhkhasi, K., Brakel, P., Ramabhadran, B., Thomas, S., Bengio, Y. “Invariant Representations for Noisy Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1612.01928](https://arxiv.org/abs/1612.01928). Adversarial invariance to labelled noise conditions in acoustic recognition.
5. <a id="ref-5"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *Proc. IEEE ICASSP 2016*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Same group; the lipreader and the development/evaluation speaker protocol the target reuses. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Automatic Speechreading of Impaired Speech.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> MAP then MLLR adaptation of speaker-independent audio-visual HMMs to one subject. [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md) [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md)
7. <a id="ref-7"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Per-speaker MLLR of visual HMMs. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
8. <a id="ref-8"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The Challenge of Multispeaker Lip-reading.” *Proc. AVSP 2008*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> The target's ref. [28]. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
9. <a id="ref-9"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. AVSP 2010*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> The target's ref. [29]. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
10. <a id="ref-10"></a>Wang, J., Hahm, S. “Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training.” *Proc. Interspeech 2015*, 2015, 2415-2419. doi:[10.21437/Interspeech.2015-522](https://doi.org/10.21437/Interspeech.2015-522). EMA silent speech; Procrustes matching and speaker adaptive training; the target's ref. [18]. [wiki: isca-wang15g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g_interspeech/article.md) [wiki: isca-wang15g-spkindep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g-spkindep/article.md)
11. <a id="ref-11"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). GRID unseen speakers, LipNet split; unsupervised and labelled adaptation. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
12. <a id="ref-12"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Gradient-reversal speaker branch plus visual-text alignment on GRID unseen speakers, no target data. [later] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
13. <a id="ref-13"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). Same group; the design carried to EMG recording sessions. [later] [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
14. <a id="ref-14"></a>Oneata, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *Proc. 29th European Signal Processing Conference (EUSIPCO 2021)*, 2021, 46-50. doi:[10.23919/EUSIPCO54536.2021.9616266](https://doi.org/10.23919/EUSIPCO54536.2021.9616266). arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Gradient-reversal speaker loss on a GRID lip encoder for synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
15. <a id="ref-15"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). Same group; unsupervised MLLR session adaptation of an EMG recognizer. [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
16. <a id="ref-16"></a>Sun, S., Zhang, B., Xie, L., Zhang, Y. “An unsupervised deep domain adaptation approach for robust speech recognition.” *Neurocomputing*, 2017, 257, 79-87. doi:[10.1016/j.neucom.2016.11.063](https://doi.org/10.1016/j.neucom.2016.11.063). Gradient-reversed domain classifier with unlabelled target-domain audio. [concurrent]
17. <a id="ref-17"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. BIOSIGNALS 2011*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). Same group; the target's ref. [41]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
18. <a id="ref-18"></a>Schmidhuber, J. “Learning Factorial Codes by Predictability Minimization.” *Neural Computation*, 1992, 4(6), 863-879. doi:[10.1162/neco.1992.4.6.863](https://doi.org/10.1162/neco.1992.4.6.863). Credited by the target as the origin of the adversarial objective (ref. [39]).
19. <a id="ref-19"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-Reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors fed to the hidden layers; GRID speakers 1, 2, 20, 22 held out. [later] [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
20. <a id="ref-20"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC speaker adaptive training in an audio-visual recognizer. [later] [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)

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
- [`components/M03/adversarial-speaker-removal-from-signal-encoder.csv`](../../components/M03/adversarial-speaker-removal-from-signal-encoder.csv): M03 topic "adversarial-speaker-removal-from-signal-encoder", every candidate paper with its decision (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- [`components/M03/visual-speech-speaker-adaptation.csv`](../../components/M03/visual-speech-speaker-adaptation.csv): M03 topic "visual-speech-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM (M06), which became the field default, and per-step training (M03) are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units (M08) and DNN-HMM (M06) are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution (M05) are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features (M06) are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.
- [Generating Intelligible Audio Speech From Visual Speech](../generating-intelligible-audio-speech-from-visual-speech/) (2017). Codebook classification (M06) and training-mean excitation (M08) are standard; the controlled gain over windowed regression is 7.2 points, untested, on two speaker-dependent GRID speakers.
- [Improved Speech Reconstruction from Silent Video](../improved-speech-reconstruction-from-silent-video/) (2017). Optical-flow tower (M05) and mel-to-linear post-net (M06) are standard: no flow gain in Table 5; trails Le Cornu on S3; no listener test (M12); Lip2Wav's re-run: 27.83% vs 14.08% WER.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
