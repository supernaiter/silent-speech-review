# Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system

Martin Heckmann, Frédéric Berthommier, Christophe Savariaux, Kristian Kroschel. ICSLP 2000, Beijing. [doi:10.21437/ICSLP.2000-739](https://doi.org/10.21437/ICSLP.2000-739)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One male speaker, read number strings | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Two alignment passes from a bootstrapped network; video labels copied | Segmentation from audio, of 5 stating it | 3 of 5 | ● Standard (Second pass: 7.1% to 4.0% WER (Table 1).) |
| M03 Train / calibrate | Audio network pretrained on NUMBERS95, then trained further | Audio-visual corpus only, of 13 | 11 of 13 | ● Standard (About 11 points worse at 0 dB (Fig. 4).) |
| M04 Use-time act | Voiced speech, audio and video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | 8 kHz audio; six chroma-key lip parameters | Microphone plus mouth-region video |  | ● Standard (Blue lip ink (Sec. 2).) |
| M06 Decoding | Hybrid MLP/HMM per stream, hand-set exponent | Generative scoring, of 21 | 13 of 21 | ● Standard (Equals the better stream at -12 dB, -6 dB and clean (Fig. 5).) |
| M07 Runtime aids | 30-number dictionary | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | New one-speaker corpus, 1700 sentences | Small one-speaker corpora |  | ● Standard (–) |
| M12 Evaluation | WER per SNR, white noise | WER over SNR with added noise |  | ● Standard (Exponent data not stated (Sec. 2).) |
| M13 Hardware & limits | Blue lip ink; cost not given | Not reported in this era |  | ✕ Not reported (–) |

</details>

## Verdict

No earlier result shares this condition: the paper gives the first word error rates (WER) on its own one-speaker corpus of number strings, 4.0% for clean audio after relabelling and 35.1% video-only [[1]](#ref-1), and the best on the same recordings today is the group's own [later] 0.8% clean audio (0.6% audio-visual) and 22.1% video-only [[2]](#ref-2), with no other group reporting on the corpus (Appendix). The changed component, automatic multi-stage labelling with video labels copied from audio (M02), is standard: 3 of the 5 earlier audio-visual recognizers that state their training segmentation took it from audio, two from recognizers trained on other audio data [[3]](#ref-3), [[4]](#ref-4) (Appendix). Its measured value is the second alignment pass, which cut clean-audio WER from 7.1% to 4.0% (Table 1), 44% relative<!--calc-->. Pretraining the audio network on a telephone corpus (M03) is standard and its result negative: about one point gained at 12 dB, 11 lost at 0 dB (Fig. 4)<!--calc-->. The hybrid recognizer (M06) is standard; the labels are judged only by downstream WER, with no hand-labelled check (Secs. 3.2, 4).

## Against the field, component by component

### M02 Training supervision: automatic multi-stage segmentation, video labels copied from audio

**Usual approach:** Of 22 earlier audio-visual recognizers, 5 state how their training segmentation was obtained (Appendix): 3 took it from audio, by audio-only alignment [[3]](#ref-3), [[4]](#ref-4) or acoustic segmentation [[5]](#ref-5), and 2 hand-segmented [[6]](#ref-6).

**State of the art:** In 2023, Auto-AVSR [later] trains on automatic sentence transcripts with no frame labels and reaches 0.9% audio-visual WER on LRS3 [[7]](#ref-7); the gap is one of design.

Dupont and Luettin had segmented digit strings "using standard Viterbi alignment with a system trained on the Swiss" French Polyphone database and gave the visual models "the same initial segmentation" [[3]](#ref-3), and Potamianos et al. bootstrapped a single speaker's audio models from speaker-independent ones and the visual models from those [[4]](#ref-4); the authors name labelling with "an ANN trained on a different database" as the approach they extend (Sec. 3.2). Dupont and Luettin also re-aligned iteratively, without per-pass rates [[3]](#ref-3); the paper adds those rates: 28.5% WER with the bootstrapped network, 7.1% after the first labels, 4.0% after relabelling (Table 1). Verdict: standard. The authors call the copied video labels' phoneme-viseme synchrony "a rather coarse approximation" (Sec. 2), but at the same labelling step the group's [later] paper reached 25.9% against 35.1% (Table 1) after low-pass filtering the lip parameters [[2]](#ref-2), which points to feature noise rather than labels<!--calc-->.

### M03 Training: pretraining the audio network on a telephone corpus

**Usual approach:** Of 13 earlier recognizers with source text, 11 train the audio model on the audio-visual corpus alone; one bootstraps single-speaker audio models from speaker-independent ones [[4]](#ref-4) (Appendix). The paper pretrains on 3000 NUMBERS95 utterances (Sec. 3.2).

**State of the art:** In 2025, a [later] system built on a Whisper encoder reaches 1.9% WER on LRS3 with babble noise at 0 dB [[8]](#ref-8).

Pretraining gains about 1 point at 12 dB and costs about 7 points at -6 dB and 11 at 0 dB (Fig. 4)<!--calc-->. The authors report the "1–2%" gain and attribute the loss to NUMBERS95 being "recorded over telephone lines" (Secs. 4.1, 5). With equal labels and target data, this shows a mismatched channel hurting, not pretraining as such. Verdict: standard.

### M06 Processing: hybrid ANN/HMM with separate identification

**Usual approach:** Of 21 classified earlier audio-visual recognizers, 13 score frames generatively and 8 with neural networks (Appendix), among them a TDNN for continuously spelled letters [[9]](#ref-9).

**State of the art:** In 2022, a [later] decision-fusion network over hybrid posteriors with reliability inputs gave a 51% relative WER reduction over the hybrid audio-only model on LRS2 [[10]](#ref-10).

The claim that the fused score beats both streams at each SNR (Sec. 4.2) fails in Fig. 5: the fused curve lies on the video curve at -12 and -6 dB and on the audio curve for clean speech, gaining about 1 point at 0 dB and 2.5 at 6 dB<!--calc-->; the authors call the synergy "rather moderate" (Sec. 4.2). A manual per-noise-level exponent with the SNR known (Sec. 2) can fall back on the better stream. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One male speaker, read number strings | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Two alignment passes from a bootstrapped network; video labels copied | Segmentation from audio, of 5 stating it (3) | – | standard |
| M03 Training and adaptation | Audio network pretrained on NUMBERS95, then trained further | Audio-visual corpus only, of 13 (11) | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | 8 kHz audio; six chroma-key lip parameters | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Hybrid MLP/HMM per stream, hand-set exponent | Generative scoring, of 21 (13) | – | standard |
| M07 Lexicon and LM | 30-number dictionary | Closed vocabulary | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | New one-speaker corpus, 1700 sentences | Small one-speaker corpora | – | standard |
| M12 Evaluation | WER per SNR, white noise | WER over SNR with added noise | – | standard |
| M13 Device and cost | Blue lip ink; cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "These tests demonstrate the efficiency of the labeling process" (Sec. 4): no alternative labelling is scored; label quality enters only through WER (Table 1, Fig. 5).
- The audio-only curve of Fig. 5 (about 92% at -6 dB, 56% at 0 dB) matches the pretrained curve of Fig. 4, not the from-scratch one (85%, 45%), although the system "was trained directly on the new database" (Sec. 4.2). Against the from-scratch network (13% at 6 dB), the audio-visual gain at 6 dB is about half a point<!--calc-->.

## What the field needs next

- M02: score the automatic boundaries against a hand-labelled subset, and one against two passes on the audio-visual result.
- M02: viseme labels with their own timing against copied audio labels (Sec. 5).
- M03: pretraining on a channel-matched corpus against the telephone corpus, at each SNR.
- M11: a second speaker.

## Questions for the authors

- Are the Table 1 rates measured on the test half, and how many words does it hold?
- On which data was the fusion exponent for each SNR chosen?
- Which audio network gives the audio-only curve of Fig. 5?

## Appendix: literature search

- Population (all three topics): audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only and corpus-only studies and single-modality recognizers excluded; versions merged by title; every recognizer the target cites added; target excluded), dated against 2000-10: prior before 2000-04, [concurrent] 2000-04 to 2001-04. Candidates: the keyword population of the frame-scorer topic table, 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled), plus works without a record; every candidate given an include or exclude decision. Prior population 22: 13 with source text and 9 without (the target's two cited recognizers, Rogozan and Deléglise 1998 and Teissier et al. 1999, and seven others known from their records or from the group's 2001 paper); [concurrent] included 5.
- M02, avsr-training-segmentation-source. Inclusion rule: the population above, each labelled for how frame, state or segment boundaries used in training were obtained. Of the 22 priors (confirmed, per-study labels): automatic from audio 3 ([[3]](#ref-3), with a recognizer trained on another audio corpus; [[4]](#ref-4); [[5]](#ref-5)), hand segmentation 2 ([[6]](#ref-6) and Cox et al. 1997), not stated 8, no source text 9; 3 of the 5 that state the source. Deciding priors read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6). Later work read for the state of the art: [[7]](#ref-7). Known-item recall not computable: neither audio-visual recognizer the target cites has a record in the collection.
- M03, avsr-pretrained-audio-recognizer-extension (topic table, 349 keyword-matched AVSR studies, pattern match; 1526 slot-filled; its earlier known-item recall of 0.67 belongs to another target's citations). Inclusion rule: the population above, labelled for whether the audio model starts from a model trained on other or larger audio-only data. Of the 13 priors with source text: no other audio data named 11, initialised from larger audio-only models 1 ([[4]](#ref-4)), other corpus for segmentation only 1 ([[3]](#ref-3)); 9 unclassified. Read: [[4]](#ref-4), [[3]](#ref-3); state of the art read: [[8]](#ref-8).
- M06, avsr-frame-classifier-hybrid (topic table, 1011 keyword-matched studies, pattern match; 7345 slot-filled; its earlier known-item recall of 1.0 belongs to another target's citations). Inclusion rule: the population above, labelled for the frame or state scorer. Of 21 classified priors (1 unclassified): generative HMM or Gaussian mixture 13, neural network 8 (5 with source text; Stork et al. 1992, Bregler et al. 1993 and Meier et al. 1996 labelled from the group's 2001 description). Read: [[9]](#ref-9); state of the art read: [[10]](#ref-10).
- Corpus check for the standing: keyword matches for the corpus name over all main texts: only the target, the group's 2001 paper (two records) and the group's 2002 paper, which uses a second database with a different speaker.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-739](https://doi.org/10.21437/ICSLP.2000-739). Target. [wiki: isca-heckmann00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann00_icslp/article.md)
2. <a id="ref-2"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001, 189–194. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Later; same group, system and recordings. [later] [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
3. <a id="ref-3"></a>Dupont, S., Luettin, J. “Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database.” *5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; AV corpus segmented by a recognizer trained on another audio corpus. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
4. <a id="ref-4"></a>Potamianos, G., Cosatto, E., Graf, H. P., Roe, D. B. “Speaker independent audio-visual database for bimodal ASR.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 65–68. <https://www.isca-archive.org/avsp_1997/potamianos97_avsp.html> Prior; single-speaker models bootstrapped from speaker-independent audio models. [wiki: isca-potamianos97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos97_avsp/article.md)
5. <a id="ref-5"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio visual speech recognition and segmental master slave HMM.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; automatic acoustic segmentation projected onto the lip stream. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
6. <a id="ref-6"></a>Matthews, I., Bangham, J. A., Cox, S. “Audiovisual speech recognition using multiscale nonlinear image decomposition.” *4th International Conference on Spoken Language Processing (ICSLP 1996)*, 1996. doi:[10.21437/ICSLP.1996-10](https://doi.org/10.21437/ICSLP.1996-10). Prior; hand-segmented utterances. [wiki: isca-matthews96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews96_icslp/article.md)
7. <a id="ref-7"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-visual speech recognition with automatic labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Later; automatic transcripts, no frame alignment. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
8. <a id="ref-8"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based audio-visual speech recognition with minimal multimodal speech tokens.” *arXiv preprint*, 2025. arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Later; Whisper encoder pretrained on audio alone. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md)
9. <a id="ref-9"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; neural recognizer of continuously spelled letters. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
10. <a id="ref-10"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)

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
- [`components/M02/avsr-training-segmentation-source.csv`](../../components/M02/avsr-training-segmentation-source.csv): M02 topic "avsr-training-segmentation-source", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M03/avsr-pretrained-audio-recognizer-extension.csv`](../../components/M03/avsr-pretrained-audio-recognizer-extension.csv): M03 topic "avsr-pretrained-audio-recognizer-extension", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/avsr-frame-classifier-hybrid.csv`](../../components/M06/avsr-frame-classifier-hybrid.csv): M06 topic "avsr-frame-classifier-hybrid", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 29, 4 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models](../estimation-of-speech-acoustics-from-visual-speech-features-a-comparison-of-linear-and-non-linear-mod/) (1999). No matched benchmark at the time (r = 0.55 to 0.64, one speaker); later linear results are level. First to compare static and velocity lip input; the network dates from 1989; split unclear.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
