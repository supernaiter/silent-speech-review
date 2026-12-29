# Visual-Aware Speech Recognition for Noisy Scenarios

Balaji Darur, Karan Singla. EMNLP 2025, pp. 16698-16706. [doi:10.18653/v1/2025.emnlp-main.845](https://doi.org/10.18653/v1/2025.emnlp-main.845) (first public as [arXiv:2504.07229](https://arxiv.org/abs/2504.07229), April 2025)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Own VANS set: each AudioSet clip's soundtrack mixed into People's Speech | Noise unrelated to the picture; Luo et al. 2024 mixed scene audio |  | ● Standard (Luo et al. 2024 paired recorded scenes with their own noise.) |
| M02 Teacher signal | Transcript plus noise-class word | Transcripts |  | ● Standard (–) |
| M03 Train / calibrate | Conformer-CTC re-trained on 420 h; adapters, encoders frozen | Pretrained recogniser adapted |  | ● Standard (–) |
| M04 Use-time act | Spoken English, synthetic noise | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Scene video of the noise source, no talker | Lips, face or mouth | 69 of 69 | ● Standard (At least 16 earlier whole-frame or scene-context recognisers; Luo et al. 2024 filmed the noise source.) |
| M06 Decoding | Frozen CLIP and Conformer with adapters, self-attention fusion | Frozen speech model plus CLIP features |  | ● Standard (As AVFormer 2023.) |
| M07 Runtime aids | Not stated | Language model often used |  | ✕ Not reported (–) |
| M08 Output | Transcript plus noise-class token | Transcript |  | ● Standard (Audio-only class accuracy near chance.) |
| M09 Confirmation | Offline | – |  | – Not applicable (–) |
| M10 Correction | Offline | – |  | – Not applicable (–) |
| M11 Eval reference | VANS test (2K clips); LibriSpeech plus AudioSet at 0 dB | Public test sets |  | ● Standard (VANS not yet released.) |
| M12 Evaluation | WER and class accuracy, one run per row | Several SNRs, public benchmark |  | ● Standard (–) |
| M13 Hardware & limits | 453M with CLIP, 150M audio-only | – |  | ● Standard (CLIP cost flagged by the authors.) |

</details>

## Verdict

On its own test set, 44 AudioSet noise classes mixed into People's Speech at 10 dB, the headline model reaches 20.71% word error rate (WER) [[1]](#ref-1), behind the 16.64% that the earlier Whisper Large V3 reaches on the same clips with audio alone, a comparison the proceedings version added (Table 2) [[2]](#ref-2); the set has no outside results, so that gap stands today. No changed component is new in kind: whole-frame or scene video in place of the lips (M05) had at least 16 earlier recognisers [[3]](#ref-3), [[4]](#ref-4), the fusion (M06) repeats AVFormer's frozen speech model with injected CLIP features [[5]](#ref-5), and the data pipeline (M01) automates Luo et al.'s pairing of a filmed noise scene with its own sound [[6]](#ref-6). That pairing is the main confound: the picture labels the noise class and no talker is visible. The visual gain is 2.40 points over the matched audio-only model at 10 dB and 0.19 to 0.44 points on LibriSpeech <!--calc-->. The claims that visual training improves the audio pathway and beats scaling the model rest on one run each and are contradicted by the paper's own Table 2.

## Against the field, component by component

### M05 Sensors: scene video of the noise source instead of the speaker

**Usual approach:** Recognisers film the speaker: all 69 earlier audio-visual recognisers (to 2023) whose record names a filmed body site name the lips, face or mouth (Appendix). A second line uses whole frames or scenes as context: 16 earlier systems among those labelled for this review, from object and scene features [[3]](#ref-3), [[7]](#ref-7) to AVATAR [[8]](#ref-8), AVFormer [[5]](#ref-5), SynesLM [[9]](#ref-9) and EVA [[10]](#ref-10). The target's frames show only the noise source (Sec. 3), as Luo et al.'s did [[6]](#ref-6).

**State of the art:** On the paper's test set (2025), Whisper Large V3 with audio alone is best at every SNR from 20 to 0 dB, 16.64% against 20.71% at 10 dB; Gemini 1.5 Flash is best at -5, -10 and -20 dB; a model of the paper leads only at -15 dB, 78.53% against 78.76% (proceedings Table 2) [[2]](#ref-2).

Scene context was tested under degraded audio before, uncited by the target (References): Srinivasan et al. found models that "do not incorporate visual information when the audio signal has been corrupted" [[4]](#ref-4), then recovered masked words with images [[11]](#ref-11). Verdict: standard.

### M01 Data: noise taken from the clip that is shown

**Usual approach:** Test noise is unrelated to the picture: AVATAR draws AudioSet noise at random (Sec. 5.2) [[8]](#ref-8). The one earlier exception is Luo et al., who recorded 11 noise scenes on video and mixed their sound with LRS3 speech (Appendix) [[6]](#ref-6).

**State of the art:** Luo et al. (2024) report WER lower by up to 4.9% with "visual information synchronized with background noises" [[6]](#ref-6); VANS is the larger, automatically built instance, not yet released (Sec. 1).

Each clip has one noise label (Sec. 3.1), splits are class-balanced (Sec. 3.2), and frame and noise share a clip, so the visual stream reduces to a 44-way label. The authors concede the annotations "may not fully capture the complexity" of real environments (Limitations). Verdict: standard.

### M06 Fusion: frozen encoders joined by self-attention

**Usual approach:** For whole-frame context the recipe is a frozen speech model with adapters into which frozen CLIP features are projected [[5]](#ref-5); the target swaps in a Conformer-CTC encoder and a four-layer transformer (Sec. 4.1).

**State of the art:** AVFormer (2023) remains the template [[5]](#ref-5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own VANS set: each AudioSet clip's soundtrack mixed into People's Speech | Noise unrelated to the picture; Luo et al. 2024 mixed scene audio | – | standard |
| M02 Training-only supervision | Transcript plus noise-class word | Transcripts | – | standard |
| M03 Training and adaptation | Conformer-CTC re-trained on 420 h; adapters, encoders frozen | Pretrained recogniser adapted | – | standard |
| M04 Use-time action | Spoken English, synthetic noise | Voiced speech | – | standard |
| M05 Sensors | Scene video of the noise source, no talker | Lips, face or mouth (69) | – | standard |
| M06 Processing and decoding | Frozen CLIP and Conformer with adapters, self-attention fusion | Frozen speech model plus CLIP features | – | standard |
| M07 Lexicon and LM | Not stated | Language model often used | – | not reported |
| M08 Output | Transcript plus noise-class token | Transcript | – | standard |
| M09 Confirmation | Offline | – | – | not applicable |
| M10 Correction | Offline | – | – | not applicable |
| M11 Reference construction | VANS test (2K clips); LibriSpeech plus AudioSet at 0 dB | Public test sets | – | standard |
| M12 Evaluation | WER and class accuracy, one run per row | Several SNRs, public benchmark | Whisper Large V3, 16.64% WER on the VANS test at 10 dB [[2]](#ref-2) | standard |
| M13 Device and cost | 453M with CLIP, 150M audio-only | – | – | standard |

## Where the claims outrun the evidence

- **The noise-label result does not show that vision is needed.** Audio-only models reach 2.98% and 4.54% noise-class accuracy (Table 1), near the 2.27% chance of 44 balanced classes <!--calc-->. The noise is the clip's own soundtrack, so this points to a weak audio pathway for the final token; the authors write that it "proves our hypothesis" (Sec. 5.1).
- **Most of the gain is fine-tuning.** Audio-only adaptation takes WER from 26.99% to 23.11% at 10 dB; video adds the step to 20.71% (Table 1).
- **Audio-only inference.** Trained with video and tested without, the model scores 22.29% against 23.11%, a 0.82-point gap from one run each <!--calc-->, which carries the claim of "a more nuanced understanding of complex acoustic environments" (Sec. 5.1).
- **The proceedings text contradicts its Table 2.** The uniform-SNR model is said to win "below -5 dB", yet the fixed-SNR model is better at -10 and -15 dB (65.70% against 68.52%, 78.53% against 80.48%); fixed-SNR models are said to be better "at higher SNR values", yet they are worse at 20, 15 and 10 dB <!--calc-->. Below 0 dB the uniform model ranks fourth, third, third and second <!--calc-->, and at 20 and 15 dB third behind both Whisper models (at 5 dB it ties Whisper Medium for second). "More effective than scaling model size alone" stands beside Whisper Large V3 at 16.64%, a gap the authors attribute to Whisper's data and compute (Sec. 5.1). Sec. 5.2 cites the ablation rows one off.

## What the field needs next

- M01: test clips with visible talkers, off-screen or multiple noise sources, and mismatched frames.
- M05: scene frames plus lip video against lip video alone on the same clips.
- M12: a strong recogniser fine-tuned with and without the scene stream, with repeated runs.

## Questions for the authors

- How does accuracy change when the frame shows a source other than the one heard?
- Why does an audio-only model trained to emit the noise class stay near chance?
- Was the same text normaliser applied to Whisper, Gemini and your models?

## Appendix: literature search

- M05, topic avsr-scene-context-video (also used for M01). Inclusion rule: audio-visual speech recognisers among the 371 unique studies whose record names audio-visual speech recognition (slot-filled 7,329 unique studies for M05), plus decoders the target cites and multimodal or visual-context recognisers that the collection lacks, dated against 2025-04 (prior before 2024-10; [concurrent] 2024-10 to 2025-10; [later] after 2025-10). Whole population: 145 recognisers dated to 2023; 69 record a filmed body site, all 69 the lips, face or mouth (slot-filled); 76 record none. Labelled subset: the 50 studies besides the target whose main text names whole frames, visual or background scenes, noise sources or CLIP (keyword matches), plus 12 cited additions, each labelled by visual input and source of the test noise; versions merged by real title. Prior, 35: lips, face or mouth 18 (including AV-HuBERT and AVEC, cited by the target, and Huang and Kingsbury 2013); whole frames or scenes for spoken content 16 (AVATAR, AVFormer, Peng et al. 2023, SlideAVSR, SynesLM, EVA; added: Miao and Metze 2016, Sun et al. 2016, Gupta et al. 2017, Palaskar et al. 2018, Caglayan et al. 2019, Srinivasan et al. 2019, 2020a, 2020b, Ghorbani et al. 2020, Chang et al. 2023); scene video of the noise source with its own sound 1 (Luo et al. 2024). [concurrent]: whole frames 3 (VHASR, BPO-AVASR, Chinese-LiPS), lips 3. [later]: whole frames 3, lips 7. Excluded 11 (perception studies, enhancement, captioning, synthesis, wake-word spotting). Usual design: lips, face or mouth, 69 of 69 (slot-filled). Read: [[8]](#ref-8), [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10) (prior); [[6]](#ref-6), [[4]](#ref-4), [[11]](#ref-11) (prior, at the abstract). Known-item recall 0.5 (2 of 4 cited audio-visual recognisers the collection holds; the two missed lip-based ones, AV-HuBERT and AVEC, were labelled as cited works and are among the 18).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Darur, B., Singla, K. “Visual-Aware Speech Recognition for Noisy Scenarios.” *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2025, 16698-16706. doi:[10.18653/v1/2025.emnlp-main.845](https://doi.org/10.18653/v1/2025.emnlp-main.845). arXiv:[2504.07229](https://arxiv.org/abs/2504.07229). Target. First public as arXiv:2504.07229v1 (9 April 2025). [wiki: arxiv-2504.07229](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.07229/article.md)
2. <a id="ref-2"></a>Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., Sutskever, I. “Robust Speech Recognition via Large-Scale Weak Supervision.” *International Conference on Machine Learning (ICML)*, 2023. arXiv:[2212.04356](https://arxiv.org/abs/2212.04356). Prior; Whisper, whose Large V3 checkpoint the target evaluates on its own test set (standing).
3. <a id="ref-3"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Interspeech 2016*, 2016. doi:[10.21437/Interspeech.2016-412](https://doi.org/10.21437/Interspeech.2016-412). Prior; object and scene features of open-domain video (M05).
4. <a id="ref-4"></a>Srinivasan, T., Sanabria, R., Metze, F. “Analyzing Utility of Visual Context in Multimodal Speech Recognition Under Noisy Conditions.” *How2 Challenge Workshop, ICML 2019*, 2019. arXiv:[1907.00477](https://arxiv.org/abs/1907.00477). Prior; visual context under corrupted audio (M05).
5. <a id="ref-5"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior; CLIP frame features injected into a frozen ASR model with adapters (M06). [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
6. <a id="ref-6"></a>Luo, C., Liu, Y., Sun, W., Sun, Z. “Multi-Modality Speech Recognition Driven by Background Visual Scenes.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10926-10930. doi:[10.1109/ICASSP48485.2024.10446142](https://doi.org/10.1109/ICASSP48485.2024.10446142). Prior; scene video of noise sources with their own recorded audio mixed into LRS3 speech (M01, M05); cited by the target.
7. <a id="ref-7"></a>Palaskar, S., Sanabria, R., Metze, F. “End-to-End Multimodal Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 5774-5778. doi:[10.1109/ICASSP.2018.8462439](https://doi.org/10.1109/ICASSP.2018.8462439). arXiv:[1804.09713](https://arxiv.org/abs/1804.09713). Prior; object and scene features in end-to-end recognisers (M05).
8. <a id="ref-8"></a>Gabeur, V., Seo, P. H., Nagrani, A., Sun, C., Alahari, K., Schmid, C. “AVATAR: Unconstrained Audiovisual Speech Recognition.” *Interspeech 2022*, 2022, 2818-2822. doi:[10.21437/Interspeech.2022-776](https://doi.org/10.21437/Interspeech.2022-776). arXiv:[2206.07684](https://arxiv.org/abs/2206.07684). Prior; full-frame AV-ASR tested with AudioSet noise drawn at random (M01, M05). [wiki: isca-gabeur22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22_interspeech/article.md) [wiki: isca-gabeur22-avatar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22-avatar/article.md) [wiki: arxiv-2206.07684](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07684/article.md)
9. <a id="ref-9"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *Synthetic Data's Transformative Role in Foundational Speech Models (SynData4GenAI)*, 2024, 31-35. doi:[10.21437/SynData4GenAI.2024-7](https://doi.org/10.21437/SynData4GenAI.2024-7). arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). Prior; CLIP features of entire frames (M05). [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
10. <a id="ref-10"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43-48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Prior; EVA, whole-frame visual input (M05). [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
11. <a id="ref-11"></a>Srinivasan, T., Sanabria, R., Metze, F. “Looking Enhances Listening: Recovering Missing Speech Using Images.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6304-6308. doi:[10.1109/ICASSP40776.2020.9053397](https://doi.org/10.1109/ICASSP40776.2020.9053397). arXiv:[2002.05639](https://arxiv.org/abs/2002.05639). Prior; images recover masked words (M05).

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
- [`components/M05/avsr-scene-context-video.csv`](../../components/M05/avsr-scene-context-video.csv): M05 topic "avsr-scene-context-video", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
