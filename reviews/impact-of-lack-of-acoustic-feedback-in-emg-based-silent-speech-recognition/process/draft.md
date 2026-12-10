# Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition

Matthias Janke, Michael Wand, Tanja Schultz. Proc. Interspeech 2010, pp. 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712)

## Verdict

On session-dependent silent EMG-UKA recognition with a 108-word test vocabulary, the paper's best word error rate, 54.52% with vowel-class mapping [[1]](#ref-1), was above the 50.7% the same group reported eight months earlier with session-wide mapping on 16 sessions of the corpus [[2]](#ref-2); later work reports 47.13% over 24 sessions [[3]](#ref-3) [later] and 48.29% without any mapping [[4]](#ref-4) [later]. The changed component, a spectral mapping estimated and applied only on frames of one phonetic class (M03), is a new design: none of the 5 earlier studies recognizing silent beside audible or whispered EMG conditioned a mapping on phone class (Appendix). It stays standard: Table 1 omits the session-wide mapping on the same 22 sessions, so the 11.59% relative gain cannot be credited to the class conditioning, and the source of the test-time frame classes is not stated (Sec. 5). The strongest overreach is the claimed joint audible and silent models with seamless switching (Sec. 1): every recognizer in Sec. 3.3 is trained on silent EMG alone. The more durable result is physiological, stronger silent articulation of bilabials and rounded vowels (Figs. 4-6), though Sec. 6 calls it proved on pooled spectra of two channels without a test statistic.

## Against the field, component by component

### M03 Training and adaptation: speaking-mode compensation for silent EMG

