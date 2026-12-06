# Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech

Tao, F., Busso, C. · Interspeech 2014 · 2014 · [doi:10.21437/Interspeech.2014-294](https://doi.org/10.21437/Interspeech.2014-294)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Neutral or whispered training set | Read voiced speech |  | ● Standard (Training mode analysed under M04.) |
| M02 Teacher signal | Digit class labels | Class labels |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | MLLR plus MAP, 1-4 samples per digit | Mean normalisation, of 125 | 34 of 125 | ● Standard (Visual HMM adaptation as in [@potamianos2001impaired]; no speaker-dependent control at equal data.) |
| M04 Use-time act | Whispered test, neutral-trained models | Normal-trained model tested on unvoiced mode, of 99 | 4 of 99 | ● Standard (Same-group single-speaker precedent (Fan et al. 2011); lips on silent speech in 2010 [@florescu2010silent]; whisper-to-neutral cell missing.) |
| M05 Sensing | Frontal HD camera, lip ROI | Optical camera, mouth ROI |  | ● Standard (AVW recording set-up from the same group.) |
| M06 Decoding | Lip distances plus DCT, word HMMs | HMM over hand-crafted features, of 125 | 115 of 125 | ● Standard (Alternatives dropped after preliminary tests (Sec. 3.2); no validation split described.) |
| M07 Runtime aids | Closed 11-digit set, no LM | No LM for closed sets |  | – Not applicable (Chance 9% (Sec. 4).) |
| M08 Output | One of 11 digit labels | Word or digit class |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Absent |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | AVW corpus, 40 speakers | Prompted labels with alignment |  | ● Standard (18-19% of clips discarded by tracking quality control (inference).) |
| M12 Evaluation | SD and leave-one-speaker-out folds, means only | Speaker-independent test, of 125 | 54 of 125 | ● Standard (No spread or test; "significantly higher" untested (Sec. 4).) |
| M13 Hardware & limits | Laboratory, offline | Laboratory, offline |  | – Not applicable (No device or cost measurement.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes whispered testing of a neutral-trained lipreader (M04), MLLR plus MAP adaptation (M03) and lip distances plus DCT (M06). All three are standard: normal-trained visual HMMs were tested on impaired speech and adapted in 2001 [[2]](#ref-2), lips on silent speech in 2010 [[3]](#ref-3), and HMM lip features are the default (Appendix). New is scale: 40 speakers of whispered digits scored separately (Appendix: no prior). The headline 8.9-point whisper drop mixes test sets; on one whisper test set the training mode costs 10.79 points speaker-dependent but 1.47 points speaker-independent (inference, Table 1): speaker variability, not mode, limits lipreading. No result carries spread or a test (Table 1), yet Sec. 4 calls a gain significant.

## Against the field, component by component

### M04 Use-time action: whispered test speech, neutral-trained model

**Usual approach:** a normal-trained recognizer tested on whisper, murmur or silent speech: 4 of 99 prior unvoiced-recognition studies, acoustic [[4]](#ref-4), murmur or ultrasound-plus-lip [[3]](#ref-3), plus 3 on EMG (Appendix).

**State of the art:** in 2018 a [later] lipreader (13 test speakers, 10 digits) falls from 68.0% (normal test) to 64.7% (whispered), SD 2.1 and 1.3 over 10 runs [[5]](#ref-5).

The same group ran this mismatch on one speaker (Fan, Busso and Hansen, EUSIPCO 2011): below 71% matched, 55% mismatched (Sec. 4). Lip templates scored 36% vocalized and 26.8% silent, four speakers [[3]](#ref-3); Mandarin acoustic digits (10 training, 10 test speakers) fall from 95.45% to 32.95% [[4]](#ref-4); Lombard speech, a voiced boundary case, cost visual HMMs 9% relative [[6]](#ref-6). The target's speaker-independent drop, 52.93% to 50.87%, is 3.9% relative (inference), the direction of the [later] 4.9% from a 68.0% start. A Dutch lipreader already scored whispered sentences pooled with normal ones [[7]](#ref-7), so the Sec. 1 claim of the first whisper lipreading fails; the multi-speaker claim holds (Appendix: 0 prior). Verdict: standard; the whisper-to-neutral cell is missing.

### M03 Training and adaptation: MLLR plus MAP to the test speaker

**Usual approach:** mean normalisation, named in 34 of 125 prior lip-reading decoders; MLLR or MAP in 10 (pattern match, Appendix). The paper uses both.

**State of the art:** in 2023, [later] adaptation reaches 90.45% on 500-word LRW-ID, 20 unseen speakers, 5 minutes of data, from 87.91%, sets disjoint [[8]](#ref-8).

Adapted models stay below speaker-dependent ones (77.31 against 80.78 neutral, Table 1), and no speaker-dependent model on three samples per digit is reported, so the 39-speaker prior's value is unmeasured. Verdict: standard, because MLLR plus MAP on visual HMMs with separate adaptation and test sets appears in 2001 [[2]](#ref-2); per-speaker visual MLLR in 2005 [[9]](#ref-9).

### M06 Processing and decoding: lip distances plus DCT, word HMMs

**Usual approach:** HMMs over hand-crafted lip features, 115 of 125 prior lip-reading decoders; geometric or shape features 73, DCT 58, both combined 7 (pattern match, Appendix).

**State of the art:** in 2026, [later] landmark graphs with appearance patches reach 92.3% ± 0.2 top-1 on 500-word, in-the-wild LRW clips [[10]](#ref-10).

Appearance-only features lose about 40% from speaker-dependent to independent, against about 27% combined (Sec. 4), untabulated. Three alternatives were dropped after preliminary tests (Sec. 3.2); with no validation split, selection on evaluation data is possible (inference). Verdict: standard.

### M12 Evaluation: speaker-dependent and speaker-independent folds

**Usual approach:** a speaker-independent test, named in 54 of 125 prior lip-reading decoders; speaker-dependent 32; spread or significance 30 (pattern match, Appendix).

**State of the art:** the best spread-reporting mode-mismatch protocol, 2018 [later]: 13 test speakers, a validation split, SD over 10 runs, 68.0% on 10 digits [[5]](#ref-5).

The 2010 lip study gave 95% intervals [[3]](#ref-3); the target gives means only. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Neutral or whispered training set | Read voiced speech | – | standard |
| M02 Training-only supervision | Digit class labels | Class labels | – | standard |
| M03 Training and adaptation | MLLR plus MAP, 1-4 samples per digit | Mean normalisation, of 125 (pattern match 34) | [[8]](#ref-8) (2023): LRW-ID 90.45% | standard |
| M04 Use-time action | Whispered test, neutral-trained models | Normal-trained model tested on unvoiced mode, of 99 (pattern match 4) | [[5]](#ref-5) (2018): 68.0% to 64.7%, 13 test speakers | standard |
| M05 Sensors | Frontal HD camera, lip ROI | Optical camera, mouth ROI | – | standard |
| M06 Processing and decoding | Lip distances plus DCT, word HMMs | HMM over hand-crafted features, of 125 (pattern match 115) | [[10]](#ref-10) (2026): LRW 92.3% ± 0.2 | standard |
| M07 Lexicon and LM | Closed 11-digit set, no LM | No LM for closed sets | – | not applicable |
| M08 Output | One of 11 digit labels | Word or digit class | – | standard |
| M09 Confirmation | Offline | Absent | – | not applicable |
| M10 Correction | Offline | Absent | – | not applicable |
| M11 Reference construction | AVW corpus, 40 speakers | Prompted labels with alignment | – | standard |
| M12 Evaluation | SD and leave-one-speaker-out folds, means only | Speaker-independent test, of 125 (pattern match 54) | [[5]](#ref-5) (2018): 68.0%, SD over 10 runs, 13 test speakers | standard |
| M13 Device and cost | Laboratory, offline | Laboratory, offline | – | not applicable |

## Where the claims outrun the evidence

- The authors read the 9-point drop as slight visual differences (Sec. 4), but matched whisper beats matched neutral by 1.86 points (inference), no spread; the loss follows training mode.
- The authors suggest "different whisper strategies" (Sec. 4) from a speaker-dependent-to-independent loss of 30.30 points for whisper against 27.85 for neutral (inference), a 2.45-point gap (inference), no spread.
- Sec. 1 says over 24% and Sec. 5 over 18%; Table 1 gives 24.38, 23.90 and 17.27 points (inference), so neither floor covers the mismatched row.
- One cited acoustic loss is 71% (Sec. 4) and 63% (Sec. 5).
- 838 neutral and 809 whisper clips are discarded (Sec. 3.2), 18-19% per mode (inference), not broken down by speaker.
- "Very competitive" with CUAVE (Sec. 4) omits the 85% speaker-independent CUAVE result cited in Sec. 2; AVW is less controlled, they note. Chance is 9%.

## What the field needs next

- M04: the full train-by-test mode grid on fixed test sets.
- M03: adaptation against speaker-dependent models on equal data.
- M12: per-speaker spread and paired tests for mode comparisons.

## Questions for the authors

- Are adaptation samples excluded from the same speaker's test samples?
- Do speaker-dependent whisper tests use the same samples across training modes?
- Are feature means computed on training folds only?
- How do whisper-trained models score on neutral tests?

## Appendix: literature search

Dating against 2014-09: prior before 2014-03, [concurrent] 2014-03 to 2015-03, [later] after; months from arXiv ids, ISCA venue months or the publisher record, else year. Counts are full-text mention counts with reference lists removed (upper bounds).

**M04, unvoiced-speech-recognition** (published table, appended). Inclusion rule: recognizers of speech without vocal-fold vibration (whisper, murmur, mimed or silent), any signal; imagined speech, mode classifiers, conversion without a recognizer and reviews excluded; versions once. Ledger: slot-filled M04 5595 unique studies; pattern match 506 unique studies. Population with source text and a recognizer term: 99 prior, 8 [concurrent], 24 date unresolved. Prior: murmur 59, silent 51, video or lip terms 38, whisper 36, normal-trained model tested on the unvoiced mode 7 pattern hits, of which 4 report such a result (acoustic whisper 2, murmur 1, ultrasound with lips 1) and 3 do not (a conversion system, a thesis chapter, a speechreading lexicon study). Surface-EMG audible-to-silent tests in the same population, confirmed in the published overt-to-silent table: 3 (2005, 2010, 2011). Prior lipreading of whispered speech scored separately with several speakers: 0. Same group: Fan, Busso and Hansen, EUSIPCO 2011 (target's ref. 2), lip features, isolated digits, neutral training and whisper test, one speaker. Boundary cases with voiced conditions: impaired speech [[2]](#ref-2), Lombard speech [[6]](#ref-6). Usual design: normal-trained recognizer tested on the unvoiced mode, 4 (pattern match). Audio-visual murmur recognition with facial movement: [[11]](#ref-11). Read: [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[11]](#ref-11), [[2]](#ref-2); state of the art [[5]](#ref-5). Known-item recall 1.0.

One lip-reading population for M03, M06 and M12: camera-input decoders naming lip reading, VSR or AVSR in ledger or title, plus 22 decoders from a full-text search of older folders; versions merged; non-decoders removed by category and a recognizer-term filter; target excluded: 125 prior, 10 [concurrent], 620 [later], 1 date unresolved.

**M03, visual-speech-speaker-adaptation** (published table, appended). Inclusion rule: the population classified by the speaker adaptation or normalisation named; acoustic-only adaptation excluded. Ledger: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (125): mean normalisation 34, speaker adaptation named 12, MLLR or MAP 10, amount of adaptation data varied 1, fine-tuning 0. Usual design: mean normalisation, 34 (pattern match). Read: [[2]](#ref-2), [[9]](#ref-9); state of the art [[8]](#ref-8). Known-item recall 1.0.

**M06, lip-landmark-geometric-stream** (published table, appended). Inclusion rule: the population classified by decoder and visual feature family. Ledger: slot-filled M06 7345 unique studies; pattern match 1116 unique studies. Prior (125): HMM 115, geometric or shape 73, PCA or eigenlips 60, DCT 58, neural network 37, geometric with appearance 7. Usual design: HMM, 115 (pattern match). State of the art [[10]](#ref-10). Known-item recall 1.0.

**M12, lipreading-speaker-dependence-protocol** (published table, appended). Inclusion rule: the population classified by evaluation partition, spread reporting and speaking-mode conditions. Ledger: slot-filled M12 6960 unique studies; pattern match 975 unique studies. Prior (125): speaker-independent 54, speaker-dependent 32, both in one passage 3, variability or significance 30, speaking-mode condition 9. Usual design: speaker-independent test, 54 (pattern match). Read: [[3]](#ref-3); state of the art [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tao, F., Busso, C. “Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech.” *Proc. Interspeech 2014*, 2014, 1154-1158. doi:[10.21437/Interspeech.2014-294](https://doi.org/10.21437/Interspeech.2014-294). Target. [wiki: isca-tao14-digitlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao14-digitlip/article.md) [wiki: isca-tao14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao14_interspeech/article.md)
2. <a id="ref-2"></a>Potamianos, G., Neti, C. “Automatic Speechreading of Impaired Speech.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Prior; normal-trained visual HMMs tested on impaired speech and adapted with MLLR and MAP (M03, M04 boundary case). [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md) [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md)
3. <a id="ref-3"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; deciding prior for M04 and M12 (lip-only vocalized-to-silent mismatch with confidence intervals). [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
4. <a id="ref-4"></a>Ru, T., Xie, X., Yin, H., Kuang, J. “Mandarin Connected Digits Recognition for Whispered Speech.” *Proc. Interspeech 2008*, 2008, 1141-1144. doi:[10.21437/Interspeech.2008-347](https://doi.org/10.21437/Interspeech.2008-347). Prior; acoustic whisper digit mismatch (M04). [wiki: isca-ru08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ru08_interspeech/article.md)
5. <a id="ref-5"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Later; state of the art for M04 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
6. <a id="ref-6"></a>Heracleous, P., Sato, M., Ishi, C. T., Hagita, N. “Investigating the Role of the Lombard Reflex in Visual and Audiovisual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html> Prior; visual-only Lombard mismatch, a voiced boundary case for M04. [wiki: isca-heracleous10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_avsp/article.md)
7. <a id="ref-7"></a>Wojdeł, J. C. “Automatic Lipreading in the Dutch Language.” *PhD thesis, Delft University of Technology*, 2003. <https://repository.tudelft.nl/file/File_7ee19127-e116-4686-a26f-bc561010524d> Prior; whispered sessions pooled in lipreading training and test (M04). [wiki: oa-W1607796654](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W1607796654/article.md)
8. <a id="ref-8"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Later; state of the art for M03. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
9. <a id="ref-9"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Prior; per-speaker MLLR of visual HMMs (M03). [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
10. <a id="ref-10"></a>Hoang, V. T., Dinh, N., Phuong, L. Q., Tran-Trung, K., Hong, H. D. T., Van, B. N., et al. “NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition.” *Computers, Materials & Continua*, 2026, 88(1). doi:[10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089). Later; state of the art for M06. [later] [wiki: cmc-nestlipgnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmc-nestlipgnn/article.md)
11. <a id="ref-11"></a>Heracleous, P., Beautemps, D., Tran, V., Loevenbruck, H., Bailly, G. “Exploiting visual information for NAM recognition.” *IEICE Electronics Express*, 2009, 6(2), 77-83. doi:[10.1587/elex.6.77](https://doi.org/10.1587/elex.6.77). Prior; audio-visual murmur recognition (M04). [wiki: doi-10.1587-elex.6.77](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1587-elex.6.77/article.md)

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
- [`components/M03/visual-speech-speaker-adaptation.csv`](../../components/M03/visual-speech-speaker-adaptation.csv): M03 topic "visual-speech-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)
- [`components/M04/unvoiced-speech-recognition.csv`](../../components/M04/unvoiced-speech-recognition.csv): M04 topic "unvoiced-speech-recognition", every candidate paper with its decision (5595 slot-filled, 506 pattern match, usual design in 3, 5 read in full)
- [`components/M06/lip-landmark-geometric-stream.csv`](../../components/M06/lip-landmark-geometric-stream.csv): M06 topic "lip-landmark-geometric-stream", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (M06 standard); test-word frames trained the CNN, inflating its PCA comparison (M12 behind).
- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (M06 standard); stream weights and depth are tuned on the test words (M12 behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (M06 standard); no decoding, unlike earlier IBM work (M12 behind).
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM (M06) follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (M12 behind).
- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping (M06) and whispered direct-synthesis output (M08) are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility (M12).
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection (M06) is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
