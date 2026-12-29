# Mind captioning: Evolving descriptive text of mental content from human brain activity

Tomoyasu Horikawa. Science Advances 11(45), eadw1464 (2025), first public as a bioRxiv preprint (2024). [DOI 10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464) · [bioRxiv 10.1101/2024.04.23.590673](https://doi.org/10.1101/2024.04.23.590673)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Viewing silent natural videos | Perceived or produced language |  | ● Standard (Decoders trained on viewing only.) |
| M02 Teacher signal | None beyond feature regression | None |  | ● Standard (No training-only target.) |
| M03 Train / calibrate | Per-subject ridge, 2,108 videos | Per-subject training |  | ● Standard (About 11.8 h of training data each.) |
| M04 Use-time act | Viewing and cued recall of videos | Perceived or produced language | 32 of 32 | ▲ Ahead (First text from visual recall; cue among references.) |
| M05 Sensing | 3T whole-brain fMRI | fMRI, EEG or MEG |  | ● Standard (Language network not needed.) |
| M06 Decoding | Linear map to all-layer LM features | Trained deep decoder |  | ● Standard (Kamitani-lab linear feature decoding.) |
| M07 Runtime aids | Masked-LM edit search on decoded features | Token decoder trained on brain data | 18 of 18 | ▲ Ahead (New search; later comparison on the same clips conflicting.) |
| M08 Output | Free English sentence | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Crowd captions, twenty per video | Stimulus transcript or caption |  | ● Standard (Recall cue drawn from the references.) |
| M12 Evaluation | Identification among 100 by feature correlation | Overlap or error metrics |  | ● Standard (Headline in the searched feature space.) |
| M13 Hardware & limits | Offline, no deployment | Offline model |  | ● Standard (Not a deployment study.) |

</details>

## Verdict

No earlier study reported results on this task or data when mind captioning appeared (bioRxiv, 2024-04; Appendix): text generated from fMRI picked the viewed video out of 100 candidates about 50% of the time and, for proficient subjects, the recalled video nearly 40% of the time (chance 1%), and it beat corpus retrieval re-run on the same decoded features on feature correlation (Figure S5B) [[1]](#ref-1); today a [later] study reports both 0.642 and 0.970 pairwise identification for the method on the same 72 clips against 0.951 for in-domain caption retrieval [[2]](#ref-2), so the ranking is unresolved. The text search (M07) is ahead by design: none of 40 earlier brain-to-language decoders builds a sentence by iterative masked-language-model edits scored against decoded sentence features (Appendix). Decoding recalled visual content into sentences (M04) is ahead as a first demonstration; 0 of the 40 did it (Appendix). The strongest confound is the recall cue: subjects read one of the video's captions before each recall, and that caption is among the scoring references (Methods). The claim to surpass existing approaches rests on discriminability and on feature correlation in the space the search optimises; the author states that both re-run baselines reach higher raw scores on precision-oriented metrics such as BLEU, which he attributes to less varied wording (Figure S6, added after v1).

## Against the field, component by component

### M07 Text production: iterative masked-LM edit search against decoded features

**Usual approach:** 7 of the 8 earlier decoders trained on viewing feed decoded features to a trained caption or language decoder [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) and 1 retrieves the nearest of 3.1 million captions [[6]](#ref-6); across all 40 earlier decoders, 18 train a token decoder on brain data (Appendix). Mind captioning edits a sentence from an empty start for 100 iterations, keeping candidates whose features best match the decoded ones.

**State of the art:** unresolved as of 2026; on the same 72 clips a [later] study gives in-domain caption retrieval 0.951 pairwise identification (chance 0.5) and the iterative method 0.642 in one table but 0.970 in another [[2]](#ref-2).

Scoring text against brain-decoded features was not new: 2 of the 40 rank language-model proposals by their match to decoded word embeddings [[7]](#ref-7), [[8]](#ref-8), as does the [concurrent] MapGuide [[9]](#ref-9); a masked language model had filled single words from brain data [[10]](#ref-10), and iterative optimisation against decoded features is this lineage's image-reconstruction design [[11]](#ref-11). New is the sentence-level edit search with no caption corpus or trained captioner; with an untrained masked language model it falls short (fig. S3B). Ahead by design; its gain is shown on discriminability and feature correlation, not on surface metrics.

### M04 Use-time task: recall of visual content decoded into text

**Usual approach:** 32 of 40 earlier decoders decode perceived or produced language and 8 of 40 decode viewed images or videos (Appendix). The closest priors are a listening-trained decoder tested on imagined story telling and silent films [[12]](#ref-12) and the author's earlier decoding of imagined and dreamed content into object labels [[13]](#ref-13), [[14]](#ref-14); none produced sentences.

**State of the art:** as of 2026, no later study reports text from visual recall (Appendix).

Viewing-trained decoders transfer to recall, even single-trial (Fig. 4F): ahead as a first demonstration. Decoding the cue-reading period stays near chance for most subjects except S2 (fig. S12D), which the author offers against a cue effect while conceding the cue may have influenced imagery activity [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing silent natural videos | Perceived or produced language | – | standard |
| M02 Training-only supervision | None beyond feature regression | None | – | standard |
| M03 Training and adaptation | Per-subject ridge, 2,108 videos | Per-subject training | – | standard |
| M04 Use-time action | Viewing and cued recall of videos | Perceived or produced language (32) | – | ahead |
| M05 Sensors | 3T whole-brain fMRI | fMRI, EEG or MEG | – | standard |
| M06 Processing and decoding | Linear map to all-layer LM features | Trained deep decoder | – | standard |
| M07 Lexicon and LM | Masked-LM edit search on decoded features | Token decoder trained on brain data (18) | – | ahead |
| M08 Output | Free English sentence | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Crowd captions, twenty per video | Stimulus transcript or caption | – | standard |
| M12 Evaluation | Identification among 100 by feature correlation | Overlap or error metrics | – | standard |
| M13 Device and cost | Offline, no deployment | Offline model | – | standard |

## Where the claims outrun the evidence

- **Superiority depends on the metric.** The 50% figure is stated only for feature correlation (Fig. 2E), computed with the model whose features the search maximises; the baselines lead on BLEU-type scores [[1]](#ref-1).
- **Recall scored against the cue.** Cue descriptions were taken from each video's twenty captions, and identification compares the output with all twenty [[1]](#ref-1); no score without the cue caption is reported.
- **"Non-verbal thought" and aphasia.** All six subjects were healthy and every recall was prompted by a sentence [[1]](#ref-1); the aphasia claim rests on a language-network ablation in healthy brains (Fig. 3H).
- **Pipeline tuned on a pre-exposed subject.** Parameters were set on S1, who had seen the stimuli several times; S1 stays in every average [[1]](#ref-1).

The author's own caveats deserve credit: the output is an interpretive interface, not a reconstruction, and success may rest on biases toward typical scenes [[1]](#ref-1).

## What the field needs next

- M04 and M11: recall with non-verbal cues, or scoring without the cue caption, on the same 72 videos.
- M07: the released iterative outputs, in-domain retrieval and a captioner under one stated scorer independent of the search features, plus human ratings.
- M07: controlled role-reversed and atypical scenes, the author's own proposed next step (Discussion).

## Questions for the authors

- What is identification among 100 with BERTScore or CIDEr instead of feature correlation?
- How much does recall identification fall when the cue caption is removed from the references?
- How much do results vary across the five random restarts, and how do the averages change without S1?

## Appendix: literature search

Population for both topics: brain-signal decoders with multi-word language output, any recording modality and task, versions merged, first public before 2023-10: the 32 prior studies of the brain-signal language-decoder population, the three prior visual-caption decoders cited by the target [[6]](#ref-6), [[5]](#ref-5), [[15]](#ref-15), and five further prior language decoders [[3]](#ref-3), [[16]](#ref-16), [[17]](#ref-17), [[18]](#ref-18), [[19]](#ref-19), 40 studies, one label per study and topic. The five further decoders and Huang et al. (Neural Networks) carry labels from their abstracts and titles. Timing: prior = first public before 2023-10; [concurrent] 2023-10 to 2024-10 (target first public 2024-04, bioRxiv v1); [later] after 2024-10.

**M07 / iterative-masked-lm-text-search-against-decoded-features.** Inclusion rule: the population above; design compared is the step that turns brain-derived representations into text; candidates scored against decoded embeddings count as decoded-feature scoring even with autoregressive proposals; a language model used only for training targets does not count. Counts: 119 unique studies slot-filled; 688 unique keyword matches for the population. Design labels (of 40): token decoder trained on brain data 18; closed-set classification 9; caption or language decoder conditioned on decoded features 9 (7 of the 8 decoders trained on viewing); proposals scored against decoded embeddings 2; proposals scored by an encoding model 1; caption-corpus retrieval 1; iterative masked-LM edit search 0. Outside the population: single-word masked-LM filling from brain data [[10]](#ref-10); image reconstruction by iterative optimisation against decoded features [[11]](#ref-11). Main-text keyword matches for masked-LM edit search over the whole collection: versions of the target only; recall sample of 5 keyword matches outside the population, none with the design. Read at the deciding passage: Tang et al. [[12]](#ref-12), Wang et al. [[8]](#ref-8), Brain2Word [[7]](#ref-7), Doerig et al. [[6]](#ref-6), Ferrante et al. [[5]](#ref-5) (prior); EmoMind, Table 2 and Appendix A.12 [[2]](#ref-2) (state of the art). Known-item recall: 6 of 6 (1.0).

**M04 / recalled-visual-content-to-text.** Inclusion rule: the same population; label is the use-time task whose brain activity is decoded; imagined story telling counts as language production; imagined or dreamed content decoded only into object labels [[13]](#ref-13), [[14]](#ref-14) is outside the population. Counts: 119 unique studies slot-filled; 688 unique keyword matches. Design labels (of 40): perceived or produced language 32 (one with a silent-film test); viewing images or videos 8; recall of visual content 0. Read at the deciding passage: Tang et al. [[12]](#ref-12) and Huang et al. [[4]](#ref-4) (prior). Known-item recall: 6 of 6 (1.0).

**Standing check.** The first public version (bioRxiv v1, 2024-04-26) states the same viewed and recalled identification values and compares only with the database search; the captioning-model baseline and the image-dataset comparison (figs. S6, S7) were added in later versions.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Horikawa, T. “Mind captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025, 11(45), eadw1464. doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). bioRxiv 10.1101/2024.04.23.590673, v1 posted 2024-04-26; values from v3 (2025-06-19), headline values identical in v1 [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md) [wiki: pmc-12588295-mindcap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588295-mindcap/article.md) [wiki: doi-10.1126-sciadv.adw1464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adw1464/article.md)
2. <a id="ref-2"></a>Mohammed, B. A., Gu, L., Fang, R. “EmoMind: Decoding Affective Captions from Human Brain fMRI.” *arXiv preprint*, 2026. arXiv:[2605.16739](https://arxiv.org/abs/2605.16739). values from v3 [later] [wiki: arxiv-2605.16739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.16739/article.md)
3. <a id="ref-3"></a>Matsuo, E., Kobayashi, I., Nishimoto, S., Nishida, S., Asoh, H. “Describing Semantic Representations of Brain Activity Evoked by Visual Stimuli.” *arXiv preprint*, 2018. arXiv:[1802.02210](https://arxiv.org/abs/1802.02210).
4. <a id="ref-4"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089–5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md)
5. <a id="ref-5"></a>Ferrante, M., Ozcelik, F., Boccato, T., VanRullen, R., Toschi, N. “Brain Captioning: Decoding human brain activity into images and text.” *arXiv preprint*, 2023. arXiv:[2305.11560](https://arxiv.org/abs/2305.11560).
6. <a id="ref-6"></a>Doerig, A., Kietzmann, T. C., Allen, E., Wu, Y., Naselaris, T., Kay, K., et al. “Semantic scene descriptions as an objective of human vision.” *arXiv preprint*, 2022. arXiv:[2209.11737](https://arxiv.org/abs/2209.11737). arXiv v1 2022-09-23; later versions retitled "Visual representations in the human brain are aligned with large language models"
7. <a id="ref-7"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
8. <a id="ref-8"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
9. <a id="ref-9"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *arXiv preprint*, 2024. arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). [concurrent] [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
10. <a id="ref-10"></a>Zou, S., Wang, S., Zhang, J., Zong, C. “Cross-Modal Cloze Task: A New Task to Brain-to-Word Decoding.” *Findings of the Association for Computational Linguistics: ACL 2022*, 2022, 648–657. doi:[10.18653/v1/2022.findings-acl.54](https://doi.org/10.18653/v1/2022.findings-acl.54).
11. <a id="ref-11"></a>Shen, G., Horikawa, T., Majima, K., Kamitani, Y. “Deep image reconstruction from human brain activity.” *PLOS Computational Biology*, 2019, 15(1), e1006633. doi:[10.1371/journal.pcbi.1006633](https://doi.org/10.1371/journal.pcbi.1006633). bioRxiv 10.1101/240317, 2017-12-28
12. <a id="ref-12"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744, 2022-09-29 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
13. <a id="ref-13"></a>Horikawa, T., Kamitani, Y. “Generic decoding of seen and imagined objects using hierarchical visual features.” *Nature Communications*, 2017, 8, 15037. doi:[10.1038/ncomms15037](https://doi.org/10.1038/ncomms15037).
14. <a id="ref-14"></a>Horikawa, T., Tamaki, M., Miyawaki, Y., Kamitani, Y. “Neural Decoding of Visual Imagery During Sleep.” *Science*, 2013, 340(6132), 639–642. doi:[10.1126/science.1234330](https://doi.org/10.1126/science.1234330).
15. <a id="ref-15"></a>Huang, W., Yan, H., Cheng, K., Wang, C., Li, J., Wang, Y., et al. “A neural decoding algorithm that generates language from visual activity evoked by natural images.” *Neural Networks*, 2021, 144, 90–100. doi:[10.1016/j.neunet.2021.08.006](https://doi.org/10.1016/j.neunet.2021.08.006).
16. <a id="ref-16"></a>Takada, S., Togo, R., Ogawa, T., Haseyama, M. “Generation of Viewed Image Captions From Human Brain Activity Via Unsupervised Text Latent Space.” *2020 IEEE International Conference on Image Processing (ICIP)*, 2020, 2521–2525. doi:[10.1109/ICIP40778.2020.9191262](https://doi.org/10.1109/ICIP40778.2020.9191262).
17. <a id="ref-17"></a>Mai, W., Zhang, Z. “UniBrain: Unify Image Reconstruction and Captioning All in One Diffusion Model from Human Brain Activity.” *arXiv preprint*, 2023. arXiv:[2308.07428](https://arxiv.org/abs/2308.07428).
18. <a id="ref-18"></a>Chen, J., Qi, Y., Wang, Y., Pan, G. “MindGPT: Interpreting What You See with Non-invasive Brain Recordings.” *arXiv preprint*, 2023. arXiv:[2309.15729](https://arxiv.org/abs/2309.15729).
19. <a id="ref-19"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *arXiv preprint*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030).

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
- [`components/M04/recalled-visual-content-to-text.csv`](../../components/M04/recalled-visual-content-to-text.csv): M04 topic "recalled-visual-content-to-text", every candidate paper with its decision (119 slot-filled, 688 pattern match, usual design in 31, 3 read in full)
- [`components/M07/iterative-masked-lm-text-search-against-decoded-features.csv`](../../components/M07/iterative-masked-lm-text-search-against-decoded-features.csv): M07 topic "iterative-masked-lm-text-search-against-decoded-features", every candidate paper with its decision (119 slot-filled, 688 pattern match, usual design in 18, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
