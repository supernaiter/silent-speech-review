# A Study of Influence of Word Lip Reading by Change of Frame Rate

Takeshi Saitoh, Ryosuke Konishi. AVSP 2010, Hakone, Japan, pp. 131-136, 2010. [isca-archive.org/avsp_2010/saitoh10_avsp.html](https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Words spoken aloud, recorded in advance | Voiced speech of a recorded corpus |  | ● Standard |
| M02 Teacher signal | Word labels from the prompted word list | Word labels from the prompt |  | ● Standard |
| M03 Train / calibrate | Per-speaker reference templates at the training frame rate | Per-speaker templates or HMMs |  | ● Standard |
| M04 Use-time act | 25 isolated Japanese words; speaking rate not controlled | Small closed vocabulary of isolated words or digits |  | ● Standard |
| M05 Sensing | 60 fps camera; 11 lower rates (30 to 2 fps) by dropping frames, crossed between training and test | No rate varied between training and test; 30 fps or less where stated | 62 of 62 | ● Standard |
| M06 Decoding | Active appearance models, trajectory feature TF(Si, Ai, St), DP matching (authors’ 2008 method) | Hand-crafted features with HMM or template matching |  | ● Standard |
| M07 Runtime aids | None (closed-set word matching) | None for isolated-word lip reading |  | – Not applicable |
| M08 Output | One of 25 words | Word class |  | ● Standard |
| M09 Confirmation | None (offline study) | None |  | – Not applicable |
| M10 Correction | None (offline study) | None |  | – Not applicable |
| M11 Eval reference | Prompted word as reference | Prompted word or transcript |  | ● Standard |
| M12 Evaluation | Speaker-dependent leave-one-out, 10 speakers; mismatched rates as curves only | Speaker-dependent or independent split, one result per condition |  | ● Standard |
| M13 Hardware & limits | Offline; no processing time reported | Offline; timing rarely reported |  | ✕ Not reported |

</details>

## Verdict

The paper has no shared measure: on its own corpus of 25 Japanese words from ten male speakers (speaker-dependent, leave-one-out) it reaches 94.6% with 60 fps video (best of 17 feature sets screened on the same evaluation, §3.2) and at least 90% whenever training and test share a rate of 10 fps or more [[1]](#ref-1), against a 1998 lip reader whose floor was 15 Hz on four-digit strings, as a [concurrent] thesis reports [[2]](#ref-2), [[3]](#ref-3); no later work uses this corpus, and that thesis finds recognition highly degraded below 10 Hz [[3]](#ref-3). The one changed component, the video frame rate (M05), is standard: it was varied twelve years earlier, as the thesis and the JSALT 2000 report record [[3]](#ref-3), [[4]](#ref-4), and the new grid of mismatched training and test rates is shown once. The headline asymmetry, that the test frame rate matters more than the training one (Abstract), is not shown to be a property of the data: as printed, the matcher's initialisation treats the two sequences differently (§2.6), and no experiment swaps their roles.

## Against the field, component by component

### M05 Sensors: video frame rate and training/test mismatch

**Usual approach:** none of the 62 earlier lip-reading decoders with source text varies the rate between training and test; 38 of the 46 that state a rate use 30 fps or less (Appendix), as in the decoders the paper cites [[5]](#ref-5), [[6]](#ref-6), and 8 use 50 or 60 Hz frames or fields [[7]](#ref-7). The paper records at 60 fps and builds eleven lower rates down to 2 fps by dropping frames (§3.3, Fig. 9), then crosses all twelve rates between training and test.

**State of the art:** the closest result, the [concurrent] Delft thesis (2010), subsamples its 100 Hz Dutch recordings as a whole to 5-90 Hz and finds recognition highly degraded below 10 Hz, a peak near 30 Hz at normal speaking rate and about 50 Hz for fast-spoken letters (Sec. 8.3) [[3]](#ref-3). No later work reuses this corpus. The authors' [later] real-time system runs the same method at 15.4 fps, 81.6% for three seated speakers, without crossing training and test rates [[8]](#ref-8); a [later] sEMG and lip synthesiser lowers the lip frame rate at inference only [[9]](#ref-9); the authors' [later] event-camera study selects 60 fps among four rates [[10]](#ref-10).

The claim that frame rate was "seldom discuss[ed] until now" (§4) holds for the field at large: none of the 62 earlier decoders with source text compares rates (Appendix). It misses the closest prior: Potamianos, Graf and Cosatto trained one lip reader on the same features at 60, 30, 20, 15, 12, 10 Hz and lower and set 15 Hz as the lower limit [[2]](#ref-2), as the [concurrent] thesis reports (Sec. 2.3) [[3]](#ref-3); the JSALT 2000 report, which adds no visual noise itself, cites that study among earlier video-degradation studies [[4]](#ref-4). Its 10 fps floor is lower than the 1998 floor of 15 Hz, but task (25 words against four-digit strings), speakers and recogniser differ, so the floors do not rank the two.

Verdict: standard. Varying a lip reader's frame rate dates from 1998, and the mismatched-rate grid is shown once, on one corpus, with frame-dropped copies rather than cameras at those rates.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Words spoken aloud, recorded in advance | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Word labels from the prompted word list | Word labels from the prompt | – | standard |
| M03 Training and adaptation | Per-speaker reference templates at the training frame rate | Per-speaker templates or HMMs | – | standard |
| M04 Use-time action | 25 isolated Japanese words; speaking rate not controlled | Small closed vocabulary of isolated words or digits | – | standard |
| M05 Sensors | 60 fps camera; 11 lower rates (30 to 2 fps) by dropping frames, crossed between training and test | No rate varied between training and test; 30 fps or less where stated (62) | Data subsampled to 5-90 Hz: highly degraded below 10 Hz (2010) [[3]](#ref-3) | standard |
| M06 Processing and decoding | Active appearance models, trajectory feature TF(Si, Ai, St), DP matching (authors’ 2008 method) | Hand-crafted features with HMM or template matching | – | standard |
| M07 Lexicon and LM | None (closed-set word matching) | None for isolated-word lip reading | – | not applicable |
| M08 Output | One of 25 words | Word class | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | Prompted word as reference | Prompted word or transcript | – | standard |
| M12 Evaluation | Speaker-dependent leave-one-out, 10 speakers; mismatched rates as curves only | Speaker-dependent or independent split, one result per condition | – | standard |
| M13 Device and cost | Offline; no processing time reported | Offline; timing rarely reported | – | not reported |

## Where the claims outrun the evidence

- **The asymmetry may come from the matcher.** As printed, the initialisation (g(i, 0) = 0 for every test frame, an infinite cost on the reference side) would let the path skip leading test frames at no cost, and the cost is divided by I + J (§2.6), so dropping test frames and dropping reference frames need not be mirror operations; the larger fall when the test rate changes (Fig. 10, §3.3) could arise from this alone. The claim rests on curve heights in Fig. 10, with no numbers for the 144 rate pairs and no spread<!--calc-->.
- **The recommendation sits uneasily with the data.** The conclusion asks for test video faster than training video (§4), yet in our reading its own 90% condition shows that training at 30 fps and testing at 15 or 20 fps also suffices (§3.3, §4).
- **Frame dropping is not a slower camera.** Exposure, motion blur and frame jitter of a real 15 or 30 fps camera are absent; the authors state that the conclusion still has to be proved with a real-time lip reader (§4), and their [later] real-time system does not test the rate grid [[8]](#ref-8).
- **Speaker analysis rests on two speakers.** The word-dependence and mouth-shape-variance conclusions use speakers E and J only (Fig. 12, Table 4).

## What the field needs next

- M05: record the same speakers with cameras actually running at 15, 30 and 60 fps, and report the full training/test grid as numbers with the spread over folds.
- M06: repeat the grid with a matcher symmetric in its boundary conditions, or with the reference and test roles swapped, to test whether the asymmetry survives.
- M04: control speaking rate; the [concurrent] thesis finds fast speech needs about 50 Hz where normal speech peaks near 30 Hz [[3]](#ref-3).

## Questions for the authors

- Which frame offset was kept when dropping frames, and was it varied?
- What are the recognition rates behind Fig. 10 for the mismatched pairs?
- Is the Fig. 12 condition LFPS = 4 or 40?

## Appendix: literature search

**M05 lip-video-frame-rate.** Inclusion rule: machine lip-reading recognisers (visual-only or audio-visual) that report a recognition result, first public before 2010-03, from one filtered population (the dated decoder population of topic table M06/pose-robust-visual-features, dated against the same 2010-09 cut-off), plus every decoder the target cites and two earlier frame-rate studies by other groups named in the [concurrent] thesis [[3]](#ref-3); each labelled by the video frame rate it decodes as stated in the main text and by whether recognition is compared across frame rates. A rate named only for audio features or for interpolation to the audio rate is not a comparison; perception studies that vary frame rate for human viewers are excluded.

- Counts (unique studies): 7,329 slot-filled; 823 keyword matches on a camera-based lip-reading record; 129 studies of all years match the frame-rate keywords in the main text (112 further papers only through them).
- Dated population: 83 prior decoders (62 with source text, 19 cited without source text, 2 frame-rate studies outside the collection), 12 [concurrent], 226 excluded. Window: prior before 2010-03; [concurrent] 2010-03 to 2011-03.
- Design labels (prior, confirmed): stated rate 30 fps or less 38; stated rate above 30 fps (50 or 60 Hz frames or fields) 8; no rate stated 16; unclassified 19; recognition compared across frame rates 0 of 62 with source text, 1 outside the collection [[2]](#ref-2); 1 frame-rate data-coverage study without a recognition comparison (Chitu and Rothkrantz 2007, per [[3]](#ref-3)).
- Usual design: no rate varied between training and test, 62 of 62 (46 with a stated rate, 16 with none stated); examples [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).
- Frame-rate keyword check over the main text of every camera paper first public up to 2011: 43 matches, no prior decoder comparing frame rates; the JSALT 2000 report cites the 1998 study [[4]](#ref-4). Recall sample over all years: 30 of the 129 matching studies read at the matching passage, 0 with the same design before the target.
- Papers read: the target [[1]](#ref-1); the [concurrent] thesis, Sec. 2.3 and 8.3 [[3]](#ref-3); the JSALT 2000 report, Sec. 3 [[4]](#ref-4); [later] works at the frame-rate passage [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10).
- State of the art: [concurrent] thesis, data subsampled to 5-90 Hz, recognition highly degraded below 10 Hz [[3]](#ref-3).
- Known-item recall: 2 of 2 decoders the target cites that are in the collection (refs. 1 and 5), recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Saitoh, T., Konishi, R. “A Study of Influence of Word Lip Reading by Change of Frame Rate.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010, 131-136. <https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html> Target; AVSP 2010, Hakone, Japan. [wiki: isca-saitoh10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh10_avsp/article.md)
2. <a id="ref-2"></a>Potamianos, G., Graf, H. P., Cosatto, E. “An image transform approach for HMM based automatic lipreading.” *Proceedings of the 1998 International Conference on Image Processing (ICIP 98)*, 1998, 173-177. doi:[10.1109/ICIP.1998.999008](https://doi.org/10.1109/ICIP.1998.999008). Prior; trains a lip reader on the same features at 60 Hz down to 10 Hz and lower (account in the Chitu thesis, Sec. 2.3).
3. <a id="ref-3"></a>Chitu, A. G. “Towards Robust Visual Speech Recognition: Automatic Systems for Lip Reading of Dutch.” *PhD thesis, Delft University of Technology*, 2010. <https://repository.tudelft.nl/file/File_ba3b92f1-f666-4a34-a950-94924e53e26f> Concurrent; Sec. 2.3 (earlier frame-rate studies) and Sec. 8.3 (100 Hz recordings subsampled to 5-90 Hz). [concurrent]
4. <a id="ref-4"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-visual speech recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; adds no visual noise in its own experiments and cites the 1998 frame-rate study among earlier video-degradation studies (refs. 78, 101). [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
5. <a id="ref-5"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip Location Normalized Training for Visual Speech Recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969-1977. <https://nitech.repo.nii.ac.jp/record/4893/files/E83-D_1969.pdf> Prior; target ref. 1; video at 30 Hz and 25 Hz corpora. [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
6. <a id="ref-6"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-based analysis of visual speech from multiple views.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 69-73. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Prior; target ref. 5; visual features at the 30 Hz video rate. [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; mouth region taken at 60 Hz (fields). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
8. <a id="ref-8"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Later; same group; real-time version of the target method at 15.4 fps. [later] [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
9. <a id="ref-9"></a>del Blanco, E., Gimeno-Gomez, D., Navas, E., Martinez-Hinarejos, C., Hernaez, I. “Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2606.09667](https://doi.org/10.48550/arXiv.2606.09667). arXiv:[2606.09667](https://arxiv.org/abs/2606.09667). Later; lip frame rate lowered at inference only. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading) [wiki: arxiv-2606.09667](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.09667/article.md)
10. <a id="ref-10"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). Later; same group; event images at 29.97 to 200 fps. [later] [wiki: pmc-9874941-eventcam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9874941-eventcam/article.md)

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
- [`components/M05/lip-video-frame-rate.csv`](../../components/M05/lip-video-frame-rate.csv): M05 topic "lip-video-frame-rate", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [An Investigation Into Features For Multi-View Lipreading](../an-investigation-into-features-for-multi-view-lipreading/) (2010). No shared measure: on two speakers a new DCT mask cut frontal-trained profile WER from 45.56% to 22.78%; first error curve over ten head angles. The mask was chosen using the profile test data.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.
- [Real-time audio-visual voice activity detection for speech recognition in noisy environments](../real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments/) (2010). No shared measure: a live lip-motion gate for speech recognition that matched its audio-only detector in mall noise and lost 8 points in office noise; the detector itself is never scored.
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
