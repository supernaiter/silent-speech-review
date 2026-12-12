# Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition

Etienne Marcheret, Stephen M. Chu, Vaibhava Goel, Gerasimos Potamianos. Interspeech 2004 (ICSLP), Jeju Island, 2004. [doi:10.21437/Interspeech.2004-680](https://doi.org/10.21437/Interspeech.2004-680)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced connected-digit strings, IBM studio-DIGIT corpus, 50 subjects | Voiced speech of an audio-visual corpus |  | ● Standard |
| M02 Teacher signal | Word transcripts | Word or phone labels |  | ● Standard |
| M03 Train / calibrate | Context-dependent HMMs trained on clean data (159 leaves, 3.2K Gaussians); co-occurrence maps counted on all 5.4K training utterances | HMMs trained on clean data |  | ● Standard |
| M04 Use-time act | Voiced speech, offline; babble added to test audio at 11.5 and 8.5 dB | Voiced speech, offline; audio noise added |  | ● Standard |
| M05 Sensing | Microphone and full-face frontal video; tracked 64x64 mouth region | Microphone and mouth region of interest |  | ● Standard |
| M06 Decoding | Hierarchical labeling on one stream; visual Gaussians chosen by a trained co-occurrence map (45 vs 853 per frame on average) | No selection of visual Gaussians from another stream; no cost reduction described in 32 of 35 earlier recognizers | 32 of 35 | ▲ Ahead (First cross-stream Gaussian selection among audio-visual recognizers; works with the fused AVf master, degrades WER with the audio-only master in noise.) |
| M07 Runtime aids | Connected-digit vocabulary | Closed small vocabulary |  | ● Standard |
| M08 Output | Digit strings | Word sequence |  | ● Standard |
| M09 Confirmation | None (offline) | – |  | – Not applicable |
| M10 Correction | None (offline) | – |  | – Not applicable |
| M11 Eval reference | Corpus transcripts | Corpus prompts |  | ● Standard |
| M12 Evaluation | WER at 19.5, 11.5 and 8.5 dB on 623 test utterances; Gaussians evaluated per frame; one run each | WER per noise level, one run each |  | ● Standard (Threshold-setting data not stated.) |
| M13 Hardware & limits | Decoding time, hardware and real-time factor not given; only Gaussians evaluated per frame | – |  | ✕ Not reported (Speed gains claimed in the abstract are not timed.) |

</details>

## Verdict

At publication this was the first audio-visual recognizer to choose the visual Gaussians it scores from another stream's scores, cutting visual evaluations from 853 to 45 per frame on average (56 at 8.5 dB) while WER at 8.5 dB stayed at 12.06% against 12.12% with independent scoring [[1]](#ref-1); none of the 35 earlier audio-visual recognizers did this (Appendix), and the nearest later cost result, a GPU speed-up factor of up to 32 with every Gaussian scored, uses another measure [[2]](#ref-2). The one changed component, cross-stream Gaussian selection in the decoder, is ahead by design: earlier schemes worked on whole hypotheses (an unadopted N-best scheme [[3]](#ref-3), lattice rescoring as a shortcut [[4]](#ref-4)), while the target lets one stream restrict the other per Gaussian. The result holds only where the master stream contains the visual features: the working master is the fused AVf stream, while with the audio-only master WER at 8.5 dB rises from 14.10% to 16.03%, as the authors report (§5.2). The abstract's "speed gains at decoding" are not timed (Tables 1–2). It shows two-stream accuracy for about 8% more Gaussian evaluations than the single fused stream<!--calc-->.

## Against the field, component by component

### M06 Decoding: visual-stream likelihood computation

**Usual approach:** none of the 35 earlier audio-visual recognizers selects visual Gaussians or states from another stream's scores, and 32 of 35 describe no reduction of visual-stream likelihood cost (Appendix); 1 notes the extra cost without a reduction [[5]](#ref-5), 1 announces an unspecified reduction and mentions, unadopted, scoring one stream's N-best list with the other [[3]](#ref-3), and 1 rescores first-pass lattices (audio-only or HiLDA audio-visual) as a shortcut for HTK's speed demands [[4]](#ref-4).

**State of the art:** no later study reports visual Gaussians evaluated per frame. The nearest later cost result (2010) is GPU decoding of audio-visual coupled HMMs with speed-up factors of up to 32 (WFST) and 25 (token passing) over sequential execution, every Gaussian still scored [[2]](#ref-2); the measures do not rank.

An earlier labial master and acoustic slave HMM modelled asynchrony and chose nothing to score [[6]](#ref-6). The group's 2001 paper replaced the workshop's lattice rescoring with full audio-visual decoding and better results [[7]](#ref-7). Restricting one stream by another per frame and Gaussian earns ahead by design; the authors' claim that no earlier technique used the parallel streams this way (§1) holds for audio-visual recognition (Appendix); audio multi-band systems, which it also covers, lie outside this population.

The gain is smaller than 94.7%. Independent AVf plus VI scoring costs 543 + 853 = 1,396 evaluations per frame on average, the co-occurrence system 543 + 45 = 588, a 58% cut in all evaluations<!--calc-->. The single fused AVf stream costs 543 and reaches 15.98% WER at 8.5 dB, so the selected pair buys a 25% relative WER reduction at near single-stream cost<!--calc-->. The 853 mean is held down by the labeler's absolute cutoff (§5.2, Fig. 3B), so the independent baseline is itself pruned.

With the audio-only master, WER rises from 8.97% to 9.57% at 11.5 dB and from 14.10% to 16.03% at 8.5 dB, a 13.7% relative loss that leaves the AU+VI pair no better than the fused stream alone at 15.98%<!--calc-->; the authors suggest a weaker AU–VI dependence (§5.2). The working master, AVf, projects the concatenated 60-dimensional audio and 41-dimensional visual features (§4), so the map in the successful case partly recovers features its master was built from. Audio-to-video selection thus degrades WER in both noisy conditions, where the visual stream matters, and helps only with clean audio (1.46% against 1.61%).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced connected-digit strings, IBM studio-DIGIT corpus, 50 subjects | Voiced speech of an audio-visual corpus | – | standard |
| M02 Training-only supervision | Word transcripts | Word or phone labels | – | standard |
| M03 Training and adaptation | Context-dependent HMMs trained on clean data (159 leaves, 3.2K Gaussians); co-occurrence maps counted on all 5.4K training utterances | HMMs trained on clean data | – | standard |
| M04 Use-time action | Voiced speech, offline; babble added to test audio at 11.5 and 8.5 dB | Voiced speech, offline; audio noise added | – | standard |
| M05 Sensors | Microphone and full-face frontal video; tracked 64x64 mouth region | Microphone and mouth region of interest | – | standard |
| M06 Processing and decoding | Hierarchical labeling on one stream; visual Gaussians chosen by a trained co-occurrence map (45 vs 853 per frame on average) | No selection of visual Gaussians from another stream; no cost reduction described in 32 of 35 earlier recognizers (32) | – | ahead |
| M07 Lexicon and LM | Connected-digit vocabulary | Closed small vocabulary | – | standard |
| M08 Output | Digit strings | Word sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus prompts | – | standard |
| M12 Evaluation | WER at 19.5, 11.5 and 8.5 dB on 623 test utterances; Gaussians evaluated per frame; one run each | WER per noise level, one run each | – | standard |
| M13 Device and cost | Decoding time, hardware and real-time factor not given; only Gaussians evaluated per frame | – | – | not reported |

## Where the claims outrun the evidence

- No decoding time, real-time factor or CPU share is given (Tables 1–2, Fig. 3). On the authors' own figures, time roughly linear in Gaussians (§1) and Gaussian computation at 50% to 70% of recognition effort (§3), a 58% cut in evaluations would save roughly 29% to 41% of decoding time before the map look-up<!--calc-->.
- The conclusion limits "without any loss in accuracy" to "certain stream pairs" (§6); the abstract's "about 5% of the visual Gaussian components" carries no such limit.
- The threshold t1 is "empirically determined" (§3) and the 663-utterance held-out set is never said to be used (§5.1). If t1 was tuned on the 623 test utterances, the 12.06% against 12.12% match is test-set selection.
- Only stream pairs are tested of the three streams defined (§4), and the AU master's Gaussian counts are absent (Table 2).

## What the field needs next

- M06: compare an audio-only and a fused master at equal Gaussian budgets, to separate cross-modal co-occurrence from co-occurrence through shared features.
- M13: time decoding, map look-up included, against audio-lattice rescoring [[4]](#ref-4).

## Questions for the authors

- On which data were t1 and the number of visual Gaussians stored per master Gaussian chosen?
- What was the decoding time, and what share went to labeling and map look-up?
- How many Gaussians did the AU master evaluate, and how many visual Gaussians did it select?

## Appendix: literature search

M06, av-recognizer-visual-stream-likelihood-cost. Inclusion rule: audio-visual speech recognizers (acoustic speech plus lip or face video combined for recognition, with an error-rate or accuracy result), first public before 2005-05, each labelled from its main text for how the decoder handles the cost of scoring the visual stream: (a) Gaussians or states of one stream chosen from another stream's scores; (b) audio-generated lattices or N-best lists constraining the audio-visual search for cost; (c) decoder cost noted with no reduction method shown; (d) none. Prior before 2004-04; [concurrent] 2004-04 to 2005-04. Boundary: perception, synthesis, coding, enhancement, separation, speaker identification, localization, corpus-only and visual-only studies excluded; N-best late integration chosen as a fusion design counts as (d); real-time face or lip tracking is not decoder cost; versions merged by real title; target excluded.

Counts: slot-filled 7,345 unique studies; keyword match for audio-visual recognition or multi-stream HMMs 363 unique studies, each given an include or exclude decision together with every audio-visual study dated up to 2005 found by a scan of the collected papers. Population: 35 prior unique studies, all with source text, and 3 [concurrent]. Design labels on reading (confirmed, unique studies): (a) 0 of 35; (b) 1 of 35 [[4]](#ref-4); (c) 2 of 35 [[3]](#ref-3), [[5]](#ref-5); (d) 32 of 35. [Concurrent]: 0 of 3 with a reduction. Usual design: no reduction of visual-stream likelihood cost described, 32 of 35 (confirmed); no cross-stream selection, 35 of 35. The words Gaussian selection, Gaussians evaluated, fast likelihood or Gaussian computation, likelihood computation and hierarchical labeling occur in 15 studies besides the target, 0 of them an audio-visual recognizer first public before 2004-04. Known-item recall 6 of 6. The target's reference list adds two same-group works, cited for HiLDA multi-stream accuracy and for the need to manage load in real time (§1): [[8]](#ref-8), [[9]](#ref-9). Read in full or at the matching passage: [[6]](#ref-6), [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7) (prior); [[2]](#ref-2) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Marcheret, E., Chu, S. M., Goel, V., Potamianos, G. “Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition.” *Interspeech 2004 (ICSLP)*, 2004, 2297-2300. doi:[10.21437/Interspeech.2004-680](https://doi.org/10.21437/Interspeech.2004-680). Target; Interspeech 2004 - ICSLP, Jeju Island, October 4-8, 2004. [wiki: isca-marcheret04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret04-interspeech/article.md) [wiki: isca-marcheret04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret04_interspeech/article.md)
2. <a id="ref-2"></a>Kolossa, D., Chong, J., Zeiler, S., Keutzer, K. “Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data.” *Interspeech 2010*, 2010, 2698-2701. doi:[10.21437/Interspeech.2010-715](https://doi.org/10.21437/Interspeech.2010-715). Later; GPU coupled-HMM decoding, speed-up factors. [later] [wiki: isca-kolossa10-manychmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kolossa10-manychmm/article.md) [wiki: isca-kolossa10_manycore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kolossa10_manycore/article.md)
3. <a id="ref-3"></a>Dupont, S., Luettin, J. “Using the Multi-Stream Approach for Continuous Audio-Visual Speech Recognition: Experiments on the M2VTS Database.” *International Conference on Spoken Language Processing (ICSLP)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
4. <a id="ref-4"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *Johns Hopkins University CLSP summer workshop; IDIAP Research Report RR-00-35*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; audio lattice rescoring as decoding strategy. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
5. <a id="ref-5"></a>Dupont, S., Luettin, J. “Audio-Visual Speech Modeling for Continuous Speech Recognition.” *IEEE Transactions on Multimedia*, 2000, 2(3), 141-151. doi:[10.1109/6046.865479](https://doi.org/10.1109/6046.865479). Prior; cited by the target as [4]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-modeling-for-continuous-speech-recognition)
6. <a id="ref-6"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio Visual Speech Recognition and Segmental Master Slave HMM.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Eurospeech 2001*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
8. <a id="ref-8"></a>Potamianos, G., Neti, C., Gravier, G., Garg, A., Senior, A. W. “Recent Advances in the Automatic Recognition of Audiovisual Speech.” *Proceedings of the IEEE*, 2003, 91(9), 1306-1326. doi:[10.1109/JPROC.2003.817150](https://doi.org/10.1109/JPROC.2003.817150). Prior; cited by the target as [5].
9. <a id="ref-9"></a>Connell, J. H., Haas, N., Marcheret, E., Neti, C., Potamianos, G., Velipasalar, S. “A Real-Time Prototype for Small-Vocabulary Audio-Visual ASR.” *International Conference on Multimedia and Expo (ICME)*, 2003, II-469-472. doi:[10.1109/ICME.2003.1221655](https://doi.org/10.1109/ICME.2003.1221655). Prior, same group; cited by the target as [6].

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
- [`components/M06/av-recognizer-visual-stream-likelihood-cost.csv`](../../components/M06/av-recognizer-visual-stream-likelihood-cost.csv): M06 topic "av-recognizer-visual-stream-likelihood-cost", every candidate paper with its decision (7345 slot-filled, 363 pattern match, usual design in 32, 7 read in full)


## More reviews in Lip & face video

- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [A System for Audio-Visual Speech Recognition](../a-system-for-audio-visual-speech-recognition/) (2005). No shared benchmark at publication: 41% visual-only word accuracy on its own 100-word German corpus. Its lip feature had close 1996-97 precursors; no mouth-box DCT baseline, no audio-visual numbers.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Exploiting lower face symmetry in appearance-based automatic speechreading](../exploiting-lower-face-symmetry-in-appearance-based-automatic-speechreading/) (2005). Level with the best on the 623-utterance IBM studio digit split (28.2% vs 28.56% WER); the symmetry idea predates it, and the gain is clear only up to 50 coefficients.
- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
