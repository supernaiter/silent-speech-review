# Visual-Aware Speech Recognition for Noisy Scenarios

Balaji Darur, Karan Singla. EMNLP 2025, pp. 16698-16706. [doi:10.18653/v1/2025.emnlp-main.845](https://doi.org/10.18653/v1/2025.emnlp-main.845) (first public as [arXiv:2504.07229](https://arxiv.org/abs/2504.07229), April 2025)

## Verdict

On its own test set, 44 AudioSet noise classes mixed into People's Speech at 10 dB, the headline model reaches 20.71% word error rate (WER) [[1]](#ref-1), behind the 16.64% that the earlier Whisper Large V3 reaches on the same clips with audio alone in the authors' proceedings table [[2]](#ref-2); the set has no outside results, so that gap stands today. No changed component is new in kind: whole-frame video instead of the lips (M05) had six earlier recognisers and an earlier scene-of-the-environment system [[3]](#ref-3), and the fusion (M06) repeats AVFormer's frozen speech model with injected CLIP features [[4]](#ref-4). The data pipeline (M01) is the one departure, taking the noise from the very clip shown, and it is also the main confound: the picture becomes a label of the noise class and no talker is ever visible. The visual gain is 2.40 points over the matched audio-only model at 10 dB and 0.19 to 0.44 points on LibriSpeech <!--calc-->. The claims that visual training improves the audio pathway and beats scaling the model rest on one run each and on rankings the paper's own Whisper rows contradict.

## Against the field, component by component

### M05 Sensors: scene video of the noise source instead of the speaker

**Usual approach:** Recognisers watch the speaker: of 25 earlier recognisers labelled for this review, 18 use the lips, face or mouth; six use whole frames to anticipate what is said, among them AVATAR [[5]](#ref-5), AVFormer [[4]](#ref-4), SynesLM [[6]](#ref-6) and EVA [[7]](#ref-7); one, Luo et al., uses the scene of the speaking environment (Appendix) [[3]](#ref-3). The target's frames show only the noise source (Sec. 3).

**State of the art:** On the paper's test set (2025), Whisper Large V3 with audio alone is best at every SNR from 20 to 0 dB, 16.64% against 20.71% at 10 dB; Gemini 1.5 Flash is best at -5, -10 and -20 dB; a model of the paper leads only at -15 dB, 78.53% against 78.76% (proceedings Table 2) [[2]](#ref-2).

No test separates the noise source from the wider scene. Verdict: standard; the input has precedents, and its benefit is shown only where the frame was chosen to match the noise.

### M01 Data: noise taken from the clip that is shown

**Usual approach:** Test noise is unrelated to the picture: AVATAR draws AudioSet noise at random (Sec. 5.2) [[5]](#ref-5), and none of the 25 labelled earlier recognisers takes it from the clip shown (Appendix).

**State of the art:** The target's 75 training hours over 44 classes (Sec. 3) are the only public instance (2025; Appendix).

Every clip has a single noise label (Sec. 3.1), the splits are balanced by class (Sec. 3.2), and frame and noise come from the same clip, so the visual stream reduces to a 44-way label. The authors concede the annotations "may not fully capture the complexity" of real environments (Limitations). Verdict: standard; the paper itself presents Luo et al.'s manually collected data as the earlier scene-matched set (Sec. 1) [[3]](#ref-3).

### M06 Fusion: frozen encoders joined by self-attention

**Usual approach:** For whole-frame context the recipe is a frozen speech model with adapters into which frozen CLIP features are projected [[4]](#ref-4); the target does the same with a Conformer-CTC encoder and a four-layer transformer (Sec. 4.1).

**State of the art:** AVFormer (2023) remains the template [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own VANS set: each AudioSet clip's soundtrack mixed into People's Speech | Noise unrelated to the picture | – | standard |
| M02 Training-only supervision | Transcript plus noise-class word | Transcripts | – | standard |
| M03 Training and adaptation | Conformer-CTC re-trained on 420 h; adapters, encoders frozen | Pretrained recogniser adapted | – | standard |
| M04 Use-time action | Spoken English, synthetic noise | Voiced speech | – | standard |
| M05 Sensors | Scene video of the noise source, no talker | Lip, face or mouth region (18) | – | standard |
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
- **The proceedings text misreads its table.** It claims "second-best performance at 20 dB, 15 dB, and 5 dB" (Sec. 5.1); at 20 and 15 dB the model ranks third behind both Whisper models and at 5 dB ties Whisper Medium at 24.96% (Table 2). "This modeling is more effective than scaling model size alone" stands beside Whisper Large V3 at 16.64%, a gap the authors attribute to Whisper's data and compute (Sec. 5.1).
- **Row labels.** The visual gain is read from "R2 and R4" (Sec. 5.1), but in v1 two rows are numbered 3 and row 4 is the unpretrained model at 23.59%, worse than audio-only 23.30% (Table 1).

## What the field needs next

- M01: test clips with visible talkers, several or off-screen noise sources, and frames that do not match the noise.
- M05: scene frames added to lip video, against lip video alone, on the same noisy clips.
- M12: a strong recogniser fine-tuned on the same data with and without the scene stream, with repeated runs.

## Questions for the authors

- How does accuracy change when the frame shows a source other than the one heard?
- Why does an audio-only model trained to emit the noise class stay near chance?
- Is a language model used in decoding?
- When will the VANS split be released?

## Appendix: literature search

- M05, topic avsr-scene-context-video (also used for M01). Inclusion rule: audio-visual speech recognisers among the 371 unique studies whose record names audio-visual speech recognition (slot-filled 7,329 unique studies for M05), plus decoders the target cites that the collection lacks, dated against 2025-04 (prior before 2024-10; [concurrent] 2024-10 to 2025-10; [later] after 2025-10). The 50 studies besides the target whose main text names whole frames, visual or background scenes, noise sources or CLIP (keyword matches) were each labelled by visual input and by the source of the test noise; versions merged by real title. Prior, 25 recognisers including 2 cited additions (Luo et al. 2024; Huang and Kingsbury 2013): lip, face or mouth region 18; whole frames for spoken content 6 (AVATAR, AVFormer, Peng et al. 2023, SlideAVSR, SynesLM, EVA); scene of the speaking environment 1 (Luo et al.); noise drawn from the clip shown 0. [concurrent]: whole frames 3 (VHASR, BPO-AVASR, Chinese-LiPS), lips 3. [later]: whole frames 3, lips 7. Excluded 11 (perception studies, enhancement, captioning, synthesis, wake-word spotting). Usual design: lip, face or mouth region, 18 of 25 (pattern match). Read: [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7) (prior). Known-item recall 0.5 (2 of 4 cited audio-visual recognisers the collection holds; the two lip-based ones, AV-HuBERT and AVEC, were added by citation).

## References

Numbered by first citation. BibTeX in the same order and keys: [visual-aware-speech-recognition-for-noisy-scenarios.bib](visual-aware-speech-recognition-for-noisy-scenarios.bib).

1. <a id="ref-1"></a>Darur, B., Singla, K. “Visual-Aware Speech Recognition for Noisy Scenarios.” *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2025, 16698-16706. doi:[10.18653/v1/2025.emnlp-main.845](https://doi.org/10.18653/v1/2025.emnlp-main.845). arXiv:[2504.07229](https://arxiv.org/abs/2504.07229). Target. First public as arXiv:2504.07229v1 (9 April 2025). [wiki: arxiv-2504.07229](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.07229/article.md)
2. <a id="ref-2"></a>Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., Sutskever, I. “Robust Speech Recognition via Large-Scale Weak Supervision.” *International Conference on Machine Learning (ICML)*, 2023. arXiv:[2212.04356](https://arxiv.org/abs/2212.04356). Prior; Whisper, whose Large V3 checkpoint the target evaluates on its own test set (standing).
3. <a id="ref-3"></a>Luo, C., Liu, Y., Sun, W., Sun, Z. “Multi-Modality Speech Recognition Driven by Background Visual Scenes.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10926-10930. doi:[10.1109/ICASSP48485.2024.10446142](https://doi.org/10.1109/ICASSP48485.2024.10446142). Prior; scene video of the speaking environment, manually collected (M01, M05); cited by the target.
4. <a id="ref-4"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior; CLIP frame features injected into a frozen ASR model with adapters (M06). [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
5. <a id="ref-5"></a>Gabeur, V., Seo, P. H., Nagrani, A., Sun, C., Alahari, K., Schmid, C. “AVATAR: Unconstrained Audiovisual Speech Recognition.” *Interspeech 2022*, 2022, 2818-2822. doi:[10.21437/Interspeech.2022-776](https://doi.org/10.21437/Interspeech.2022-776). arXiv:[2206.07684](https://arxiv.org/abs/2206.07684). Prior; full-frame AV-ASR tested with AudioSet noise drawn at random (M01, M05). [wiki: isca-gabeur22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22_interspeech/article.md) [wiki: isca-gabeur22-avatar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gabeur22-avatar/article.md) [wiki: arxiv-2206.07684](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07684/article.md)
6. <a id="ref-6"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *Synthetic Data's Transformative Role in Foundational Speech Models (SynData4GenAI)*, 2024, 31-35. doi:[10.21437/SynData4GenAI.2024-7](https://doi.org/10.21437/SynData4GenAI.2024-7). arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). Prior; CLIP features of entire frames (M05). [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
7. <a id="ref-7"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43-48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Prior; EVA, whole-frame visual input (M05). [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
