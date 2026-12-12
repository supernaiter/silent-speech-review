# F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces

Grósz, T., Gosztolya, G., Tóth, L., Csapó, T. G., Markó, A. · ICASSP 2018 · 2018 · [doi:10.1109/ICASSP.2018.8461732](https://doi.org/10.1109/ICASSP.2018.8461732)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 4 3 8   r e a d   s e n t e n c e s ,   o n e   s p e a k e r | Overt speech with parallel audio |  | ● Standard (310 training, 41 development, 87 test sentences (Sec. 2).) |
| M02 Teacher signal | V o c o d e r   p a r a m e t e r s   a n d   v o i c i n g   f r o m   p a r a l l e l   a u d i o | Acoustic features of parallel audio |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | S p e a k e r - d e p e n d e n t ,   o n e   f e m a l e   s p e a k e r | Per-speaker training |  | ● Standard (The authors expect the single speaker to have helped (Sec. 4).) |
| M04 Use-time act | A u d i b l e   r e a d i n g | Vocalized articulation |  | ● Standard (Silent articulation left for future work by the authors (Sec. 4).) |
| M05 Sensing | M i d s a g i t t a l   t o n g u e   u l t r a s o u n d ,   8 2   f p s | Tongue ultrasound, often with lip video |  | ● Standard (Image includes the hyoid bone (Sec. 2.2).) |
| M06 Decoding | F u l l y   c o n n e c t e d   D N N s ,   1 - 1 7   f r a m e s | DNN regression to vocoder features |  | ● Standard (Input representation from the group's 2017 study (Sec. 2.3).) |
| M07 Runtime aids | N o n e | None |  | – Not applicable (Frame-level synthesis, no lexicon.) |
| M08 Output | V o i c i n g   D N N   p l u s   F 0   D N N   o n   v o i c e d   f r a m e s | F0 copied from the recording (plurality), of 40 prior | 12 of 40 | ● Standard (5 of 40 earlier decoders already predicted F0 (EMG, EMA, magnet articulography); first F0 contour from tongue ultrasound among 9 earlier ultrasound synthesizers with a known excitation.) |
| M09 Confirmation | N o n e   ( o f f l i n e ) | None |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e   ( o f f l i n e ) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | F 0   a n d   s p e c t r a   o f   t h e   o r i g i n a l   r e c o r d i n g | Parallel recorded speech |  | ● Standard (Frames scored against the same speaker's audio.) |
| M12 Evaluation | V / U   a c c u r a c y ,   N M S E ,   r ;   M U S H R A ,   2 4   l i s t e n e r s | Objective F0 metrics plus listening test |  | ● Standard (Predicted spectra in every listening condition; frames and scale of the correlation not stated (Sec. 3.1).) |
| M13 Hardware & limits | L a b o r a t o r y   r e c o r d i n g ,   o f f l i n e | Laboratory setup |  | ● Standard (No latency or device claim.) |

</details>

## Verdict

At publication, the 0.742 F0 correlation and 87.2% voicing accuracy from one speaker's tongue ultrasound [[1]](#ref-1) were level with the best earlier results from signals that do not record the larynx: 0.691 and 80.8% from facial EMG [[2]](#ref-2), 13.12% voicing error from magnet articulography [[3]](#ref-3) and 82% voicing from ultrasound with lip video [[4]](#ref-4). Today the same group's four-speaker system reaches 78.84% voicing [[5]](#ref-5) [later]; the one higher correlation, 0.77 after time alignment, uses another protocol [[6]](#ref-6) [later]. The changed component, predicted voicing and F0 in place of F0 copied from the recording (M08), is standard: 5 of 40 earlier synthesizers already predicted F0, and what is new is the signal: none of the 9 earlier ultrasound synthesizers with a known excitation predicted an F0 contour (Appendix). Sec. 1 credits that work, the abstract's "common belief" framing does not, and the F0 prediction in reference 9, eight months earlier<!--calc-->, goes unmentioned [[3]](#ref-3). The claim that predicted and original F0 sound the same holds only under predicted spectra, which hold every variant at 20-36 of 100; silent articulation is untested, as the authors note (Sec. 4).

## Against the field, component by component

### M08 Output: excitation, voicing and F0

**Usual approach:** before 2017-10, F0 copied from the parallel recording (audio or EGG) was the most common design, in 12 of 40 decoders that synthesize speech from a measured non-acoustic signal, ahead of constant pitch (6) and noise (5) (Appendix), including the group's own 2017 system [[7]](#ref-7). The paper replaces it with a voicing classifier plus an F0 regressor trained on voiced frames (Sec. 2.2), the split Nakamura et al. had used on EMG (Sec. 1).

**State of the art:** the group's 2019 system reached 78.84% voicing over two women and two men, its authors noting that the earlier 86-88% came from one speaker (Sec. 4.2) [[5]](#ref-5) [later]. One Mandarin speaker's ultrasound reached 0.77 F0 correlation after DTW alignment, 0.03 above the target<!--calc-->, with 0.82 voicing, below it; alignment and tone language make neither like-for-like [[6]](#ref-6) [later].

Five earlier decoders predicted F0 (Appendix). On EMG, Nakamura et al. reached 0.5 and 84% (per Sec. 1), and Janke a best mean of 0.691 and 80.8% over six speaker-sessions (Table 8.4) [[2]](#ref-2). On magnet articulography, LSTMs gave about 0.66 log-F0 correlation for one woman and about 0.4 for three men (Fig. 3b) [[8]](#ref-8), and a BiRNN over six speakers had 13.12% voicing error [[3]](#ref-3); on EMA, 20.29% and 22.76 Hz [[9]](#ref-9). With ultrasound and lip video, Hueber et al. predicted voicing at 0.82 accuracy and kept a constant pitch [[4]](#ref-4). The target's numbers are the highest, but its 0.051 margin<!--calc--> over the best EMG mean is smaller than the spread across that study's own sessions, 0.649-0.727 (Fig. 8.8) [[2]](#ref-2), and the group's voicing fell to 78.84% with four speakers. Verdict: standard; what holds is the first F0 contour from tongue ultrasound.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 438 read sentences, one speaker | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Vocoder parameters and voicing from parallel audio | Acoustic features of parallel audio | – | standard |
| M03 Training and adaptation | Speaker-dependent, one female speaker | Per-speaker training | – | standard |
| M04 Use-time action | Audible reading | Vocalized articulation | – | standard |
| M05 Sensors | Midsagittal tongue ultrasound, 82 fps | Tongue ultrasound, often with lip video | – | standard |
| M06 Processing and decoding | Fully connected DNNs, 1-17 frames | DNN regression to vocoder features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Voicing DNN plus F0 DNN on voiced frames | F0 copied from the recording (plurality), of 40 prior (12) | V/U 78.84%, four speakers, 2019 [[5]](#ref-5); r 0.77 after DTW, one Mandarin speaker, 2025 [[6]](#ref-6) | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | F0 and spectra of the original recording | Parallel recorded speech | – | standard |
| M12 Evaluation | V/U accuracy, NMSE, r; MUSHRA, 24 listeners | Objective F0 metrics plus listening test | – | standard |
| M13 Device and cost | Laboratory recording, offline | Laboratory setup | – | standard |

## Where the claims outrun the evidence

- "Contrary to the common belief that F0 is unpredictable" (Abstract) is not what Sec. 1 shows: it cites Nakamura, Hueber, Liu and Zhao for voicing or F0 prediction, and its narrower claim, no deep F0 estimation from tongue ultrasound alone, holds. Sec. 1 omits that reference 9, grouped with systems predicting "just the spectral features", predicted log F0 and voicing [[3]](#ref-3), and it leaves out the magnet and EMG F0 studies [[8]](#ref-8) [[2]](#ref-2).
- Sec. 1 faults Zhao et al. for lacking a listening test, but Liu et al., cited alongside, had one: predicted against natural excitation, 34.12% against 40.22% preference, p = 0.0735 [[9]](#ref-9).
- "Could not distinguish" (Abstract; "could not differentiate", Sec. 3.2.1) is a non-significant MUSHRA difference over 10 sentences and 24 listeners with DNN spectra in every condition, which sit at 20-36 against about 60 for vocoded speech. Constant F0 did rank significantly lower. With natural spectra and a GMM F0 of mean correlation 0.61, EMG-predicted F0 scored 28 against 41 for the original [[2]](#ref-2).
- The speech was read aloud (Sec. 2) and the image includes the hyoid bone (Sec. 2.2), which moves with the larynx; the F0 cue may be absent in silent articulation, which the authors leave for future work (Sec. 4).

## What the field needs next

- M04: train on audible and test on silent articulation, with and without the hyoid region.
- M08: log-F0 correlation on frames voiced in both contours, RMSE in Hz and voicing error, for several speakers of both sexes.
- M12: a listening test with natural spectra, plus question-statement identification.

## Questions for the authors

- Over which frames and on which F0 scale is correlation computed (Sec. 3.1), per sentence or pooled?
- What is the voiced share of test frames, and what accuracy does a majority-class guess give?
- Did the F0-orig stimuli use original or predicted voicing decisions?
- How much accuracy is lost when the hyoid region is removed from the input?
- Why is the F0 and voicing prediction of reference 9 absent from the F0 paragraph of Sec. 1, and how many training runs underlie Table 1?

## Appendix: literature search

- M08 articulatory-f0-prediction (topic table, appended). Inclusion rule: decoders that synthesize speech audio or vocoder parameters from a measured non-acoustic speech signal (ultrasound with or without lip video, lip video, EMA, magnet articulography, facial EMG, rtMRI, neural recordings), classified by where the output's F0 and voicing come from. Excluded: signals that record the larynx (neck-muscle EMG, which had reached 0.87 correlation and 87% voicing per Janke Sec. 3.3.1), acoustic inputs (whisper, NAM, electrolarynx), talking heads, inversion, text-to-speech, recognizers, perception studies and reviews; versions merged by title; every decoder the target cites decided. Topic table counts: slot-filled 3,268 unique studies; keyword matches 138 unique studies (all years). Dated population (first public 2018-04; prior before 2017-10), from the topic table, a keyword scan of 642 records with a non-acoustic signal and a synthesis output, and the target's references: 206 candidate records; 57 prior records merge to 40 studies (10 ultrasound), 10 [concurrent] to 7, 91 [later] to 74, 48 excluded to 46. The AVSP 2015 lip-video voicing paper is a separate study without synthesis and is excluded. Prior designs: F0 copied 12; constant or artificial pitch 6; noise 5; F0 predicted 5 (EMG 2, EMA 1, magnet articulography 2); not stated 5; unit selection 3; no excitation 2; voicing with constant pitch 1; implicit in a spectrogram 1. [concurrent] F0 predictors: Zhao et al. 2017 and Taguchi et al. 2018 (EMA), Gonzalez et al. 2017 (magnet articulography). Denby and Stone 2004 is known only from the reference list, so the ultrasound absence holds for 9 studies with a known excitation. Read in full: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3), [[9]](#ref-9), [[4]](#ref-4), [[5]](#ref-5) [later], [[6]](#ref-6) [later], target; [[7]](#ref-7) for its excitation. Known-item recall 1.0 (4 of 4 cited decoders with a record).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Grósz, T., Gosztolya, G., Tóth, L., Csapó, T. G., Markó, A. “F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 291-295. doi:[10.1109/ICASSP.2018.8461732](https://doi.org/10.1109/ICASSP.2018.8461732). Target. [wiki: doi-10-1109-icassp-2018-8461732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10-1109-icassp-2018-8461732/article.md)
2. <a id="ref-2"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *Dissertation, Karlsruhe Institute of Technology*, 2016. doi:[10.5445/IR/1000054490](https://doi.org/10.5445/IR/1000054490). Prior; thesis; a journal paper from this work appeared as Janke and Diener, IEEE/ACM TASLP 25(12):2375-2385, 2017, doi:10.1109/TASLP.2017.2738568. [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
3. <a id="ref-3"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). Prior; target ref. [9]. [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md) [wiki: isca-gonzalez17-magdeep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17-magdeep/article.md)
4. <a id="ref-4"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping Between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Prior; target ref. [3]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md)
5. <a id="ref-5"></a>Csapó, T. G., Al-Radhi, M. S., Németh, G., Gosztolya, G., Grósz, T., Tóth, L., et al. “Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder.” *Proc. Interspeech 2019*, 2019, 894-898. doi:[10.21437/Interspeech.2019-2046](https://doi.org/10.21437/Interspeech.2019-2046). arXiv:[1906.09885](https://arxiv.org/abs/1906.09885). Later, same group; four speakers. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder) [wiki: doi-10.21437-interspeech.2019-2046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2019-2046/article.md) [wiki: isca-csapo19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19_interspeech/article.md) [wiki: arxiv-1906.09885](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.09885/article.md) [wiki: isca-csapo19-usvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19-usvocoder/article.md)
6. <a id="ref-6"></a>Li, F., Shen, F., Ma, D., Zhou, J., Zhang, S., Wang, L., et al. “End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 140-149. doi:[10.1109/TNSRE.2024.3520498](https://doi.org/10.1109/TNSRE.2024.3520498). Later; published online 2024-12-20. [later] [wiki: doi-10.1109-tnsre.2024.3520498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2024.3520498/article.md)
7. <a id="ref-7"></a>Csapó, T. G., Grósz, T., Gosztolya, G., Tóth, L., Markó, A. “DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface.” *Proc. Interspeech 2017*, 2017, 3672-3676. doi:[10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939). Prior, same group; target ref. [6]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface) [wiki: isca-csapo17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_interspeech/article.md) [wiki: isca-csapo17-us2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17-us2speech/article.md) [wiki: isca-csapo17_ussynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ussynth/article.md) [wiki: isca-csapo17_ustospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ustospeech/article.md)
8. <a id="ref-8"></a>Gilbert, J. M., Gonzalez, J. A., Cheah, L. A., Ell, S. R., Green, P., Moore, R. K., et al. “Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics.” *The Journal of the Acoustical Society of America*, 2017, 141(3), EL307-EL313. doi:[10.1121/1.4978364](https://doi.org/10.1121/1.4978364). Prior. [wiki: doi-10.1121-1.4978364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.4978364/article.md)
9. <a id="ref-9"></a>Liu, Z., Ling, Z., Dai, L. “Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks.” *Proc. Interspeech 2016*, 2016, 1502-1506. doi:[10.21437/Interspeech.2016-715](https://doi.org/10.21437/Interspeech.2016-715). Prior; target ref. [15]. [wiki: isca-liu16g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu16g_interspeech/article.md)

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
- [`components/M08/articulatory-f0-prediction.csv`](../../components/M08/articulatory-f0-prediction.csv): M08 topic "articulatory-f0-prediction", every candidate paper with its decision (3268 slot-filled, 138 pattern match, usual design in 31, 5 read in full)


## More reviews in Ultrasound & tongue imaging

- [Updating the Silent Speech Challenge benchmark with deep learning](../updating-the-silent-speech-challenge-benchmark-with-deep-learning/) (2018). Kaldi DNN-HMM cuts SSC WER from 17.4% to 6.45% (decoding, evaluation: standard), but with the same bigram its own GMM gives 12.71%, so the DNN halves WER; one speaker, no spread.
- [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/) (2019). Standard on the encoder: autoencoder features predate it and it is never compared with PCA or DCT; behind on F0, which is copied from the recording, so the listening test is not of a silent system.
- [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/) (2019). Convolutional denoising AE features are standard: denoising and CNN features predate it; DCT margin 0.21-0.41 points (2-4 of 1023 words), one speaker, runs unstated.
- [SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks](../sottovoce/) (2019). Audio route into an unmodified smart speaker is ahead; CNN mapping and ultrasound-only input are standard; silent use and the unreported held-out split are behind.
- [Speaker-independent Classification of Phonetic Segments from Raw Ultrasound in Child Speech](../speaker-independent-classification-of-phonetic-segments-from-raw-ultrasound-in-child-speech/) (2019). First of its kind: 67.00% on 58 unseen children; a 2024 self-supervised model reaches 85.18% on the same split. The speaker-mean input carries the gain but is not new and does not help everywhere.
- [Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder](../ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder/) (2019). Continuous F0 targets from articulation were prior work; MVF carrying voicing instead of a flag is new but unproven: the F0 RMSE gain uses different reference contours and naturalness is not better.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
