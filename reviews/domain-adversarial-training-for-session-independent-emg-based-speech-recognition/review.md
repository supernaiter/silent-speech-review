# Domain-Adversarial Training for Session Independent EMG-based Speech Recognition

Wand, M., Schultz, T., Schmidhuber, J. · Proc. Interspeech 2018 · 2018 · [doi:10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318)

## Verdict

At publication this paper [[1]](#ref-1) gave the best label-free result on unseen EMG-UKA sessions at a matched training size, 28.5% WER on 24 held-out sessions with six source sessions against 30.2% for unsupervised MLLR with seven [[2]](#ref-2) on the same two speakers' 32 and 16 sessions in the same eight-session blocks, though MLLR with 15 source sessions had reached 23.3% [[2]](#ref-2), and no later study reports this split (Appendix). The lead belongs to the neural frontend (M06, ahead): with no adaptation step it averages 24.35% over development and held-out sessions, against 34.9% for the unadapted 2014 GMM with seven source sessions and 27.0% with 15 [[2]](#ref-2)<!--calc-->. The headline change, session-adversarial training (M03), is standard: label-free adaptation to a re-attached session predates it [[3]](#ref-3), [[2]](#ref-2), and the same group had put a gradient-reversal identity adversary on a lipreader a year earlier [[4]](#ref-4). On held-out sessions the adversary buys 1.4 points, 4.7% relative (Sec. 5.3), against 13.5% relative for MLLR on a GMM recognizer in 2014 [[2]](#ref-2); the 17.0% development gain comes from the tuning sessions<!--calc--> (Secs. 3, 5.2). The authors note that speaker 2's sessions "frequently" show no improvement while speaker 8's held-out sessions improve from 15.9% to 9.7% (Sec. 5.3); the averages imply a net loss of about one point on speaker 2's 16 held-out sessions<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: unsupervised session adaptation

**Usual approach:** 23 of 36 classified sEMG speech decoders before 2018-03 trained and tested within one recording; 4 tested a held-out session, and 2 adapted to it without transcripts: feature-space adaptation on ten digits [[3]](#ref-3) and confidence-weighted MLLR on 40 untranscribed sentences of this corpus [[2]](#ref-2) (Appendix). The paper uses a session classifier behind an inverted gradient instead (Sec. 4.3).

**State of the art:** Unchanged since 2018: no later study reports WER on held-out EMG-UKA sessions (Appendix), so 28.5% (six source sessions) stays the best label-free held-out value at matched size; in 2014 unsupervised MLLR reached 23.3% from 15 source sessions, and supervised MLLR with 40 transcribed sentences 21.3% from seven and 17.5% from 15 [[2]](#ref-2).

The group's 2017 lipreader learned "to confuse speakers instead of separating them" from untranscribed target frames [[4]](#ref-4), the 1 of 4 earlier non-acoustic decoders addressing speaker identity that uses a gradient-reversal adversary (Appendix). Held-out WER falls from 29.9% to 28.5% and frame accuracy rises from 17.2% to 17.4% (Table 2, Sec. 5.3). The authors say the effect "varies drastically" across session combinations (Sec. 6). Session classification at the adversary layer drops only from 53% to 44% over seven sessions, where chance is about 14.3%<!--calc-->, on one combination picked for a strong effect (Sec. 5.2). Verdict: standard, by the priors above (Appendix).

### M06 Processing and decoding: neural frontend for unseen sessions

**Usual approach:** Of the 4 earlier sEMG decoders tested on a held-out session, 3 used Gaussian-mixture HMMs [[3]](#ref-3), [[5]](#ref-5), [[2]](#ref-2) and 1 used SVMs [[6]](#ref-6); 0 used a neural network (Appendix). The group's DNN frontend had been run session-dependently only [[7]](#ref-7).

**State of the art:** Unchanged since 2018: the paper's own unadapted DNN, 18.8% (development) and 29.9% (held-out), is the latest value on this split (Appendix).

On the same sessions the DNN lowers WER from 30.6% to 18.8% and from 41.4% to 29.9% (Table 2), 38.6% and 27.8% relative, beyond its 13% session-dependent gain [[7]](#ref-7)<!--calc-->. Dropout with wider layers and per-session normalization, which "greatly improves" accuracy with no number given (Sec. 4.1), are not separated. Per-session normalization implies target-session statistics, so the unadapted baseline uses unlabelled target data (Sec. 4.1). Its own GMM (36.0% mean) is close to the 2014 GMM, so the sessions are comparable<!--calc-->. Verdict: ahead (rule b): unadapted, it averages 24.35% on the 48 target sessions against 34.9% and 27.0% for the unadapted 2014 GMM with 7 and 15 source sessions [[2]](#ref-2); by design it is also the first neural frontend in a held-out-session sEMG test (0 of 4 earlier, 11 of 47 earlier decoders unresolved, Appendix)<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read sentences | Audible read sentences | – | standard |
| M02 Training-only supervision | Audio-derived phone alignments | Audio-derived alignments | – | standard |
| M03 Training and adaptation | Session-adversarial DNN on untranscribed target frames | Within one recording, of 36 classified priors (23) | No later result on this split; best prior: [[2]](#ref-2) (2014): 30.2% (7 sessions), 23.3% (15 sessions), unsupervised MLLR | standard |
| M04 Use-time action | Audible speech | One speaking mode | – | standard |
| M05 Sensors | 5 of 6 EMG channels, 600 Hz | EMG-UKA electrode layout | – | standard |
| M06 Processing and decoding | DNN frontend, per-session normalization, no LDA | GMM-HMM frontend, of 4 held-out-session priors (3) | No later result on this split | ahead |
| M07 Lexicon and LM | 108 test words, trigram LM | Test-word list, n-gram LM | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read BASE and SPEC prompts | Read prompts | – | standard |
| M12 Evaluation | WER on 24 development and 24 held-out sessions | Session-averaged WER, no held-out session set | – | standard |
| M13 Device and cost | Wired, offline | Wired, offline | – | standard |

## Where the claims outrun the evidence

- "Domain-adversarial training is applicable to a state-of-the-art session-independent" recognizer (Sec. 6) rests on 1.4 held-out points (Table 2), with a net loss of about one point on speaker 2's 16 of 24 held-out sessions (Secs. 3, 5.3)<!--calc-->.
- The 17.0% gain (Sec. 6) is measured on the development sessions where the adversary was set up "after initial experiments" (Secs. 3, 5.2).
- Early stopping uses "the test data of the source sessions" (Sec. 4.2) while test sentences are identical across sessions (Sec. 3), so model selection sees other recordings of the target's test sentences.

## What the field needs next

- M03: adversarial training and unsupervised MLLR on one DNN frontend with the same 40 untranscribed sentences, per speaker with session-level spread.
- M06: an ablation of per-session normalization, dropout and LDA removal.
- M12: target test sentences absent from source sessions, and silently mouthed target sessions.

## Questions for the authors

- What is the WER without per-session normalization, and do its statistics include target test utterances?
- How many of the 24 held-out sessions improve with adversarial training?

## Appendix: literature search

**M03 emg-cross-session-recalibration** (topic table, extended). Inclusion rule: as the topic rule, dated against 2018-09: all surface-EMG speech decoders (word, phone or sentence recognition, EMG-to-speech) first public before 2018-03, classified by session handling; reviews, toolkits, datasets without a decoder and non-EMG sensors excluded; versions merged by title; same-group papers counted separately; the target reference list checked. Counts (all years): slot-filled 1,526 unique studies; keyword matches 41 unique studies. Filtered population at the target's time (prior = before 2018-03): 47 sEMG speech decoders, the 32 before 2014-03 listed in this table for the 2014 review plus 15 first public from 2014-03 to 2018-03 (3 known only through citations); classified 36: within one recording 23, split not by session 7, pooled multi-session random split 2, held-out session with test-session tokens in training 1 [[6]](#ref-6), held-out re-attached session 3 [[3]](#ref-3), [[5]](#ref-5), [[2]](#ref-2); unresolved 11. Adaptation to the held-out session without transcripts: 2 [[3]](#ref-3), [[2]](#ref-2). Unresolved members include Jorgensen and Binsted 2005, known only through citation. [concurrent] (2018-03 to 2019-03): 4 (Meltzner et al. 2018 and Diener and Schultz 2018, within one recording; Watanabe et al. 2018 and Kapur et al. 2018 (AlterEgo, neural sEMG decoder, IUI 2018), unresolved, the latter known only through citation). Later: keyword matches for "EMG-UKA" in the main text of all records: 26 records; none after the target reports WER on held-out EMG-UKA sessions. Read: [[2]](#ref-2), [[3]](#ref-3); passages [[5]](#ref-5), [[6]](#ref-6). Known-item recall 1.0 (3 of 3).

**M03 adversarial-speaker-removal-from-signal-encoder** (topic table, extended). Inclusion rule: as the topic rule (non-acoustic speech decoders whose signal encoder is trained against a speaker, subject or session classifier), dated against 2018-09; the records of the 2017 lipreader merged; talking-face generation excluded. Counts (all years): slot-filled 1,526 unique studies; keyword matches 18 unique studies. Dated: 17 unique studies; prior 4, of which 1 names gradient reversal [[4]](#ref-4) and 0 target EMG or sessions; [concurrent] 0; [later] 11; the target; 1 excluded. Read: [[4]](#ref-4). Known-item recall 1.0 (2 of 2 records of the 2017 lipreader).

**M06 emg-session-independent-recognizer-frontend** (new topic). Inclusion rule: surface-EMG speech decoders tested on a recording session not used for training, classified by the classifier feeding the decoder (Gaussian-mixture HMM, SVM, neural network); same-session and pooled random splits, EMG-to-speech without recognition, non-EMG sensors and reviews excluded; prior before 2018-03. Counts (all years): slot-filled 7,345 unique studies; keyword matches 34 unique studies (model-family values among them, slot-filled: other 12, HMM 5, linear model 4, RNN 3, transformer 3). Prior held-out-session sEMG decoders: 4, the same as in the M03 population; Gaussian-mixture HMM 3, SVM 1, neural network 0. Nearest neural prior: [[7]](#ref-7), session-dependent. Read: [[2]](#ref-2), [[7]](#ref-7). Known-item recall 0.75 (3 of 4; Raugas et al. 2010 added from the M03 population).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018, 3167-3171. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
2. <a id="ref-2"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
3. <a id="ref-3"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
4. <a id="ref-4"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
5. <a id="ref-5"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
6. <a id="ref-6"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
7. <a id="ref-7"></a>Wand, M., Schmidhuber, J. “Deep Neural Network Frontend for Continuous EMG-based Speech Recognition.” *Proc. Interspeech 2016*, 2016, 3032-3036. doi:[10.21437/Interspeech.2016-340](https://doi.org/10.21437/Interspeech.2016-340). [wiki: isca-wand16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand16_interspeech/article.md)
