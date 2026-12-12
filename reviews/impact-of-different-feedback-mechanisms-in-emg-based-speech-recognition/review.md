# Impact of Different Feedback Mechanisms in EMG-based Speech Recognition

Christian Herff, Matthias Janke, Michael Wand, Tanja Schultz. Proc. Interspeech 2011, pp. 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579)

## Verdict

As the first study to add a feedback aid while speakers articulate silently for an articulatory-sensor recognizer (0 of 13 classifiable earlier recognizers, Appendix), the paper lowered nine novices' mean silent EMG word error rate from 93.92% to 88.44% with replayed own audio and 91.40% with a mirror [[1]](#ref-1) <!--calc-->; no later study repeats the comparison (Appendix), and the level stays far above the same group's 54.52% with spectral mapping (61.67% without) a year earlier [[2]](#ref-2) and 48.29% per session in 2014 [[3]](#ref-3) [later], both from speakers with more recorded sessions. The changed component, the sensory condition during silent articulation, is ahead by design. The paper's own Table 3 undoes its causal reading: silent speech under loud music, with no added aid, reached 89.14%, within 0.7 points of the replayed audio (under one word) and better than the mirror <!--calc-->, so a condition without any aid gains as much and the data cannot attribute the gain to feedback. The Sec. 5 conclusion that the gains are "a clear indicator" that feedback helps is unsupported; the authors offer the spectral evidence only as a hypothesis (Sec. 4.4).

## Against the field, component by component

### M04 Use-time action: feedback aids during silent articulation

**Usual approach:** Before this paper, 13 of the 13 classifiable earlier silent-speech recognizers recorded silent articulation with no added aid, for example EMG word and sentence recognizers [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5) and an ultrasound recognizer whose supervisor only checked for silence [[6]](#ref-6) (Appendix). The target adds a mirror and replayed own audio, plus silent speech under masking music.

**State of the art:** No later recognizer study tests an added aid (Appendix). On the same corpus and recognizer family, the 2014 paper reports 48.29% silent word error per session with 40 training utterances [[3]](#ref-3) [later], an average weighted toward speaker 2 (15 of 32 sessions, 32.80%), while a one-session speaker scores 99.00%; the gap to the target's 93.92% <!--calc--> tracks speaker experience. The best silent EMG result today, 12.2% on an open-vocabulary benchmark of another corpus with language-model-enhanced recognition [[7]](#ref-7) [later], is not a like-for-like level.

Deng et al. proposed practice "with biofeedback of their movements (e.g. reflection of their face" as future work [[5]](#ref-5); the same group suggested articulation feedback from the silent-audible magnitude difference [[4]](#ref-4); a magnetic-sensing interface kept audible feedback [[8]](#ref-8). These deciding priors did not run the experiment (Appendix).

Verdict: ahead by design: the within-speaker comparison with and without an aid is absent from all 13 classifiable earlier recognizers (Appendix) and is repeated across nine speakers.

### M12 Evaluation: the comparison that undoes the feedback conclusion

**Usual approach:** The same group's earlier mode comparisons used the same sentence sets in every mode [[2]](#ref-2); here plain silent speech uses 50 sentences and the aided modes a subset of 30 (Sec. 3), with 10 shared test sentences (Sec. 4.5).

**State of the art:** No study through 2026 reports a matched comparison of aided and unaided silent articulation (Appendix).

The silent loud-music mode is a no-aid comparison on the same 30 sentences, though not a neutral one: it raised mean EMG amplitude in all channels (Sec. 4.3). Its word error rates (Table 3, row Sil-Lomb.) beat plain silent speech for 7 of 9 speakers and tie for one, a relative reduction of the mean of 5.09%, against 5.83% for the replayed audio and 2.69% for the mirror <!--calc-->. Training size does not explain the order: with the 10 test sentences shared, plain silent speech trains on up to 40 sentences and the 30-sentence modes on up to 20 <!--calc-->. The ranking the conclusion needs, aid above no aid, is absent from the paper's own matched rows. With 10 test sentences, one word changes a score by about one point <!--calc-->, so the smallest mirror gains of about 1% relative (Sec. 4.5) are a single word; no test statistic is given.

Verdict: not reported, with this section because the missing matched baseline undoes the Sec. 5 conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 or 30 prompted English sentences per mode, nine novices | Prompted reading | – | standard |
| M02 Training-only supervision | Not described | Cross-modal labeling or transcript alignment | – | not reported |
| M03 Training and adaptation | Per-mode, session-dependent training | Session-dependent training | – | not reported |
| M04 Use-time action | Silent speech with a mirror, with replayed own audio, and under masking music | Silent articulation with no added aid (13) | – | ahead |
| M05 Sensors | Six-channel facial EMG, 600 Hz | Multi-channel facial EMG | – | standard |
| M06 Processing and decoding | Phonetic-feature HMMs | Time-domain features, HMMs | – | standard |
| M07 Lexicon and LM | Not stated | Closed vocabulary, n-gram LM | – | not reported |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | 10 test sentences per mode, per-speaker WER | Session-dependent split, mean WER | – | not reported |
| M13 Device and cost | Wired laboratory recording | Lab recording | – | standard |

## Where the claims outrun the evidence

- "our feedback modes do yield an improvement in recognition results and are thus useful for inexperienced SSI users" (Sec. 4.5) rests on per-speaker gains of 1 to 6 points for the mirror and 2 to 16 points for the replayed audio on 10 test sentences <!--calc-->, with no test statistic, while the no-aid music mode gains as much (Table 3).
- The spectral argument rests on channels 3 and 4, with the other channels only described as similar (Sec. 4.4), and on mean spectra without any test.
- The plain silent level, 93.92% <!--calc-->, is near the ceiling the same group described for inexperienced speakers, above 80% for most of them, against 30.10% for its one experienced speaker [[4]](#ref-4).

## What the field needs next

- M04: plain, aided and masked silent modes on one sentence set and training size, in counterbalanced rather than randomized order.
- M12: per-mode means, a paired test across speakers and a larger test set.
- M04: repeated sessions with and without the aid, to separate an aid from practice, the effect the same group found for experienced speakers [[4]](#ref-4).
- M09: recognizer output fed back between utterances, against no feedback in the same speakers.

## Questions for the authors

- How many training sentences did each mode's recognizer use, and were the 10 test sentences drawn from the 30 shared sentences?
- Which vocabulary and language model were used?
- How were the randomized mode orders distributed over the nine speakers, and does word error depend on a mode's position in the session?

## Appendix: literature search

- M04 silent-articulation-feedback-aids. Inclusion rule: speech recognizers from non-acoustic articulatory signals (surface EMG, ultrasound, video, articulography, magnetic or other articulator sensors) that record silently articulated speech and report a recognition measure on it, classified by the sensory condition imposed while articulating silently: (A) no added feedback, (B) visual feedback of the own articulators, (C) an auditory guide such as replay of the speaker's own audio, (D) masking noise, (E) closed-loop feedback from a recognizer or synthesizer. Excluded: imagined or inner speech and neural recordings, acoustic whisper or murmur recognizers, synthesis without a recognition measure, mode classifiers, reviews and articulation analyses; versions merged by title; every work the target cites decided. Counts: slot-filled 5,595 unique studies; keyword matches 596 unique studies (all years, main text). Dated population (target first public 2011-08; prior before 2011-02; [concurrent] 2011-02 to 2012-02; [later] after 2012-02): 784 candidate records, of which 112 prior records (78 unique), 17 [concurrent], 654 [later] and 1 target record. Prior: 25 records merge to 14 included studies, 87 records excluded (acoustic or audible-speech processing 28, perception or neuroimaging 24, recognizers of vocalized speech only 18, synthesis or acquisition 7, no recognizer 4, lip reading or cued speech 3, review 1, works cited by the target 2). Usual design at the target's time, tier confirmed: A, 13 of 13 classifiable included studies; B, C, D and E 0 of 13 classifiable; one cited study (Jorgensen et al. 2003) has no source text and is not classified. Later records: main text of the 275 silent-speech records of all years with a feedback, mirror, headphone, playback or Lombard keyword screened; none compares non-acoustic silent articulation with and without an added aid or masking noise (murmur recognizers tested under Lombard noise are acoustic and excluded); 0 of 30 sampled keyword-only records is a silent-speech recognizer. Read in full: [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8) (deciding priors); [[3]](#ref-3) [later] (state of the art on the same corpus). Read at the matching passage: [[7]](#ref-7) [later] (current best silent EMG level, other corpus). Known-item recall 1.0 (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Herff, C., Janke, M., Wand, M., Schultz, T. “Impact of Different Feedback Mechanisms in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579). Target. [wiki: isca-herff11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-herff11_interspeech/article.md)
2. <a id="ref-2"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Prior, same group; target ref. [2]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition) [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md) [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md)
3. <a id="ref-3"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). Later, same group. [later] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
4. <a id="ref-4"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Prior, same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-different-speaking-modes-on-emg-based-speech-recognition) [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
5. <a id="ref-5"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/disordered-speech-recognition-using-acoustic-and-semg-signals) [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
6. <a id="ref-6"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
8. <a id="ref-8"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
