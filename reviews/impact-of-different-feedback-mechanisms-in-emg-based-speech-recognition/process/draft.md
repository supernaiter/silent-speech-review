# Impact of Different Feedback Mechanisms in EMG-based Speech Recognition

Christian Herff, Matthias Janke, Michael Wand, Tanja Schultz. Proc. Interspeech 2011, pp. 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579)

## Verdict

As the first silent-speech recognizer study to add a feedback aid during silent articulation (0 of 13 classifiable earlier recognizers, Appendix), the paper lowered nine novices' mean silent EMG word error rate from 93.92% to 88.44% with replayed own audio and 91.40% with a mirror [[1]](#ref-1) <!--calc-->; no later study repeats the comparison (Appendix), and the level stays far above the 54.52% of the same group a year earlier [[2]](#ref-2) and 48.29% per session in 2014 [[3]](#ref-3) [later], with other speakers and training sizes. The changed component, the sensory condition during silent articulation, is ahead by design. The paper's own Table 3 undoes its causal reading: silent speech under loud music, with no added aid, reached 89.14%, as good as the replayed audio and better than the mirror <!--calc-->, so the gain follows the 30-sentence modes rather than the feedback. The Sec. 5 conclusion that the gains are "a clear indicator" that feedback helps is unsupported; the authors themselves offer the spectral evidence only as a hypothesis (Sec. 4.4).

## Against the field, component by component

### M04 Use-time action: feedback aids during silent articulation

