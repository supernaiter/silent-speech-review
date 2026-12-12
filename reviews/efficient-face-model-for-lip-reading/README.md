# Efficient Face Model for Lip Reading

Takeshi Saitoh. AVSP 2013, Annecy, France, 2013. [isca-archive.org/avsp_2013/saitoh13_avsp.html](https://www.isca-archive.org/avsp_2013/saitoh13_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Digits spoken aloud (CUAVE normal task) | Voiced speech of a recorded corpus |  | ● Standard |
| M02 Teacher signal | Prompted digit labels; word boundaries set by eye | Word labels from the prompt |  | ● Standard |
| M03 Train / calibrate | Per-speaker DP templates and HMMs; AAMs from hand-labelled frames | Per-speaker or multi-speaker templates and HMMs |  | ● Standard |
| M04 Use-time act | Ten isolated English digits, 30 speakers, still pose | Small closed vocabulary of isolated words or digits |  | ● Standard |
| M05 Sensing | CUAVE video; 20 AAM face models mixing lips, nose, outline, eyes, eyebrows | Visual features from the mouth or lip region only | 71 of 71 | ● Standard |
| M06 Decoding | AAM combined parameters; DP matching and HMMs (HTK) | Hand-crafted shape or appearance features with HMM or templates |  | ● Standard |
| M07 Runtime aids | None (closed-set digit classification) | None for isolated-digit lip reading |  | – Not applicable |
| M08 Output | One of ten digits | Word class |  | ● Standard |
| M09 Confirmation | None (offline study) | None |  | – Not applicable |
| M10 Correction | None (offline study) | None |  | – Not applicable |
| M11 Eval reference | Prompted digit as reference | Prompted word or transcript |  | ● Standard |
| M12 Evaluation | Speaker-dependent, one of five repetitions held out, 30 speakers; HMM states (3-30) picked on test | Speaker-dependent or independent split, best setting reported |  | ● Standard |
| M13 Hardware & limits | Offline; no processing time reported | Offline; timing rarely reported |  | ✕ Not reported |

</details>

## Verdict

At publication the headline was level with the best, not ahead: 82.4% speaker-dependent digit accuracy on 30 CUAVE speakers [[1]](#ref-1) sits beside the 83% a visemic AAM had reached on the same task under a harder split, speaker-independent rotation over all 36 speakers [[2]](#ref-2); today a [later] speaker-dependent protocol gives 81.03%, level [[3]](#ref-3), and unseen-speaker accuracy with audio-aided features is 96.22% [[4]](#ref-4) [later]. The one changed component, the facial region behind the features (M05), is standard: Cox et al. had run full-face and mouth-only AAMs through one recogniser and found the mouth better [[5]](#ref-5), and 3 of 82 earlier decoders compare region coverage (Appendix). The new part-by-part grid of 20 models confirms Cox et al. on the whole face and adds that eyes and eyebrows hurt, which a [later] learned-feature ablation agrees with: masking the eyes moves LRS3 error only from 42.5% to 42.7%, while the neck and sides carry most of the face's gain [[6]](#ref-6). Its claim that the nose helps is the weak part: nose alone adds nothing under HMMs, the gain appears only in combinations chosen with a state count picked on the test folds (§4.2), and the paper's DP-matching bars rank the lips-only model first (Fig. 3).

## Against the field, component by component

### M05 Sensors: which face parts feed the visual features

**Usual approach:** 71 of 82 earlier lip-reading decoders take features from the mouth or lip region only; 5 add face parts such as nose and chin distances [[7]](#ref-7) or the author's lips-plus-nostrils model [[8]](#ref-8); 3 use the whole face, among them JSALT 2000 "with limited success" [[9]](#ref-9); 3 compare region coverage (Appendix). The paper switches five face parts on and off across 20 AAM models, recogniser fixed (§4.3-4.4).

**State of the art:** Zhang et al. (2022) find entire-face input better than lip input on LRS3, 34.6% against 40.3% visual-only WER (433 h labelled, same pretraining targets), but masking the eye region changes WER only from 42.5% to 42.7% (30 h), and the authors find the neck and two sides of the face contribute most besides the lips [[6]](#ref-6) [later]. On the paper's own task the [later] matched figure, 81.03% [[3]](#ref-3), is level with its 82.4%.

The claim that "there is no paper which analyzed this answer quantitatively" (§1) passes over the paper's own reference 2: Cox et al. tested complete-face and mouth-only AAMs and printed only the mouth results, always better [[5]](#ref-5). The target supplies the numbers Cox et al. omitted: 69.8% with HMMs for the 90-point whole face (§4.3) against about 76% for lips only (Fig. 3).

Earlier evidence splits the positive half: in a patch-wise analysis of the mouth region, Lucey et al. found the nose patch least informative and the lips-and-jaw patches most useful [[10]](#ref-10), against the nose and for the outline. The author's explanation, the nose as "the reference part of a lips position" (§4.4), points to shape normalisation, which the grid does not separate from speech information.

Verdict: standard. The grid is finer than the 3 earlier region comparisons (Appendix) and isolating eyes and eyebrows is new, but the comparison dates from 2008, the whole-face result repeats Cox et al., and the nose result holds under one of two recognisers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Digits spoken aloud (CUAVE normal task) | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Prompted digit labels; word boundaries set by eye | Word labels from the prompt | – | standard |
| M03 Training and adaptation | Per-speaker DP templates and HMMs; AAMs from hand-labelled frames | Per-speaker or multi-speaker templates and HMMs | – | standard |
| M04 Use-time action | Ten isolated English digits, 30 speakers, still pose | Small closed vocabulary of isolated words or digits | – | standard |
| M05 Sensors | CUAVE video; 20 AAM face models mixing lips, nose, outline, eyes, eyebrows | Visual features from the mouth or lip region only (71) | – | standard |
| M06 Processing and decoding | AAM combined parameters; DP matching and HMMs (HTK) | Hand-crafted shape or appearance features with HMM or templates | – | standard |
| M07 Lexicon and LM | None (closed-set digit classification) | None for isolated-digit lip reading | – | not applicable |
| M08 Output | One of ten digits | Word class | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | Prompted digit as reference | Prompted word or transcript | – | standard |
| M12 Evaluation | Speaker-dependent, one of five repetitions held out, 30 speakers; HMM states (3-30) picked on test | Speaker-dependent or independent split, best setting reported | CUAVE speaker-dependent digits, five-fold, 33 speakers: 81.03% (2015) [[3]](#ref-3) | standard |
| M13 Device and cost | Offline; no processing time reported | Offline; timing rarely reported | – | not reported |

## Where the claims outrun the evidence

- **The ranking is chosen on the test folds.** Per model the HMM state count ran from 3 to 30 and the best test result was kept (§4.2), 28 settings<!--calc-->; M10 and M18 differ by under 1%, as the author notes, with an across-speaker standard deviation of 14.9% (§4.4). The claim that lips, nose and outline give "the highest recognition rate" (§5) needs a model order fixed in advance.
- **The two recognisers disagree.** With DP matching the lips-only M2 has the highest of the 20 DP bars, about 81%, against about 77% for M10 (Fig. 3); under HMMs neither nose (M5, about 76%, equal to M2) nor outline (M6, about 65%) helps alone, and only combinations reach 81-82% (Fig. 3); the reversal is not discussed (§4.3-4.4).
- **One corpus carries a general claim.** Lips plus eyebrows fall to about 50% with DP and 56% with HMMs (Fig. 3) and the Abstract generalises to lip reading, from AAM features on speaker-dependent CUAVE only (§4).
- **"Efficient" is not measured.** No processing time is reported, every sequence starts from a hand-set lip position (§3.2), and words are segmented by eye (§4.2).

## What the field needs next

- M05: rerun the grid on speaker-independent folds with model order fixed on held-out data, with spread for all 20 models.
- M05: use nose and outline points only to normalise the lip shape, and compare with feeding them as features.
- M05: test on CUAVE with learned features whether the whole-face gain comes from jaw and outline rather than the nose, as Zhang et al. found on LRS3 [[6]](#ref-6).

## Questions for the authors

- Which HMM state count did each model use, and how do the 20 models rank with one count fixed in advance?
- Why were six of the 36 speakers excluded (§4.1)?
- Did the hand-labelled AAM training images include frames of the test repetitions?
- What are the rates and per-speaker spreads behind Fig. 3?

## Appendix: literature search

Population: the filtered lip-reading decoder population of the topic table (camera input; lip reading, VSR or AVSR decoders; non-decoders such as perception, synthesis, tracking, enhancement and corpus papers removed; versions merged by real title), plus one whole-face decoder classified in the same table and every decoder the target cites that is in the collection. Dating against 2013-08: prior before 2013-02, [concurrent] 2013-02 to 2014-02, [later] after. Result: 82 prior (all with source text), 3 [concurrent]; every other candidate of the table excluded as later or outside the decoder population.

**M05, visual-speech-roi-selection**. Inclusion rule: the population above, each prior labelled by the facial region its own visual features come from (mouth or lip only; lips plus other face parts such as nose, chin, jaw or outline; whole face) and by whether it compares region coverage at a fixed recogniser; face parts used only to locate or crop the mouth, or named in related work, count as mouth only. Counts (unique studies, all years): 7329 slot-filled for M05; 1108 keyword matches on a camera lip-reading record. Keyword screen (main text) for nose, nostril, jaw, chin, eyebrow, cheek, lower face, whole or full face, face outline and face model: 35 of the 85 prior and [concurrent] decoders match; every match read at the matching passage. Design labels, prior (82): mouth or lip only 71; lips plus other face parts 5 [[7]](#ref-7), [[8]](#ref-8); whole face 3 [[9]](#ref-9); region coverage compared 3 (full face against mouth AAM [[5]](#ref-5); patches of the mouth region [[10]](#ref-10); lip parameters with and without a jaw distance). Studies described only through the target's own Table 1 are labelled from it (two: the author's 2010 model and the 73-point face model of Hilder et al.). The 3 comparisons vary whole regions, not single face parts outside the mouth. [Concurrent] (3): mouth region 2; lower-face region with jaw and cheeks 1. Usual design: features from the mouth or lip region only, 71 of 82 (confirmed). Read: [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10), [[7]](#ref-7), [[2]](#ref-2); state of the art [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0 (4 of 4 decoders the target cites that are in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Saitoh, T. “Efficient Face Model for Lip Reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2013)*, 2013. <https://www.isca-archive.org/avsp_2013/saitoh13_avsp.html> Target; AVSP 2013, Annecy, France. [wiki: isca-saitoh13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh13_avsp/article.md)
2. <a id="ref-2"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; CUAVE visual-only digits, 30 training and 6 test speakers, visemic AAM 83% word accuracy. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
3. <a id="ref-3"></a>Kumaravel, S. S. “Visual Speech Recognition using Histogram of Oriented Displacements.” *MS thesis, Clemson University*, 2015. <https://tigerprints.clemson.edu/all_theses/2112/> Later; CUAVE speaker-dependent digits, five-fold within speaker, 33 speakers. [later] [wiki: oa-W650851844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W650851844/article.md)
4. <a id="ref-4"></a>Yang, X., Ramesh, P., Chitta, R., Madhvanath, S., Bernal, E. A., Luo, J. “Deep Multimodal Representation Learning from Temporal Data.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. arXiv:[1704.03152](https://arxiv.org/abs/1704.03152). Later; CUAVE video at test with audio in feature learning, even/odd speaker split. [later] [wiki: arxiv-1704.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.03152/article.md)
5. <a id="ref-5"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; target ref. 2; complete-face and mouth-only AAMs tested on the same recogniser. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
6. <a id="ref-6"></a>Zhang, J., Wan, G., Pan, J. “Is Lip Region-of-Interest Sufficient for Lipreading?.” *arXiv preprint*, 2022. arXiv:[2205.14295](https://arxiv.org/abs/2205.14295). Later; entire-face against lip input on LRS3; face-region masking ablation. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/is-lip-region-of-interest-sufficient-for-lipreading) [wiki: arxiv-2205.14295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.14295/article.md)
7. <a id="ref-7"></a>Sánchez Martínez, M. J., de la Cruz Gutiérrez, J. P. “AudioVisual Speech Recognition Using Motion Based Lipreading.” *Interspeech 2004 (ICSLP)*, 2004. <https://www.isca-archive.org/interspeech_2004/martinez04_interspeech.html> Prior; nose-to-lip, lip-to-chin and nose-to-chin distances as visual features. [wiki: isca-martinez04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-martinez04_interspeech/article.md)
8. <a id="ref-8"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Prior; same author; target ref. 10; lip model with nostril points (38 points). [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
9. <a id="ref-9"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-visual speech recognition (JSALT 2000 summer workshop final report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; whole-face AAM features (68 landmarks); lip-only and lower-face models not evaluated for recognition. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
10. <a id="ref-10"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-Based Analysis of Visual Speech from Multiple Views.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 69-73. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Prior; patch-wise analysis of the mouth region; nose patch least informative. [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)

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
- [`components/M05/visual-speech-roi-selection.csv`](../../components/M05/visual-speech-roi-selection.csv): M05 topic "visual-speech-roi-selection", every candidate paper with its decision (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)


## More reviews in Lip & face video

- [Articulatory Synthesis of French Connected Speech from EMA Data](../articulatory-synthesis-of-french-connected-speech-from-ema-data/) (2013). No shared measure at publication: listeners rated its physics-based resynthesis of 10 French sentences 2.58 of 5 for intelligibility, with no baseline and timing taken from transcripts and audio.
- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/) (2014). Level with the best live result: 96.67-100% on 60 trained silent phrases vs 95-100% from ultrasound in 2011; first with an articulograph, but no trial count and speaker-confounded feature claims.
- [Resolution limits on visual speech recognition](../resolution-limits-on-visual-speech-recognition/) (2014). Resolution sweep is standard: block sizes compared before, resilience replicated, but tracking stays at full resolution and Table 4 barely backs the 4-pixel threshold for T2.
- [Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions](../robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions/) (2014). No shared benchmark: only this group used its XM2VTS isolated-digit test. The stream weighting repeats the authors' 2007 method, and its 'significant' edge over another dynamic method is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
