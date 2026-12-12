# A Multiple Deformable Template Approach for Visual Speech Recognition

D. Chandramohan, P. L. Silsbee. Proc. ICSLP 96 (Philadelphia), 1996. [doi:10.21437/ICSLP.1996-13](https://doi.org/10.21437/ICSLP.1996-13)

## Verdict

At publication the headline, 33% visual-only identification of 22 consonants in /a/-C-/a/ syllables with six templates against 16% with one (Table 1; chance about 5%<!--calc-->), had no earlier result on the same data to stand against, and no later study reports on it (Appendix), so it neither set nor trailed a mark [[1]](#ref-1); the nearest later lip-model system reached 87.5% visual-only word accuracy on one talker's 40 words, a different task [[2]](#ref-2). The one changed component, choosing and initialising one of several lip templates per frame by pixel matching to archetype images, is standard: 3 of 10 earlier decoders already fitted deformable lip templates (Appendix), and the step that sets this paper apart, more than one default shape, is backed by example figures and a test on 88 tokens<!--calc-->. The idea was taken up: the later multi-state lip model of Vogt defines itself against this paper [[2]](#ref-2), while the route the field followed, one shape model learned from training contours, appeared at the same conference [[3]](#ref-3). The weakest point is the baseline: the recognizer sees only oral-cavity height and width (Sec. 4), quantities a thresholding front end already measured [[4]](#ref-4), and neither thresholding nor the pixel matcher the system runs first (Sec. 3.1) is scored as a rival. The doubling shows a better height-and-width estimate, not a better route to lip reading than pixels or simple geometry.

## Against the field, component by component

### M06 Processing: template choice and initialisation for lip-contour features

**Usual approach:** The common front end before this paper passed pixels or pixel transforms to the recognizer, in 5 of 10 earlier decoders (Appendix), for example 24x16 gray-level mouth images [[5]](#ref-5); 3 of 10 fitted a deformable lip template to image edges, and one measured lip width and height by thresholding [[4]](#ref-4) (Appendix). The paper departs by keeping several templates of one topology that differ in default shape and active springs (Sec. 1), and by picking one per frame, with its starting position, through hierarchical pixel matching against archetype images taken from the training set (Sec. 3.2).

**State of the art:** No later study reports results on these consonant data (Appendix). For the step itself, choosing a lip-model state per frame, the best later figure (1997) is 97.48% correct six-state classification on one talker's 40 words, feeding an 87.5% visual-only word recognizer [[2]](#ref-2) [later]; the paper reports no accuracy for its own archetype choice (Sec. 3.2).

The problem the paper names is real: a template tuned for open mouths fits nearly closed ones badly (Sec. 4, Figs. 2-3). Its answer, several hand-set default shapes chosen by a coarse classifier, was a reasonable step, and Vogt's six-state model a year later kept the structure while letting states add parts such as inner edges, contrasting it with this paper's fixed inner-lip shape [[2]](#ref-2) [later]. The concurrent alternative removed hand-set defaults altogether: an active shape model learns shape variation from training contours, so that "heuristic assumptions about legal shape deformation are avoided" [[3]](#ref-3) [concurrent], and with intensity profiles it reached 90.6% on speaker-independent digits. The paper names the earlier template decoders only in a citation list and does not state how many templates or which initialisation they used (Sec. 2), so its contrast with "single-model approaches" (Abstract) is asserted, not measured. Verdict: standard: a plausible refinement of template fitting, whose recognition evidence is one comparison with an unspecified single-template arm.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced /a/-C-/a/ syllables | Voiced read speech | – | standard |
| M02 Training-only supervision | Consonant labels | Transcribed labels | – | standard |
| M03 Training and adaptation | Six tokens per consonant for training; archetype images from training frames | Training on the test talkers | – | standard |
| M04 Use-time action | Offline isolated-syllable recognition | Offline recognition | – | standard |
| M05 Sensors | Grayscale mouth video, 80 x 80 pixels, 30 frames/s | Frontal camera | – | standard |
| M06 Processing and decoding | One of several deformable lip templates chosen and initialised per frame by archetype pixel matching; height and width as features | Deformable lip templates in 3 of 10 earlier decoders; pixels or pixel transforms to the recognizer (5) | – | standard |
| M07 Lexicon and LM | Closed 22-consonant set | Closed vocabulary | – | standard |
| M08 Output | One of 22 consonants | Phone or word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted syllables | Prompted text | – | standard |
| M12 Evaluation | Four test tokens per consonant; one against six templates | One accuracy per system on a fixed split | – | not reported |
| M13 Device and cost | Offline; speed-up claimed without run times | Not reported | – | standard |

## Where the claims outrun the evidence

- **"Consistently provides better solutions" (Abstract).** The support is example images (Figs. 2-3) and Table 1. The authors say themselves that they "primarily focused on validating the templates by visual inspection" and ran "a few recognition experiments" (Sec. 4); no fit error against hand-marked contours is given.
- **"Significant improvement" (Sec. 4).** No test is reported. From the table, the two arms score about 14 and 29 of 88 test tokens<!--calc-->, and an unpaired two-proportion test gives p near 0.009<!--calc-->, so the gain itself is unlikely to be chance if the tokens are independent; what is missing is the talker count, the classifier, and which six templates were used (Sec. 4, Table 1).
- **Credit to the templates.** Only height and width reach the recognizer (Sec. 4). A thresholded height and width [[4]](#ref-4), or the archetype class that the matcher already outputs per frame (Sec. 3.2), would show whether template fitting adds anything; neither arm is run.
- **"Significantly less time" (Sec. 5).** No run time is given for either method.

## What the field needs next

- **M06:** on one split, multiple templates against a single template, an active shape model and thresholded height and width, with fit error against hand-marked lip contours.
- **M06:** accuracy of the archetype choice per frame, and recognition with the archetype class alone as the feature.
- **M12:** talker-independent testing with more than four test tokens per consonant.

## Questions for the authors

- How many talkers produced the 22 consonants, and which classifier produced Table 1?
- Which six archetypes and templates form the six-template set, and which template is the single-template arm?
- How often does the archetype match pick the template a human would assign?

## Appendix: literature search

**M06, lip-contour-template-selection-and-initialisation.** Inclusion rule: visual and audio-visual speech decoders from the collection records whose title or component text names lip, lipreading, speechreading, visual or audio-visual speech, mouth or bimodal, plus every decoder the target cites; merged by real title; perception, memory, clinical and production studies without a decoder excluded; target excluded. Dated against 1996-10: prior before 1996-04, [concurrent] 1996-04 to 1997-04, [later] after; the six chapters of the 1996 NATO ASI volume the target cites carry a year only and are date unresolved. Labels: features from (a) pixels or pixel transforms, (b) thresholded geometry, (c) markers, (d) a deformable template fitted to edges; template decoders labelled by number of templates and initialisation.

- Counts: 7,345 unique studies slot-filled for this component; 23 unique studies whose main text names a deformable or multiple lip template or a multi-state lip model (keyword matches, whole collection, all years).
- Population: 10 prior decoders (2 in the collection, 2 from the topic table lip-image-input-reduction-pre-1995, 6 cited by the target with no source text), 3 [concurrent], 6 [later] from 1997; 34 records excluded as non-decoders.
- Design labels (confirmed, unique studies): (a) 5 of 10; (b) 1 of 10; (d) 3 of 10 (Hennecke et al. 1994, Rao and Mersereau 1994, Silsbee 1994, labelled from the target's Sec. 2); Stork et al. 1992 is listed by the target with pixel-input networks and described elsewhere as using lip markers. Several templates chosen per frame: 0 of 10 by the descriptions available; [later]: 1 (Vogt 1997, six states).
- Same group: Silsbee 1993 (pixel matching) and Silsbee 1994 (deformable template) are counted as priors.
- Read at the deciding passages: [[4]](#ref-4), [[5]](#ref-5) (prior); [[3]](#ref-3) ([concurrent]); [[2]](#ref-2) ([later], state of the art for the selection step).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-multiple-deformable-template-approach-for-visual-speech-recognition.bib](a-multiple-deformable-template-approach-for-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Chandramohan, D., Silsbee, P. L. “A Multiple Deformable Template Approach for Visual Speech Recognition.” *Proc. 4th International Conference on Spoken Language Processing (ICSLP 96)*, 1996. doi:[10.21437/ICSLP.1996-13](https://doi.org/10.21437/ICSLP.1996-13). Target. [wiki: isca-chandramohan96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chandramohan96_icslp/article.md)
2. <a id="ref-2"></a>Vogt, M. “Interpreted Multi-State Lip Models for Audio-Visual Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/vogt97_avsp.html> Later; six-state lip model with neural state selection; cites the target. [later] [wiki: isca-vogt97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vogt97_avsp/article.md)
3. <a id="ref-3"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading Using Shape and Intensity Information.” *Proc. ICSLP 1996*, 1996. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Concurrent; active shape model learned from training contours. [concurrent] [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
4. <a id="ref-4"></a>Watanabe, T., Kohda, M. “Lip-reading of Japanese Vowels Using Neural Networks.” *Proc. 1st International Conference on Spoken Language Processing (ICSLP 90)*, 1990. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). Prior; lip width and height by thresholding. [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; gray-level pixel front end. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
