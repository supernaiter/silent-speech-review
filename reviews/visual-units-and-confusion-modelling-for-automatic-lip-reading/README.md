# Visual Units and Confusion Modelling for Automatic Lip-reading

Dominic Howell, Stephen Cox, Barry Theobald. Image and Vision Computing 51, 1-12, 2016. [doi:10.1016/j.imavis.2016.03.003](https://doi.org/10.1016/j.imavis.2016.03.003)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | RM sentences (one male talker) and 211 isolated words (one female talker) | Read words or sentences |  | ● Standard (3000 RM-3000 sentences, about 1000-word vocabulary.) |
| M02 Teacher signal | Flat-start embedded training on dictionary phoneme transcriptions | Forced-alignment labels |  | ● Standard (Baum-Welch re-estimation, 20 iterations.) |
| M03 Train / calibrate | Speaker-dependent models | Speaker-dependent training |  | ● Standard (One talker per corpus.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (No live use.) |
| M05 Sensing | Combined AAM lip shape and appearance | Camera mouth region |  | ● Standard (Same AAM lineage as the group's RM-3000 DNN study.) |
| M06 Decoding | Confusion transducer rescoring a triphone word decoder | HMM word decoder; learned confusion model at decoding 1 of 134 prior | 1 of 134 | ● Standard (Repeats the authors' 2013 cascade; continuous-speech version first in the 2015 thesis; +0.56 points, all from fewer insertions.) |
| M07 Runtime aids | Bigram word LM from held-out RM text, tuned grammar scale | n-gram LM with tuned scale |  | ● Standard (Tuning data not stated.) |
| M08 Output | Phoneme against Fisher viseme units, plus a synthetic homophene test | One unit without comparison; phoneme and viseme words compared in 1 of 134 prior | 1 of 134 | ● Standard (One talker and one map; Bear et al. 2015 compared both on 12 talkers.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts with dictionary phonemes | Corpus transcripts |  | ● Standard (BEEP dictionary.) |
| M12 Evaluation | Ten-fold cross-validation, McNemar test | Cross-validation |  | ● Standard (No fold spread for the unit comparison.) |
| M13 Hardware & limits | Offline laboratory | Offline |  | – Not applicable (No device.) |

</details>

## Verdict

At the article's publication [[1]](#ref-1) its headline stood below the best on its own corpus: 76.14% word accuracy on RM-3000 (one male talker, about 1000 words, ten-fold cross-validation, Table 5) trails the 84.67% that a same-group DNN-HMM reported on the same corpus and fold scheme seven months earlier [[2]](#ref-2), still the best RM-3000 figure listed in 2017 [[3]](#ref-3). We judge at the journal date deliberately: the same 76.14% was public in the first author's 2015 thesis [[4]](#ref-4), before any other RM-3000 result, and was overtaken four months later. Both changed components are standard. The confusion transducer (M06) repeats the authors' own 2013 isolated-word system [[5]](#ref-5), which the paper does not cite, and its continuous-speech gain of 0.56 points<!--calc--> comes entirely from 167 fewer inserted words while correct words fall by 23 (Table 5)<!--calc-->. The phoneme-over-viseme finding (M08) holds for this talker and one map; the authors cite Hazen, Hassanat and Yu for the same direction (Sec. 4.1.1), and the uncited same-institution study of Bear et al. found phoneme classifiers "often better" on 12 talkers of the same sentence material [[6]](#ref-6). The synthetic-feature test puts the combined segmentation and homophene cost at about 2% but does not carry the abstract's claim that ambiguity is not the cause.

## Against the field, component by component

### M06 Processing and decoding: a learned confusion transducer

**Usual approach:** a conventional HMM decoder that searches a network of legal words under an n-gram language model; 122 of 134 earlier lip-reading decoders mention HMMs, and 1 uses a learned confusion model at decoding, the authors' 2013 system [[5]](#ref-5) (Appendix). The method comes from dysarthric speech [[7]](#ref-7).
**State of the art:** on RM-3000 a CD-DNN-HMM reached 84.67% word accuracy (2015, trigram LM), and 77.49% with the same AAM feature type as here [[2]](#ref-2); the paper's best is 8.53 points below the first and 1.35 points below the second<!--calc-->.

The 2013 paper already reports the cascade, timing-gated confusions and smoothing on the same talker; rows A, B, C, D and G of Table 4 match its Table 1 to rounding, standard deviations included [[5]](#ref-5). The bigram confusion model (52.9%, still 7 points below the plain HMM, Sec. 6) and the continuous-speech system, where the phoneme-input cascade falls to 12.8% against 66.3% (Sec. 7) and the rescoring version gives Table 5, were first reported in the thesis [[4]](#ref-4). The authors themselves say most of the gain came from fewer insertions (Sec. 7.1); Table 5 shows all of it does: deletions rise from 2,308 to 2,363 and correct words fall from 20,500 to 20,477. Verdict: standard.

### M08 Output: phoneme against viseme units

**Usual approach:** a decoder picks one unit without testing the other; phoneme units are named in 34 and viseme units in 20 of 134 earlier decoders, and 1 compares word recognition with both on the same visual data [[6]](#ref-6) (Appendix).
**State of the art:** no later matched result on one talker; on multi-talker TCD-TIMIT with DNN-HMMs, 38 phoneme units again beat 13 visemes in word accuracy (2017) [[8]](#ref-8).

On one talker and the 14-class Fisher map, visual word accuracy is about 23% lower with visemes (Sec. 4.1; about 66% against 44% at 2700 training sentences in Fig. 3, a third relative)<!--calc-->. The homophene test, first reported in the thesis [[4]](#ref-4), has no counterpart among the 134 earlier decoders except a 2003 simulation without a recogniser (Appendix): with features synthesised from the trained viseme models, a bigram LM lifts word accuracy from 92% to about 98% (Fig. 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | RM sentences (one male talker) and 211 isolated words (one female talker) | Read words or sentences | – | standard |
| M02 Training-only supervision | Flat-start embedded training on dictionary phoneme transcriptions | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Speaker-dependent models | Speaker-dependent training | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Combined AAM lip shape and appearance | Camera mouth region | – | standard |
| M06 Processing and decoding | Confusion transducer rescoring a triphone word decoder | HMM word decoder; learned confusion model at decoding 1 of 134 prior (1) | 84.67% RM-3000 word accuracy, CD-DNN-HMM, same ten-fold 8/1/1 scheme [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Bigram word LM from held-out RM text, tuned grammar scale | n-gram LM with tuned scale | – | standard |
| M08 Output | Phoneme against Fisher viseme units, plus a synthetic homophene test | One unit without comparison; phoneme and viseme words compared in 1 of 134 prior (1) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcripts with dictionary phonemes | Corpus transcripts | – | standard |
| M12 Evaluation | Ten-fold cross-validation, McNemar test | Cross-validation | – | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- The paper cites the 2015 DNN study only as "speaker-independent results on a 1000 word connected speech task" (Sec. 2); that study reports single-speaker RM-3000 results, 84.67% among them [[2]](#ref-2). The revision of January 2016 kept the description.
- The same group's HTK baselines on RM-3000 were 33.32% (monophone) and 47.48% (triphone) [[2]](#ref-2), against 66.3% and 75.58% here (Sec. 7, Table 5). Gaps of 32.98 and 28.10 points<!--calc--> on one corpus with AAM features from the same group are unexplained; the grammar scale here was "optimised to give the best results" on unnamed data (Sec. 4.1).
- A gain made only of fewer insertions could also come from retuning the baseline's insertion penalty; that control is missing, so the McNemar result (p < 0.001, Sec. 7.1) shows the two outputs differ, not that confusion modelling is the cause.
- Table 5 lists 26,710 total words for the cascade, which is the 26,114 reference words plus its 596 insertions<!--calc-->; the text gives the gain as 0.58 points, the table 0.56<!--calc-->.
- The synthetic features are each state's most used mixture mean (Sec. 4.1.1), so the LM sees only correct visemes; the 2% segmentation and homophene cost is a floor, and "this explanation is wrong" (Sec. 4.1) does not follow.

## What the field needs next

- M06: rescore a DNN-HMM word decoder on RM-3000, with the baseline's insertion penalty retuned on development folds.
- M08: repeat the homophene test with real viseme posteriors, several maps and several talkers.

## Questions for the authors

- On which folds were the grammar scale factor, the insertion penalty and the bigram-confusion weight β chosen?
- How many states, mixtures and tied states does the triphone decoder use?

## Appendix: literature search

Population: one filtered lip-reading decoder population dated against 2016-04 (Image and Vision Computing, online April 2016): 134 prior decoders with text (before 2015-10), 12 [concurrent] (2015-10 to 2016-10), 718 [later], 1 date unresolved. Lip-reading decoders the target cites that the collection lacks (21, among them Hazen 2006, Goldschen et al. 1994, Luettin and Thacker 1997, Yu 2008, Pei et al. 2013) are listed as prior decoders without text and get no design label. Keyword matches cover the main text only and are upper bounds.

- M06 lip-reading-recogniser-confusion-model-decoding. Inclusion rule: a decoder counts when its own experiment learns the recogniser's substitution, insertion and deletion pattern from held-out output and applies it at decoding to produce words; confusion matrices reported as results, confusions used only to derive viseme classes, fusion weights and audio-only error models excluded. Collection counts: slot-filled 7345, keyword matches 62 unique studies. Prior keyword matches (of 134): HMM 122, neural network 48, finite-state transducer 3, confusion terms 25. Recall sample: all 25 prior and 5 [concurrent] confusion-term decoders plus 2 transducer-only decoders, each given a design label. Checked design counts: same design 1 of 134 prior [[5]](#ref-5); related design 1, learned phone-confusion costs for audio-visual term search [[9]](#ref-9); 0 of 12 [concurrent]. Usual design: HMM word decoder, 122 of 134 (keyword matches). Read: [[5]](#ref-5), [[9]](#ref-9), [[2]](#ref-2) (prior), [[3]](#ref-3) (later). Known-item recall 1.0 (2 of 2 seeds: the target and [[5]](#ref-5)); the first author's 2015 thesis [[4]](#ref-4), with the same design on continuous speech, is a prior not held in the collection.
- M08 lip-reading-phoneme-versus-viseme-word-units. Inclusion rule: a decoder counts when its own experiment recognises words from the same visual data with phoneme and with viseme units; viseme maps compared only among themselves, classification without words, viseme against whole-word units and lexical simulations recorded as related. Collection counts: slot-filled 3268, keyword matches 253 unique studies. Prior keyword matches (of 134): phoneme units 34, viseme units 20. Recall sample: all 20 prior, 3 [concurrent] and 1 date-unresolved viseme-unit matches, each given a design label. Checked design counts: same design 1 of 134 prior [[6]](#ref-6); related 4 (consonant classification, context clustering, whole-word units, lexical simulation); viseme maps compared only among themselves 2; [concurrent] 2 of 12, both same-institution. Usual design: one unit without comparison. Read: [[6]](#ref-6) (prior), [[8]](#ref-8) (later). Known-item recall 1.0 (3 of 3 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Howell, D., Cox, S., Theobald, B. “Visual Units and Confusion Modelling for Automatic Lip-reading.” *Image and Vision Computing*, 2016, 51, 1-12. doi:[10.1016/j.imavis.2016.03.003](https://doi.org/10.1016/j.imavis.2016.03.003). Target. [wiki: doi-10.1016-j.imavis.2016.03.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imavis.2016.03.003/article.md) [wiki: imavis-58310-visunits](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/imavis-58310-visunits/article.md)
2. <a id="ref-2"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 127-131. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Prior; same group; best RM-3000 visual-only word accuracy. [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
3. <a id="ref-3"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Later; lists 84.67% as the best RM-3000 result. [later] [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
4. <a id="ref-4"></a>Howell, D. L. “Confusion Modelling for Lip-Reading.” *PhD thesis, School of Computing Sciences, University of East Anglia*, 2015. <https://ueaeprints.uea.ac.uk/id/eprint/53395/> Prior; first author's thesis; first report of the RM-3000 results.
5. <a id="ref-5"></a>Howell, D., Theobald, B., Cox, S. “Confusion Modelling for Automated Lip-Reading using Weighted Finite-State Transducers.” *Auditory-Visual Speech Processing (AVSP 2013)*, 2013. <https://www.isca-archive.org/avsp_2013/howell13_avsp.html> Prior; same authors; deciding prior for M06. [wiki: isca-howell13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-howell13_avsp/article.md)
6. <a id="ref-6"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Prior; same institution; deciding prior for M08; ISCA archive https://www.isca-archive.org/avsp_2015/bear15_avsp.html [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md) [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md)
7. <a id="ref-7"></a>Caballero Morales, S. O., Cox, S. J. “Modelling Errors in Automatic Speech Recognition for Dysarthric Speakers.” *EURASIP Journal on Advances in Signal Processing*, 2009, 2009. doi:[10.1155/2009/308340](https://doi.org/10.1155/2009/308340). Prior; audio confusion-model WFSTs for dysarthric speech, the source of the method.
8. <a id="ref-8"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing phonemes and visemes with DNN-based lipreading.” *British Machine Vision Conference (BMVC 2017), Workshop on Deep Learning for Machine Lip Reading*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). Later; phoneme against viseme units with DNN-HMMs on TCD-TIMIT. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
9. <a id="ref-9"></a>Kalantari, S., Dean, D., Sridharan, S. “Incorporating visual information for spoken term detection.” *Interspeech 2015*, 2015, 558-562. doi:[10.21437/Interspeech.2015-203](https://doi.org/10.21437/Interspeech.2015-203). Prior; learned phone-confusion costs in audio-visual term search. [wiki: isca-kalantari15b-std](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15b-std/article.md)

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
- [`components/M06/lip-reading-recogniser-confusion-model-decoding.csv`](../../components/M06/lip-reading-recogniser-confusion-model-decoding.csv): M06 topic "lip-reading-recogniser-confusion-model-decoding", every candidate paper with its decision (7345 slot-filled, 62 pattern match, usual design in 1, 4 read in full)
- [`components/M08/lip-reading-phoneme-versus-viseme-word-units.csv`](../../components/M08/lip-reading-phoneme-versus-viseme-word-units.csv): M08 topic "lip-reading-phoneme-versus-viseme-word-units", every candidate paper with its decision (3268 slot-filled, 253 pattern match, usual design in 1, 2 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
