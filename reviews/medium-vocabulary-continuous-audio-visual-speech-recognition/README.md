# Medium vocabulary continuous audio-visual speech recognition

Pascal Wiggers, Jacek C. Wojdeł, Leon J. M. Rothkrantz. Proc. ICSLP 2002, Denver, 2002. [doi:10.21437/ICSLP.2002-433](https://doi.org/10.21437/ICSLP.2002-433)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Polyphone telephone speech for audio; about 500 audio-visual utterances, five Dutch speakers | Voiced speech |  | ● Standard |
| M02 Teacher signal | Word transcripts | Transcripts |  | ● Standard |
| M03 Train / calibrate | Audio models extended with visual dimensions; weights set manually per known noise level | Automatic or trained weights, among 24 earlier stating a rule | 15 of 24 | ▼ Behind (15 of the 24 earlier recognizers that state a rule set weights automatically or by training; this paper uses outside knowledge of the noise level (Sec. 7).) |
| M04 Use-time act | Read Dutch; white noise added to test audio | Voiced speech with added noise |  | ● Standard |
| M05 Sensing | PC microphone; 25 Hz lip geometry and intensity features | Microphone plus mouth video |  | ● Standard |
| M06 Decoding | Multi-stream HMM, phoneme audio units, viseme-tied lip stream | Lip stream in audio units or whole words, among 27 earlier with known units | 24 of 27 | ● Standard (Viseme units beside phoneme audio units in 3 of 27 earlier recognizers with known units; vocabulary size belongs to the task.) |
| M07 Runtime aids | 1,050-word bigram trained on the corpus | Bigram or task grammar |  | ● Standard |
| M08 Output | Word strings | Word strings |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Prompt transcripts | Corpus transcripts |  | ● Standard |
| M12 Evaluation | One 40-utterance test set, same speakers; weights compared on it | One held-out test set |  | ● Standard (Weight selection on the test set weakens the ranking of Tables 2 and 4, not the clean-accuracy loss.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable |

</details>

## Verdict

No other recognition result exists on this five-speaker Dutch corpus [[1]](#ref-1), then or now (the second author's [later] 2003 thesis repeats the same tables [[2]](#ref-2)), so there is no shared measure; where IBM's earlier 10,400-word recognizer cut WER from 12.4% to 11.3% with vision at 19.5 dB SNR [[3]](#ref-3), the best audio-visual system here loses clean word accuracy, 82.09% against 83.82% for audio alone (Tables 1 and 4). The changed decoder, phoneme units for audio and viseme-tied units for the lips (M06), is standard: viseme units beside phoneme audio units appear in 3 of 27 earlier recognizers whose units are known (Appendix), and the 1,050-word task, not the decoder, is what differs from them. The weight setting (M03) is behind: weights are set manually per known noise level, as the authors concede (§7), while 15 of the 24 earlier recognizers that state a rule set them automatically or by training [[4]](#ref-4) (Appendix). Under white noise the gain is real: 12 points of word recognition at 5 dB (§6), and in the later thesis an average effective noise reduction of 1.4 dB below 8 dB, 2.5 dB with the noise-dependent consonant weights [[2]](#ref-2); IBM reports about 4 dB for models trained at 19.5 dB and tested in babble noise, on another measure and corpus [[3]](#ref-3).

## Against the field, component by component

### M06 Decoder: phoneme audio stream, viseme-tied lip stream

**Usual approach:** before 2002-03, 27 of 30 audio-visual recognizers with a known task stay below 1,000-word continuous recognition, and 24 of 27 with known units model the lips in the audio units or as whole words (Appendix). Viseme units beside phoneme audio units go back to "62 phoneme or 42 viseme states" for continuous spelling [[5]](#ref-5), [[6]](#ref-6) and a master-slave HMM [[7]](#ref-7); at 10,400 words the lips keep phone units in the decoder, with 13 viseme-level weights only in N-best rescoring [[8]](#ref-8). Tying the lip stream by 18 viseme classes (Table 3) is the design of those three earlier systems; the vocabulary size is a property of the task, not of the decoder.

**State of the art:** at the target's publication, the best earlier result (2001): IBM's speaker-independent 10,400-word system went from 12.4% to 11.3% WER with HiLDA fusion, while plain concatenation degraded to 13.3% [[3]](#ref-3). No later result exists on this corpus (Appendix).

Training is matched (§5.1), and with equal weights the phoneme multi-stream system reproduces feature fusion exactly (Tables 1 and 2). At the best weights tying adds 2.68 accuracy points over phoneme units, but the gap between words recognized and accuracy grows from 0.42 points for audio alone to 3.83 points<!--calc-->: the lip stream adds insertions. The thesis reports that a stand-alone lip reader on this corpus stayed at "pure chance" (§7.3.1) [[2]](#ref-2), unmentioned in the paper (§3).

Verdict: standard. A viseme-unit lip stream beside phoneme audio units is in 3 earlier designs [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (Appendix).

### M03 Training and stream weights: audio-bootstrapped models, hand-set weights

**Usual approach:** 15 of the 24 earlier recognizers that state a rule set weights automatically or by training, 5 manually per condition, 4 use none (Appendix). Extending the audio Gaussians with visual dimensions (§5.1) suits about 500 training utterances; the weights do not: they "were set in an ad hoc manner depending on outside knowledge of the noise levels" (§7), and the consonant-viseme weights follow a schedule that peaks at 0.8 dB (§6).

**State of the art:** at the target's publication, the best earlier design (2001): automatic fusion for continuous numbers whose weight follows the entropy of the audio posteriors "averaged over the whole test set", with no known SNR [[4]](#ref-4); earlier, weights computed during recognition from estimated stream reliability [[5]](#ref-5).

The headline "Improvements up to 16%" (§7) comes from this oracle schedule; the thesis adds that "the noise level must be known beforehand" [[2]](#ref-2).

Verdict: behind, against the best comparable work [[4]](#ref-4) and 15 earlier recognizers that meet the condition (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Polyphone telephone speech for audio; about 500 audio-visual utterances, five Dutch speakers | Voiced speech | – | standard |
| M02 Training-only supervision | Word transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Audio models extended with visual dimensions; weights set manually per known noise level | Automatic or trained weights, among 24 earlier stating a rule (15) | Entropy-driven automatic fusion [[4]](#ref-4) | behind |
| M04 Use-time action | Read Dutch; white noise added to test audio | Voiced speech with added noise | – | standard |
| M05 Sensors | PC microphone; 25 Hz lip geometry and intensity features | Microphone plus mouth video | – | standard |
| M06 Processing and decoding | Multi-stream HMM, phoneme audio units, viseme-tied lip stream | Lip stream in audio units or whole words, among 27 earlier with known units (24) | – | standard |
| M07 Lexicon and LM | 1,050-word bigram trained on the corpus | Bigram or task grammar | – | standard |
| M08 Output | Word strings | Word strings | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompt transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | One 40-utterance test set, same speakers; weights compared on it | One held-out test set | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Clean-speech gain.** §5.3 says the viseme system improves on audio alone "even when both streams have equal weights"; its accuracy is 80.28% against 83.82% (Tables 1 and 4). Only words recognized rise, 84.24% to 85.56%.
- **Weights chosen on the test set.** Weighting schemes were run "on the test set" (§5.2), so the best rows of Tables 2 and 4 are selected on the 40 test utterances.
- **Task scale.** §1 says "most results presented so far are limited to isolated word recognition" or digits, yet its own ref. 1 [[8]](#ref-8) and [[3]](#ref-3) ran 10,400-word continuous recognition earlier, with no comparison.

## What the field needs next

- M03: weights estimated from the signal on this task, against the oracle schedule of Fig. 1.
- M06: viseme-tied against phoneme-unit lip streams at 1,000 words or more, in accuracy.
- M12: a development set for weights and a test set with its word count and speaker split.

## Questions for the authors

- How many words do the 40 test utterances contain, and is it 40 in total or per speaker?
- Do test sentences occur in the training transcriptions or in the bigram's text?
- Were the noisy-condition systems trained on clean audio only?
- What accuracy does the viseme-tied lip stream reach on its own?

## Appendix: literature search

Population: audio-visual speech recognizers (acoustic and lip or face video combined, with a recognition result) dated against 2002-09 (ICSLP 2002, Denver, 16-20 September): prior = first public before 2002-03, 38 recognizers, 27 in the collection; [concurrent] (2002-03 to 2003-03) 4 listed, not counted: Liu et al. ICSLP 2002 (coupled HMM), Heckmann et al. ICSLP 2002, Lucey et al. ICSLP 2002, Bengio NIPS 2002; [later] same experiment: [[2]](#ref-2). Candidate decisions: the 1,488 decisions of the M03 topic table, re-dated from 2001-09 to 2002-09; added Heckmann et al. 2001 [[4]](#ref-4), Dupont and Luettin 2000 (now in the collection) and the target's ref. 2 (Verma et al. 1999, late integration on continuous speech; vocabulary not stated in the citation, so unclassified for task scale); IBM's ICASSP 2001 large-vocabulary recognizers are not in the collection and are excluded from the count; excluded Daubias and Deléglise 2001 (lip location, no recognition result) and the same group's visual-only digit lip reader (Wojdeł and Rothkrantz 2001) and corpus paper (ICSLP 2002). Main texts naming the corpus or the paper: 9 besides the target; none reports a later recognition result on the corpus.

- **M06 av-recognizer-stream-integration-and-asynchrony** (topic table, appended). Inclusion rule: the population above, labelled from each main text by task scale (continuous word recognition with a vocabulary of 1,000 words or more vs smaller tasks) and by the units of the visual stream (viseme units beside phoneme or sub-word audio units vs the audio units or whole words); studies with no source text labelled only from a citing paper's description, else unclassified. Collection counts: slot-filled 7,345, keyword matches 368 unique studies. Design counts of 38: large-vocabulary continuous 3 [[8]](#ref-8), [[3]](#ref-3) and IBM's AVSP 2001 impaired-speech study; smaller task 27; unclassified 8. Visual units: viseme beside phoneme or sub-word audio 3 [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); other 24; unclassified 11. Both designs together: 0 of the 27 with known units. Tier: confirmed (design labels per study). Read: [[3]](#ref-3) (best earlier value 11.3% WER, different corpus), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); [later]: [[2]](#ref-2). Known-item recall in this review 0.93 (25 of 27 population members in the collection found by keyword matches); 0.73 in the topic table.
- **M03 avsr-stream-weight-setting** (topic table, appended). Inclusion rule: the same 38 recognizers, labelled for how stream weights are set: automatically or by training (reliability or confidence measure, SNR mapping, discriminative training), manually per condition, none or fixed, not stated; unclassified when no description of the rule is available. Collection counts: slot-filled 7,345, keyword matches 1,011 unique studies. Design counts of 38: automatically or by training 15, manually per condition 5, none or fixed 4, not stated 6, unclassified 8; 15 of the 24 that state a rule. Tier: confirmed (design labels per study). Read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6). Known-item recall in this review 0.96 (26 of 27); 1.0 in the topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wiggers, P., Wojdeł, J. C., Rothkrantz, L. J. M. “Medium vocabulary continuous audio-visual speech recognition.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002), Denver*, 2002. doi:[10.21437/ICSLP.2002-433](https://doi.org/10.21437/ICSLP.2002-433). Target. [wiki: isca-wiggers02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wiggers02_icslp/article.md)
2. <a id="ref-2"></a>Wojdeł, J. C. “Automatic Lipreading in the Dutch Language.” *PhD thesis, Technische Universiteit Delft*, 2003. <https://openalex.org/W1607796654> Later; second author's thesis, Sec. 7.3 reports the same experiment and tables. [later] [wiki: oa-W1607796654](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W1607796654/article.md)
3. <a id="ref-3"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001), Aalborg*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; IBM ViaVoice, 10,400-word vocabulary, HiLDA and concatenative feature fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
4. <a id="ref-4"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001), Aalborg*, 2001, 189-194. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Prior; continuous numbers, automatic fusion from the entropy of the audio posteriors. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; continuous spelling, phoneme units for audio and viseme units for video, weights from estimated reliability. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; phoneme and viseme activations, SNR-mapped weight bias. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
7. <a id="ref-7"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio visual speech recognition and segmental master slave HMM.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; viseme units for the lips beside acoustic pseudo-diphones. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
8. <a id="ref-8"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Final Workshop 2000 Report).” *IDIAP Research Report RR-00-35 (JHU CLSP summer workshop 2000)*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; cited by the target as ref. 1; large-vocabulary audio-visual recognition, viseme-based context questions for visual models. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)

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
- [`components/M03/avsr-stream-weight-setting.csv`](../../components/M03/avsr-stream-weight-setting.csv): M03 topic "avsr-stream-weight-setting", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)
- [`components/M06/av-recognizer-stream-integration-and-asynchrony.csv`](../../components/M06/av-recognizer-stream-integration-and-asynchrony.csv): M06 topic "av-recognizer-stream-integration-and-asynchrony", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [DCT-based video features for audio-visual speech recognition](../dct-based-video-features-for-audio-visual-speech-recognition/) (2002). First video-only result on its one-speaker number corpus (28% WER); its finding that DCT beats geometric lip features rests on two different speakers and corpora.
- [Audio-Visual Speech Recognition in Challenging Environments](../audio-visual-speech-recognition-in-challenging-environments/) (2003). First audio-visual recognizer tested on office-webcam and moving-car video: vision cut babble-noise error in both, but on real car audio its gain was small and inconsistent.
- [Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images](../audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images/) (2003). First reported speech recognition from a side camera on the lips, as a phone would see them; it beat audio alone in noise, but no frontal camera or hand-held phone was ever tested.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
