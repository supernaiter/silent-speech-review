# Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition

Jiadong Wang, Zexu Pan, Malu Zhang, Robby T. Tan, Haizhou Li. AAAI 2024. [doi:10.1609/aaai.v38i17.29882](https://doi.org/10.1609/aaai.v38i17.29882)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced read and broadcast speech (LRS2, LRS3) | Voiced speech |  | ● Standard |
| M02 Teacher signal | Clean frames, pixel occlusion masks and transcripts through a frozen lip reader | Transcript supervision of the recogniser |  | ● Standard |
| M03 Train / calibrate | Restorer trained on LRS2 (224 h) with simulated occluders; recognisers not retrained | Recogniser trained on clean video (3 of 160 train on or weight against corrupted video) |  | ● Standard (Recognisers kept as trained on clean video (Quantitative Evaluation Metrics).) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard |
| M05 Sensing | Face video and microphone; objects pasted on about 30% of frames | Clean lip video |  | ● Standard (Occluder set and placement follow [@hong2023watch].) |
| M06 Decoding | Occluded-frame detection, mask, audio-conditioned lip synthesis and matching before an unchanged recogniser | No handling of occluded lip frames | 156 of 156 | ▲ Ahead (No earlier AVSR study restores occluded frames from the audio; Yu et al. restored them without audio and found fine-tuning on occluded video better [@yu2021audiovisual].) |
| M07 Runtime aids | No language model | Varies |  | ● Standard |
| M08 Output | Transcript; restored video reusable by other audio-visual tasks | Transcript |  | ● Standard |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS2 and LRS3 transcripts; original frames as restoration targets | Corpus transcripts |  | ● Standard |
| M12 Evaluation | WER triples at four SNRs, two corpora, four recognisers; noise source, test occlusion sampling and run spread not given | WER on a named noise set |  | ✕ Not reported (Noise type behind the SNRs is not named (Experiments).) |
| M13 Hardware & limits | Extra detection, mask and two encoder-decoder networks per occluded frame; no cost figures | Offline benchmark |  | ✕ Not reported (No parameter count, latency or compute for the restorer.) |

</details>

## Verdict

The headline, AV-HuBERT at -5 dB on LRS2 falling from 13.87% WER with occluded lips to 11.87% after restoration (10.62% on clean video) [[1]](#ref-1), shares no measure with any earlier result: the nearest prior, AV-RelScore at 11.32% under the same occluder set at -5 dB, used other noise, a language model and a retrained recogniser [[2]](#ref-2); with that visual occlusion the best value today is 9.1% for DPC-Net (2026) [[3]](#ref-3). The one changed component, restoring occluded frames from the audio before an unchanged recogniser, is ahead by design: none of the 160 earlier audio-visual recognisers (Appendix) does it, and the closest, Yu et al., inpainted occluded frames without audio [[4]](#ref-4). The gain holds across four recognisers on LRS2 and three on LRS3, but restoration is not compared with reliability scoring or retraining on occluded video (Tables 1-2), and no test uses occluders held out from training.

## Against the field, component by component

### M06 Processing: restoration of occluded lip frames before recognition

**Usual approach:** 156 of 160 earlier audio-visual recognisers name no handling of occluded lip frames at all; 3 evaluate under occlusion and absorb it inside the recogniser, by stream weighting or by training on corrupted video [[5]](#ref-5) [[6]](#ref-6) [[2]](#ref-2); 1 restores the frames, without audio [[4]](#ref-4) (Appendix).

**State of the art:** with the visual occlusion of Hong et al. on LRS2 at -5 dB, the best result is DPC-Net (2026) [later] at 9.1% WER (AD-AVSR 9.5% [[7]](#ref-7)), with recognisers trained on corrupted data [[3]](#ref-3). The paper's 11.87% is not comparable: Hong et al. add babble to random audio chunks and use a language model, the paper names no noise and uses none, and the two occluded Conformer rows at -5 dB differ 2.8-fold, 17.30% against 48.7% [[2]](#ref-2)<!--calc-->.

Ahead by design. Hong et al. score reliability but restore nothing [[2]](#ref-2); Afouras et al. rely on a voice embedding [[8]](#ref-8); Yu et al. inpainted from the current frame alone [[4]](#ref-4). Lip movements generated from noisy speech [[9]](#ref-9) and the [concurrent] visual features generated for missing video [[10]](#ref-10) restore no real video; the new element is detection, masking and audio-conditioned filling in front of a frozen recogniser. The same group's uncited ImagineNet had already filled occluded visual embeddings for speaker extraction [[11]](#ref-11). The added matching stage beats the talking-face generators Wav2Lip and TalkLip on lip-reading WER, 29.87% against 35.26% (Wav2Lip) and 32.39% (TalkLip) (Table 3). It recovers 61.5% to 75% of the occlusion damage at -5 dB across four recognisers on LRS2, least for AV-HuBERT, whose family supplies the guiding lip reader, so the gain is not specific to that model.

On LRS2 at -5 dB, occlusion adds 3.25 points to AV-HuBERT (31% relative) and restoration removes 2.00 points (14% relative), leaving 1.25 points above clean video<!--calc-->. On LRS3 the restorer, trained only on LRS2, recovers 1.9 of 3.5 points for AV-HuBERT at -5 dB and is slightly worse than no restoration at 10 dB (1.9% against 1.8%)<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced read and broadcast speech (LRS2, LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Clean frames, pixel occlusion masks and transcripts through a frozen lip reader | Transcript supervision of the recogniser | – | standard |
| M03 Training and adaptation | Restorer trained on LRS2 (224 h) with simulated occluders; recognisers not retrained | Recogniser trained on clean video (3 of 160 train on or weight against corrupted video) | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Face video and microphone; objects pasted on about 30% of frames | Clean lip video | – | standard |
| M06 Processing and decoding | Occluded-frame detection, mask, audio-conditioned lip synthesis and matching before an unchanged recogniser | No handling of occluded lip frames (156) | DPC-Net, 9.1% WER on LRS2 with the Hong et al. lip occlusion at -5 dB, recogniser trained on corrupted data (2026) [[3]](#ref-3); not the target's condition | ahead |
| M07 Lexicon and LM | No language model | Varies | – | standard |
| M08 Output | Transcript; restored video reusable by other audio-visual tasks | Transcript | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 transcripts; original frames as restoration targets | Corpus transcripts | – | standard |
| M12 Evaluation | WER triples at four SNRs, two corpora, four recognisers; noise source, test occlusion sampling and run spread not given | WER on a named noise set | – | not reported |
| M13 Device and cost | Extra detection, mask and two encoder-decoder networks per occluded frame; no cost figures | Offline benchmark | – | not reported |

## Where the claims outrun the evidence

The one earlier test of restoration against retraining, by Yu et al., found fine-tuning on occluded video better than visual-only inpainting (Fig. 9) [[4]](#ref-4); the paper cites Yu et al. but does not test whether audio conditioning reverses that. Whether restoration beats AV-RelScore (11.32% at -5 dB [[2]](#ref-2)) is open too, and "no re-training" moves cost to a restorer trained on the same simulated occluders.

Occluder generalisation is untested. The paper describes one occluder set and placement rule and reports no test with occluders held out from training (Implementation Details), so the 99.74% detection recall measures that distribution. Afouras et al. had tested with occluders unseen in training [[8]](#ref-8), and CAV2vec [later] tests hands and pixelated faces [[12]](#ref-12). The claim of "good generalization across datasets" changes speakers, not occluders.

The appearance cue is the nearest occlusion-free frame; Fig. 5 stops near 70% occluded frames, and a clip occluded throughout is not evaluated.

## What the field needs next

- M06: run restoration, AV-RelScore and a recogniser fine-tuned on occluded video on one occlusion set, SNR range and decoder.
- M05: test with occluders excluded from training (hands, microphones, real recordings) and with clips occluded throughout.
- M12: name the noise source and release the test occlusion masks.
- M13: report the restorer's compute and latency per frame.

## Questions for the authors

- Which noise corpus set the SNRs in Tables 1 and 2, and are test occlusions fixed across recognisers?
- How does AVLR compare with AV-RelScore and with AV-HuBERT fine-tuned on occluded video on the same occlusions?
- What happens when every frame of a clip is occluded and no clean appearance cue exists?
- How does AVLR relate to the group's earlier ImagineNet, which also fills occluded visual input from the audio?

## Appendix: literature search

- Dating and population: target first public 2024-03 (AAAI-24 proceedings, published 24 March 2024); prior before 2023-09, [concurrent] 2023-09 to 2024-09, [later] after. One population: audio-visual speech recognition decoders from the shared AVSR topic table (surveys, datasets without decoders, perception, voice activity, visual-only, separation-only and synthesis studies removed, versions merged by title), plus every audio-visual recogniser the target cites (P&U net and Yu et al. added; three cited recognisers without source text counted), target excluded: 278 unique studies (160 prior, 27 [concurrent], 91 [later]).
- M06, occluded-lip-video-restoration-for-avsr. Inclusion rule: each study labelled by how it handles occluded lip frames at recognition time: (a) restoration of the occluded frames before recognition, with or without the audio; (b) evaluation under lip or face occlusion handled inside the recogniser; (c) none named; frame dropping or zeroing for missing video, modality dropout, privacy blurring, pose frontalization and related-work mentions do not count. Counts: 7,345 unique studies slot-filled for M06; 349 unique studies with AVSR keyword matches in the study record. Main-text keyword matches: restoration wording near occlusion wording in 1 prior study (no restoration) and 0 [concurrent]; occlusion wording in 9 prior studies, all read at the matching passage: 3 evaluate under occlusion [[5]](#ref-5) [[6]](#ref-6) [[2]](#ref-2), 6 mention it. Prior labels: audio-conditioned restoration 0 of 160; restoration without audio 1 [[4]](#ref-4); occlusion handled inside the recogniser 3; none named 156 (pattern match, unique studies). [Concurrent]: 0 of 27 restore frames; 1 generates visual features from audio when video is missing [[10]](#ref-10). Whole-collection recall: the same restoration wording over all lip, face and audio-visual texts outside the population gave 37 records (28 unique works), all decided: no earlier work restores occluded lip frames for recognition; prior matches are speech-driven facial animation naming occlusion filling as a use, enhancement under occlusion [[8]](#ref-8) and pose frontalization; audio-to-lip generation for enhancement [[9]](#ref-9) and embedding inpainting for speaker extraction [[11]](#ref-11) were decided outside it. Known-item recall of the study-record keywords: 9 of 10 recognisers cited by the target (0.9); AV-HuBERT, the one missed, is in the population as a cited work. Read at the matching passage: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[3]](#ref-3), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Pan, Z., Zhang, M., Tan, R. T., Li, H. “Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2024, 38(17), 19144-19152. doi:[10.1609/aaai.v38i17.29882](https://doi.org/10.1609/aaai.v38i17.29882). Target; AAAI-24, proceedings published 2024-03-24. [wiki: aaai-29882-lips-occlusion-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-29882-lips-occlusion-avsr/article.md)
2. <a id="ref-2"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; cited by the target; LRS2 occlusion results in Table 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
3. <a id="ref-3"></a>Xu, X., Xie, H., Qin, S. J., Li, L., Tao, X., Wang, F. L. “Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning.” *arXiv preprint*, 2026. arXiv:[2605.01673](https://arxiv.org/abs/2605.01673). Later; LRS2 occlusion results in Table VI. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/delayed-commitment-for-representation-readiness-in-stage-wise-audio-visual-learning) [wiki: arxiv-2605.01673](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673/article.md) [wiki: arxiv-2605.01673-dpcnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673-dpcnet/article.md)
4. <a id="ref-4"></a>Yu, J., Zhang, S., Wu, B., Liu, S., Hu, S., Geng, M., et al. “Audio-Visual Multi-Channel Integration and Recognition of Overlapped Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2067-2082. doi:[10.1109/TASLP.2021.3078883](https://doi.org/10.1109/TASLP.2021.3078883). arXiv:[2011.07755](https://arxiv.org/abs/2011.07755). Prior; cited by the target; in-painting against fine-tuning on occluded video in Sec. VI-F, Fig. 9.
5. <a id="ref-5"></a>Pachoud, S., Gong, S., Cavallaro, A. “Space-Time Audio-Visual Speech Recognition with Multiple Multi-Class Probabilistic Support Vector Machines.” *Auditory-Visual Speech Processing (AVSP)*, 2009. <https://www.isca-archive.org/avsp_2009/pachoud09_avsp.html> Prior; tested under partial lip occlusion. [wiki: isca-pachoud09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pachoud09_avsp/article.md)
6. <a id="ref-6"></a>Yoshida, T., Nakadai, K. “Audio-Visual Speech Recognition System for a Robot.” *Auditory-Visual Speech Processing (AVSP)*, 2010. <https://www.isca-archive.org/avsp_2010/yoshida10_avsp.html> Prior; visual data with face occlusion. [wiki: isca-yoshida10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshida10_avsp/article.md)
7. <a id="ref-7"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st Workshop and Challenge on Subtle Visual Computing (SVC '25), ACM Multimedia*, 2025. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Later; LRS2 results with the Hong et al. visual occlusion in Table 2; audio noise type and decoder not stated. [later] [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)
8. <a id="ref-8"></a>Afouras, T., Chung, J. S., Zisserman, A. “My Lips Are Concealed: Audio-Visual Speech Enhancement Through Obstructions.” *Interspeech*, 2019, 4295-4299. doi:[10.21437/Interspeech.2019-3114](https://doi.org/10.21437/Interspeech.2019-3114). Prior; cited by the target. [wiki: isca-afouras19-concealed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras19-concealed/article.md) [wiki: isca-afouras19_lipsconcealed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras19_lipsconcealed/article.md)
9. <a id="ref-9"></a>Hegde, S. B., Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Visual Speech Enhancement Without A Real Visual Stream.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2021, 1925-1934. doi:[10.1109/WACV48630.2021.00197](https://doi.org/10.1109/WACV48630.2021.00197). arXiv:[2012.10852](https://arxiv.org/abs/2012.10852). Prior; lip movements generated from noisy speech.
10. <a id="ref-10"></a>Zhang, F., Zhu, Y., Wang, X., Chen, H., Sun, X., Xu, L. “Visual Hallucination Elevates Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2024, 38(17), 19542-19550. doi:[10.1609/aaai.v38i17.29926](https://doi.org/10.1609/aaai.v38i17.29926). Concurrent; visual features generated from audio when video is missing. [concurrent] [wiki: aaai-29926-vishallu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-29926-vishallu/article.md)
11. <a id="ref-11"></a>Pan, Z., Wang, W., Borsdorf, M., Li, H. “ImagineNet: Target Speaker Extraction with Intermittent Visual Cue Through Embedding Inpainting.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097232](https://doi.org/10.1109/ICASSP49357.2023.10097232). arXiv:[2211.00109](https://arxiv.org/abs/2211.00109). Prior; same group; not cited by the target.
12. <a id="ref-12"></a>Kim, S., Cho, S., Bae, S., Jang, K., Yun, S. “Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2504.18539](https://arxiv.org/abs/2504.18539). Later; evaluates unseen corruption types. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-task-corrupted-prediction-for-learning-robust-audio-visual-speech-representation) [wiki: arxiv-2504.18539](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.18539/article.md)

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
- [`components/M06/occluded-lip-video-restoration-for-avsr.csv`](../../components/M06/occluded-lip-video-restoration-for-avsr.csv): M06 topic "occluded-lip-video-restoration-for-avsr", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition](../learning-video-temporal-dynamics-with-cross-modal-attention-for-robust-audio-visual-speech-recogniti/) (2024). Best noisy-LRS3 result at publication (4.6% vs 5.2% word error averaged over noise types) via video direction, speed and order targets; part of the lead may come from always-on training noise.
- [Let There Be Sound: Reconstructing High Quality Speech from Silent Videos](../let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos/) (2024). HuBERT-unit, pitch and energy targets and flow post-net are standard, after ReVISE and VCVTS; GRID WER 17.07% vs 17.62%; seen-speaker tests only (evaluation behind).
- [LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading](../lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading/) (2024). Best reported unseen-speaker GRID speech at publication (ESTOI 0.363 vs 0.289) after 2,442 h of audio-visual pre-training, but no run without it; its lip-reading records were already beaten.
- [LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading](../lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading/) (2024). Lip-reader text conditioning is new but standard: words come from the lip reader (19.1% reading WER becomes 21.4%; 86.2% unguided), and no cascade control is run.
- [MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition](../mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/) (2024). In-encoder cross-attention fusion is standard: a prior in-encoder AVSR design exists, the gain is confounded with Inter-CTC, and the MISP2022 SOTA claim rests on ROVER, as the Abstract states.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
