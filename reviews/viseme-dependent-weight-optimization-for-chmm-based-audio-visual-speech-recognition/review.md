# Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition

Alexey Karpov, Andrey Ronzhin, Konstantin Markov, Miloš Železný. Interspeech 2010, Makuhari. [doi:10.21437/Interspeech.2010-710](https://doi.org/10.21437/Interspeech.2010-710)

## Verdict

No other result shares the headline's condition: per-viseme weights give 97.3% word recognition at 25 dB and 65.0% at 5 dB babble noise against 96.6% and 62.6% with one global weight pair on a private ten-speaker Russian digit test (Table 2) [[1]](#ref-1); the closest earlier design, 13 viseme-class weights tuned on a held-out set in the target's own ref. 2, moved clean large-vocabulary WER from 13.35% to 13.22% on a separate test set [[2]](#ref-2). The changed component, a separate audio-video weight pair for each of ten viseme classes (M03), is not new: 3 of 62 classified earlier audio-visual recognizers already used per-unit weights (Appendix), all fitted on training or held-out data [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). It is behind that best comparable work on protocol: per-viseme and global weights are both picked by minimizing WER, with only a training and a test split named (Secs. 3.1-3.3). What is new is the setting, a state-asynchronous coupled-HMM decoder (M06) and Russian. The headline "relative reduction of WER by 20%" (Abstract) holds only at 25 dB; at 5 and 10 dB the reduction is 5-6%<!--calc-->, and with no development split named the gains were most likely selected on the data that measure them.

## Against the field, component by component

### M03 Calibration: one weight pair per viseme class

**Usual approach:** Of 62 classified audio-visual recognizers before 2010-03, 59 apply one audio and one video weight to the whole stream, whether global, per noise condition or per frame, or use no stream weights (Appendix). Per-unit weights were in print: in Jourlin's recognizer a "labial weight is attached to each recognition unit", fitted "to minimise error rate on a learning set" [[3]](#ref-3); Miyajima et al. trained model-dependent weights by discriminative descent on training data at the test SNR [[4]](#ref-4); and the JSALT 2000 report gave one weight to each of 13 viseme classes, tuned by simplex search on a held-out set and scored on a separate test set (Sec. 5.5.4) [[2]](#ref-2). The paper cites the JSALT report only for asynchronous multi-stream HMMs (Sec. 1). Its search runs class by class in steps of 0.1 within ±0.4 of the global weight (Sec. 3.3).

**State of the art:** A [later] 2022 decision-fusion network with time-varying reliability inputs gives a 51% average relative WER reduction over hybrid audio-only on LRS2 (43% for its end-to-end system) and beats oracle dynamic stream weighting [[5]](#ref-5); per-unit static weights have no later result on a shared benchmark.

Verdict: behind, against the best comparable work. Three earlier recognizers fit per-unit weights without the test outcome: on training data [[3]](#ref-3), [[4]](#ref-4) and, closest to this design, on a held-out set with viseme classes [[2]](#ref-2). The target names only a training split (60% of each speaker's utterances) and a test split (Sec. 3.1), and tunes both the baseline weights (Sec. 3.2) and the per-viseme weights (Sec. 3.3) to the minimum of the WER. If that WER is the test WER, searching ten classes over nine values each per SNR on the same roughly 600 digit strings makes part of the 0.7- to 2.4-point gain a selection effect<!--calc-->. The authors concede that at 10 dB the per-viseme weights "are not much different from the optimal global stream weights" (Sec. 3.3).

The per-class reading of the weights (Fig. 5), more video for labial and rounded visemes in noise, is the paper's own addition; its silence result repeats the JSALT finding that silence is better modeled by audio (Sec. 5.3) [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten speakers reading sentences and digit strings aloud | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Phoneme transcripts; ten-class viseme map from the group's earlier work | Phoneme labels with a viseme map | – | standard |
| M03 Training and adaptation | One audio-video weight pair per viseme class, tuned to minimum WER | Whole-stream weights, of 62 classified (59) | – | behind |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | Microphone plus 25 fps video; MFCC and PCA/LDA mouth pixels | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Coupled HMM as a two-stream product HMM | Synchronous multi-stream or coupled HMM | – | standard |
| M07 Lexicon and LM | Connected digits at test, phonetically balanced sentences in training | Closed vocabulary | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Private Russian corpus, 10 speakers, 1500 phrases | Small private corpora | – | standard |
| M12 Evaluation | Word recognition rate per SNR with babble noise; one tuning pass | Accuracy over SNR with added noise | – | not reported |
| M13 Device and cost | Not reported | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- Per-pair weights "lead to relative reduction of WER by 20%" (Abstract) and "10-20% depending on acoustical environment" (Sec. 4): taking WER as 100 minus the word recognition rate, as the paper does, Table 2 gives 37.4 to 35.0 at 5 dB (6.4% relative), 20.6 to 19.6 at 10 dB (4.9%) and 3.4 to 2.7 at 25 dB (20.6%)<!--calc-->. The 10% lower bound is not met at either noisy SNR.
- The clean-speech gain is 0.7 points of word recognition rate, about 13 to 25 words on a test of 1,800 to 3,600 digits<!--calc-->, with no significance test or per-speaker breakdown (Table 2).
- "setting the AV weights must to be done on a per-viseme basis" (Sec. 4): the baseline is a WER-minimizing sweep over 20 weight pairs per SNR (Sec. 3.3), on data the paper does not separate from the test set, not per-model weights trained on training data [[4]](#ref-4).
- "We attempt to fill the gap in this area and propose viseme-dependent modality weights" (Sec. 1): viseme-class weights tuned on held-out data were reported ten years earlier in the paper's own ref. 2 [[2]](#ref-2).

## What the field needs next

- M03: choose the per-viseme weights on a development split and report test WER, against per-model weights trained discriminatively on the same split.
- M12: give results per speaker and over several train/test partitions, so that a 0.7-point gain can be judged against its spread.
- M06: compare per-viseme weights with frame-level reliability weighting in the same coupled-HMM decoder [[5]](#ref-5).

## Questions for the authors

- Which data were used to choose the global weights of Table 2 and the per-viseme weights of Fig. 5: the test digits, or a held-out part of the training sentences?
- Is the word recognition rate in Table 2 percent correct or accuracy with insertions, and how was WER derived from it?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only, corpus-only, speaker-identification-only and single-modality studies excluded; versions merged by title; every work the target cites given a decision; target excluded), dated against 2010-09: prior before 2010-03, [concurrent] 2010-03 to 2011-03, [later] after 2011-03; each labelled for the granularity of its stream weights: per-unit (per word, phone, viseme or model class) or one weight pair for the whole stream (global, per condition or per frame, including systems without stream weights). Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision. Prior population 71: 61 in the collection, 9 cited by the target and absent from it, and Rogozan and Deléglise 1998, named with unit- or class-dependent weights by [[6]](#ref-6). Of the 62 classified (confirmed, per-study labels): per-unit 3 (the JSALT 2000 report [[2]](#ref-2), Jourlin 1997 [[3]](#ref-3) and Miyajima et al. 2000 [[4]](#ref-4), all read), whole stream or none 59; unclassified 9 (2 in the collection without source text; 7 absent from it, among them Glotin et al. 2001 and Patel and Ouazzane 2007, which the target credits only with weights that depend on "AV models", and Rogozan and Deléglise 1998). [concurrent] included 4. Keyword matches for unit-, model-, class-, phone-, viseme-, word- or state-dependent weights over the main text of the 58 included recognizers with source text: 4 studies, of which 2 use per-unit weights, 1 lists them as earlier work [[6]](#ref-6) and 1 concerns HMM mixture weights; the JSALT 2000 report, whose damaged text layer the keywords miss, was labelled from its Ch. 1 and Sec. 5.5. Later work read for the state of the art: [[5]](#ref-5). Known-item recall 1.0 (1 of 1 cited recognizer in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Karpov, A., Ronzhin, A., Markov, K., Železný, M. “Viseme-Dependent Weight Optimization for CHMM-Based Audio-Visual Speech Recognition.” *Interspeech 2010*, 2010, 2678–2681. doi:[10.21437/Interspeech.2010-710](https://doi.org/10.21437/Interspeech.2010-710). Target. [wiki: isca-karpov10-viswopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-karpov10-viswopt/article.md) [wiki: isca-karpov10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-karpov10_interspeech/article.md) [wiki: isca-karpov10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-karpov10/article.md)
2. <a id="ref-2"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *Center for Language and Speech Processing, Johns Hopkins University; IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; the target's ref. 2; 13 viseme-class weights tuned on a held-out set. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
3. <a id="ref-3"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 69–72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; one weight per recognition unit, fitted on a learning set. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
4. <a id="ref-4"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; model-dependent stream weights trained by GPD on training data. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
5. <a id="ref-5"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net with reliability inputs beats oracle stream weighting. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md)
6. <a id="ref-6"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423–435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; lists unit- and class-dependent weights as earlier work. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
