# Using Aerial and Geometric Features in Automatic Lip-reading

Jacek C. Wojdeł, Leon J. M. Rothkrantz. Eurospeech 2001 - Scandinavia, Aalborg, September 2001. [doi:10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ten-digit sets read aloud, one Dutch speaker | Voiced speech of a small recorded corpus |  | ● Standard |
| M02 Teacher signal | Set transcripts; no segmentation | Word or phone labels from the prompt |  | ● Standard |
| M03 Train / calibrate | Flat-start HTK digit HMMs, one Gaussian per state | Whole-word or phone HMMs |  | ● Standard |
| M04 Use-time act | Same voiced digit sets | Voiced speech |  | ● Standard |
| M05 Sensing | One PAL camera, lower face, 25 frames/s | One frontal camera, 25-30 frames/s |  | ● Standard |
| M06 Decoding | Lip distance and thickness at 18 angles plus teeth and cavity areas and centroids | Of 25 earlier recognizers, those with appearance information, alone or with lip shape | 17 of 25 | ● Standard |
| M07 Runtime aids | Digit grammar; ten digits per set imposed in one test | Digit loop or small grammar |  | ● Standard |
| M08 Output | Digit word sequence | Word sequence |  | ● Standard |
| M09 Confirmation | None (offline test) | None |  | – Not applicable |
| M10 Correction | None (offline test) | None |  | – Not applicable |
| M11 Eval reference | Prompted digit strings | Prompt text as reference |  | ● Standard |
| M12 Evaluation | HTK correct and accuracy, 90 test words, one random split of one speaker | Of 25 earlier recognizers, those rotating the held-out data (12 use one fixed split) | 8 of 25 | ▼ Behind (Yardstick: best comparable work (Luettin et al. 1996, leave-one-speaker-out).) |
| M13 Hardware & limits | Consumer CCD PAL camera, Sparc Ultra workstation; near-real-time claimed with no timing or cost | Offline workstation processing |  | ✕ Not reported (Not reported refers to the untimed real-time claim.) |

</details>

## Verdict

The paper has no shared measure: its best figure is 18.9% word error on 90 test digits from one Dutch speaker with ten digits per set imposed, and 40.0% with free decoding (Table 1)<!--calc--> [[1]](#ref-1), on a corpus no other study uses; that free-decoding figure sits between the nearest earlier visual-only connected-digit results, 35.1% for one English speaker with blue-inked lips [[2]](#ref-2) and 43.9% for 37 speakers saying French digits in fixed order [[3]](#ref-3) (neither matched). The one changed component, teeth and dark-cavity areas added to lip geometry (M06), is standard: two earlier lip readers fed teeth, tongue or cavity-brightness measures to their recognizers [[4]](#ref-4), [[5]](#ref-5), and all three earlier matched tests found that adding appearance information to lip shape helps (Appendix) [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). The evaluation (M12) is behind: the with-and-without test uses one random split of one speaker, while 8 of 25 classified earlier recognizers, including both earlier matched tests on Tulips1, rotate the held-out data (Appendix), so the "10-15%" gain the authors state (Sec. 5) has no size.

## Against the field, component by component

### M06 Visual features: teeth and cavity areas added to lip geometry

**Usual approach:** Of 25 classified lip-reading recognizers first public before March 2001, 17 put appearance information into the visual features (pixels, pixel transforms, or intensity inside a lip-shape model), 6 use lip geometry alone, and 2 add explicit inner-mouth measures to lip geometry (Appendix) [[4]](#ref-4), [[5]](#ref-5). The paper joins the last group (Sec. 2-4.1).

**State of the art:** A later matched comparison (2009) on GRID, 15 speakers tested speaker-independently, gives 0.42 word accuracy for lip shape alone against 0.65 with shape and appearance [[9]](#ref-9) [later]; current lip readers learn their features from mouth pixels, reaching 93.2% on LRW in 2024 [[10]](#ref-10) [later], so hand-defined inner-mouth areas have no successor design.

Luettin et al. scored 81.25% with shape against 90.62% with shape and intensity on Tulips1 with 12 speakers, leave-one-speaker-out, and linked the grey-level gain to the "visibility of teeth and tongue" (Table 1, Sec. 8) [[6]](#ref-6); Movellan and Mineiro repeated the gain on the same protocol, 85.4% against 91.7% [[7]](#ref-7). Czap added an oral-cavity brightness factor to inner-lip ellipse axes, 81% on nine vowels from one speaker [[5]](#ref-5); Baldwin et al. added tongue and teeth heights from colour-classified pixels [[4]](#ref-4). Separate bright and dark thresholds refine Czap's single factor; the paper's gain of 11.1 points correct in both decoding modes<!--calc--> points the same way as the earlier matched tests; hence standard.

### M12 Evaluation: one split of one speaker

**Usual approach:** Of 25 classified earlier recognizers, 12 report one fixed train/test split and 8 rotate the held-out data by leave-one-speaker-out, jack-knife cuts or cross-validation; 5 do not state a classifiable protocol (Appendix). The paper uses one random split, 9 of 30 sets (Sec. 4.1).

**State of the art:** Lan et al. (2009) cross-validate over 15 held-out speakers with standard errors [[9]](#ref-9) [later].

Against the best comparable work, both earlier matched tests on Tulips1 repeat the test once per held-out speaker [[6]](#ref-6), [[7]](#ref-7), and Dupont and Luettin average five cuts [[3]](#ref-3). Here the percent-correct difference is 10 of 90 words (Table 1)<!--calc--> with no repeat, so the direction stands on the earlier tests and the size the paper claims is not established; behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten-digit sets read aloud, one Dutch speaker | Voiced speech of a small recorded corpus | – | standard |
| M02 Training-only supervision | Set transcripts; no segmentation | Word or phone labels from the prompt | – | standard |
| M03 Training and adaptation | Flat-start HTK digit HMMs, one Gaussian per state | Whole-word or phone HMMs | – | standard |
| M04 Use-time action | Same voiced digit sets | Voiced speech | – | standard |
| M05 Sensors | One PAL camera, lower face, 25 frames/s | One frontal camera, 25-30 frames/s | – | standard |
| M06 Processing and decoding | Lip distance and thickness at 18 angles plus teeth and cavity areas and centroids | Of 25 earlier recognizers, those with appearance information, alone or with lip shape (17) | – | standard |
| M07 Lexicon and LM | Digit grammar; ten digits per set imposed in one test | Digit loop or small grammar | – | standard |
| M08 Output | Digit word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline test) | None | – | not applicable |
| M10 Correction | None (offline test) | None | – | not applicable |
| M11 Reference construction | Prompted digit strings | Prompt text as reference | – | standard |
| M12 Evaluation | HTK correct and accuracy, 90 test words, one random split of one speaker | Of 25 earlier recognizers, those rotating the held-out data (12 use one fixed split) (8) | – | behind |
| M13 Device and cost | Consumer CCD PAL camera, Sparc Ultra workstation; near-real-time claimed with no timing or cost | Offline workstation processing | – | not reported |

## Where the claims outrun the evidence

- **Framing.** The paper calls lip geometry "common use" and proposes the aerial features as an addition (Sec. 1), yet 17 of 25 earlier recognizers already used appearance information and two, neither cited, used explicit inner-mouth measures (Appendix) [[4]](#ref-4), [[5]](#ref-5).
- **Baseline stability.** The lip filter was recalibrated for lighting while the aerial filters stayed fixed (Sec. 4.1); the geometric-only arm carries noise the combined arm can offset, so teeth and cavity information is not separated from compensation.
- **Headline condition.** The best figure needs the known digit count (Sec. 4.2); free decoding adds 28 insertions with combined features and 39 with geometry alone (Table 1). The authors blame a poorly trained silence model themselves (Sec. 4.2). Their remark that the constraint "improved a bit" holds for accuracy only: percent correct falls by 4.4 points for both feature sets<!--calc-->.
- **Generality and speed.** The authors concede person independence "has to be proven as such yet" (Sec. 5), the subject of their [concurrent] AVSP paper [[11]](#ref-11); "almost real-time operation" (Sec. 5) has no timing.

## What the field needs next

- **M06:** teeth and cavity areas against intensity inside the lip model [[6]](#ref-6) on the same data.
- **M12:** several speakers with held-out-speaker testing, so a 10-word difference can be set against its spread.

## Questions for the authors

- What were the teeth and cavity thresholds, and were they set on data that included the test sets?
- How did the results vary over other random splits of the 30 sets?

## Appendix: literature search

- **Topic:** M06 aam-shape-versus-appearance-features (topic table extended for this review; earlier entries unchanged).
- **Inclusion rule:** machine lip-reading recognizers (visual-only or audio-visual) that report a recognition result from lip or face video, first public before 2001-03, taken from every collection record first public up to 2002 (or with no year) whose study record names optical-camera input or whose title names lips, the mouth, lip reading, speechreading, visemes or visual or audio-visual speech, plus AVSP, ICSLP and Eurospeech records up to 2001 naming lips, labial, visual or audio-visual terms, plus every work the target cites; versions merged by real title. Each recognizer is labelled from its own method section by the visual features that enter the recognizer: lip geometry or contour only; appearance information (pixels, pixel transforms, or intensity inside a shape model), alone or with shape; or lip geometry plus explicit teeth, tongue or cavity-brightness measures. A matched comparison trains the same recognizer on the same data and split with a shape-only arm and with an arm adding appearance-derived information. Excluded: perception, synthesis, animation, enhancement, speaker identification, tracking or feature extraction without a recognition result, and corpus papers.
- **Dating:** target first public 2001-09; prior before 2001-03; [concurrent] 2001-03 to 2002-03; [later] after.
- **Counts:** 7345 studies with this component recorded (slot-filled, unique studies); 193 unique studies with keyword matches (pattern match tier) for shape-model or shape-only terms in the topic table (all periods); 790 candidates decided for this review: 29 prior recognizers included (25 classified, 4 without source text or with no feature description, one of them cited by the target from outside the collection), 10 [concurrent] recognizers, 746 excluded, 4 merged versions; 4 AVSP 1997 recognizers whose titles escape the title terms were added by deciding every AVSP, ICSLP and Eurospeech record up to 2001 whose study record names lips, labial, visual or audio-visual terms.
- **Design counts (25 classified prior recognizers, confirmed labels, unique studies):** appearance information 17; lip geometry or contour only 6; lip geometry plus explicit inner-mouth measures 2 [[4]](#ref-4), [[5]](#ref-5); matched shape-versus-appearance comparisons 3, all favouring the appearance-bearing arm [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7); matched with-and-without tests of inner-mouth measures 0.
- **Evaluation designs (same 25):** test data rotated 8 (leave-one-speaker-out, jack-knife cuts or k-fold cross-validation) [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3); one fixed split 12; protocol not classifiable 5.
- **Same group:** no earlier paper by the authors in the collection; [concurrent]: [[11]](#ref-11) and the target's reference 7.
- **Keyword step:** teeth, tongue visibility, oral or mouth cavity and inner-mouth terms over the main text of all 90 collection texts first public up to 2001: 25 files matched; each matching prior recognizer was read at the matching passage, and only the two studies above feed inner-mouth measures to the recognizer.
- **Papers read in full:** [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9); [[8]](#ref-8) at Table 2 and Sec. 5; [[10]](#ref-10) at Table 1.
- **Known-item recall:** 1.0 (3 of 3 earlier matched comparisons found).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wojdeł, J. C., Rothkrantz, L. J. M. “Using Aerial and Geometric Features in Automatic Lip-reading.” *Eurospeech 2001 - Scandinavia, 7th European Conference on Speech Communication and Technology*, 2001. doi:[10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581). Target; Eurospeech 2001, Aalborg, 3-7 September 2001. [wiki: isca-wojdel01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wojdel01_eurospeech/article.md)
2. <a id="ref-2"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Labeling Audio-Visual Speech Corpora and Training an ANN/HMM Audio-Visual Speech Recognition System.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-739](https://doi.org/10.21437/ICSLP.2000-739). Prior; one English speaker, connected numbers, blue-inked lips, video-only word error rate. [wiki: isca-heckmann00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann00_icslp/article.md)
3. <a id="ref-3"></a>Dupont, S., Luettin, J. “Using the Multi-Stream Approach for Continuous Audio-Visual Speech Recognition: Experiments on the M2VTS Database.” *5th International Conference on Spoken Language Processing (ICSLP 98)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; M2VTS French digit strings, 37 speakers, five jack-knife cuts. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
4. <a id="ref-4"></a>Baldwin, J. F., Martin, T. P., Saeed, M. “Automatic Computer Lip-Reading using Fuzzy Set Theory.” *Auditory-Visual Speech Processing (AVSP'99)*, 1999. <https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html> Prior; tongue and teeth heights from colour-classified pixels. [wiki: isca-baldwin99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-baldwin99_avsp/article.md)
5. <a id="ref-5"></a>Czap, L. “Lip Representation by Image Ellipse.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). Prior; inner-lip ellipse axes plus an oral-cavity intensity factor. [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
6. <a id="ref-6"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading Using Shape and Intensity Information.” *4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; the target's reference 6; Tulips1 shape, intensity and combined arms. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
7. <a id="ref-7"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Auditory-Visual Speech Processing (AVSP'99)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Prior; Tulips1 leave-one-speaker-out, shape-only and shape-plus-intensity arms. [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md) [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md)
8. <a id="ref-8"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Auditory-Visual Speech Processing (AVSP'98)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; AVletters, ASM shape against AAM shape and grey level. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
9. <a id="ref-9"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Later; GRID, 15 speakers, speaker-independent, shape against shape and appearance. [later] [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
10. <a id="ref-10"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; LRW top-1 93.2%, features learned from mouth pixels. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
11. <a id="ref-11"></a>Wojdeł, J. C., Rothkrantz, L. J. M. “Obtaining Person-Independent Feature Space for Lip Reading.” *Auditory-Visual Speech Processing (AVSP 2001), Aalborg*, 2001. <https://www.isca-archive.org/avsp_2001/wojdel01_avsp.html> Concurrent; same authors. [concurrent]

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/aam-shape-versus-appearance-features.csv`](../../components/M06/aam-shape-versus-appearance-features.csv): M06 topic "aam-shape-versus-appearance-features", every candidate paper with its decision (7345 slot-filled, 193 pattern match, usual design in 2, 5 read in full)


## More reviews in Lip & face video

- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [Audio-Visual Continuous Speech Recognition Using a Coupled Hidden Markov Model](../audio-visual-continuous-speech-recognition-using-a-coupled-hidden-markov-model/) (2002). First on its XM2VTS digit split (24.6% error at 0 dB); a 2007 system reached about 5% on the same split and noise. Coupled audio-visual HMMs predate it and are never tested against simpler fusion.
- [DCT-based video features for audio-visual speech recognition](../dct-based-video-features-for-audio-visual-speech-recognition/) (2002). First video-only result on its one-speaker number corpus (28% WER); its finding that DCT beats geometric lip features rests on two different speakers and corpora.
- [Medium vocabulary continuous audio-visual speech recognition](../medium-vocabulary-continuous-audio-visual-speech-recognition/) (2002). No shared measure: the only result on its Dutch corpus. Video helps in noise, but clean accuracy falls (82.09% vs 83.82% audio-only) and noise weights are set manually from the known noise level.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
