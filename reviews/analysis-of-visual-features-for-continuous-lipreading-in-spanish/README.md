# Analysis of Visual Features for Continuous Lipreading in Spanish

David Gimeno-Gómez, Carlos-D. Martínez-Hinarejos. Proc. IberSPEECH 2021, pp. 220-224. [doi:10.21437/IberSPEECH.2021-47](https://doi.org/10.21437/IberSPEECH.2021-47) · [arXiv:2311.12468](https://arxiv.org/abs/2311.12468)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Spanish newscast speech | Voiced read or broadcast speech |  | ● Standard (About 3 hours, 2,792 utterances.) |
| M02 Teacher signal | Phoneme units and word transcripts | Text transcripts |  | ● Standard (23 phonemes; no viseme mapping.) |
| M03 Train / calibrate | Monophone GMM-HMM; PCA and autoencoder on mouth crops | Recogniser trained on the target corpus only |  | ● Standard (Data used to train the autoencoder not stated.) |
| M04 Use-time act | Offline, video only, voiced speech | Voiced speech, video only |  | ● Standard |
| M05 Sensing | Broadcast video, 32x16 mouth crop | Camera, mouth region |  | ● Standard (Mouth rotated to horizontal before eigenlip and autoencoder features.) |
| M06 Decoding | Geometric, eigenlip and autoencoder features; z-scores; delta-delta; 2-state HMM | Hand-crafted features, speaker-normalised, in an HMM |  | ● Standard (Same design as Lan et al. 2010, plus an autoencoder arm.) |
| M07 Runtime aids | Word LM from the 120 test sentences | Word LM, text source mostly unstated | 10 of 20 | ▼ Behind (Open-LM result above 90% WER.) |
| M08 Output | Spanish word sequence | Word sequence |  | ● Standard |
| M09 Confirmation | None | – |  | – Not applicable (Offline study.) |
| M10 Correction | None | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | RTVE database transcriptions | Corpus transcriptions |  | ● Standard (How the transcriptions were produced is not described.) |
| M12 Evaluation | Held-out speakers, 120 test utterances, bootstrap intervals, no development set | Held-out speakers, WER |  | ● Standard (Every configuration is chosen on the test partition; Table 1 lists 57 speakers against 43 + 13 in the split.) |
| M13 Hardware & limits | None (offline study) | – |  | – Not applicable (Offline feature study; no device or cost claim.) |

</details>

## Verdict

The headline 23.7 ± 6.4% WER [[1]](#ref-1) had no shared measure at publication and has none today: it was decoded with a language model estimated from the 120 test sentences (Sec. 5), whereas earlier Spanish visual-only systems recognised 23% of words on AV@CAR with the same speakers in training and test [[2]](#ref-2) and 20% on VLRF with no word-level constraints [[3]](#ref-3). Today the best result from the same broadcast source is 58.4 ± 1.0% speaker-independent WER, and 21.8 ± 3.0% on VLRF [[4]](#ref-4). With an open language model the pipeline exceeded 90% WER (Sec. 5), close to the authors' later eigenlip baseline on the 13-hour corpus release, 95.9 ± 0.2% [[5]](#ref-5). The changed component, a comparison of geometric, eigenlip and autoencoder features with z-score normalisation in one GMM-HMM, is standard: Lan et al. had run the same kind of comparison with per-speaker z-scores and held-out speakers on read sentences, scored in visemes [[6]](#ref-6). The test-text language model is behind: of 20 earlier visual-only sentence recognisers, 5 name training-set or external language-model text, 5 use no external word model, and none states text that includes the test sentences (Appendix). The conclusion that eigenlips plus deep features is best (Sec. 6) does not survive the paper's own intervals: three other configurations lie within 3.1 points, all selected on the test partition<!--calc-->.

## Against the field, component by component

### M06 Processing: visual feature family and normalisation

**Usual approach:** hand-crafted shape or appearance features, speaker-normalised, decoded by HMMs and compared on the same recordings: Lan et al. tested seven feature sets, AAM against DCT, with per-speaker z-scores and 12 held-out-speaker folds on read sentences, reporting viseme accuracy [[6]](#ref-6). The target repeats that design and takes its normalisation from that paper (Sec. 5).

**State of the art:** learned front ends pre-trained on English and fine-tuned on Spanish, 58.4 ± 1.0% WER on the LIP-RTVE speaker-independent test (2024) [[4]](#ref-4).

Every cell of Table 2 shares data, labels and language model, but the ranking is not resolved: the combination's gain over deep features alone, 23.7 ± 6.4 against 31.7 ± 7.3, is not significant by the authors' own statement (Sec. 5). The per-utterance collapse of deep features (46.6 to 72.4 raw) is offered as a possible lighting effect (Sec. 5), untested. Verdict: standard.

### M07 Language model: text the decoder may use

**Usual approach:** of 20 earlier visual-only recognisers of open sentence text with a word-level result, 10 use a word language model without stating its text, 5 name training-set or external text, 5 use no external or word-level model, and none states text that includes the test sentences (Appendix). The target estimates its model "only from the text included in the test partition" (Sec. 5).

**State of the art:** the best Spanish visual-only result on the same broadcast source uses the released character language model of Ma et al. (2024) [[4]](#ref-4); the LIP-RTVE baseline used about 80k sentences of other RTVE news programmes [[5]](#ref-5).

Only one prior states that the test sentences are kept out, a trigram from 5000 RM sentences held out from the recorded set [[7]](#ref-7); others name training-set text [[8]](#ref-8), training-set video subtitles [[9]](#ref-9) or LibriSpeech and LRS2 pre-train text [[10]](#ref-10) without stating test overlap. The authors state the restriction openly as a way to compare features when open decoding fails (Sec. 5), but the drop from above 90% to 23.7% WER then measures how much the 120-sentence model narrows the search, not lip reading<!--calc-->. Verdict: behind, against the best comparable work [[8]](#ref-8).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Spanish newscast speech | Voiced read or broadcast speech | – | standard |
| M02 Training-only supervision | Phoneme units and word transcripts | Text transcripts | – | standard |
| M03 Training and adaptation | Monophone GMM-HMM; PCA and autoencoder on mouth crops | Recogniser trained on the target corpus only | – | standard |
| M04 Use-time action | Offline, video only, voiced speech | Voiced speech, video only | – | standard |
| M05 Sensors | Broadcast video, 32x16 mouth crop | Camera, mouth region | – | standard |
| M06 Processing and decoding | Geometric, eigenlip and autoencoder features; z-scores; delta-delta; 2-state HMM | Hand-crafted features, speaker-normalised, in an HMM | – | standard |
| M07 Lexicon and LM | Word LM from the 120 test sentences | Word LM, text source mostly unstated (10) | External character LM, 58.4% SI WER [[4]](#ref-4) | behind |
| M08 Output | Spanish word sequence | Word sequence | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | RTVE database transcriptions | Corpus transcriptions | – | standard |
| M12 Evaluation | Held-out speakers, 120 test utterances, bootstrap intervals, no development set | Held-out speakers, WER | – | standard |
| M13 Device and cost | None (offline study) | – | – | not applicable |

## Where the claims outrun the evidence

- **Best representation.** Sec. 6 concludes that eigenlips plus deep features "provide the best approach to interpret speech visually". Table 2 scores 56 configurations on one 120-utterance test partition with no development set<!--calc-->; the winner's interval, 17.3 to 30.1, overlaps geometric plus eigenlips (26.1 ± 6.2, 26.6 ± 6.0) and the per-utterance combination (26.8 ± 7.2)<!--calc-->. The authors concede non-significance only against deep features alone (Sec. 5).
- **Closed-set transfer.** Every feature verdict assumes the test-sentence language model; the open-model figure is only "greater than 90%" for unnamed features (Sec. 5).
- **Test-speaker statistics.** Per-speaker z-scores use "all the utterances of a speaker" (Sec. 5), so test utterances are normalised with the test speaker's own test data, which assumes the speaker is known at test, as in Lan et al. [[6]](#ref-6).

## What the field needs next

- M07: rerun the feature comparison with a language model from external newscast text, as the later corpus release provides [[5]](#ref-5).
- M12: choose configurations on a development partition and compare them with paired bootstrap tests.
- M06: retest learned features with normalisation statistics that exclude the decoded utterance.

## Questions for the authors

- Was the autoencoder trained with test speakers' frames (Sec. 4.3)?
- How were the language-model weight and insertion penalty chosen, and on which partition?
- Is the lexicon restricted to the test words?
- Why does Table 1 list 57 speakers while the partitions hold 43 and 13?

## Appendix: literature search

**M07, continuous-lipreading-language-model-text-source.** Inclusion rule: visual-only machine lip-reading recognisers that decode open sentence text (read, broadcast or in-the-wild sentences; not digit strings, letters, GRID command sentences or phrase classification) and report a word-level result, from the candidates whose record names a camera modality, a lip-reading or visual speech recognition term, an HMM, GMM or Kaldi recogniser and continuous, sentence, connected or large-vocabulary speech, plus the decoders the target cites and a whole-collection main-text keyword scan for language models tied to test data; versions merged by real title; dated against 2021-03 (prior before 2020-09, [concurrent] 2020-09 to 2021-09, [later] after). Audio-lattice rescoring is not visual-only decoding; viseme- or phone-level results do not count.

- Counts: 119 unique studies slot-filled for this component; 124 unique candidates matching the HMM population pattern (keyword matches), a further sentence-corpus pattern scan (LRS, LRS2, LRS3, LSVSR, TCD-TIMIT) and 33 further records from the main-text keyword scan, every one decided; decoders cited by the target added. Included: 20 prior, 3 [concurrent], 5 [later].
- Design labels over the 20 prior recognisers (confirmed, unique studies): word language model, text source not stated 10; training-set or external text 5 (test sentences stated as kept out only in [[7]](#ref-7); also [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10)); no external or word-level language model 5; text that includes the test sentences 0. [[6]](#ref-6) reports viseme accuracy only and is excluded.
- Main-text keyword scan for a language model or n-gram tied to test sentences: 30 sampled matches read at the matching passage; no earlier camera lip-reading recogniser estimates its language model from test sentences. Known-item recall 1.0 (5 of 5 cited decoders present in the collection).
- Read at the deciding passages: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3), [[2]](#ref-2) (prior); [[5]](#ref-5), [[4]](#ref-4) ([later]).

**M06, visual feature family and normalisation.** No count is given for this component; the verdict rests on the prior read in full, [[6]](#ref-6), which the target cites for its normalisation (Sec. 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Analysis of Visual Features for Continuous Lipreading in Spanish.” *Proc. IberSPEECH 2021*, 2021, 220-224. doi:[10.21437/IberSPEECH.2021-47](https://doi.org/10.21437/IberSPEECH.2021-47). arXiv:[2311.12468](https://arxiv.org/abs/2311.12468). Target. [wiki: doi-10.21437-iberspeech.2021-47](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-iberspeech.2021-47/article.md) [wiki: arxiv-2311.12468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12468/article.md)
2. <a id="ref-2"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proc. 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISIGRAPP 2017)*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Prior; continuous Spanish lip reading on AV@CAR, 19 speakers; the target cites its extended chapter version. [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)
3. <a id="ref-3"></a>Fernandez-Lopez, A., Martinez, O., Sukno, F. M. “Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database.” *12th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2017)*, 2017, 208-215. doi:[10.1109/FG.2017.34](https://doi.org/10.1109/FG.2017.34). arXiv:[1704.08028](https://arxiv.org/abs/1704.08028). Prior; VLRF Spanish corpus with a visual-only recogniser, cited by the target. [wiki: arxiv-1704.08028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08028/article.md)
4. <a id="ref-4"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Later; same authors; best LIP-RTVE speaker-independent video-only result. [later] [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
5. <a id="ref-5"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild.” *Proceedings of the Thirteenth Language Resources and Evaluation Conference (LREC 2022)*, 2022, 2750-2758. arXiv:[2311.12457](https://arxiv.org/abs/2311.12457). Later; same authors; the extended 13-hour release of the same broadcast source, with GMM-HMM baselines. [later] [wiki: lrec22-liprtve](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-liprtve/article.md) [wiki: arxiv-2311.12457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12457/article.md)
6. <a id="ref-6"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010, paper S7-3. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> Prior; cited by the target as the source of its z-score normalisation; reports viseme accuracy only. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
7. <a id="ref-7"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *Proc. Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 127-131. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Prior; cited by the target; language model trained on sentences held out from the recorded set. [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
8. <a id="ref-8"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Proc. Interspeech 2017*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior; not cited by the target. [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
9. <a id="ref-9"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; language model from the subtitles of the training-set source videos. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
10. <a id="ref-10"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition With A Hybrid CTC/Attention Architecture.” *2018 IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; language model from LibriSpeech and LRS2 pre-train transcriptions. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)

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
- [`components/M07/continuous-lipreading-language-model-text-source.csv`](../../components/M07/continuous-lipreading-language-model-text-source.csv): M07 topic "continuous-lipreading-language-model-text-source", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.
- [Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement](../correlating-subword-articulation-with-lip-shapes-for-embedding-aware-audio-visual-speech-enhancement/) (2021). No shared test exists; over its own word-level lip-reading baseline the audio-visual embedding adds 0.13 PESQ at -5 dB. Its place labels and fusion had precursors; the early-fusion test is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
