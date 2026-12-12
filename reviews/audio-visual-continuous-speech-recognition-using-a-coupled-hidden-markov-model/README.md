# Audio-Visual Continuous Speech Recognition Using a Coupled Hidden Markov Model

Xiaoxing Liu, Yibao Zhao, Xiaobo Pi, Luhong Liang, Ara V. Nefian. ICSLP 2002, Denver, pp. 213-216. [doi:10.21437/ICSLP.2002-123](https://doi.org/10.21437/ICSLP.2002-123)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced English digit strings, XM2VTS, 295 speakers | Voiced speech of an audio-visual corpus |  | ● Standard |
| M02 Teacher signal | Phoneme-viseme labels from an audio-only recogniser and a phoneme-viseme table | Transcript or audio-alignment labels |  | ● Standard |
| M03 Train / calibrate | Isolated then embedded EM training on clean audio; per-SNR stream exponents | HMMs trained on clean audio; per-condition stream weights |  | ● Standard (the data used to set the exponents is not named) |
| M04 Use-time act | Voiced continuous digits, offline; white noise added to test audio | Voiced speech, offline; added audio noise |  | ● Standard |
| M05 Sensing | Microphone and camera; tracked mouth region, PCA then LDA features | Microphone and mouth region of interest |  | ● Standard |
| M06 Decoding | Phoneme-viseme coupled HMMs (three states per chain, cross-chain transitions, synchrony at phone boundaries) in a token-passing decoder | Streams kept in step or combined after classification, among 28 prior recognizers | 21 of 28 | ● Standard (7 of 28 earlier recognizers let the streams drift out of step; one coupled the chains) |
| M07 Runtime aids | Digit vocabulary; word network of all test words; no language model stated | Closed small vocabulary |  | ● Standard |
| M08 Output | Digit word string | Word string |  | ● Standard |
| M09 Confirmation | None (offline) | – |  | – Not applicable |
| M10 Correction | None (offline) | – |  | – Not applicable |
| M11 Eval reference | XM2VTS prompts | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Speaker-independent 200/95 split; one run; audio-only baseline only | Held-out speakers at stated SNRs |  | ● Standard |
| M13 Hardware & limits | Not stated | – |  | – Not applicable |

</details>

## Verdict

On speaker-independent XM2VTS digits (200 training, 95 test speakers) with white noise added only to the test audio, the paper's 24.62% WER at 0 dB, against about 80% for its own audio-only system [[1]](#ref-1), had no earlier result on that split, and five years later Seymour et al. reached about 5.3% at 0 dB on the same split and noise, roughly a fifth of the error, with video alone at 14.82% [[2]](#ref-2)<!--calc-->. The one changed component, phoneme-viseme coupled HMMs in a continuous decoder (M06), is standard: 7 of 28 earlier audio-visual recognizers let the streams drift out of step within a unit, the paper's own reference 8 trained phone-synchronous product HMMs jointly [[3]](#ref-3), and Chu and Huang had coupled an audio and a visual chain two years earlier [[4]](#ref-4) (Appendix). Its central claim, that coupling captures asynchrony while preserving audio-visual dependencies (§6), is unsupported: the only comparator is audio alone (§5), so the "over 55%" reduction at 0 dB measures adding video, not coupling. Exponents chosen per noise level, with no held-out data named and the test SNR known (§4), in our reading make Table 1 optimistic<!--calc-->.

## Against the field, component by component

### M06 Decoding: phoneme-viseme coupled HMMs

**Usual approach:** 21 of 28 labelled audio-visual recognizers first public before 2002-03 keep the streams in step (concatenated features or state-synchronous streams) or combine them after classification; 7 let the state sequences drift out of step within a unit, all on connected or continuous strings, among them word-level composite models [[5]](#ref-5) and the jointly trained phone-synchronous product HMM of the 2000 JHU workshop [[3]](#ref-3) (Appendix). The paper keeps phone-boundary synchrony (§2) and conditions each chain on both chains' previous states.

**State of the art:** a jointly trained product HMM (2003) reached 4.1% WER on IBM connected digits at -2.2 dB with noise-matched training, and that paper treats the coupled HMM as a product HMM with per-stream transitions (§3.4) [[6]](#ref-6). On the target's own split and noise, the [later] best is about 5.3% WER at 0 dB for maximum weighted stream posteriors with weights set without knowing the noise (Fig. 2) [[2]](#ref-2), against 24.62%; test material differs (15,200 digit tokens against 700 sequences), and video-only 14.82% against about 42% puts much of the gap in the visual front end<!--calc-->.

The coupled structure predates the paper: Chu and Huang conditioned each chain's state "on the previous state in the opposite chain" (§2.1), one model per digit, on speaker-independent connected digits [[4]](#ref-4); the paper does not cite them, and its §1 credits the product HMM to reference 2 alone. What it changes is the unit, one coupled model per phoneme-viseme pair (§2) refined by embedded training (§3), and embedded joint training of phone-level asynchronous models was already in its own reference 8, which it cites for feature fusion and the phoneme-viseme table but never for its product HMM [[3]](#ref-3). Verdict: standard; coupling and phone-level asynchrony both have read priors, and their combination is a narrow increment.

No experiment in §5 locates a gain in the coupling. At 0 dB Chu and Huang's coupled model reached 53.3% word accuracy against 36.6% for feature concatenation and 12.4% for audio alone (Table 1) [[4]](#ref-4), while Dupont and Luettin found a "not significant" gain for out-of-step over in-step modelling (§IV-C) [[5]](#ref-5). With audio alone as its only baseline (§5), the paper gives no data on which side of that split record it falls.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced English digit strings, XM2VTS, 295 speakers | Voiced speech of an audio-visual corpus | – | standard |
| M02 Training-only supervision | Phoneme-viseme labels from an audio-only recogniser and a phoneme-viseme table | Transcript or audio-alignment labels | – | standard |
| M03 Training and adaptation | Isolated then embedded EM training on clean audio; per-SNR stream exponents | HMMs trained on clean audio; per-condition stream weights | – | standard |
| M04 Use-time action | Voiced continuous digits, offline; white noise added to test audio | Voiced speech, offline; added audio noise | – | standard |
| M05 Sensors | Microphone and camera; tracked mouth region, PCA then LDA features | Microphone and mouth region of interest | – | standard |
| M06 Processing and decoding | Phoneme-viseme coupled HMMs (three states per chain, cross-chain transitions, synchrony at phone boundaries) in a token-passing decoder | Streams kept in step or combined after classification, among 28 prior recognizers (21) | – | standard |
| M07 Lexicon and LM | Digit vocabulary; word network of all test words; no language model stated | Closed small vocabulary | – | standard |
| M08 Output | Digit word string | Word string | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | XM2VTS prompts | Corpus transcripts | – | standard |
| M12 Evaluation | Speaker-independent 200/95 split; one run; audio-only baseline only | Held-out speakers at stated SNRs | – | standard |
| M13 Device and cost | Not stated | – | – | not applicable |

## Where the claims outrun the evidence

- **Coupling credited without a comparator.** The claim that the model "preserves the natural properties of audio-visual speech" (§6) rests on audio-visual against audio-only figures (Table 1, Fig. 2); no alternative set up in §1 is run on the same features.
- **Tuned exponents.** The per-SNR exponents "are obtained experimentally to minimize the average word error rate" (§4) with no development set named, unlike [[5]](#ref-5) (Table II caption), and they presuppose a known test SNR, which [[2]](#ref-2) does not (§1).
- **Weak reference.** Training audio is clean (§5); read from Fig. 2, audio-only WER rises from about 1% clean to about 8% at 30 dB, so the 0 dB reduction is taken against a weak baseline.
- **Prior work misdescribed.** §1 calls its reference 10 state-synchronous, yet that paper is titled "Asynchronous stream modeling for large vocabulary audio-visual speech recognition" [[7]](#ref-7).
- **"Consistently at all SNR levels" (§6).** At the clean point the two curves meet (Fig. 2); no significance test is given (§5).

## What the field needs next

- M06: run coupled, product and state-synchronous HMMs with the same units, features and exponent search, isolating the cross-chain transitions.
- M03 and M12: set stream exponents on held-out speakers without the test SNR and report confidence intervals.

## Questions for the authors

- On which data were the per-SNR stream exponents chosen, and what were their values?
- How does a feature-concatenation or product HMM with the same units score?
- Does the ICME 2002 paper [[8]](#ref-8) report the same experiment?

## Appendix: literature search

- Dating: target first public 2002-09 (ICSLP 2002, Denver, 16-20 September); prior before 2002-03, [concurrent] 2002-03 to 2003-03, [later] after.
- M06, av-recognizer-stream-integration-and-asynchrony (topic table, appended). Counts: 7,345 unique studies slot-filled for M06; 368 unique studies by keyword matches for audio-visual integration terms. Inclusion rule: audio-visual speech recognizers (acoustic and lip or face video combined, with a recognition result) first public before 2002-03, namely the 38 prior members of this topic table's population dated against 2002-09, plus Chu and Huang 2000 [[4]](#ref-4) (outside the collection, read from the ISCA archive); each labelled from its main text by whether the audio and visual state sequences may be out of step within a word or sub-word unit, and by whether each stream's next state is conditioned on both streams' previous states. Perception, visual-only, synthesis, lip-tracking and corpus papers excluded; versions merged by real title; the target excluded. Population 40 prior: 28 labelled, 12 with no source text unclassified. Design labels, 28 labelled: kept in step or combined after classification 21; out of step within a unit 7 (all on connected or continuous strings: four recognizers from 1997 and 1998, [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4)); cross-chain transition coupling 1 [[4]](#ref-4). Usual design: in step or combined after classification, 21 of 28. Absence check: keyword search of all source texts in the collection for coupled hidden Markov models or CHMM; no record first public before 2002-03 matches, and the earliest besides the target are from 2003. Cited by the target: references 2 and 8 are in the population; reference 10 [[7]](#ref-7) has no source text in the collection and is counted as unclassified; references 5 [[8]](#ref-8) and 7 (Nefian et al., ICASSP 2002) are same-group [concurrent] work. Known-item recall: 2 of 2 prior decoders cited by the target and present in the collection are in the population (1.0); the topic table's own recall for its 1998-dated population is 0.73. Later XM2VTS digit studies: [[2]](#ref-2) keeps the 200/95 speaker split and white noise on test audio (state of the art for the standing, read from its Fig. 2); [[9]](#ref-9) keeps the 200/95 speaker split but trains on sessions 1-2, tests on session 4 and uses babble noise at 0, 6, 12 and 18 dB. Read at the matching passage: [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, X., Zhao, Y., Pi, X., Liang, L., Nefian, A. V. “Audio-Visual Continuous Speech Recognition Using a Coupled Hidden Markov Model.” *7th International Conference on Spoken Language Processing (ICSLP 2002), Denver*, 2002, 213-216. doi:[10.21437/ICSLP.2002-123](https://doi.org/10.21437/ICSLP.2002-123). Target; Intel Microcomputer Research Labs. [wiki: isca-liu02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu02_icslp/article.md)
2. <a id="ref-2"></a>Seymour, R., Stewart, D., Ming, J. “Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Later; XM2VTS digits, same 200/95 speaker split, white noise on test audio (Fig. 2). [later] [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md) [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md)
3. <a id="ref-3"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Final Workshop 2000 Report).” *IDIAP Research Report RR-00-35 (JHU CLSP summer workshop 2000)*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; cited by the target as ref. 8 for feature fusion and the phoneme-viseme table; jointly trained phone-synchronous product HMM (Sec. 5.3). [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
4. <a id="ref-4"></a>Chu, S. M., Huang, T. S. “Bimodal Speech Recognition Using Coupled Hidden Markov Models.” *6th International Conference on Spoken Language Processing (ICSLP 2000), Beijing*, 2000, 2, 747-750. doi:[10.21437/ICSLP.2000-377](https://doi.org/10.21437/ICSLP.2000-377). Prior; two-chain coupled HMM per digit, speaker-independent connected digits (Table 1).
5. <a id="ref-5"></a>Dupont, S., Luettin, J. “Audio-Visual Speech Modeling for Continuous Speech Recognition.” *IEEE Transactions on Multimedia*, 2000, 2(3), 141-151. doi:[10.1109/6046.865479](https://doi.org/10.1109/6046.865479). Prior; cited by the target as ref. 2; word-level out-of-step composite models on continuous M2VTS digits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-modeling-for-continuous-speech-recognition)
6. <a id="ref-6"></a>Potamianos, G., Neti, C., Deligne, S. “Joint Audio-Visual Speech Processing for Recognition and Enhancement.” *International Conference on Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/potamianos03_avsp.html> Later; jointly trained product HMM on IBM connected digits (Sec. 5.4). [later] [wiki: isca-potamianos03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_avsp/article.md)
7. <a id="ref-7"></a>Luettin, J., Potamianos, G., Neti, C. “Asynchronous Stream Modeling for Large Vocabulary Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP)*, 2001, 1, 169-172. doi:[10.1109/ICASSP.2001.940794](https://doi.org/10.1109/ICASSP.2001.940794). Prior; cited by the target as ref. 10 (with Potamianos listed first) and described there as state-synchronous.
8. <a id="ref-8"></a>Liang, L., Liu, X., Zhao, Y., Pi, X., Nefian, A. V. “Speaker Independent Audio-Visual Continuous Speech Recognition.” *IEEE International Conference on Multimedia and Expo (ICME 2002)*, 2002, 25-28. doi:[10.1109/ICME.2002.1035365](https://doi.org/10.1109/ICME.2002.1035365). Concurrent; same group; cited by the target as ref. 5 for the visual front end. [concurrent]
9. <a id="ref-9"></a>Dean, D., Lucey, P., Sridharan, S., Wark, T. “Fused HMM-Adaptation of Multi-Stream HMMs for Audio-Visual Speech Recognition.” *Interspeech*, 2007, 666-669. doi:[10.21437/Interspeech.2007-285](https://doi.org/10.21437/Interspeech.2007-285). Later; XM2VTS digits, same 200/95 speaker split, sessions 1-2 train and 4 test, babble noise. [later] [wiki: isca-dean07-fhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07-fhmm/article.md) [wiki: isca-dean07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07_interspeech/article.md)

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
- [`components/M06/av-recognizer-stream-integration-and-asynchrony.csv`](../../components/M06/av-recognizer-stream-integration-and-asynchrony.csv): M06 topic "av-recognizer-stream-integration-and-asynchrony", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [DCT-based video features for audio-visual speech recognition](../dct-based-video-features-for-audio-visual-speech-recognition/) (2002). First video-only result on its one-speaker number corpus (28% WER); its finding that DCT beats geometric lip features rests on two different speakers and corpora.
- [Medium vocabulary continuous audio-visual speech recognition](../medium-vocabulary-continuous-audio-visual-speech-recognition/) (2002). No shared measure: the only result on its Dutch corpus. Video helps in noise, but clean accuracy falls (82.09% vs 83.82% audio-only) and noise weights are set manually from the known noise level.
- [Audio-Visual Speech Recognition in Challenging Environments](../audio-visual-speech-recognition-in-challenging-environments/) (2003). First audio-visual recognizer tested on office-webcam and moving-car video: vision cut babble-noise error in both, but on real car audio its gain was small and inconsistent.
- [Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images](../audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images/) (2003). First reported speech recognition from a side camera on the lips, as a phone would see them; it beat audio alone in noise, but no frontal camera or hand-held phone was ever tested.
- [Improving Audio-Visual Speech Recognition with an Infrared Headset](../improving-audio-visual-speech-recognition-with-an-infrared-headset/) (2003). A worn infrared mouth camera cut lip-reading digit error from 31.68% to 22.08% against studio video, but speakers, light and resolution changed too; the authors' later study found it only comparable.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
