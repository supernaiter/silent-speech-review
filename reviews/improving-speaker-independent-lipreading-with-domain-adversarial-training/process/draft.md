# Improving Speaker-Independent Lipreading with Domain-Adversarial Training

Wand, M., Schmidhuber, J. · Interspeech 2017 · 2017 · [doi:10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421) · [arXiv:1708.01565](https://arxiv.org/abs/1708.01565)

## Verdict

The paper [[1]](#ref-1) changes speaker adaptation (M03): a GRID word lipreader is retrained against a gradient-reversed speaker classifier fed with untranscribed target-speaker video, carrying the method of Ganin and Lempitsky [[2]](#ref-2) to visual speech. M03 is ahead: none of the 161 prior lip-reading decoders names adversarial speaker removal or adaptation from unlabelled target data, the full-text check finds no prior study with the design (Appendix), and the gain repeats over 10 held-out evaluation speakers with paired tests (Table 4). The protocol (M12) is standard, taken from the authors' 2016 lipreader [[3]](#ref-3). The headline overreaches: "around 40%" with 15 to 20 seconds is a development figure (40.0%, Table 3), 28.9% on evaluation speakers (Table 4), and with four or eight source speakers those gains are not significant, as the authors concede (Sec. 5.4). With no baseline but no adaptation (Tables 2-4), the paper shows that the adversary helps, not that it beats normalisation or fine-tuning on the same data.

## Against the field, component by component

### M03 Training and adaptation: adversarial speaker removal from untranscribed target video

**Usual approach:** Of 161 prior lip-reading decoders, 35 name feature or speaker mean normalisation and 9 MLLR or MAP of visual HMMs (pattern match, Appendix), as in the adaptation of speaker-independent visual HMMs to one subject [[4]](#ref-4) and per-speaker MLLR [[5]](#ref-5); 0 name adversarial speaker removal or unlabelled target data. The paper instead retrains the whole network on source words plus target video, with a speaker branch at the second feedforward layer (Sec. 4).

**State of the art:** [Later] LSHUC (2023) reaches 6.99% WER on GRID unseen speakers with unsupervised adaptation and 3.59% with about 5 minutes of labelled data, from 9.59% unadapted [[6]](#ref-6); [later] SIFLip (2025) reports 6.23 with a gradient-reversal speaker branch and no target data (Table 1, column labelled CER while the text names WER) [[7]](#ref-7). The paper's best unseen-speaker result is 49.3% word accuracy on isolated words with 8 source speakers (Table 4); training speakers, unit and target data all differ, so no gap follows from these numbers (inference).

Across signals, 17 unique studies train an encoder against an identity classifier (pattern match, Appendix): 3 prior, none with an adversary, and 9 [later] naming gradient reversal, among them the authors' EMG version [[8]](#ref-8) and lip-to-speech [[9]](#ref-9). The deciding priors are the group's unsupervised MLLR for EMG sessions, 13.5% relative WER gain from untranscribed data [[10]](#ref-10), and an acoustic recognizer trained against a 17-class noise adversary with labelled domains [[11]](#ref-11), not cited. New is target-speaker video as the unlabelled domain. With one source speaker the adversary wins on 8 of 9 development pairs (Fig. 3); the authors note the gain depends on the pair (Sec. 5.3). Verdict ahead for non-acoustic decoders (Appendix); the mechanism is not shown, since no speaker accuracy of the shared layer is reported (Secs. 4-6).

### M12 Evaluation: development and evaluation speakers, paired tests

**Usual approach:** Of 161 prior decoders, 69 name speaker-independent and 54 speaker-dependent evaluation; 5 name a paired test and 1 names development speakers, the authors' 2016 lipreader [[3]](#ref-3) (pattern match, Appendix). The paper keeps that design: s1 to s9 tune, s10 to s19 are held back, with one-tailed paired t-tests (Sec. 3, Sec. 5.4).

**State of the art:** [Later] LSHUC (2023) uses the LipNet split, four held-out speakers and 29 training speakers, with no spread reported [[6]](#ref-6); the paper's ten evaluation speakers and paired tests remain the stronger design.

Words are split at random within each speaker, and whether words of one sentence cross partitions is not stated (Sec. 3). Six one-tailed tests run uncorrected; at 0.05/6 the four- and eight-speaker results with all target data (p = 0.0261, 0.0266) fail (inference). Table 4 gives no deviation. Verdict standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Read corpus speech | – | standard |
| M02 Training-only supervision | Word labels; speaker labels for the adversary | Text labels | – | standard |
| M03 Training and adaptation | Gradient-reversed speaker classifier on untranscribed target video | Mean normalisation named, of 161 (pattern match 35) | [[6]](#ref-6) (2023): GRID unseen 6.99% WER, untranscribed adaptation | ahead |
| M04 Use-time action | Offline word clips | Offline clips | – | standard |
| M05 Sensors | 40x40 grayscale mouth crops | Mouth RoI | – | standard |
| M06 Processing and decoding | FC with dropout + LSTM, last-frame softmax | Published backbones | – | standard |
| M07 Lexicon and LM | None; closed 51-word softmax | Closed vocabulary | – | standard |
| M08 Output | 51 word classes | Words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | GRID word annotations | Corpus annotations | – | standard |
| M12 Evaluation | Development/evaluation speakers, paired t-tests | Speaker-independent test named, of 161 (pattern match 69) | [[6]](#ref-6) (2023): LipNet split, 4 test speakers | standard |
| M13 Device and cost | Per-speaker joint retraining | Not reported | – | not reported |

## Where the claims outrun the evidence

- "around 40%, which is highly significant" (Sec. 7) joins development gains (42.0%, 40.0%, Table 3) to evaluation tests, where the gains are 35.8% and 28.9% (Table 4). The text reports both; the summaries overstate.
- "smaller but still substantial" (Abstract) for multi-speaker training holds only with all 5,490 target sequences; with 50 sequences the evaluation gains are 5.3% (p = 0.1367) and 1.1% (p = 0.3555) relative (Table 4).
- [Later] GRID unseen-speaker results [[6]](#ref-6), [[7]](#ref-7) use 29 training speakers and sentences, so they set no target for 1 to 8 source speakers (inference).
- Improving "continuously" in use (Sec. 5.4) means retraining the joint network with all source data per speaker; no training cost is given (M13).

## What the field needs next

- M03: adversarial removal against labelled fine-tuning and normalisation at matched target amounts (15 s, 1 min, 5 min) on the LipNet unseen split used by [[6]](#ref-6) and [[7]](#ref-7).
- M03: a speaker probe on the shared layer, to show identity is removed rather than the network regularised.
- M12: per-speaker results with multiple-comparison control and sentence-level partitions that keep words of one utterance together.

## Questions for the authors

- How were the 50 target sequences chosen?
- How many runs and seeds stand behind each Table 4 mean?
- Can words of one sentence fall into both training and test?
- What speaker accuracy does the shared layer retain after training?

## Appendix: literature search

- M03, topic adversarial-speaker-removal-from-signal-encoder. Inclusion rule: non-acoustic speech decoders whose encoder is trained against a speaker, subject or session classifier (gradient reversal, confusion or entropy loss, mutual-information penalty, identity/content split); generated-audio discriminators, plain multi-speaker training and evaluation-only speaker classifiers excluded; dated against 2017-08. Ledger counts: 1,526 slot-filled unique studies; 17 unique studies by pattern match after merging the target's records by title (published table: 18 by key): 3 prior (none with an identity adversary), 0 [concurrent], 13 [later], 9 of them naming gradient reversal. Full-text check over every study, bibliographies removed: 123 matching records (91 unique studies), 0 prior. Read: [[10]](#ref-10) (prior), [[7]](#ref-7) (state of the art), [[9]](#ref-9) (published table); outside the population [[11]](#ref-11). Known-item recall 1.0.
- M03, topic visual-speech-speaker-adaptation. Inclusion rule: one filtered lip-reading decoder population dated against 2017-08 (161 prior, 31 [concurrent], 661 [later], 13 date unresolved), classified by the adaptation design its text names; mention counts, upper bounds. Prior: normalisation 35, speaker adaptation named 16, MLLR or MAP 9, embeddings or adaptors 2, fine-tuning on target speaker 0, adversarial removal 0, unlabelled target data 0; GRID named 18. [Concurrent]: adversarial removal 0. [Later]: adversarial removal 21, adaptors 70. Ledger: 1,526 slot-filled; 76 unique studies by pattern match. Read: [[6]](#ref-6) (state of the art); published table: [[4]](#ref-4), [[5]](#ref-5), [[12]](#ref-12), [[13]](#ref-13). Known-item recall 1.0.
- M12, topic lipreading-speaker-dependence-protocol. Inclusion rule: the same population, classified by partition, variability or significance, paired tests, development speakers and chance level. Prior: speaker-independent 69, speaker-dependent 54, variability or significance 55, paired test 5, development speakers 1, chance level 9. Ledger: 6,960 slot-filled; 975 unique studies by pattern match. Read: [[3]](#ref-3) (prior), [[6]](#ref-6). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [improving-speaker-independent-lipreading-with-domain-adversarial-training.bib](improving-speaker-independent-lipreading-with-domain-adversarial-training.bib).

1. <a id="ref-1"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Target. [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md)
2. <a id="ref-2"></a>Ganin, Y., Lempitsky, V. “Unsupervised Domain Adaptation by Backpropagation.” *Proc. ICML 2015*, 2015, 1180-1189. arXiv:[1409.7495](https://arxiv.org/abs/1409.7495). Gradient reversal against a domain classifier; the method the target applies (its ref. [12]).
3. <a id="ref-3"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *Proc. IEEE ICASSP 2016*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Same group; the lipreader and the development/evaluation speaker protocol the target reuses. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Automatic Speechreading of Impaired Speech.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> MLLR and MAP adaptation of speaker-independent visual HMMs to one subject. [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md) [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md)
5. <a id="ref-5"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Per-speaker MLLR of visual HMMs. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
6. <a id="ref-6"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). GRID unseen speakers, LipNet split; unsupervised and labelled adaptation. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
7. <a id="ref-7"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Gradient-reversal speaker branch on GRID unseen speakers, no target data. [later] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
8. <a id="ref-8"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). Same group; the design carried to EMG recording sessions. [later] [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
9. <a id="ref-9"></a>Oneata, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *arXiv preprint*, 2021. arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Gradient-reversal speaker loss on a GRID lip encoder for synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
10. <a id="ref-10"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). Same group; unsupervised MLLR session adaptation of an EMG recognizer. [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
11. <a id="ref-11"></a>Shinohara, Y. “Adversarial Multi-Task Learning of Deep Neural Networks for Robust Speech Recognition.” *Proc. Interspeech 2016*, 2016, 2369-2372. doi:[10.21437/Interspeech.2016-879](https://doi.org/10.21437/Interspeech.2016-879). Acoustic DNN trained against a 17-class noise-condition classifier; labelled domains, no target data.
12. <a id="ref-12"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-Reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors fed to the hidden layers; GRID speakers 1, 2, 20, 22 held out. [later] [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
13. <a id="ref-13"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC speaker adaptive training in an audio-visual recognizer. [later] [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)
