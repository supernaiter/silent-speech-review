# Generating Intelligible Audio Speech from Visual Speech

Thomas Le Cornu, Ben Milner. IEEE/ACM Transactions on Audio, Speech, and Language Processing 25(9), 2017. [doi:10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | None; GRID read speech | Speech corpora |  | ● Standard (No user training action.) |
| M02 Teacher signal | Paired audio; codebook labels | Paired audio |  | ● Standard (Labels are k-means indices of training audio vectors.) |
| M03 Train / calibrate | Per speaker; validation, seeds unstated | Per-corpus training |  | ✕ Not reported (Early stopping on validation error with the validation set undefined (Section III-A).) |
| M04 Use-time act | Voiced speech, video at test | Voiced articulation |  | ● Standard (Speakers produced audible speech.) |
| M05 Sensing | Mouth AAM, 13 dimensions | Mouth features |  | ● Standard (As in the 2015 prior.) |
| M06 Decoding | Codebook classifier, windowed | Continuous regression | 16 of 20 | ● Standard (Inventory output in 4 of 20 prior studies, 2 gated by a trained phone classifier; a classifier outputting the entry adds 7.2 points over equal-context regression, untested.) |
| M07 Runtime aids | No language model | No language model |  | ● Standard (No lexicon or LM at use time.) |
| M08 Output | Training-mean F0; aperiodicity codebook | Not from test utterance | 8 of 20 | ● Standard (Tied with F0 copied from the test recording (8 of 20); this paper uses no test audio.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID speakers 3, 4; 800/200 split | Within-speaker splits |  | ● Standard (Closed grammar; every test word in training (inference).) |
| M12 Evaluation | 32 listeners, no tests | Listener test | 16 of 20 | ● Standard (Two speaker-dependent systems; window and codebook sizes chosen on unnamed data.) |
| M13 Hardware & limits | Offline; latency estimated | Laboratory recording |  | ✕ Not reported (Real-time suitability claimed without a measured runtime (Section VII).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the estimator (M06: a DNN classifies visual windows into k-means audio codebook entries) and the excitation (M08: training-mean F0, aperiodicity looked up from the estimate). M06 leaves continuous regression (16 of 20 prior systems), but trained classifiers already gated inventory search in 2 of 20 (Appendix), and its gain is untested: standard. M08 matches one of two tied prior designs, excitation not from the test utterance (8 of 20, Appendix): standard. The only controlled contrast, regression against classification at equal context and excitation, is 77.3% against 84.5% word accuracy (Table VIII); the 33.0% REG baseline is unspecified (Section VI-C). Results cover two clear GRID speakers, speaker-dependent, with sizes chosen on unnamed data (Section VI-C).

## Against the field, component by component

### M06 Processing: audio-codebook classification

**Usual approach:** Of 20 prior studies (Appendix), 16 regress spectral parameters continuously, as did the authors' 2015 system [[2]](#ref-2); 4 output real audio from an inventory. Two gate the search with a trained classifier: phoneme classification restricting an EMA database lookup [[3]](#ref-3), visual HMM phone recognition driving unit selection [[4]](#ref-4), [[5]](#ref-5). The closest codebook is the k-means audio-and-EMG one of [[6]](#ref-6); here the classifier outputs the entry itself.

**State of the art:** Kefalas et al. (2024) [[7]](#ref-7) [later] re-score systems on four seen GRID speakers (s1, s2, s4, s29) with one recognizer: lowest WER 4.07% for the WGAN of [[8]](#ref-8), best ESTOI 0.535 for Lip2Wav (Table IV); speaker 4 is shared with this paper (ESTOI 0.434, Table II) under another split. Choi et al. (2023) [[9]](#ref-9) [later] predict 200-cluster speech units; 50 of 165 video-to-speech studies name codebooks or discrete units (pattern match, Appendix).

The authors call earlier visual-to-audio work "limited, with our own earlier regression-based method as one example" (Section I) and cite no inventory system (Appendix). Classification beats regression in ESTOI (Tables II-IV), but windows matter more: static 0.169-0.263 (Section VI-B.1) against 0.384-0.437 windowed (Tables II-III). The authors note formant widening from VQ averaging (Section VI-C.3). Verdict: standard.

### M08 Output: excitation without test audio

**Usual approach:** Of the 20 prior studies (Appendix), 8 use excitation not taken from the test utterance (a training prosody template in [[5]](#ref-5)) and 8 copy F0 from the test recording [[3]](#ref-3), [[6]](#ref-6). The 2015 system was unvoiced, with oracle excitation worth 7.5 points in the authors' summary (Section 5.3 of [[2]](#ref-2)) and 8.6 and 10.6 audio-only from Table 5 (inference). The paper fixes F0 at the training mean (100 Hz male, 207 Hz female) and looks up aperiodicity in an 8-cluster joint codebook (Section V).

**State of the art:** Michelsanti et al. (2020) [[10]](#ref-10) [later] predict F0, aperiodicity and voicing from video without text supervision: ESTOI 0.448 on four seen GRID speakers, 0.214 on 10 unseen; 0.455 and 0.227 with an auxiliary VSR loss (Table 3).

The 2015 monotone 216 Hz F0 was used only in preliminary tests (Sections 2.1 and 5.2 of [[2]](#ref-2)). The aperiodicity codebook was tuned on MSE only (Section V-A). Verdict: standard.

### M12 Evaluation: listeners, two clear speakers

**Usual approach:** 16 of 20 prior studies name a listener test, 2 a speaker-independent test (pattern match, Appendix); the 2015 prior allowed unlimited replays [[2]](#ref-2). Here 32 listeners type three sentences per configuration; standard deviations, no test (Table VIII).

**State of the art:** Kefalas et al. (2024) [[7]](#ref-7) [later] score 33 unseen GRID speakers with one recognizer at 0.1% WER on real audio: lowest 16.05% WER for the WGAN of [[8]](#ref-8), 17.08% for their own (Table VII).

Each configuration rests on 96 sentence presentations pooled over both speakers (inference). As the authors note, real video does not help the best system (83.0% against 84.5%), and speaker-dependent lip reading would likely gain (Section VI-C.1). Vid2speech's 82.6% [[11]](#ref-11) [concurrent] used forced choice, so it does not rank against this. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | None; GRID read speech | Speech corpora | – | standard |
| M02 Training-only supervision | Paired audio; codebook labels | Paired audio | – | standard |
| M03 Training and adaptation | Per speaker; validation, seeds unstated | Per-corpus training | – | not reported |
| M04 Use-time action | Voiced speech, video at test | Voiced articulation | – | standard |
| M05 Sensors | Mouth AAM, 13 dimensions | Mouth features | – | standard |
| M06 Processing and decoding | Codebook classifier, windowed | Continuous regression (pattern match 16) | 4.07% WER, GRID seen [[8]](#ref-8) re-scored in [[7]](#ref-7) | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | Training-mean F0; aperiodicity codebook | Not from test utterance (pattern match 8) | Predicted F0, ESTOI 0.448 [[10]](#ref-10) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | GRID speakers 3, 4; 800/200 split | Within-speaker splits | – | standard |
| M12 Evaluation | 32 listeners, no tests | Listener test (pattern match 16) | 16.05% WER, unseen GRID [[8]](#ref-8) re-scored in [[7]](#ref-7) | standard |
| M13 Device and cost | Offline; latency estimated | Laboratory recording | – | not reported |

## Where the claims outrun the evidence

- "intelligible audio speech can be generated solely from visual speech information" (Section VII) [[1]](#ref-1) holds for two clear speakers, each trained and tested on itself (Section VI), in a closed grammar whose test words all occur in training (inference).
- Network hyperparameters used cross-validation on training data (Section IV-B), but window, sequence and codebook sizes were "identified" by objective tests (Section VI-C) on unnamed data; only the 200 test sentences are held out (Section VI) [[1]](#ref-1).
- The 33.0% REG baseline is given only as "the regression only approach" (Section VI-C) [[1]](#ref-1); the 2015 unvoiced systems scored 40.0% and 26.9% [[2]](#ref-2), so the step to 77.3% mixes context, features and possibly excitation (inference).
- The authors give the latency as about half the visual window (Section VI-C.1); the conclusion's "within the limit" (Section VII) [[1]](#ref-1) drops that qualifier, and no runtime is measured.

## What the field needs next

- M06: classification against regression at equal context on unseen speakers.
- M08: the aperiodicity codebook against unvoiced and oracle aperiodicity, by listeners.
- M12: unseen-speaker scores from a fixed recognizer beside listeners, with significance tests.

## Questions for the authors

- Which data chose window, sequence and codebook sizes?
- Which features, estimator and excitation does REG use?
- Were listeners shown the GRID grammar, and could they replay clips?

## Appendix: literature search

- Setting (all three topics): audible speech synthesized from non-acoustic speech-production signals measured on the speaker (lip or face video alone, ultrasound, EMA or PMA, surface EMG, articulator imaging, intracortical). Target first public 2017-06 (early access); prior before 2016-12, [concurrent] 2016-12 to 2017-12. Prior population: 20 unique studies; [concurrent]: 8; 91 candidates excluded (talking-head or audiovisual TTS output 45, acoustic input 15, text input 9, recognition only 8, perception 7, inversion or analysis 5, reviews 2), each listed with its reason in the M06 topic table. Versions of one system merged, as in the published tables: Hueber 2007, 2008 and 2010; Bocquelet 2015 and 2016. Gonzalez et al. 2015, a non-parametric articulatory-to-acoustic system, is named by citation in the target (reference 4) and not counted, as no text is available to classify it. Field-wide counts come from the published 165-study video-to-speech tables.
- M06 video-to-speech-synthesis (published topic table, appended). Inclusion rule: prior studies in the setting, one design class each: continuous mapping (GMM, DNN, linear, HMM trajectory) or discrete inventory (codebook, unit selection, database lookup); for inventories, whether a trained classifier gates the search or outputs the entry itself. Slot-filled 7,345 unique studies; pattern match 165 unique studies (field-wide). Prior (classified design counts): continuous mapping 16, discrete inventory 4 (Kaburagi 1998, Hueber 2007-2010, Zahner 2014, Diener 2015), search gated by a trained classifier 2, entry output directly by a trained classifier 0, audio-side k-means codebook 1; [concurrent]: continuous 7, inventory 1. Field-wide: codebook, k-means or discrete units named in 50 of 165 (pattern match, mentions included). Usual design: continuous mapping, 16 of 20. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4), Hueber 2008, [[7]](#ref-7) [later], [[9]](#ref-9) [later], target. Known-item recall 1.0.
- M08 non-acoustic-signal-to-speech-output-route (published topic table, appended). Inclusion rule: the same 20 prior studies, one excitation class each: not from the test utterance, copied from the test recording (audio or EGG), or carried by units or a TTS model; a merged system takes its journal version's class; an oracle reference condition does not decide. Slot-filled 3,268 unique studies; pattern match 144 unique studies (published population). Prior (classified design counts): not from the test utterance 8, copied from the test recording 8, units or TTS model 1, unclassified 3; aperiodicity predicted without test audio 0. Usual design: tied, 8 and 8 of 20. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[10]](#ref-10) [later], target. Known-item recall of the reused 144-study table: 0.17.
- M12 video-to-speech-output-evaluation (published topic table, appended). Inclusion rule: the same 20 prior studies, classified by the evaluation their full text names (listener test, speaker-independent test, significance test or spread); related-work mentions included (upper bound). Slot-filled 6,960 unique studies; pattern match 165 unique studies (field-wide). Prior (pattern match, mentions included): listener test 16, speaker-independent named 2, significance or spread named 13; [concurrent]: 6, 3 and 6. Usual design: human listener test, 16 of 20. Read in full: [[2]](#ref-2), [[7]](#ref-7) [later], [[11]](#ref-11) [concurrent], target. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). Target. [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
2. <a id="ref-2"></a>Le Cornu, T., Milner, B. “Reconstructing intelligible audio speech from visual speech features.” *Interspeech 2015*, 2015, 3355-3359. doi:[10.21437/Interspeech.2015-139](https://doi.org/10.21437/Interspeech.2015-139). Prior of the same group; reference [17] of the target and the source of its REG baseline. [wiki: isca-cornu15-v2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15-v2speech/article.md) [wiki: isca-cornu15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_interspeech/article.md) [wiki: doi-10.21437-interspeech.2015-139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-139/article.md)
3. <a id="ref-3"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). Prior; deciding prior for M06 and M08. [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)
4. <a id="ref-4"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; version of the system reported in Speech Communication 2010. [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
5. <a id="ref-5"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; deciding prior for M06 and M08. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
6. <a id="ref-6"></a>Diener, L., Janke, M., Schultz, T. “Codebook Clustering for Unit Selection based EMG-to-Speech Conversion.” *Proc. Interspeech 2015*, 2015, 2420-2424. doi:[10.21437/Interspeech.2015-523](https://doi.org/10.21437/Interspeech.2015-523). Prior; deciding prior for M06 and M08. [wiki: isca-diener15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-diener15_interspeech/article.md)
7. <a id="ref-7"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2255-2268. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Later work; arXiv 2306.15464 first public 2023-06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
8. <a id="ref-8"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-To-Speech Synthesis using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). Later work; GRID results as re-scored by Kefalas et al. [later] [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
9. <a id="ref-9"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
10. <a id="ref-10"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
11. <a id="ref-11"></a>Ephrat, A., Peleg, S. “Vid2speech: Speech Reconstruction from Silent Video.” *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 5095-5099. doi:[10.1109/ICASSP.2017.7953127](https://doi.org/10.1109/ICASSP.2017.7953127). arXiv:[1701.00495](https://arxiv.org/abs/1701.00495). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vid2speech-speech-reconstruction-from-silent-video) [wiki: arxiv-1701.00495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.00495/article.md)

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
- [`components/M06/video-to-speech-synthesis.csv`](../../components/M06/video-to-speech-synthesis.csv): M06 topic "video-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 49, 3 read in full)
- [`components/M08/non-acoustic-signal-to-speech-output-route.csv`](../../components/M08/non-acoustic-signal-to-speech-output-route.csv): M08 topic "non-acoustic-signal-to-speech-output-route", every candidate paper with its decision (3268 slot-filled, 144 pattern match, usual design in 3, 7 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM (M06), which became the field default, and per-step training (M03) are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units (M08) and DNN-HMM (M06) are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution (M05) are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features (M06) are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.
- [Improved Speech Reconstruction from Silent Video](../improved-speech-reconstruction-from-silent-video/) (2017). Optical-flow tower (M05) and mel-to-linear post-net (M06) are standard: no flow gain in Table 5; trails Le Cornu on S3; no listener test (M12); Lip2Wav's re-run: 27.83% vs 14.08% WER.
- [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../improving-speaker-independent-lipreading-with-domain-adversarial-training/) (2017). Adversarial speaker removal (M03) is ahead for non-acoustic decoders and repeats over 10 speakers; the 40% headline is a development figure, multi-speaker 15-20 s gains are not significant.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
