# See me, hear me: integrating automatic speech recognition and lip-reading

Paul Duchnowski, Uwe Meier, Alex Waibel. ICSLP 94, Yokohama, 1994. [doi:10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139)

## Verdict

There is no shared measure for the headline: on one male speaker spelling German letters, visual-only letter accuracy is 38-55% across input codings (Table 1) and audio-visual fusion cuts audio-only errors by 30-40% [[1]](#ref-1), while the same laboratory's 1993 system scored 31.6% and 46.9% visual-only on two other speakers [[2]](#ref-2), and its [later] 1997 system reached 50% visual-only and 66.5% combined at 8 dB SNR on another one-speaker recording [[3]](#ref-3). The visual front end (M06) is ahead by design: a phone-supervised linear discriminant projection of lip pixels, absent from the two classified earlier decoders (Appendix), cut the input from 384 to 32 values while staying within 2 points of gray levels or above them. The fusion comparison is weak: the abstract's preference for "higher order input features" rests on plotted margins of a few letters on 15 test sequences, with untuned Net-H and Net-I. The group later chose phone-level fusion [[3]](#ref-3), as the data here support. The coding result holds; the fusion-level conclusion does not.

## Against the field, component by component

### M06 Decoder: visual input coding and fusion level

**Usual approach:** Of 8 earlier visual or audio-visual decoders, the 2 classified ones feed raw measurements: 24x16 gray levels or 13x13 FFT magnitudes in the group's 1993 system [[2]](#ref-2), three lip-geometry parameters in a vowel reader [[4]](#ref-4); the target projects the 384 gray levels onto 32 principal components or 32 discriminants trained on 62 phone labels (Sec. 2.2.2).

**State of the art:** The best later result on this task is the group's 1997 system, 50% visual-only word accuracy on one speaker with 16 discriminant parameters or gray levels [[3]](#ref-3); the 1994 paper's 52-53% LDA scores (Table 1) are level with it, on different recordings.

None of the 2 classified earlier decoders uses a learned projection of lip pixels (Appendix), so the design is ahead. The [concurrent] Eigenlips study from the same laboratory used principal components of the same 24x16 lip matrix on six speakers [[5]](#ref-5), which takes PCA out of the claim but not the discriminant projection; the [later] 1997 system kept LDA as its compact input [[3]](#ref-3). The evidence for the coding is efficiency, not accuracy: LDA scores 53 against 55 for gray levels on mumi-2 and 52 against 44 on mum9-10 (Table 1), a change of -2 and +8 points<!--calc-->.

The fusion half is standard. Entropy-weighted combination at the phone and viseme layer (Net-P) is carried over from the 1993 system [[2]](#ref-2). Input-level (Net-I) and hidden-layer (Net-H) fusion ran untuned with Net-P's 15 hidden units (Sec. 3.2); Net-I scored below audio alone on clean speech (Sec. 3.1), although the [concurrent] Eigenlips system fused at the input [[5]](#ref-5).

### M12 Evaluation: test size and the fusion ranking

**Usual approach:** Both classified earlier decoders test speaker-dependently on two speakers (Appendix); the closest one, on the same spelling task, holds out 39 and 150 sequences [[2]](#ref-2), whereas the target tests one speaker on 15 sequences (Sec. 3).

**State of the art:** The [later] 1997 system from the same group tests one speaker on 30 sequences and reports 66.5% combined accuracy at 8 dB SNR against 36.2% audio-only [[3]](#ref-3).

At about 6 letters per sequence, the test set holds roughly 90 letters, so one letter moves accuracy by about 1.1 points<!--calc-->. Net-H's lead is "marginally best", lost at the highest noise level and shown only in Fig. 4 (Sec. 3.1). The fusion bias b was set "to the empirical optimum for each parameterization and noise condition" with no selection set named (Sec. 3.1). Read together, these facts undo the abstract's conclusion on fusion level. One speaker and one split were common then; here they decide the ranking.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One male speaker, 200 spelled German letter sequences, one day | Own small corpus | – | standard |
| M02 Training-only supervision | Letter transcripts; 62 phone labels for LDA | Transcripts | – | standard |
| M03 Training and adaptation | Backpropagation, clean audio only | Backpropagation | – | standard |
| M04 Use-time action | Continuous spelling, recorded offline | Recorded utterances | – | standard |
| M05 Sensors | Camcorder 30 fps, 144x80 lip box positioned by the speaker | Camera plus microphone | – | standard |
| M06 Processing and decoding | PCA, LDA or DFT-ring lip coding; MS-TDNN with phone, hidden or input fusion | Raw gray levels, FFT or lip geometry, of 2 classified (2) | [later] 50% visual-only [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | One-stage DTW over letter models, no grammar | No language model | – | standard |
| M08 Output | German letters | Letters or words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Spelled-letter transcripts | Transcripts | – | standard |
| M12 Evaluation | One speaker, 15 test sequences, bias tuned per condition | Speaker-dependent, two speakers, of 2 classified (2) | [later] 66.5% combined at 8 dB [[3]](#ref-3) | standard |
| M13 Device and cost | Offline; no cost reported | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Integration of higher order input features works best" (Abstract) contradicts the authors' own finding that only Net-P always beats both single modalities (Section 3.2).
- The bias b is tuned per input coding and noise level (Sec. 3.1, footnote 3), so the 30-40% error reductions are best-case figures; a clean-speech optimum still helps under noise, the authors note, but without numbers.
- The factor-of-12 reduction "while maintaining recognition rates" (Abstract) holds for LDA but not for the 29 DFT ring values, which lose 6 points on mum9-10 against gray levels (Table 1)<!--calc-->.
- The claim of a practical, non-invasive capture (Sec. 1) still requires the speaker to hold the lips inside an on-screen rectangle (Sec. 2.1), and the authors report that lip size changes of 10-20% cause severe degradation (Sec. 4).

## What the field needs next

- M12: compare the three fusion levels on several speakers, with a held-out speaker, a larger test set and the bias chosen on the cross-validation set.
- M06: test whether the discriminant projection improves speaker-independent accuracy over gray levels, which the authors name as the decisive test (Sec. 3.2).
- M03: train the hidden-layer fusion network with noisy audio, the cause the authors give for its failure at the highest noise level (Sec. 3.2).

## Questions for the authors

- Which data set chose the bias b, the 32 PCA and LDA dimensions and the stopping point of each network: training, cross-validation or test?
- What are the Net-P, Net-H and Net-I letter accuracies in Fig. 3 and Fig. 4 as numbers, and how many test letters do they rest on?

## Appendix: literature search

Population (both topics): visual and audio-visual speech decoders (lip or face video in, speech units, letters or words out) first public before 1995-03, from collection records first public 1995 or earlier whose title or component text names lip, lipreading, speechreading, visual or audio-visual speech, face or mouth (24 records, target excluded; pattern match tier), plus every decoder the target cites (7); merged by real title. Perception, memory, clinical and production studies without a decoder are excluded (23 of the 24 records). Dates against the target (1994-09): prior before 1994-03, [concurrent] 1994-03 to 1995-03, [later] after. Prior decoders: 8 (1 collection record, 7 cited by the target), of which 2 are classified and 6 cited decoders have no source text (Goldschen 1993, Mase and Pentland 1991, Petajan 1984, Silsbee and Bovik 1993, Stork et al. 1992 [[6]](#ref-6), Yuhas et al. 1989). One cited acoustic-only letter recognizer (Hild and Waibel 1993) is excluded. [Concurrent]: 1 (Eigenlips [[5]](#ref-5)). [Later] in the collection up to 1997: 1 decoder on the same task [[3]](#ref-3).

**M06, lip-image-input-reduction-pre-1995.** Inclusion rule: the population above, classified by the visual input the recognizer receives (raw or filtered lip pixels, FFT magnitudes, lip geometry, markers, optical flow, or a learned linear projection of lip pixels such as PCA or LDA); projections of contour points are recorded separately; a design counts only when used. Counts: 24 records by pattern match, 23 with this component slot-filled (unique studies). Usual design: raw gray levels, FFT magnitudes or lip-geometry measures with no learned projection, 2 of 2 classified prior decoders (confirmed), of 8 prior. Learned projection of lip pixels: prior 0 of 2 classified; [concurrent] 1 (PCA); [later] 1 (LDA). Read in full: [[2]](#ref-2), [[4]](#ref-4) (deciding priors), [[5]](#ref-5) ([concurrent]), [[3]](#ref-3) (state of the art, [later]).

**M12, spelled-letter-avsr-test-protocol.** Inclusion rule: the population above, classified by test protocol (number of test speakers, held-out material, test size); speaker-independent only when a test speaker is absent from training. Counts: 24 records by pattern match, 15 with this component slot-filled (unique studies). Usual design: speaker-dependent test on held-out sequences or repetitions, two speakers per study, 2 of 2 classified prior decoders (confirmed), of 8 prior; test sizes 39 and 150 sequences [[2]](#ref-2) and 20 sets of five vowels per subject [[4]](#ref-4); [concurrent] six speakers and 346 test letters [[5]](#ref-5); [later] one speaker and 30 test sequences [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading.bib](see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading.bib).

1. <a id="ref-1"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Target. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
2. <a id="ref-2"></a>Bregler, C., Hild, H., Manke, S., Waibel, A. “Improving connected letter recognition by lipreading.” *Proc. IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 93)*, 1993, 1, 557-560. doi:[10.1109/ICASSP.1993.319179](https://doi.org/10.1109/ICASSP.1993.319179). Same group; the target's ref. 2.
3. <a id="ref-3"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of visual speech under real world conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Same group. [later] [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
4. <a id="ref-4"></a>Watanabe, T., Kohda, M. “Lip-reading of Japanese vowels using neural networks.” *Proc. 1st International Conference on Spoken Language Processing (ICSLP 90)*, 1990. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
5. <a id="ref-5"></a>Bregler, C., Konig, Y. “"Eigenlips" for robust speech recognition.” *Proc. IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 94)*, 1994, 2, 669-672. doi:[10.1109/ICASSP.1994.389567](https://doi.org/10.1109/ICASSP.1994.389567). Same laboratory. [concurrent]
6. <a id="ref-6"></a>Stork, D. G., Wolff, G., Levine, E. “Neural network lipreading system for improved speech recognition.” *Proc. International Joint Conference on Neural Networks (IJCNN 92)*, 1992, 2, 289-295. doi:[10.1109/IJCNN.1992.226994](https://doi.org/10.1109/IJCNN.1992.226994). The target's ref. 12.
