# A Study of Influence of Word Lip Reading by Change of Frame Rate

Takeshi Saitoh, Ryosuke Konishi. AVSP 2010, Hakone, Japan, pp. 131-136, 2010. [isca-archive.org/avsp_2010/saitoh10_avsp.html](https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html)

## Verdict

The paper has no shared measure: on its own corpus of 25 Japanese words from ten male speakers (speaker-dependent, leave-one-out) it reaches 94.6% at 60 fps and at least 90% whenever training and test share a rate of 10 fps or more [[1]](#ref-1), against a 1998 lip reader whose floor was 15 Hz on four-digit strings [[2]](#ref-2), [[3]](#ref-3); no later work uses this corpus, and the [concurrent] Delft thesis finds recognition highly degraded below 10 Hz [[3]](#ref-3). The one changed component, the video frame rate (M05), is standard: it was varied twelve years earlier [[2]](#ref-2); only the grid of mismatched training and test rates is new. The headline asymmetry, that the test frame rate matters more than the training one (Abstract), is not shown to be a property of the data: the matcher treats the two sequences differently (§2.6), and no experiment swaps their roles. Its recommendation that test video run faster than training video (§4) contradicts its own 30 fps training, 15 fps test operating point (§3.3).

## Against the field, component by component

### M05 Sensors: video frame rate and training/test mismatch

**Usual approach:** all 62 earlier lip-reading decoders with source text train and test at the one rate their camera recorded; 38 of the 46 that state a rate use 25 to 30 fps (Appendix), as in the decoders the paper cites [[4]](#ref-4), [[5]](#ref-5), and 8 use 50 or 60 Hz frames or fields [[6]](#ref-6). The paper records at 60 fps and builds eleven lower rates down to 2 fps by dropping frames (§3.3, Fig. 9), then crosses all twelve rates between training and test.

**State of the art:** the closest result, the [concurrent] Delft thesis (2010), subsamples 100 Hz Dutch recordings to 5-90 Hz at matched training and test rates, finds recognition highly degraded below 10 Hz, a peak near 30 Hz at normal speaking rate and about 50 Hz for fast-spoken letters (Sec. 8.3) [[3]](#ref-3). No later result uses this corpus or a matched frame-rate grid (Appendix); a [later] sEMG and lip speech synthesiser lowers the lip frame rate at inference only [[7]](#ref-7), and the authors' own [later] event-camera study selects 60 fps among four generated rates [[8]](#ref-8).

The claim that frame rate was "seldom discuss[ed] until now" (§4) holds for the field at large: none of the 62 earlier decoders with source text compares rates (Appendix), and the JSALT 2000 report lists frame-rate reduction as untested [[9]](#ref-9). It misses the closest prior: Potamianos, Graf and Cosatto trained one lip reader on the same features at 60, 30, 20, 15, 12, 10 Hz and lower and set 15 Hz as the lower limit [[2]](#ref-2), as the [concurrent] thesis reports (Sec. 2.3) [[3]](#ref-3), which also lists a 2007 study by the Delft group on video sampling rate. Its 10 fps floor is lower than the 1998 floor of 15 Hz, but task (25 words against four-digit strings), speakers and recogniser differ, so the floors do not rank the two.

Verdict: standard. Varying a lip reader's frame rate dates from 1998; the mismatched-rate grid is new but shown once, on one corpus, with frame-dropped copies rather than cameras at those rates.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Words spoken aloud, recorded in advance | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Word labels from the prompted word list | Word labels from the prompt | – | standard |
| M03 Training and adaptation | Per-speaker reference templates at the training frame rate | Per-speaker templates or HMMs | – | standard |
| M04 Use-time action | 25 isolated Japanese words; speaking rate not controlled | Small closed vocabulary of isolated words or digits | – | standard |
| M05 Sensors | 60 fps camera; 11 lower rates (30 to 2 fps) by dropping frames, crossed between training and test | One rate shared by training and test, 25 to 30 fps where stated (62) | Matched rates: highly degraded below 10 Hz (2010) [[3]](#ref-3) | standard |
| M06 Processing and decoding | Active appearance models, trajectory feature TF(Si, Ai, St), DP matching (authors’ 2008 method) | Hand-crafted features with HMM or template matching | – | standard |
| M07 Lexicon and LM | None (closed-set word matching) | None for isolated-word lip reading | – | not applicable |
| M08 Output | One of 25 words | Word class | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | Prompted word as reference | Prompted word or transcript | – | standard |
| M12 Evaluation | Speaker-dependent leave-one-out, 10 speakers; mismatched rates as curves only | Speaker-dependent or independent split, one result per condition | – | standard |
| M13 Device and cost | Offline; no processing time reported | Offline; timing rarely reported | – | not reported |

## Where the claims outrun the evidence

- **The asymmetry may come from the matcher.** The DP recursion starts with g(i, 0) = 0 for every test frame and an infinite cost on the reference side, so the test sequence has a free start, and the path cost is divided by I + J (§2.6). Dropping test frames and dropping reference frames are therefore not mirror operations, and the larger fall seen when the test rate changes (Fig. 10, §3.3) can arise from this design alone. The claim rests on curve heights in Fig. 10, with no numbers for the 144 rate pairs and no spread.
- **The recommendation contradicts the operating point.** The conclusion asks for test video faster than training video (§4), yet its own 90% condition trains at 30 fps and tests at 15 fps or more (§3.3, §4).
- **Frame dropping is not a slower camera.** Exposure, motion blur and frame jitter of a real 15 or 30 fps camera are absent; the authors state that the conclusion still has to be proved with a real-time lip reader (§4).
- **Speaker analysis rests on two speakers.** The word-dependence and utterance-time conclusions use speakers E and J only (§3.4).

## What the field needs next

- M05: record the same speakers with cameras actually running at 15, 30 and 60 fps, and report the full training/test grid as numbers with the spread over folds.
- M06: repeat the grid with a matcher symmetric in its boundary conditions, or with the reference and test roles swapped, to test whether the asymmetry survives.
- M04: control speaking rate; the [concurrent] thesis finds fast speech needs about 50 Hz where normal speech peaks near 30 Hz [[3]](#ref-3).

## Questions for the authors

- Which frame offset was kept when dropping frames, and was it varied?
- Does the B-spline interpolation of the trajectory resample it to a fixed number of points, and at what spacing?
- What are the recognition rates behind Fig. 10 for the mismatched pairs?
- Is the Fig. 12 condition LFPS = 4 or 40?

## Appendix: literature search

**M05 lip-video-frame-rate.** Inclusion rule: machine lip-reading recognisers (visual-only or audio-visual) that report a recognition result, first public before 2010-03, from one filtered population (the dated decoder population of topic table M06/pose-robust-visual-features, dated against the same 2010-09 cut-off), plus every decoder the target cites and two earlier frame-rate studies of machine lip readers named in the [concurrent] thesis [[3]](#ref-3); each labelled by the video frame rate it decodes as stated in the main text and by whether recognition is compared across frame rates. A rate named only for audio features or for interpolation to the audio rate is not a comparison; perception studies that vary frame rate for human viewers are excluded.

- Counts (unique studies): 7,329 slot-filled; 823 keyword matches on a camera-based lip-reading record; 112 further papers matched only by the frame-rate keywords in the main text.
- Dated population: 83 prior decoders (62 with source text, 19 cited without source text, 2 frame-rate studies outside the collection), 12 [concurrent], 226 excluded. Window: prior before 2010-03; [concurrent] 2010-03 to 2011-03.
- Design labels (prior, confirmed): stated rate 30 fps or less 38; stated rate above 30 fps (50 or 60 Hz frames or fields) 8; no rate stated 16; unclassified 19; recognition compared across frame rates 0 of 62 with source text, 2 outside the collection [[2]](#ref-2).
- Usual design: one recording rate shared by training and test, 62 of 62 (confirmed); examples [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6).
- Frame-rate keyword check over the main text of every camera paper first public up to 2011: 43 matches, no prior decoder comparing frame rates; the JSALT 2000 report names frame-rate reduction as untested [[9]](#ref-9). Recall sample: 30 keyword matches read at the matching passage, 0 with the same design before the target.
- Papers read: the target [[1]](#ref-1); the [concurrent] thesis, Sec. 2.3 and 8.3 [[3]](#ref-3); the JSALT 2000 report, Sec. 3 [[9]](#ref-9); [later] works at the frame-rate passage [[7]](#ref-7), [[8]](#ref-8).
- State of the art: [concurrent] thesis, matched training and test rates 5-90 Hz, recognition highly degraded below 10 Hz [[3]](#ref-3).
- Known-item recall: 2 of 2 decoders the target cites that are in the collection (refs. 1 and 5), recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate.bib](a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate.bib).

1. <a id="ref-1"></a>Saitoh, T., Konishi, R. “A Study of Influence of Word Lip Reading by Change of Frame Rate.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010, 131-136. <https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html> Target; AVSP 2010, Hakone, Japan. [wiki: isca-saitoh10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh10_avsp/article.md)
2. <a id="ref-2"></a>Potamianos, G., Graf, H. P., Cosatto, E. “An image transform approach for HMM based automatic lipreading.” *Proceedings of the 1998 International Conference on Image Processing (ICIP 98)*, 1998, 173-177. doi:[10.1109/ICIP.1998.999008](https://doi.org/10.1109/ICIP.1998.999008). Prior; trains a lip reader on the same features at 60 Hz down to 10 Hz and lower (account in the Chitu thesis, Sec. 2.3).
3. <a id="ref-3"></a>Chitu, A. G. “Towards Robust Visual Speech Recognition: Automatic Systems for Lip Reading of Dutch.” *PhD thesis, Delft University of Technology*, 2010. <https://repository.tudelft.nl/file/File_ba3b92f1-f666-4a34-a950-94924e53e26f> Concurrent; Sec. 2.3 (earlier frame-rate studies) and Sec. 8.3 (recordings at 100 Hz subsampled to 5-90 Hz). [concurrent]
4. <a id="ref-4"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip Location Normalized Training for Visual Speech Recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969-1977. <https://nitech.repo.nii.ac.jp/record/4893/files/E83-D_1969.pdf> Prior; target ref. 1; video at 30 Hz and 25 Hz corpora. [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
5. <a id="ref-5"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-based analysis of visual speech from multiple views.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 69-73. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Prior; target ref. 5; visual features at the 30 Hz video rate. [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; mouth region taken at 60 Hz (fields). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
7. <a id="ref-7"></a>del Blanco, E., Gimeno-Gomez, D., Navas, E., Martinez-Hinarejos, C., Hernaez, I. “Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2606.09667](https://doi.org/10.48550/arXiv.2606.09667). arXiv:[2606.09667](https://arxiv.org/abs/2606.09667). Later; lip frame rate lowered at inference only. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading) [wiki: arxiv-2606.09667](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.09667/article.md)
8. <a id="ref-8"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). Later; same group; event images at 29.97 to 200 fps. [later] [wiki: pmc-9874941-eventcam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9874941-eventcam/article.md)
9. <a id="ref-9"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-visual speech recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; lists frame-rate reduction among untested video degradations. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
