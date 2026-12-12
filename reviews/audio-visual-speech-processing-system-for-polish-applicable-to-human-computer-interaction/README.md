# Audio-visual speech-processing system for Polish applicable to human-computer interaction

Jadczyk, T. · Computer Science (AGH) 19(1):41–63 · 2018 · [DOI:10.7494/csci.2018.19.1.2398](https://doi.org/10.7494/csci.2018.19.1.2398)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Polish commands and read text, 24 speakers | Voiced read or prompted speech |  | ● Standard (Corpus of the author's group.) |
| M02 Teacher signal | Phone transcriptions from a pronunciation dictionary for both streams | Corpus labels or audio alignment |  | ● Standard (No viseme units.) |
| M03 Train / calibrate | Two-stream HMM and DBN trained on 21 speakers per fold; audio-only baseline on about 100 h | Audio-only and audio-visual models trained on the same data |  | ✕ Not reported (Training noise for the audio-visual models not stated.) |
| M04 Use-time act | Short phrases, offline, frontal face | Isolated words or short phrases, offline |  | ● Standard (Human-computer commands simulated offline.) |
| M05 Sensing | One frontal full-HD camera at 25 fps, one microphone | Camera and microphone |  | ● Standard (Studio recording, constant lighting.) |
| M06 Decoding | AAM or DCT lip features; concatenation, two-stream HMM, or the 2015 DBN | Multi-stream or coupled HMM | 4 of 7 | ● Standard (Rankings repeat [@dupont2000audiovisual]; DBN from [@jadczyk2015audiovisual].) |
| M07 Runtime aids | Grammar and phrase list not stated | Stated grammar or word list |  | ✕ Not reported (Decoding constraint unknown.) |
| M08 Output | Phrase transcription | Word or phrase labels |  | ● Standard (Phrase recognition rate.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcriptions | Corpus references |  | ● Standard (–) |
| M12 Evaluation | Speaker rotation, CHiME-3 noise at 8 SNRs; no spread, no test, unmatched baseline | Matched audio-only baseline, development-set weights, significance test |  | ✕ Not reported (Undoes the fusion ranking and the attribution of the 0 dB gain.) |
| M13 Hardware & limits | Offline; authors report heavy visual computation without timing | Offline |  | – Not applicable (Offline study.) |

</details>

## Verdict

At 0 dB the best setup, a two-stream HMM on AAM lip features, recognises 78.57% of Polish phrases against 63.99% audio-only [[1]](#ref-1), level with the best prior result on the same corpus and speaker folds, the author's own uncited DBN at 76.39% under street noise [[2]](#ref-2): 2.18 points higher, about 1.2 standard errors of a difference at 1000 test utterances, with a different noise mix<!--calc-->; no later study scores this corpus, and the nearest noisy benchmark today, English LRS3 at 0 dB babble, goes from 6.1% to 2.9% WER [[3]](#ref-3). Both changed parts of the decoder (M06) are standard: the multi-stream HMM is the design of 4 of 7 earlier recognizers we labelled (Appendix), its lead over early integration repeats Dupont and Luettin [[4]](#ref-4), and the DBN is the author's 2015 design. The abstract's cut of more than 30% in error at 0 dB compares a monophone two-stream HMM trained on 21 speakers with a context-dependent recognizer trained on about 100 h of mostly clean audio (Sec. 5, 7.1, 7.2), so the gain is not the visual stream's alone. The fusion ranking rests on 0 dB gaps of 2.04 and 3.33 points; even at 1000 test utterances these are 1.1 and 1.8 standard errors of a difference<!--calc-->. Evaluation (M12) is not reported where it decides these conclusions: no spread, no test, no statement of training noise.

## Against the field, component by component

### M06 Visual features and stream fusion

**Usual approach:** Of 7 earlier audio-visual recognizers we labelled (Appendix), 4 combine the streams in a multi-stream or coupled HMM ([[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7)), 2 in a deep network ([[8]](#ref-8), [[9]](#ref-9)) and 1 in a DBN, the author's 2015 system with separate phone and viseme nodes [[2]](#ref-2); for lip features, AAMs with appearance parameters "outperform other types of feature" on GRID [[10]](#ref-10). The paper adds the multi-stream HMM, with weights learned per phone state (Sec. 5), and reuses the 2015 DBN.

**State of the art:** Serdyuk et al. (2022) fuse a learned video front end with audio in one encoder trained on about 90k hours with multi-condition noise; on LRS3-TED at 0 dB babble, WER falls from 6.1% to 2.9% [[3]](#ref-3), a 52% relative cut<!--calc-->. Language, vocabulary, noise and metric differ, so no gap can be stated.

The ranking of the multi-stream HMM above concatenation at 0 dB (78.57% against 75.24%; Table 2) repeats Dupont and Luettin, where early integration "yields inferior results" on French digits averaged over clean to 5 dB white noise [[4]](#ref-4). Their asynchronous models were not worse than the synchronous one, and with learned asynchrony "performed significantly better" [[4]](#ref-4), so the DBN below the HMM runs against that precedent and, with no spread, is untested. The 2018 DBN (76.53%) reproduces the 2015 one (76.39%) [[2]](#ref-2) while switching the visual units from visemes to phones (Sec. 5), so the unit change is not tested. AAM over DCT (Sec. 7.2) holds within each fusion model (Table 2), but not under concatenation, where DCT-40 beats AAM-I at 6 of 7 SNRs and AAM-II at 4 of 7 (Table 1)<!--calc-->. Coupled HMMs had already recognised isolated Polish commands in heavily disturbed audio [[7]](#ref-7); the target cites that group's lip tracker (Sec. 2), not this recognizer. Verdict: standard.

### M12 Evaluation: unmatched baseline and untested rankings

**Usual approach:** Dupont and Luettin compare audio-only and audio-visual models in one framework, tune the weight on a development set "subject to the same noise as the test set", and test differences at .05 [[4]](#ref-4); the paper lacks all three.

**State of the art:** Serdyuk et al. (2022) state their training noise and report audio-only beside audio-visual results [[3]](#ref-3).

The authors concede that the audio-only system "was trained on a large amount of mostly clean data (near 100 h)" (Sec. 7.2) to explain its lead on clean audio (98.51%). At 0 dB the two-stream HMM also changes decoder and phone set (Sec. 5), and even the concatenation result, decoded by the same engine (Sec. 7.1), changes the training data, with training noise unstated; zero visual weight would isolate vision. Every value of five rows is a whole multiple of 1/126 while the AAM rows are not<!--calc-->, so the rows may score different numbers of phrases; if a row scores 126 phrases, the 2.04-point lead over the DBN is under half a standard error of the difference<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Polish commands and read text, 24 speakers | Voiced read or prompted speech | – | standard |
| M02 Training-only supervision | Phone transcriptions from a pronunciation dictionary for both streams | Corpus labels or audio alignment | – | standard |
| M03 Training and adaptation | Two-stream HMM and DBN trained on 21 speakers per fold; audio-only baseline on about 100 h | Audio-only and audio-visual models trained on the same data | – | not reported |
| M04 Use-time action | Short phrases, offline, frontal face | Isolated words or short phrases, offline | – | standard |
| M05 Sensors | One frontal full-HD camera at 25 fps, one microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | AAM or DCT lip features; concatenation, two-stream HMM, or the 2015 DBN | Multi-stream or coupled HMM (4) | – | standard |
| M07 Lexicon and LM | Grammar and phrase list not stated | Stated grammar or word list | – | not reported |
| M08 Output | Phrase transcription | Word or phrase labels | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcriptions | Corpus references | – | standard |
| M12 Evaluation | Speaker rotation, CHiME-3 noise at 8 SNRs; no spread, no test, unmatched baseline | Matched audio-only baseline, development-set weights, significance test | – | not reported |
| M13 Device and cost | Offline; authors report heavy visual computation without timing | Offline | – | not applicable |

## Where the claims outrun the evidence

- **"Word error rate".** The text's 24.76% "WER" (Sec. 7.2) is 100 minus a phrase recognition rate (Table 1 caption), a phrase error rate<!--calc-->.
- **Unfinished text.** "The AAM model with N parametrization points" (Sec. 7.2) leaves the fused AAM setup unnamed.
- **Uncited self-prior.** The author's 2015 DBN system on the same corpus and folds [[2]](#ref-2) is absent from the references.

## What the field needs next

- M12: an audio-only two-stream HMM trained on the same speakers, with per-fold spread and a paired test between fusion methods.
- M06: viseme against phone units for the visual stream, and learned visual features in place of AAM.

## Questions for the authors

- Were the audio-visual models trained on clean or noise-mixed audio?
- Which grammar, phrase list or language model constrained decoding, and how many distinct phrases were tested?
- How many utterances does each row of Tables 1 and 2 score, and what is the spread across the eight folds?

## Appendix: literature search

Dating: target first public 2018-02 (online 2018-02-19); prior before 2017-08, [concurrent] 2017-08 to 2018-08, [later] after 2018-08.

**M06, avsr-stream-fusion-and-weighting.** Inclusion rule: audio-visual recognizers (acoustic plus lip or face video, word or phrase output) dated before 2017-08 that the target cites, plus Polish-language audio-visual recognizers found in the collection or by a DOI search on the target's topic; every one of the target's 57 references has an include or exclude decision. Topic table counts: slot-filled 7,345 unique studies; pattern match 349 unique studies (keyword matches, main text). Population: 22 recognizers (20 cited, 2 Polish found by search); 7 labelled, 5 from their text, [[7]](#ref-7) from its abstract and [[2]](#ref-2) from its text; 15 cited recognizers have no source text in the collection and carry no design label; the collection holds no prior Polish audio-visual recognizer (both Polish priors were found outside it), and its two Polish audio-visual records are a later child-speech diagnosis dataset and a lip-reading perception study (excluded). Design labels, 7 of 22: multi-stream or coupled HMM 4 [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); deep network fusion 2 [[8]](#ref-8), [[9]](#ref-9); DBN fusion 1 [[2]](#ref-2). Usual design at the time: multi-stream or coupled HMM, 4 of 7 labelled (confirmed). Papers read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8), [[10]](#ref-10), [[7]](#ref-7) (abstract), [[2]](#ref-2), [[3]](#ref-3) [later]. Known-item recall of the topic table's subset rule: 1.0 on its own 7 seeds; on this review's 5 seeds (cited recognizers in the collection) 2 of 5 = 0.4, so the population above was built from the reference list, not from the table. Use of the target's corpus: the author's 2015 paper [[2]](#ref-2) (prior); the collection holds 2 later papers that cite it only as a reference.

**M12.** No topic table: the verdict rests on the target's own Tables 1–2 and Sec. 7 and on [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jadczyk, T. “Audio-visual speech-processing system for Polish applicable to human-computer interaction.” *Computer Science (AGH)*, 2018, 19(1), 41-63. doi:[10.7494/csci.2018.19.1.2398](https://doi.org/10.7494/csci.2018.19.1.2398). Target. Published online 19 February 2018. [wiki: doi-10.7494-csci.2018.19.1.2398](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7494-csci.2018.19.1.2398/article.md)
2. <a id="ref-2"></a>Jadczyk, T., Ziółko, M. “Audio-visual speech processing system for Polish with dynamic Bayesian network models.” *Proceedings of the World Congress on Electrical Engineering and Computer Systems and Science (EECSS 2015), Barcelona*, 2015, 343-1-343-7. <https://avestia.com/EECSS2015_Proceedings/files/papers/MVML343.pdf> Same author, same corpus and folds; not cited by the target.
3. <a id="ref-3"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-based video front-ends for audio-visual speech recognition for single and multi-person video.” *Interspeech 2022*, 2022. arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md)
4. <a id="ref-4"></a>Dupont, S., Luettin, J. “Audio-visual speech modeling for continuous speech recognition.” *IEEE Transactions on Multimedia*, 2000, 2(3), 141-151. doi:[10.1109/6046.865479](https://doi.org/10.1109/6046.865479). Cited by the target as [10]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-modeling-for-continuous-speech-recognition)
5. <a id="ref-5"></a>Nakamura, S., Ito, H., Shikano, K. “Stream weight optimization of speech and lip image sequence for audio-visual speech recognition.” *ICSLP 2000*, 2000. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468). Cited by the target as [34]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition) [wiki: doi-10.21437-icslp.2000-468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-icslp.2000-468/article.md)
6. <a id="ref-6"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42, 722-737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Cited by the target as [38]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
7. <a id="ref-7"></a>Kubanek, M., Bobulski, J., Adrjanowicz, L. “Characteristics of the use of coupled hidden Markov models for audio-visual Polish speech recognition.” *Bulletin of the Polish Academy of Sciences: Technical Sciences*, 2012, 60(2), 307-316. doi:[10.2478/v10175-012-0041-6](https://doi.org/10.2478/v10175-012-0041-6). Polish audio-visual command recognizer with coupled HMMs; not cited by the target.
8. <a id="ref-8"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal deep learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> Cited by the target as [37]. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
9. <a id="ref-9"></a>Mroueh, Y., Marcheret, E., Goel, V. “Deep multimodal learning for audio-visual speech recognition.” *ICASSP 2015*, 2015. arXiv:[1501.05396](https://arxiv.org/abs/1501.05396). Cited by the target as [32]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-multimodal-learning-for-audio-visual-speech-recognition) [wiki: arxiv-1501.05396](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1501.05396/article.md)
10. <a id="ref-10"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing visual features for lipreading.” *AVSP 2009*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, a lone run: standard.
- [Building Large-vocabulary Speaker-independent Lipreading Systems](../building-large-vocabulary-speaker-independent-lipreading-systems/) (2018). Level with the best TCD-TIMIT lip reader of 2018 (53.83% word accuracy, unseen speakers); the 68% from longer language models likely reflects sentences shared across speakers.
- [Can DNNs Learn to Lipread Full Sentences?](../can-dnns-learn-to-lipread-full-sentences/) (2018). Highest reported speaker-dependent TCD-TIMIT viseme accuracy (66.27% vs 46.61%), on its own viseme map; a decoder given no video already scores 45.87%.
- [Deep Audio-Visual Speech Recognition](../deep-audio-visual-speech-recognition/) (2018). LRS2-BBC outlasts the models: the CTC vs seq2seq comparison is confounded, the 22-point gain is not attributable to the new architecture, and test speaker overlap is unreported.
- [Deep Learning for Lip Reading using Audio-Visual Information for Urdu Language](../deep-learning-for-lip-reading-using-audio-visual-information-for-urdu-language/) (2018). No shared measure: the paper reports no lip-reading result on its new Urdu corpus, only 62% audio word accuracy with no stated split; the visual network was never trained.
- [Deep Lip Reading: a comparison of models and an online application](../deep-lip-reading-a-comparison-of-models-and-an-online-application/) (2018). Standard: first CTC and Transformer lip readers side by side on LRS2, but objective and architecture are confounded and runs single; online decoding lacks partial-hypothesis accuracy and ms delay.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