**Usual approach:** Before this paper, 13 of the 13 classifiable earlier silent-speech recognizers recorded silent articulation with no added aid, for example EMG word and sentence recognizers [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5) and an ultrasound recognizer in which a supervisor only checked that no sound was produced [[6]](#ref-6) (Appendix). The target adds two aids, a mirror and the speaker's own earlier audio on headphones, plus silent speech under masking music.

**State of the art:** No later recognizer study tests an added aid (Appendix). For plain silent EMG with the same recognizer family, the 2014 corpus paper reports 48.29% word error per session with 40 training utterances [[3]](#ref-3) [later], against the target's 93.92% for novices <!--calc-->; speakers and training size differ.

The idea was proposed but untested. Deng et al. proposed practice "with biofeedback of their movements (e.g. reflection of their face" as future work [[5]](#ref-5); the same group suggested giving feedback on articulation from the silent-audible magnitude difference [[4]](#ref-4); a magnetic-sensing interface kept auditory feedback and deferred no-feedback trials [[7]](#ref-7). These deciding priors did not run the experiment (Appendix).

Verdict: ahead by design: the within-speaker comparison with and without an added aid is absent from all 13 classifiable earlier recognizers (Appendix) and is repeated across nine speakers. What it shows about feedback is taken up below.

### M12 Evaluation: the control that undoes the feedback conclusion

**Usual approach:** The same group's earlier mode comparisons recorded every mode on the same sentence sets [[2]](#ref-2); here the plain silent mode uses 50 sentences and the aided modes a subset of 30 (Sec. 3), with 10 shared test sentences (Sec. 4.5) and unstated training sizes.

**State of the art:** No study through 2026 reports a matched comparison of aided and unaided silent articulation (Appendix).

The silent loud-music mode is the matched control: same 30 sentences, silent, no added aid. Its per-speaker word error rates (Table 3, row Sil-Lomb.) beat plain silent speech for 7 of 9 speakers and tie for one, a mean relative gain of 5.09%, against 5.83% for the replayed audio and 2.69% for the mirror <!--calc-->. The ranking the conclusion needs, aid above no aid, is absent from the paper's own matched rows. With 10 test sentences, one word changes a score by about one point <!--calc-->, so the smallest mirror gains of about 1% relative (Sec. 4.5) are a single word; no test statistic is given. Plain silent speech lasted 91.47% of the audible duration, the replayed-audio mode 112.96% (Table 2), so frame count also differs between the compared modes.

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

- "our feedback modes do yield an improvement in recognition results and are thus useful for inexperienced SSI users" (Sec. 4.5) rests on per-speaker differences of one to a few words on 10 test sentences, with no repeated sessions or test statistic.
- The spectral argument rests on channels 3 and 4, with the other channels only described as similar (Sec. 4.4), and on mean spectra without any test.
- The plain silent level, 93.92% <!--calc-->, is near the ceiling the same group described for inexperienced speakers, above 80% for most of them, against 30.10% for its one experienced speaker [[4]](#ref-4); at this level small differences between modes say little about articulation.

## What the field needs next

- M04: plain, aided and masked silent modes on one sentence set and training size, in counterbalanced order.
- M12: per-mode means with a paired test across speakers and a larger test set.
- M04: repeated sessions with and without the aid, to separate an aid from practice, the effect the same group found for experienced speakers [[4]](#ref-4).
- M09: recognizer output fed back between utterances, compared with no feedback in the same speakers.

## Questions for the authors

- How many training sentences did each mode's recognizer use, and were the 10 test sentences drawn from the 30 shared sentences?
- What vocabulary and language model did decoding use?
- Were the six modes recorded in one session in a fixed position relative to each other for each speaker?

## Appendix: literature search

- M04 silent-articulation-feedback-aids. Inclusion rule: speech recognizers from non-acoustic articulatory signals (surface EMG, ultrasound, video, articulography, magnetic or other articulator sensors) that record silently articulated speech and report a recognition measure on it, classified by the sensory condition imposed while articulating silently: (A) no added feedback, (B) visual feedback of the own articulators, (C) an auditory guide such as replay of the speaker's own audio, (D) masking noise, (E) closed-loop feedback from a recognizer or synthesizer. Excluded: imagined or inner speech and neural recordings, acoustic whisper or murmur recognizers, synthesis without a recognition measure, mode classifiers, reviews and articulation analyses; versions merged by title; every work the target cites decided. Counts: slot-filled 5,595 unique studies; keyword matches 596 unique studies (all years, main text). Dated population (target first public 2011-08; prior before 2011-02; [concurrent] 2011-02 to 2012-02; [later] after 2012-02): 784 candidate records, of which 112 prior records (78 unique), 17 [concurrent], 654 [later] and 1 target record. Prior: 25 records merge to 14 included studies, 87 records excluded (acoustic or audible-speech processing 28, perception or neuroimaging 24, recognizers of vocalized speech only 18, synthesis or acquisition 7, no recognizer 4, lip reading or cued speech 3, review 1, works cited by the target 2). Usual design at the target's time, tier confirmed: A, 13 of 13 classifiable included studies; B, C, D and E 0 of 14; one cited study (Jorgensen et al. 2003) has no source text and is not classified. Later records: main text of the 275 silent-speech records of all years with a feedback, mirror, headphone, playback or Lombard keyword screened; none compares non-acoustic silent articulation with and without an added aid or masking noise (murmur recognizers tested under Lombard noise are acoustic and excluded); 0 of 30 sampled keyword-only records is a silent-speech recognizer. Read in full: [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7) (deciding priors); [[3]](#ref-3) [later] (state of the art). Known-item recall 1.0 (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [impact-of-different-feedback-mechanisms-in-emg-based-speech-recognition.bib](impact-of-different-feedback-mechanisms-in-emg-based-speech-recognition.bib).

1. <a id="ref-1"></a>Herff, C., Janke, M., Wand, M., Schultz, T. “Impact of Different Feedback Mechanisms in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579). Target. [wiki: isca-herff11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-herff11_interspeech/article.md)
2. <a id="ref-2"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Prior, same group; target ref. [2]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition) [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md) [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md)
3. <a id="ref-3"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). Later, same group. [later] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
4. <a id="ref-4"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Prior, same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-different-speaking-modes-on-emg-based-speech-recognition) [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
5. <a id="ref-5"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/disordered-speech-recognition-using-acoustic-and-semg-signals) [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
6. <a id="ref-6"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
7. <a id="ref-7"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
