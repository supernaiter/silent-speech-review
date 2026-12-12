# Using Aerial and Geometric Features in Automatic Lip-reading

Jacek C. Wojdeł, Leon J. M. Rothkrantz. Eurospeech 2001 - Scandinavia, Aalborg, September 2001. [doi:10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581)

## Verdict

The paper has no shared measure: its best figure, 81.1% word accuracy on 90 test digits from one Dutch speaker with ten digits per set imposed (60.0% without, Table 1) [[1]](#ref-1), comes from a corpus no other study uses; the nearest earlier visual-only connected-number result, 35.1% word error for one English speaker with blue-inked lips [[2]](#ref-2), differs in language, vocabulary and lip marking. The one changed component, teeth and dark-cavity areas added to lip geometry (M06), is standard: two earlier lip readers fed teeth, tongue or cavity-brightness measures to their recognizers [[3]](#ref-3), [[4]](#ref-4), and all three earlier matched tests found that adding appearance information to lip shape helps (Appendix) [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7). The with-and-without test, which neither earlier inner-mouth study ran (Appendix), rests on one random split of one speaker, and the lip filter was recalibrated for lighting while the aerial filters stayed fixed (Sec. 4.1), so information from teeth and cavity is not separated from compensation for unstable lip measurements. The "10-15%" summary (Sec. 5) fits percent correct but understates the accuracy gains of 16.7 and 23.3 points<!--calc-->.

## Against the field, component by component

### M06 Visual features: teeth and cavity areas added to lip geometry

**Usual approach:** Of 21 classified lip-reading recognizers first public before March 2001, 15 put appearance information into the visual features (pixels, pixel transforms, or intensity inside a lip-shape model), 4 use lip geometry alone, and 2 add explicit inner-mouth measures to lip geometry (Appendix) [[3]](#ref-3), [[4]](#ref-4). The paper joins the last group: lip distance and thickness at 18 angles plus the area and centroid of a bright-teeth and a dark-cavity image (Sec. 2-4.1).

**State of the art:** In the largest later matched comparison (2009), on GRID with 15 speakers tested speaker-independently, lip shape alone reaches 0.42 word accuracy against 0.65 with shape and appearance combined [[8]](#ref-8) [later], the same direction at larger scale; no later study uses the paper's corpus.

That the inner mouth carries speech information was established before. Luettin et al. scored 81.25% with shape against 90.62% with shape and intensity on Tulips1, 12 speakers tested one at a time, and linked the grey-level gain to the "visibility of teeth and tongue" (Table 1, Sec. 8) [[5]](#ref-5); Movellan and Mineiro repeated the gain on the same split, 85.4% against 91.7% [[6]](#ref-6). Czap added an oral-cavity brightness factor for teeth and tongue to inner-lip ellipse axes, 81% on nine vowels from one speaker [[4]](#ref-4); Baldwin et al. added tongue and teeth heights from colour-classified pixels [[3]](#ref-3). The paper's separate bright and dark thresholds refine Czap's single factor, and its plus 11.1 points correct in both decoding modes<!--calc--> points the same way as the earlier matched tests while adding one speaker and one split; hence standard. Its most useful finding, reported rather than measured, is that the aerial thresholds stayed unchanged across sessions while the colour lip filter did not (Sec. 4.1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten-digit sets read aloud, one Dutch speaker | Voiced speech of a small recorded corpus | – | standard |
| M02 Training-only supervision | Set transcripts; no segmentation | Word or phone labels from the prompt | – | standard |
| M03 Training and adaptation | Flat-start HTK digit HMMs, one Gaussian per state | Whole-word or phone HMMs | – | standard |
| M04 Use-time action | Same voiced digit sets | Voiced speech | – | standard |
| M05 Sensors | One PAL camera, lower face, 25 frames/s | One frontal camera, 25-30 frames/s | – | standard |
| M06 Processing and decoding | Lip distance and thickness at 18 angles plus teeth and cavity areas and centroids | Of 21 earlier recognizers, those with appearance information, alone or with lip shape (15) | – | standard |
| M07 Lexicon and LM | Digit grammar; ten digits per set imposed in one test | Digit loop or small grammar | – | standard |
| M08 Output | Digit word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline test) | None | – | not applicable |
| M10 Correction | None (offline test) | None | – | not applicable |
| M11 Reference construction | Prompted digit strings | Prompt text as reference | – | standard |
| M12 Evaluation | HTK correct and accuracy, 90 test words, one split | One split, one score per system | – | standard |
| M13 Device and cost | Workstation; near-real-time claimed, not timed | Offline workstation processing | – | not reported |

## Where the claims outrun the evidence

- **Size of the gain.** With the ten-digit constraint, errors fall from 32 to 17 of 90 words<!--calc-->; percent correct moves by 10 words (Table 1)<!--calc-->. One random split (Sec. 4.1), no repeat and no test: the direction agrees with three earlier matched comparisons, the size is not established.
- **Baseline stability.** The lip filter was recalibrated for illumination changes, the aerial filters were not (Sec. 4.1); the geometric-only arm carries noise the combined arm can offset, and the paper does not say whether recalibrated sets are in the test set.
- **Headline condition.** 81.1% needs the known digit count (Sec. 4.2); without it, 28 insertions with combined features and 39 with geometry alone give 60.0% and 36.7% (Table 1). The authors themselves blame a poorly trained silence model (Sec. 4.2).
- **Generality and speed.** The authors concede person independence "has to be proven as such yet" (Sec. 5); "almost real-time operation" (Sec. 5) has no timing.

## What the field needs next

- **M06:** teeth and cavity areas against intensity sampled inside the lip model [[5]](#ref-5) on the same data, to show whether explicit inner-mouth areas add anything beyond general appearance.
- **M12:** several speakers, held-out-speaker testing and repeated splits, so a 10-word difference can be set against its spread.
- **M05:** a controlled lighting sweep of the colour lip filter against the brightness thresholds.

## Questions for the authors

- What were the teeth and cavity thresholds, and were they set on data that included the test sets?
- Did any recalibrated sequence fall in the test set?
- How did the results vary over other random splits of the 30 sets?
- Which digits gained from the aerial features?

## Appendix: literature search

- **Topic:** M06 aam-shape-versus-appearance-features (topic table extended for this review; earlier entries unchanged).
- **Inclusion rule:** machine lip-reading recognizers (visual-only or audio-visual) that report a recognition result from lip or face video, first public before 2001-03, taken from every collection record first public up to 2002 (or with no year) whose study record names optical-camera input or whose title names lips, the mouth, lip reading, speechreading, visemes or visual or audio-visual speech, plus every work the target cites; versions merged by real title. Each recognizer is labelled from its own method section by the visual features that enter the recognizer: lip geometry or contour only; appearance information (pixels, pixel transforms, or intensity inside a shape model), alone or with shape; or lip geometry plus explicit teeth, tongue or cavity-brightness measures. A matched comparison trains the same recognizer on the same data and split with a shape-only arm and with an arm adding appearance-derived information. Excluded: perception, synthesis, animation, enhancement, speaker identification, tracking or feature extraction without a recognition result, and corpus papers.
- **Dating:** target first public 2001-09; prior before 2001-03; [concurrent] 2001-03 to 2002-03; [later] after.
- **Counts:** 7345 studies with this component recorded (slot-filled, unique studies); 193 unique studies with keyword matches (pattern match tier) for shape-model or shape-only terms in the topic table (all periods); 786 candidates decided for this review: 25 prior recognizers included (21 classified, 4 without source text or with no feature description, one of them cited by the target from outside the collection), 10 [concurrent] recognizers, 746 excluded, 4 merged versions.
- **Design counts (21 classified prior recognizers, confirmed labels, unique studies):** appearance information 15; lip geometry or contour only 4; lip geometry plus explicit inner-mouth measures 2 [[3]](#ref-3), [[4]](#ref-4); matched shape-versus-appearance comparisons 3, all favouring the appearance-bearing arm [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6); matched with-and-without tests of inner-mouth measures 0.
- **Keyword step:** teeth, tongue visibility, oral or mouth cavity and inner-mouth terms over the main text of all 90 collection texts first public up to 2001: 25 files matched; each matching prior recognizer was read at the matching passage, and only the two studies above feed inner-mouth measures to the recognizer.
- **Papers read in full:** [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2), [[8]](#ref-8); [[7]](#ref-7) at Table 2 and Sec. 5.
- **Known-item recall:** 1.0 (3 of 3 earlier matched comparisons found).

## References

Numbered by first citation. BibTeX in the same order and keys: [using-aerial-and-geometric-features-in-automatic-lip-reading.bib](using-aerial-and-geometric-features-in-automatic-lip-reading.bib).

1. <a id="ref-1"></a>Wojdeł, J. C., Rothkrantz, L. J. M. “Using Aerial and Geometric Features in Automatic Lip-reading.” *Eurospeech 2001 - Scandinavia, 7th European Conference on Speech Communication and Technology*, 2001. doi:[10.21437/Eurospeech.2001-581](https://doi.org/10.21437/Eurospeech.2001-581). Target; Eurospeech 2001, Aalborg, 3-7 September 2001. [wiki: isca-wojdel01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wojdel01_eurospeech/article.md)
2. <a id="ref-2"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Labeling Audio-Visual Speech Corpora and Training an ANN/HMM Audio-Visual Speech Recognition System.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-739](https://doi.org/10.21437/ICSLP.2000-739). Prior; one English speaker, connected numbers, blue-inked lips, video-only word error rate. [wiki: isca-heckmann00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann00_icslp/article.md)
3. <a id="ref-3"></a>Baldwin, J. F., Martin, T. P., Saeed, M. “Automatic Computer Lip-Reading using Fuzzy Set Theory.” *Auditory-Visual Speech Processing (AVSP'99)*, 1999. <https://www.isca-archive.org/avsp_1999/baldwin99_avsp.html> Prior; tongue and teeth heights from colour-classified pixels. [wiki: isca-baldwin99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-baldwin99_avsp/article.md)
4. <a id="ref-4"></a>Czap, L. “Lip Representation by Image Ellipse.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). Prior; inner-lip ellipse axes plus an oral-cavity intensity factor. [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
5. <a id="ref-5"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading Using Shape and Intensity Information.” *4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; the target's reference 6; Tulips1 shape, intensity and combined arms. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
6. <a id="ref-6"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Auditory-Visual Speech Processing (AVSP'99)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Prior; Tulips1 leave-one-speaker-out, shape-only and shape-plus-intensity arms. [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md) [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md)
7. <a id="ref-7"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Auditory-Visual Speech Processing (AVSP'98)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; AVletters, ASM shape against AAM shape and grey level. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
8. <a id="ref-8"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Later; GRID, 15 speakers, speaker-independent, shape against shape and appearance. [later] [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
