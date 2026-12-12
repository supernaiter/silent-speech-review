# A Multiple Deformable Template Approach for Visual Speech Recognition

D. Chandramohan, P. L. Silsbee. Proc. ICSLP 96 (Philadelphia), 1996. [doi:10.21437/ICSLP.1996-13](https://doi.org/10.21437/ICSLP.1996-13)

## Verdict

At publication the headline, 33% visual-only identification of 22 consonants in /a/-C-/a/ syllables with six templates against 16% with one (Table 1; chance about 5%<!--calc-->), had no earlier result on the same data to stand against, and no later study reports on it (Appendix), so it neither set nor trailed a mark [[1]](#ref-1); the nearest later lip-model system reached 87.5% visual-only word accuracy, the best of several feature sets on one talker's 40 words, a different task [[2]](#ref-2). The one changed component, choosing and initialising one of several per-shape lip templates per frame by pixel matching to archetype images, is ahead by design: none of 15 earlier decoders does this (Appendix), the closest earlier idea being a single mouth template stretched over open and closed mouths with several starts run in parallel [[3]](#ref-3). Vogt's later multi-state lip model compares itself with this paper [[2]](#ref-2). The design's benefit rests on one comparison of 88 test tokens<!--calc--> against an unspecified single-template arm, and the weakest point is the baseline: the recognizer sees only oral-cavity height and width (Sec. 4), quantities that 3 of 15 earlier decoders measured directly, from Petajan's thesis to [[4]](#ref-4) (Appendix), and neither thresholding nor the archetype matcher the system runs first (Sec. 3.2) is scored as a rival.

## Against the field, component by component

### M06 Processing: template choice and initialisation for lip-contour features

**Usual approach:** Before this paper, 7 of 15 earlier decoders passed pixels, pixel transforms or an image codebook to the recognizer, for example 24x16 gray-level mouth images [[5]](#ref-5); 3 of 15 used measured or thresholded geometry [[4]](#ref-4); 3 of 15 fitted one lip contour or template model to the image, such as a closed-form lip model at 85% on two words [[6]](#ref-6) or an improved lip-tracking template [[7]](#ref-7) (Appendix). The paper departs by keeping several templates of one topology that differ in default shape and active springs (Sec. 1), and by picking one per frame, with its starting position, through hierarchical pixel matching against archetype images from the training set (Sec. 3.2).

**State of the art:** No later study reports results on these consonant data (Appendix). For the step itself, choosing a lip-model state per frame, the best later figure (1997) is about 96% six-state classification on one talker's 40 words (best epoch 97.48%, epoch-to-epoch spread up to 5%); that system's 87.5% visual-only word maximum does not use the state output [[2]](#ref-2) [later]. The paper reports no accuracy for its own archetype choice (Sec. 3.2).

The problem the paper names is real: a template tuned for open mouths fits nearly closed ones badly (Sec. 4, Figs. 2-3). Yuille's mouth template handled both cases with one shape whose teeth region vanishes, and his several parallel templates were copies started at different places, kept by lowest energy [[3]](#ref-3); per-shape defaults chosen by a classifier are this paper's step. Vogt also switches lip models with a per-frame classifier, but lets each state add parts such as inner edges, where this paper keeps one topology [[2]](#ref-2) [later]. The concurrent alternative dropped hand-set defaults: an active shape model avoids "heuristic assumptions about legal shape deformation" [[8]](#ref-8) [concurrent], and the paper itself lists Luettin's earlier shape-model chapter among template methods (Sec. 2). Verdict: ahead by design; the thin recognition test is a separate evaluation finding, not a reason to deny it.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced /a/-C-/a/ syllables | Voiced read speech | – | standard |
| M02 Training-only supervision | Consonant labels | Transcribed labels | – | standard |
| M03 Training and adaptation | Six tokens per consonant for training; archetype images from training frames | Training on the test talkers | – | standard |
| M04 Use-time action | Offline isolated-syllable recognition | Offline recognition | – | standard |
| M05 Sensors | Grayscale mouth video, 80 x 80 pixels, 30 frames/s | Frontal camera | – | standard |
| M06 Processing and decoding | One of several deformable lip templates chosen and initialised per frame by archetype pixel matching; height and width as features | Pixels, pixel transforms or image codebook; one fitted lip model in 3 of 15 earlier decoders, several per-shape templates in none (7) | – | ahead |
| M07 Lexicon and LM | Closed 22-consonant set | Closed vocabulary | – | standard |
| M08 Output | One of 22 consonants | Phone or word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted syllables | Prompted text | – | standard |
| M12 Evaluation | Not stated: talker count, classifier, six-template set; four test tokens per consonant | One accuracy per system on a fixed split | – | not reported |
| M13 Device and cost | Offline; speed-up claimed without run times | Not reported | – | standard |

## Where the claims outrun the evidence

- **"Consistently provides better solutions" (Abstract).** The support is example images (Figs. 2-3) and Table 1; the authors say themselves that they "primarily focused on validating the templates by visual inspection" (Sec. 4). No fit error against hand-marked contours is given.
- **"Significant improvement" (Sec. 4).** No test is reported. The arms score about 14 and 29 of the same 88 test tokens<!--calc-->; the paired test this calls for needs per-token results, and an unpaired two-proportion test, which the reported figures do allow, gives p near 0.009<!--calc-->. The talker count, the classifier and the six-template set are not stated (Sec. 4, Table 1).
- **Credit to the templates.** Only height and width reach the recognizer (Sec. 4); thresholded height and width [[4]](#ref-4), or the archetype class the matcher already outputs (Sec. 3.2), would show whether template fitting adds anything. Neither arm is run.
- **"Significantly less time" (Sec. 5).** No run time is given for either method.

## What the field needs next

- **M06:** on one split, multiple templates against a single template, an active shape model and thresholded height and width, with fit error against hand-marked contours and the accuracy of the archetype choice.
- **M12:** talker-independent testing with more than four test tokens per consonant, scored per token so that a paired test is possible.

## Questions for the authors

- How many talkers produced the 22 consonants, and which classifier produced Table 1?
- Which six templates form the six-template set, and which template is the single-template arm?
- How does Table 1 compare with the pixel-based lipreader of the same group [[9]](#ref-9) on the same consonants, if the data are shared?

## Appendix: literature search

**M06, lip-contour-template-selection-and-initialisation.** Inclusion rule: visual and audio-visual speech decoders from the collection records whose title or component text names lip, lipreading, speechreading, visual or audio-visual speech, mouth or bimodal, plus every decoder the target cites and the decoders on its citation trail; merged by real title; perception, memory, clinical and production studies without a decoder excluded; lip-contour trackers with no recognition result listed apart; target excluded. Dated against 1996-10: prior before 1996-04, [concurrent] 1996-04 to 1997-04, [later] after; the six chapters of the 1996 NATO ASI volume the target cites carry a year only and are date unresolved. Labels: features from (a) pixels, pixel transforms or an image codebook, (b) measured or thresholded geometry, (c) markers, (d) a lip contour or template model fitted to the image, (e) optical flow; contour decoders labelled by number of templates and initialisation.

- Counts: 7,345 unique studies slot-filled for this component; 23 unique studies whose main text names a deformable or multiple lip template or a multi-state lip model (keyword matches, whole collection, all years).
- Population: 15 prior decoders (2 in the collection, 13 outside it: 4 cited by the target, 9 from its citation trail and the topic table lip-image-input-reduction-pre-1995), 4 [concurrent] (one of them the same group's 1996 journal paper), 6 [later] from 1997; 2 template trackers with no recognition result (Hennecke et al. 1994; Silsbee 1994, same group); 37 records excluded.
- Design labels (confirmed, unique studies): (a) 7 of 15 (Petajan et al. 1988, Yuhas et al. 1989, Bregler et al. 1993, Silsbee 1993, Bregler et al. 1994 twice, Duchnowski et al. 1994); (b) 3 of 15 (Petajan 1984, Watanabe and Kohda 1990, Goldschen 1993); (d) 3 of 15 (Bregler and Omohundro 1994, Rao and Mersereau 1994, Hennecke et al. 1995), each fitting one model; (e) 1 of 15 (Mase and Pentland 1991); Stork et al. 1992 has conflicting descriptions (pixel-input network, lip markers). Several per-shape templates chosen per frame: 0 of 15; [later]: 1 (Vogt 1997, six states).
- Closest prior idea outside the decoders: Yuille 1991, one mouth template for open and closed mouths and parallel starts kept by lowest energy [[3]](#ref-3).
- Same group: Silsbee 1993 (pixel matching) counted as prior; Silsbee 1994 listed with the trackers.
- Read at the deciding passages: [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3) (prior); [[6]](#ref-6), [[7]](#ref-7) (prior, abstracts); [[8]](#ref-8) ([concurrent]); [[9]](#ref-9) ([concurrent], abstract); [[2]](#ref-2) ([later], state of the art for the selection step).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chandramohan, D., Silsbee, P. L. “A Multiple Deformable Template Approach for Visual Speech Recognition.” *Proc. 4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-13](https://doi.org/10.21437/ICSLP.1996-13). Target. [wiki: isca-chandramohan96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chandramohan96_icslp/article.md)
2. <a id="ref-2"></a>Vogt, M. “Interpreted Multi-State Lip Models for Audio-Visual Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/vogt97_avsp.html> Later; six-state lip model with neural state selection; cites the target. [later] [wiki: isca-vogt97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vogt97_avsp/article.md)
3. <a id="ref-3"></a>Yuille, A. L. “Deformable Templates for Face Recognition.” *Journal of Cognitive Neuroscience*, 1991, 3(1), 59-70. doi:[10.1162/jocn.1991.3.1.59](https://doi.org/10.1162/jocn.1991.3.1.59). Prior; one mouth template for open and closed mouths, parallel starts kept by lowest energy; no speech decoder.
4. <a id="ref-4"></a>Watanabe, T., Kohda, M. “Lip-reading of Japanese Vowels Using Neural Networks.” *Proc. 1st International Conference on Spoken Language Processing (ICSLP 90)*, 1990. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). Prior; lip width and height by thresholding. [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; gray-level pixel front end. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Rao, R., Mersereau, R. M. “Lip Modeling for Visual Speech Recognition.” *Proc. 28th Asilomar Conference on Signals, Systems and Computers*, 1994, 1, 587-590. doi:[10.1109/ACSSC.1994.471520](https://doi.org/10.1109/ACSSC.1994.471520). Prior; the target's ref. [8]; closed-form lip model, 85% on two words.
7. <a id="ref-7"></a>Hennecke, M. E., Prasad, K. V., Stork, D. G. “Automatic Speech Recognition System Using Acoustic and Visual Signals.” *Proc. 29th Asilomar Conference on Signals, Systems and Computers*, 1995, 2, 1214-1218. doi:[10.1109/ACSSC.1995.540892](https://doi.org/10.1109/ACSSC.1995.540892). Prior; complete speechreading system with an improved lip-tracking template.
8. <a id="ref-8"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading Using Shape and Intensity Information.” *Proc. ICSLP 1996*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Concurrent; active shape model learned from training contours. [concurrent] [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
9. <a id="ref-9"></a>Silsbee, P. L., Bovik, A. C. “Computer Lipreading for Improved Accuracy in Automatic Speech Recognition.” *IEEE Transactions on Speech and Audio Processing*, 1996, 4(5), 337-351. doi:[10.1109/89.536928](https://doi.org/10.1109/89.536928). Concurrent, same group; speaker-dependent HMM lipreader, two small phoneme discrimination tasks. [concurrent]
