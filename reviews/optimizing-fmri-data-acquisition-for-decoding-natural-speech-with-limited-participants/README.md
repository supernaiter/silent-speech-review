# Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants

Louis Jalouzot, Alexis Thual, Yair Lakretz, Christophe Pallier, Bertrand Thirion. arXiv preprint, 2025. [arXiv:2505.21304](https://arxiv.org/abs/2505.21304)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to Moth stories, 6 to 16.5 h each | Listening datasets |  | ● Standard (LeBel data; eight participants, three with extra stories (Sec. 2.1).) |
| M02 Teacher signal | Sentence embeddings of transcript with context | Language-model features of the transcript |  | ● Standard (LLM2Vec chosen among several embedding models (Sec. 3.1).) |
| M03 Train / calibrate | Per-participant and pooled decoders; shared-story share varied | Training amount stated, not analysed | 26 of 35 | ▲ Ahead (Share of training stories across participants varied in one pooled decoder; 0 of 35 earlier decoders vary it (Appendix). Scaling and pooling follow Tang et al. and Défossez et al.) |
| M04 Use-time act | Perception only, offline | Perception or production |  | ● Standard (Heard stories at training and test.) |
| M05 Sensing | 3T fMRI; 4096 voxels by encoding score | fMRI with voxel selection |  | ● Standard (Voxels chosen on training and validation data (Sec. 2.1).) |
| M06 Decoding | Contrastive loss, chunk ranking | Classification into fixed classes | 5 of 13 | ● Standard (BP-GPT added an fMRI-to-text contrastive term on the same data earlier [@chen2024bpgpt]; contrastive ranking from MEG and EEG [@defossez2023].) |
| M07 Runtime aids | No language model; closed candidate set | No language model |  | ● Standard (About 2000 test chunks per fold.) |
| M08 Output | Ranked chunk identity | Text or class labels |  | ● Standard (No text is generated (Sec. 5).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Transcripts; run-disjoint splits | Held-out runs or stories |  | ● Standard (Retrieval set drawn from the test split (Sec. 2.1).) |
| M12 Evaluation | Top-10 retrieval, 5 or 15 folds | Per-participant cross-validation |  | ● Standard (Seeds not reported; hyperparameters tuned on cross-validated top-10 of subjects 1-3 (Sec. 2.1).) |
| M13 Hardware & limits | 3T laboratory, eight healthy listeners | Laboratory |  | ● Standard (Code promised on publication (Sec. 2.1).) |

</details>

## Verdict

None of the 13 earlier fMRI language decoders reports top-k chunk retrieval on the LeBel data (Appendix), so the headline of the paper [[1]](#ref-1), a mean top-10 of 27% among about 2000 held-out chunks with 13.5 h of training data per participant, has no like-for-like predecessor or successor; the nearest same-data ranking scores, a time-point identification percentile rank of 0.85–0.91 within one test story [[2]](#ref-2) and the authors' 1.6% rescoring of BrainLLM [[3]](#ref-3), a model not trained for retrieval, do not convert to it. In training (M03), varying the share of training stories across participants inside one pooled decoder is ahead: none of 35 earlier non-invasive speech or language decoders does so (Appendix), and the null effect holds in three participants and two model sizes (Fig. 5). The scaling curve and the pooled model with a per-subject first layer are standard [[2]](#ref-2), [[4]](#ref-4); as the authors note (Sec. 4), the null pooling result runs against MEG pooling gains [[4]](#ref-4). The contrastive decoder (M06) is standard, and its first-use claim (Sec. 3.1) overlooks BP-GPT [[5]](#ref-5), which trained an fMRI-to-text contrastive term on the same participants a year earlier. The deep-phenotyping advice has no fixed-budget test of its own (Fig. 4); Tang and Huth [[6]](#ref-6) found cross-participant transfer better than within-participant decoding only below 2 h of goal-participant story data, which bounds the advice rather than contradicting it.

## Against the field, component by component

### M03 Training: data per participant, pooling and shared stimuli

**Usual approach:** Of 35 earlier non-invasive speech or language decoders that state their training amount, 26 do not analyse decoding against it (Appendix). Four analyse it within participants [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8); three vary the number of training participants [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10); Tang and Huth [[6]](#ref-6) compare cross-participant transfer with within-participant decoders at equal goal-participant data. None of the 35 varies the share of training stimuli inside one pooled decoder (Appendix).

**State of the art:** Cephalonauts One (2026) [[11]](#ref-11) [later], same group, scales to 30 h per subject with top-10 among 2000 audio segments rising to 22.3–27.3% without saturation (Fig. 3), on other data.

The curve reaches 13.5 h without a plateau (Sec. 3.1), where Tang et al. found decoding "plateaued after 7 scanning sessions" on the same participants (Extended Data Fig. 7), which suggests the plateau reflects their decoder, not the data. BrainLLM had found win rates on 8 Huth and 28 Narratives participants (dataset mean 21 minutes) "very close when using the same training data size" (Appendix of [[3]](#ref-3)). The pooling test is conservative (best of 255 combinations, Fig. 4; tuning in the pooled setup, Sec. 2.1) but narrow: about 4 h of training data per participant and no functional alignment. The overlap test (subjects 1-3, about 4.5 h each, 0% to 100% shared stories, Sec. 2.2; Fig. 5) is the new design; the nearest priors vary the kind of alignment stimuli, story or movie [[6]](#ref-6), or convert visual codes without shared stimuli [[12]](#ref-12), not the share of training stories. Verdict: ahead by design; scaling and pooling are standard.

### M06 Decoding: contrastive retrieval of sentence embeddings

**Usual approach:** Of 13 earlier fMRI decoders of speech or language content, 5 classify into fixed classes and 1 adds a brain-to-text contrastive term (Appendix). The paper moves the contrastive chunk ranking of Défossez et al. [[4]](#ref-4) from MEG and EEG to fMRI and text.

**State of the art:** No later study in the population reports chunk retrieval on the LeBel stories (Appendix); Cephalonauts One (2026) [[11]](#ref-11) [later] keeps the loss on other data.

Against "the first successful decoding of natural speech from fMRI data using a contrastive objective" (Sec. 3.1), BP-GPT [[5]](#ref-5) "incorporated a contrastive loss to align the fMRI prompt with the text prompt" on LeBel participants (Sec. 1); MapGuide [[13]](#ref-13) contrasts only fMRI with masked fMRI. The first-use claim holds only for a contrastive loss used alone with retrieval scoring. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to Moth stories, 6 to 16.5 h each | Listening datasets | – | standard |
| M02 Training-only supervision | Sentence embeddings of transcript with context | Language-model features of the transcript | – | standard |
| M03 Training and adaptation | Per-participant and pooled decoders; shared-story share varied | Training amount stated, not analysed (26) | – | ahead |
| M04 Use-time action | Perception only, offline | Perception or production | – | standard |
| M05 Sensors | 3T fMRI; 4096 voxels by encoding score | fMRI with voxel selection | – | standard |
| M06 Processing and decoding | Contrastive loss, chunk ranking | Classification into fixed classes (5) | – | standard |
| M07 Lexicon and LM | No language model; closed candidate set | No language model | – | standard |
| M08 Output | Ranked chunk identity | Text or class labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Transcripts; run-disjoint splits | Held-out runs or stories | – | standard |
| M12 Evaluation | Top-10 retrieval, 5 or 15 folds | Per-participant cross-validation | – | standard |
| M13 Device and cost | 3T laboratory, eight healthy listeners | Laboratory | – | standard |

## Where the claims outrun the evidence

- The 27% against 1.6% gap (Fig. 2) sets a retrieval-trained decoder against generation embeddings scored on one split for subjects 1-4 with a rebuilt ground truth (Sec. 3 Baseline); the authors note BrainLLM "has not been trained for retrieval".
- Hyperparameters maximise "the cross-validated top-10 accuracy on a subset of subjects (subjects 1, 2, and 3)" (Sec. 2.1), the subjects behind the headline; if those folds include test folds, the headline is selected on test data.
- "Our decoders better model syntactic than semantic features" (Abstract) compares POS-tag edit distance with a GloVe bag of content words (Sec. 3.3.2), so the steeper profile ranks the measures, not the decoder.
- The authors grant their findings "may not be for larger cohorts" (Sec. 5), yet the Fig. 5 single-subject baseline at 4.5 h is not reported.

## What the field needs next

- M03: one scanning budget split over one, three or eight participants, pooled with and without functional alignment.
- M06: BP-GPT, BrainLLM and this decoder on identical LeBel splits and one retrieval score, with repeated seeds.
- M12: hyperparameter search on folds kept apart from those that report the headline.

## Questions for the authors

- Is the cross-validated top-10 of the hyperparameter search computed on validation or on test folds?
- What single-subject top-10 do subjects 1-3 reach at 4.5 h, and how large is the seed spread next to Fig. 5?

## Appendix: literature search

- Setting: decoders of speech or language content from non-invasive brain recordings, any task. Target first public 2025-05 (arXiv v1, 27 May 2025); prior before 2024-11-27, [concurrent] 2024-11-27 to 2025-11-27, [later] after. Versions of one study count once. Same group: prior Thual et al. 2022 and 2023 and Aggarwal et al. 2024 (cited by the target; excluded as alignment-only, visual or non-language decoders); [later] [[11]](#ref-11). Target reference list: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4) and [[6]](#ref-6) (prior through its CCN 2024 version) cited; [[5]](#ref-5), [[13]](#ref-13) and [[12]](#ref-12) not cited.
- M03 noninvasive-language-decoder-training-data-scale (topic table extended to this target's window). Inclusion rule: non-invasive speech or language decoders whose text states the training amount; designs: amount stated only, within-participant analysis, number of training participants varied, training-stimulus overlap across participants varied. Slot filled 1,526 unique studies (field-wide); keyword matches 131 unique studies (main text). Prior before 2024-01: 27 included (stated only 21, within-participant 3, participants varied 3). Added for 2024-01 to 2024-11: 4 included (stated only 3; amount analysis with participant scope not stated 1, Chisco), 3 excluded (clinical-state decoder, review, motor imagery). Added from the target's references and the M06 topic: BrainLLM (within-participant), MapGuide and BP-GPT (stated only), Tang and Huth (cross-participant transfer at equal goal data, alignment stimuli varied). Prior population 35 (confirmed design counts): stated only 26, within-participant 4, scope not stated 1, participants varied 3, cross-participant transfer 1, share of training stimuli varied in one pooled decoder 0; 0 unclassified. [Concurrent]: d'Ascoli et al. 2024-12 and 3 others. Out-of-setting precedent: [[12]](#ref-12) (vision, no shared stimuli). Keyword search for shared or overlapping stimuli over the whole collection: 68 matches, none a decoder first public before 2024-11-27 that varies the share of training stimuli; known-item recall 1.0 (Tang and Huth). Known-item recall of the keywords 0.67 (BrainLLM found through the reference list). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6), [[11]](#ref-11) [later], target.
- M06 fmri-language-decoder-training-objective. Inclusion rule: decoders of speech or language content from fMRI, alone or with EEG; design: the training objective. Slot filled 7,345 unique studies (field-wide); keyword matches 95 unique studies (fMRI entries naming decoding, reconstruction, retrieval, text or language models). Prior: 13 included (confirmed design counts): classification 5, regression to embeddings 3, encoding-model likelihood 2, generation loss 2, brain-to-text contrastive term 1, contrastive objective alone with candidate ranking 0; excluded as visual-stimulus decoders, reviews, commentaries, vocal-tract MRI or analyses without a content decoder; versions merged; 2025 and later entries [concurrent] or [later]. Top-k chunk retrieval on the LeBel stories: 0 of 13; time-point identification rank on the LeBel test story: 1 ([[2]](#ref-2)). Cross-signal precedent: [[4]](#ref-4) (MEG, EEG). Read: [[5]](#ref-5), [[13]](#ref-13), [[3]](#ref-3), [[4]](#ref-4), [[11]](#ref-11) [later], target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jalouzot, L., Thual, A., Lakretz, Y., Pallier, C., Thirion, B. “Optimizing fMRI Data Acquisition for Decoding Natural Speech with Limited Participants.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.21304](https://doi.org/10.48550/arXiv.2505.21304). arXiv:[2505.21304](https://arxiv.org/abs/2505.21304). Target; arXiv v1. [wiki: arxiv-2505.21304](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.21304/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; deciding prior for M03 (same LeBel data). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
3. <a id="ref-3"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8, 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). Prior (arXiv 2023-11, as BrainLLM); deciding prior for M03 and M06; the target's comparison baseline. [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
4. <a id="ref-4"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; deciding prior for M03 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
5. <a id="ref-5"></a>Chen, X., Du, C., Liu, C., Wang, Y., He, H. “Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.07840](https://doi.org/10.48550/arXiv.2405.07840). arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). Prior; deciding prior for M06 (fMRI-to-text contrastive term on the LeBel data). [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
6. <a id="ref-6"></a>Tang, J., Huth, A. G. “Semantic language decoding across participants and stimulus modalities.” *Current Biology*, 2025, 35(5), 1023-1032.e6. doi:[10.1016/j.cub.2025.01.024](https://doi.org/10.1016/j.cub.2025.01.024). Prior (first public as a CCN 2024 conference paper, 2024-08); deciding prior for M03. [wiki: pmc-11903136-crosssemdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-crosssemdec/article.md) [wiki: pmc-11903136-cub](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-cub/article.md) [wiki: pmc-pmc11903136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11903136/article.md)
7. <a id="ref-7"></a>Dash, D., Ferrari, P., Malik, S., Montillo, A., Maldjian, J. A., Wang, J. “Determining the Optimal Number of MEG Trials: A Machine Learning and Speech Decoding Perspective.” *Brain Informatics (BI 2018), Lecture Notes in Computer Science*, 2018, 163-172. doi:[10.1007/978-3-030-05587-5_16](https://doi.org/10.1007/978-3-030-05587-5_16). Prior; M03. [wiki: pmc-6876632-megtrials](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6876632-megtrials/article.md)
8. <a id="ref-8"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7(6), e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; M03. [wiki: pmc-5474698-vowelst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-vowelst/article.md)
9. <a id="ref-9"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
10. <a id="ref-10"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *AAAI Conference on Artificial Intelligence*, 2022. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; M03 (training set enlarged by subjects). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
11. <a id="ref-11"></a>Collas, A., Jalouzot, L., Ilinca, G., Caris, C., Valabrègue, R., Hassayoune, A., et al. “Cephalonauts One: A deep fMRI dataset for decoding naturalistic speech in the human brain.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.03558](https://doi.org/10.48550/arXiv.2610.03558). arXiv:[2610.03558](https://arxiv.org/abs/2610.03558). Later; same group; nearest later result for M03 and M06. [later] [wiki: arxiv-2610.03558-ceph1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.03558-ceph1/article.md) [wiki: arxiv-2610-03558-cephalonauts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610-03558-cephalonauts/article.md)
12. <a id="ref-12"></a>Wang, H., Ho, J. K., Cheng, F. L., Aoki, S. C., Muraki, Y., Tanaka, M., et al. “Inter-individual and inter-site neural code conversion without shared stimuli.” *arXiv preprint*, 2024. arXiv:[2403.11517](https://arxiv.org/abs/2403.11517). Prior; out-of-setting (visual) precedent for M03.
13. <a id="ref-13"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *Proceedings of NAACL 2024*, 2024. arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). Prior; M06 (InfoNCE between fMRI and masked fMRI). [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)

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
- [`components/M03/noninvasive-language-decoder-training-data-scale.csv`](../../components/M03/noninvasive-language-decoder-training-data-scale.csv): M03 topic "noninvasive-language-decoder-training-data-scale", every candidate paper with its decision (1526 slot-filled, 131 pattern match, usual design in 21, 7 read in full)
- [`components/M06/fmri-language-decoder-training-objective.csv`](../../components/M06/fmri-language-decoder-training-objective.csv): M06 topic "fmri-language-decoder-training-objective", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
