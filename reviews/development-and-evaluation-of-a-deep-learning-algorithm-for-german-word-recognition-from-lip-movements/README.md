# Development and evaluation of a deep learning algorithm for German word recognition from lip movements

Dinh Nam Pham, Torsten Rahne. HNO 70(6):456–465, 2022 (German original, online January 2022); English translation arXiv:2504.15792, 2025. [doi:10.1007/s00106-021-01143-9](https://doi.org/10.1007/s00106-021-01143-9) · [arXiv:2504.15792](https://arxiv.org/abs/2504.15792)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced German speech, YouTube | Voiced speech video |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Vosk recognizer labels; test hand-checked | Labels aligned from the audio track |  | ● Standard (As in LRW [@chung2016lrw]; training-label errors unmeasured.) |
| M03 Train / calibrate | From scratch; best validation epoch | Training on the target corpus |  | ● Standard (Epoch chosen on the compared set.) |
| M04 Use-time act | Word clips cut at audio-derived boundaries, padded to 28 frames | Pre-segmented words |  | ● Standard (Boundaries need the audio track.) |
| M05 Sensing | Lip crop 150x100; 90x90 face compared | Mouth crop, of 172 decoders before 2019-09 | 133 of 172 | ● Standard (Face gap confounded by resolution [@zhang2020roi].) |
| M06 Decoding | Small 3D CNN (8-32 kernels) plus two bidirectional GRUs | 3D convolutions with a recurrent back end |  | ● Standard (LipNet design [@assael2016lipnet], smaller than word-level front ends of its time.) |
| M07 Runtime aids | None; 18-word closed set | None for word classification |  | ● Standard (Unchanged.) |
| M08 Output | One of 18 words | Word class |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | 38,391 clips, 18 words, 32 speakers; unreleased | Laboratory recordings, of 7 prior German recognizers | 6 of 7 | ● Standard (Seven earlier German recognizers, three closed-set word classifiers [@krone1997neural; @shdaifat2005system].) |
| M12 Evaluation | Seen 87.3%, unseen 62.61%; one run | One value per system |  | ● Standard (Seen-speaker split by clip.) |
| M13 Hardware & limits | Four V100 GPUs | Compute rarely reported |  | ● Standard (Training hardware stated.) |

</details>

## Verdict

No shared measure exists, then or now: on its unreleased set of 18 German words the network reached 87.3% on seen and 62.61% on four unseen speakers [[1]](#ref-1); the closest earlier German word classifiers scored 41% video-only on 100 city names (10 speakers, speaker-dependent) [[2]](#ref-2) and 69.63% on 25 letter-words of one speaker [[3]](#ref-3), and the best later German closed-set result is 45.20% top-1 on 15 GLips words [[4]](#ref-4) [later]. The paper changes the data (M11), not the method (M02, M05, M06 standard), and its claim to the first German automatic lip reading (Preface) does not hold against 7 earlier German recognizers (Appendix). The 87.3% comes from a clip-level split within 22 speakers (Sec. 2.1), so the unseen-speaker 62.61% is the number that counts, and the English comparison sets 18 classes against tasks with hundreds of classes or full sentences.

## Against the field, component by component

### M11 Reference: a German word set from YouTube

**Usual approach:** 6 of 7 earlier German lip-reading recognizers used laboratory recordings of letters, letter-words, visemes or words, mostly from one speaker or speaker-dependent (Appendix): spelling [[5]](#ref-5), [[6]](#ref-6), 25 letter-words [[3]](#ref-3), [[7]](#ref-7), five visemes [[8]](#ref-8), 100 city names from 10 speakers [[2]](#ref-2); the seventh spots keywords in German TED video [[9]](#ref-9). The paper takes 38,391 clips of 18 words from 32 YouTube speakers (Sec. 2.1).

**State of the art:** No later work reports on this set. On 15 words of the [concurrent] GLips corpus (2022) [[10]](#ref-10), a later model by the first author reaches 41.47% top-1 trained on GLips alone and 45.20% with sign-language mouthing and LRW data added, against 83.87% on 15 LRW words [[4]](#ref-4) [later].

The Preface's "first ever peer-reviewed publication on automatic lip reading for the German language" is contradicted by these priors (Appendix). What is new is narrow, German words from web video tested on held-out speakers; web video already carried German keyword spotting [[9]](#ref-9), and held-out speakers German spelling [[6]](#ref-6), so this is no first demonstration. Holding out 4 speakers (Table 1) is a strength GLips lacks [[10]](#ref-10). Verdict: standard.

### M02 Supervision: word labels from a speech recognizer

**Usual approach:** Since LRW (ACCV 2016), broadcast and web corpora take word labels and timings from the audio: aligned subtitles [[11]](#ref-11), force-aligned YouTube transcripts [[12]](#ref-12). The paper cuts clips at Vosk word timestamps (Sec. 2.1).

**State of the art:** Automatic alignment remains the norm; the [concurrent] GLips corpus (2022) aligns subtitles with WebMAUS [[10]](#ref-10).

Only validation and test clips were checked manually (Sec. 2.1), so training-label errors are unknown, as the authors concede (Sec. 4); LRW, the closest earlier design, is not cited. Verdict: standard.

### M05 Sensors: lip crop against face crop

**Usual approach:** A mouth crop: 133 of 172 lip-reading decoders before 2019-09 name one, and the 3 region comparisons among them favoured the mouth (Appendix). Here a 90×90 face is set against a 150×100 mouth (Sec. 2.2).

**State of the art:** Matched comparisons favour the face: 83.46% against 83.30% on LRW and 41.71% against 38.64% on LRW-1000 (2020) [[13]](#ref-13); 34.6% against 40.3% word error on LRS3 (2022) [[14]](#ref-14) [concurrent].

The 33.82% face against 70.29% lip result (Sec. 3) confounds region with input size, about 8,100 against 15,000 pixels per frame<!--calc-->, and with training length: the face model's training accuracy was still rising at 69.69% when the lip model had saturated at 98.62% (Sec. 3). The authors name the resolution (Sec. 4); no test backs "significantly" (Abstract). Colour spaces span 69.23% to 73.47%, one run each, epochs picked on the reported validation set (Sec. 2.3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced German speech, YouTube | Voiced speech video | – | standard |
| M02 Training-only supervision | Vosk recognizer labels; test hand-checked | Labels aligned from the audio track | – | standard |
| M03 Training and adaptation | From scratch; best validation epoch | Training on the target corpus | – | standard |
| M04 Use-time action | Word clips cut at audio-derived boundaries, padded to 28 frames | Pre-segmented words | – | standard |
| M05 Sensors | Lip crop 150x100; 90x90 face compared | Mouth crop, of 172 decoders before 2019-09 (133) | – | standard |
| M06 Processing and decoding | Small 3D CNN (8-32 kernels) plus two bidirectional GRUs | 3D convolutions with a recurrent back end | – | standard |
| M07 Lexicon and LM | None; 18-word closed set | None for word classification | – | standard |
| M08 Output | One of 18 words | Word class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | 38,391 clips, 18 words, 32 speakers; unreleased | Laboratory recordings, of 7 prior German recognizers (6) | – | standard |
| M12 Evaluation | Seen 87.3%, unseen 62.61%; one run | One value per system | – | standard |
| M13 Device and cost | Four V100 GPUs | Compute rarely reported | – | standard |

## Where the claims outrun the evidence

- "Comparable to English-language algorithms" (Abstract): LRW has 500 classes [[11]](#ref-11), and with 18 classes chance is 5.6%<!--calc-->; the quoted English range (Sec. 1) mixes tasks and class counts.
- The 87.3% (Sec. 3) comes from an 8:1:1 clip split within the 22 Dataset B speakers (Sec. 2.1); nothing keeps clips of one source video apart, and the drop to unseen speakers is 24.7 points<!--calc-->.
- The largest class, "beispiel", is 24% of the unseen-speaker set (Table 2); no majority baseline is given.
- "Dataset size impacts accuracy more than model choice" (Sec. 4): from A to B speakers (6 to 22) and validation set change too (Table 1).
- Test clips are cut at boundaries from the audio track (Sec. 2.1), against the stated aim of input without audio (Sec. 1); padding by repeating the last frame (Sec. 2.2) means the count of repeated frames can encode word duration<!--calc-->.
- Tables 1 and 2 sum to 38,361 clips, not 38,391 (Sec. 2.1), with no Dataset B test count, and the Abstract's 69% to 72% range omits the 73.47% LAB result (Sec. 3)<!--calc-->.

## What the field needs next

- M11: release the 18-word set, or test on GLips with a speaker-disjoint split.
- M12: split by source video; report a majority baseline and run spread.
- M05: compare face and mouth crops at matched resolution and training length.
- M04: test on fixed windows or visually segmented clips.

## Questions for the authors

- Did clips of one source video enter both training and test of Dataset B?
- How many validation and test clips were removed as mislabelled?
- How many runs stand behind each accuracy, and how large is their spread?
- Is the dataset, or its list of source videos and timestamps, available?

## Appendix: literature search

Dates: target first public 2022-01 (HNO online); prior before 2021-07, [concurrent] 2021-07 to 2022-07, [later] after 2022-07. Papers read in full: [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3), [[2]](#ref-2), [[12]](#ref-12), [[11]](#ref-11), [[15]](#ref-15), [[13]](#ref-13) (prior); [[10]](#ref-10) ([concurrent]); [[14]](#ref-14) ([concurrent]); [[4]](#ref-4) ([later]). Read at the matching passage: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).

- M11, german-language-lip-reading. Inclusion rule: machine lip-reading recognizers (visual-only or audio-visual; letters, visemes, words, keywords or sentences) trained or tested on German speech video and reporting a recognition result, merged by real title; perception and neuroscience studies, clinical test material, synthesis and dubbing, surveys, visual language identification, non-video sensors and corpora of other languages that only name German in related work excluded; multilingual systems count when they report a German result; target versions excluded. Counts: 0 slot-filled; 84 keyword-matched records (main text names German at least twice, title or component text names it, or a German task phrase such as "German alphabet" appears), 61 unique studies, every one decided; included: 7 prior, 1 [concurrent], 8 [later]. Usual design (pattern match): laboratory recordings, 6 of 7 prior; letters or letter-words 4, visemes 1, isolated words 1, keyword spotting in web video 1; closed-set word classifiers 3; none on web video with held-out speakers.
- M05, visual-speech-roi-selection (topic table, rule kept). Inclusion rule: visual or audio-visual speech recognition decoders classified by the facial region fed to the visual front end and by whether they compare regions; lip-to-speech synthesis excluded. Counts: 7,329 unique studies slot-filled for the sensor component; classification of 172 prior decoders before 2019-09: mouth or lip crop 133 (pattern match, mention count), whole face as decoder input 2, region-coverage comparisons 3; the interval 2019-09 to 2021-07 is not classified beyond the deciding prior [[13]](#ref-13). Known-item recall 1.0 (7 of 7 lip-reading decoders cited by the target).
- M02, word labels from a speech recognizer: compared with the corpora named in the text [[11]](#ref-11), [[12]](#ref-12), [[10]](#ref-10); no count given.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Pham, D. N., Rahne, T. “Development and evaluation of a deep learning algorithm for German word recognition from lip movements.” *HNO*, 2022, 70(6), 456-465. doi:[10.1007/s00106-021-01143-9](https://doi.org/10.1007/s00106-021-01143-9). arXiv:[2504.15792](https://arxiv.org/abs/2504.15792). Target. German original in HNO (online 2022-01-13); English translation on arXiv (2025-04). [wiki: arxiv-2504.15792](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.15792/article.md) [wiki: doi-10.1007-s00106-021-01143-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s00106-021-01143-9/article.md) [wiki: pmc-9160146-germandl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9160146-germandl/article.md) [wiki: pmc-9160146-germanlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9160146-germanlip/article.md)
2. <a id="ref-2"></a>Shdaifat, I., Grigat, R. “A System for Audio-Visual Speech Recognition.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-367](https://doi.org/10.21437/Interspeech.2005-367). Prior; 100 German city names, 10 speakers. [wiki: isca-shdaifat05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shdaifat05_interspeech/article.md)
3. <a id="ref-3"></a>Krone, G., Talle, B., Wichert, A., Palm, G. “Neural Architectures for Sensorfusion in Speechrecognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/krone97_avsp.pdf> Prior; 25 German letter-word classes, one speaker. [wiki: isca-krone97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-krone97_avsp/article.md)
4. <a id="ref-4"></a>Pham, D. N., Avramidis, E. “Transfer Learning from Visual Speech Recognition to Mouthing Recognition in German Sign Language.” *2025 19th International Conference on Automatic Face and Gesture Recognition (FG)*, 2025. arXiv:[2505.13784](https://arxiv.org/abs/2505.13784). Later; German closed-set word results on GLips subsets. [later] [wiki: arxiv-2505.13784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13784/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. <https://www.isca-archive.org/icslp_1994/duchnowski94_icslp.html> Prior; German spelling. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; German spelling, speaker-independent tests. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
7. <a id="ref-7"></a>Talle, B., Wichert, A. “Audio-visual sensorfusion with neural architectures.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/talle99_avsp.pdf> Prior; German letter-words. [wiki: openaccess_avsp_talle99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_talle99/article.md)
8. <a id="ref-8"></a>Shdaifat, I., Grigat, R., Lütgert, S. “Viseme Recognition Using Multiple Feature Matching.” *Proc. Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-573](https://doi.org/10.21437/Eurospeech.2001-573). Prior; German viseme classification. [wiki: isca-shdaifat01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shdaifat01_eurospeech/article.md)
9. <a id="ref-9"></a>Momeni, L., Afouras, T., Stafylakis, T., Albanie, S., Zisserman, A. “Seeing wake words: Audio-visual Keyword Spotting.” *British Machine Vision Conference (BMVC) 2020*, 2020. arXiv:[2009.01225](https://arxiv.org/abs/2009.01225). Prior; visual keyword spotting on German TED video (LRS3-De). [wiki: arxiv-2009.01225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.01225/article.md)
10. <a id="ref-10"></a>Schwiebert, G., Weber, C., Qu, L., Siqueira, H., Wermter, S. “A Multimodal German Dataset for Automatic Lip Reading Systems and Transfer Learning.” *Proc. Language Resources and Evaluation Conference (LREC) 2022*, 2022. arXiv:[2202.13403](https://arxiv.org/abs/2202.13403). Concurrent; GLips corpus. [concurrent] [wiki: arxiv-2202.13403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13403/article.md) [wiki: lrec22-glips](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-glips/article.md)
11. <a id="ref-11"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV) 2016, LNCS 10111*, 2017. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; subtitle-aligned word labels from broadcast video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
12. <a id="ref-12"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Proc. Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Prior; YouTube clips with force-aligned transcripts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19-largescale](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md)
13. <a id="ref-13"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Prior; face against mouth input with one network. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
14. <a id="ref-14"></a>Zhang, J., Wan, G., Pan, J. “Is Lip Region-of-Interest Sufficient for Lipreading?.” *arXiv preprint*, 2022. doi:[10.48550/arXiv.2205.14295](https://doi.org/10.48550/arXiv.2205.14295). arXiv:[2205.14295](https://arxiv.org/abs/2205.14295). Later; face against lip input on LRS3. [concurrent] [wiki: arxiv-2205.14295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.14295/article.md)
15. <a id="ref-15"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. doi:[10.48550/arXiv.1611.01599](https://doi.org/10.48550/arXiv.1611.01599). arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; three spatiotemporal convolutions plus two Bi-GRUs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)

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
- [`components/M05/visual-speech-roi-selection.csv`](../../components/M05/visual-speech-roi-selection.csv): M05 topic "visual-speech-roi-selection", every candidate paper with its decision (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)
- [`components/M11/german-language-lip-reading.csv`](../../components/M11/german-language-lip-reading.csv): M11 topic "german-language-lip-reading", every candidate paper with its decision (0 slot-filled, 61 pattern match, usual design in 6, 7 read in full)


## More reviews in Lip & face video

- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end are standard; 9.14x mel speedup is real, but evaluation drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). Set the LRS3 lip-reading record in 2022 (26.9% WER; 32.5% with 30 h of labels against 33.6% from 31,000 h) through audio-visual masked pre-training; later methods reach 21.5% at the same budget.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.
- [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/) (2022). VAE-GAN lip-to-speech with a reference-audio voice: a standard design whose gains are in distribution and sync metrics; no WER is reported, behind its own lineage on evaluation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