**Usual approach:** Before this paper, 3 of the 5 EMG recognizers that recorded silent beside audible or whispered speech built the silent recognizer from audible-EMG models, alignments or pooled data [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), and 2 trained each mode separately [[7]](#ref-7), [[8]](#ref-8) (Appendix). One of them, the same group's workshop paper, already rescaled the whole silent signal by a session-wide spectral ratio [[2]](#ref-2); the target keeps that recipe and restricts the ratio to consonant or vowel frames.

**State of the art:** The lowest session-dependent silent result on the same corpus, test sentences and vocabulary is 47.13% WER from joint audible and silent training over 24 sessions (2011) [[3]](#ref-3); mode-dependent training without mapping gives 48.29% (2014) [[4]](#ref-4). The paper's 54.52% is 7.39 points above the first <!--calc-->, but the averaging differs (below).

The relative gain beats the predecessor's: 11.59% (61.67% to 54.52%) against 6.74% (54.36% to 50.7%) for the same silent-trained recognizer with an audible base [[2]](#ref-2). The absolute level moved the other way: the unmapped baseline rose by 7.31 points when the corpus grew from 16 to 22 sessions <!--calc-->, as much as the whole mapping gain of 7.15 points <!--calc-->. The predecessor also showed that the base mode matters, with whispered-base mapping worsening the silent-trained recognizer from 50.31% to 52.77% [[2]](#ref-2); Table 1 does not name its base mode (Sec. 5).

Averaging decides the ranking against later work. The paper averages "over all speakers" (Sec. 5); the later figures average over sessions, and one speaker with 11 sessions reaches 16.79% silent WER while another stays at 92.93% [[3]](#ref-3). Per speaker, the later 47.13% and 48.29% become 64.27% and 67.63% <!--calc-->, both above 54.52%; per session, the paper is behind. The session sets differ either way.

Verdict: standard. The design is new against all 5 earlier studies (Appendix), but a gain shown once, as one pooled mean against an internal baseline, without the session-wide mapping as control, is neither a matched result nor a new capability.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 prompted sentences per session in three modes | Prompted reading | – | standard |
| M02 Training-only supervision | Alignment from an audible- or whisper-trained recognizer | Cross-modal labeling | – | standard |
| M03 Training and adaptation | Spectral mapping on consonant or vowel frames only | Audible-EMG models, alignments or pooled data (3) | 47.13% WER, 2011 [[3]](#ref-3) | standard |
| M04 Use-time action | Silently mouthed sentences | Silent mouthing | – | standard |
| M05 Sensors | Six-channel facial EMG, 600 Hz | Multi-channel facial EMG | – | standard |
| M06 Processing and decoding | TD15, LDA, phonetic-feature HMMs | Time-domain features, HMMs | – | standard |
| M07 Lexicon and LM | Trigram LM, 108-word test vocabulary | Closed vocabulary, n-gram LM | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | 40/10 sentences per session, one mean WER | Session-dependent split | – | not reported |
| M13 Device and cost | Wired lab recording | Lab recording | – | standard |

## Where the claims outrun the evidence

- Phone-class conditioning is not isolated: Table 1 lists baseline, consonant (57.16%) and vowel mapping (54.52%), not the session-wide mapping of [[2]](#ref-2).
- Sec. 5 assigns frames to the mapping class "according to the time alignment" and maps test data too; if test utterances were aligned to their reference transcripts, the front end uses test labels. The paper does not say.
- "Up to 11.59%" (Abstract) is the better of two mapping classes, both scored on the 10 BASE test sentences, with no validation data (Sec. 2).
- Joint models and seamless mode switching (Sec. 1) are not tested: Sec. 3.3 creates "specific acoustic models for silent EMG", and the same group presented joint audible and silent training as new a year later [[3]](#ref-3).
- "We proved" (Sec. 6) rests on mean spectra of channels 2 and 4 (Figs. 3-5) and ellipses of unstated confidence (Fig. 6). The authors themselves note that the phone grouping depends on alignments the mode discrepancy degrades (Secs. 3.3, 4). A later manipulation supports the direction: replaying the speaker's own audio during silent speech moved silent spectra toward audible EMG and cut novices' silent WER by 2.2% to 17.2% relative [[9]](#ref-9) [later].

## What the field needs next

- M03: session-wide against class-conditioned mapping on the same sessions, both base modes, per-session WER and a paired test.
- M12: test-time frame classes from a decoding pass, and means stated per speaker or per session.
- M04: one recognizer decoding interleaved audible and silent utterances, to test the switching claim.
- M05: the somatosensory account on all six channels with per-speaker statistics and a feedback manipulation as in [[9]](#ref-9).

## Questions for the authors

- Which base mode produced Table 1?
- How were test utterances aligned to assign frames to the mapping class?
- Are Table 1 means per speaker or per session, and what are the per-speaker WERs?
- Were mapping factors computed on training utterances only or on the whole session?
- What does the session-wide mapping give on these 22 sessions?

## Appendix: literature search

- M03 emg-speaking-mode-compensation. Inclusion rule: EMG speech recognizers that record silent (mouthed, non-audible, subvocal) speech together with audible or whispered speech from the same speakers and report a recognition measure on silent EMG, classified by how the silent recognizer uses the other mode: (A) mode-specific training only, (B) models, alignments or pooled training data from audible or whispered EMG, (C) signal-level mapping of silent EMG toward the other mode. Excluded: silent-only corpora, audible-only recognizers, EMG-to-speech synthesis without a recognition measure, speaking-mode classification, reviews and neuroscience studies; versions merged by title; every work the target cites decided. Counts: slot-filled 1,526 unique studies; keyword matches 109 unique studies (all years, main text), plus 1 study found only by a whole-paper keyword scan. Usual design over all years, tier pattern match: models, alignments or mixed data from audible EMG, 8 of 109. Dated population (target first public 2010-09; prior before 2010-03; [concurrent] 2010-03 to 2011-03; [later] after 2011-03): 152 candidate records, of which 24 prior records, 6 [concurrent], 119 [later] and 3 target records. Prior: 9 records merge to 5 included studies, 15 records excluded (audible-only 6, silent-only 2, synthesis 1, acoustic signal 1, review 1, non-decoders 4). Prior designs: B 3 of 5 (confirmed; one of them also C), A 2 of 5, phone-class-conditioned mapping 0 of 5. Over all years, phone-class spectral mapping matches only the target's own records (2). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7) (deciding priors); [[3]](#ref-3), [[4]](#ref-4) (state of the art) and [[9]](#ref-9), all [later]. Known-item recall 1.0 (3 of 3 cited decoders).

## References

Numbered by first citation. BibTeX in the same order and keys: [impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition.bib](impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition.bib).

1. <a id="ref-1"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Target. [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md) [wiki: isca-janke10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10/article.md) [wiki: isca-janke10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10_interspeech/article.md)
2. <a id="ref-2"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010), Valencia*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). Prior, same group; target ref. [4]. [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
3. <a id="ref-3"></a>Wand, M., Janke, M., Schultz, T. “Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 601-604. doi:[10.21437/Interspeech.2011-241](https://doi.org/10.21437/Interspeech.2011-241). Later, same group. [later] [wiki: isca-wand11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand11_interspeech/article.md)
4. <a id="ref-4"></a>Wand, M., Janke, M., Schultz, T. “The EMG-UKA Corpus for Electromyographic Speech Processing.” *Proc. Interspeech 2014*, 2014, 1593-1597. doi:[10.21437/Interspeech.2014-379](https://doi.org/10.21437/Interspeech.2014-379). Later, same group. [later] [wiki: isca-wand14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14b_interspeech/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior, same group; target ref. [5]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Wand, M., Jou, S. S., Toth, A. R., Schultz, T. “Impact of Different Speaking Modes on EMG-based Speech Recognition.” *Proc. Interspeech 2009*, 2009, 648-651. doi:[10.21437/Interspeech.2009-228](https://doi.org/10.21437/Interspeech.2009-228). Prior, same group; target ref. [7]. [wiki: isca-wand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand09_interspeech/article.md)
7. <a id="ref-7"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
8. <a id="ref-8"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior. [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
9. <a id="ref-9"></a>Herff, C., Janke, M., Wand, M., Schultz, T. “Impact of Different Feedback Mechanisms in EMG-based Speech Recognition.” *Proc. Interspeech 2011*, 2011, 2213-2216. doi:[10.21437/Interspeech.2011-579](https://doi.org/10.21437/Interspeech.2011-579). Later, same group. [later] [wiki: isca-herff11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-herff11_interspeech/article.md)
