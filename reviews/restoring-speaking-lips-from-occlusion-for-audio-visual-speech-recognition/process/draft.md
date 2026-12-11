# Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition

Jiadong Wang, Zexu Pan, Malu Zhang, Robby T. Tan, Haizhou Li. AAAI 2024. [doi:10.1609/aaai.v38i17.29882](https://doi.org/10.1609/aaai.v38i17.29882)

## Verdict

The headline, AV-HuBERT at -5 dB on LRS2 falling from 13.87% WER with occluded lips to 11.87% after restoration (10.62% on clean video) [[1]](#ref-1), shares no measure with any earlier result: the nearest prior, AV-RelScore at 11.32% under the same occluder set at -5 dB, used babble noise, an external language model and a recogniser retrained on corrupted video [[2]](#ref-2), and on that protocol the best value today is 9.5% for AD-AVSR (2025) [[3]](#ref-3). The one changed component, restoring occluded frames from the audio before an unchanged recogniser, is ahead by design: none of the 160 earlier audio-visual recognisers (Appendix) does it, and the closest, Yu et al., inpainted occluded frames without audio [[4]](#ref-4). The gain holds across four recognisers and two corpora, but restoration is never compared with the route it argues against, reliability scoring or retraining on occluded video (Tables 1-2), and the test occluders come from the training distribution.

## Against the field, component by component

### M06 Processing: restoration of occluded lip frames before recognition

**Usual approach:** 156 of 160 earlier audio-visual recognisers name no handling of occluded lip frames at all; 3 evaluate under occlusion and absorb it inside the recogniser, by stream weighting or by training on corrupted video [[5]](#ref-5) [[6]](#ref-6) [[2]](#ref-2); 1 restores the frames, without audio [[4]](#ref-4) (Appendix). The paper instead restores the occluded frames from the audio and hands them to a recogniser trained on clean video.

**State of the art:** on the occluder protocol the paper borrows, the best result is AD-AVSR (2025) [later] at 9.5% WER on LRS2 at -5 dB, against 11.3% for AV-RelScore [[3]](#ref-3); the paper's 11.87% is not comparable (unnamed noise, no language model, about 30% of frames occluded instead of Hong et al.'s chunks [[2]](#ref-2)).

Ahead by design. Hong et al. score frame reliability and retrain on corrupted video but restore nothing [[2]](#ref-2); Afouras et al. keep enhancement working under occlusion through a voice embedding [[7]](#ref-7); Yu et al. inpainted from the video alone, which, as the paper notes, cannot recover a fully covered mouth [[4]](#ref-4). The same group had already filled missing visual information from the audio, but at the embedding level and for speaker extraction (ImagineNet) [[8]](#ref-8); the paper does not cite it. The audio-driven lower-face synthesis is the talking-face design of Wav2Lip and TalkLip; the added matching stage beats both on lip-reading WER, 29.87% against 32.39% and 35.26% (Table 3). It recovers 61.5% to 75% of the occlusion damage at -5 dB across four recognisers on LRS2, the smallest share for AV-HuBERT, the family of the frozen lip reader that guides training, so the gain is not specific to that model.

On LRS2 at -5 dB, occlusion adds 3.25 points to AV-HuBERT (31% relative) and restoration removes 2.00 points (14% relative), leaving 1.25 points above clean video<!--calc-->. On LRS3 the restorer, trained only on LRS2, recovers 1.9 of 3.5 points at -5 dB and is slightly worse than no restoration at 10 dB (1.9% against 1.8%)<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced read and broadcast speech (LRS2, LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Clean frames, pixel occlusion masks and transcripts through a frozen lip reader | Transcript supervision of the recogniser | – | standard |
| M03 Training and adaptation | Restorer trained on LRS2 (224 h) with simulated occluders; recognisers not retrained | Recogniser trained or fine-tuned on corrupted video | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Face video and microphone; objects pasted on about 30% of frames | Clean lip video | – | standard |
| M06 Processing and decoding | Occluded-frame detection, mask, audio-conditioned lip synthesis and matching before an unchanged recogniser | No handling of occluded lip frames (156) | AD-AVSR, 9.5% WER on LRS2 with lip occlusion at -5 dB (2025) [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | No language model | Varies | – | standard |
| M08 Output | Transcript; restored video reusable by other audio-visual tasks | Transcript | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 transcripts; original frames as restoration targets | Corpus transcripts | – | standard |
| M12 Evaluation | WER triples at four SNRs, two corpora, four recognisers; noise source, test occlusion sampling and run spread not given | WER on a named noise set | – | not reported |
| M13 Device and cost | Extra detection, mask and two encoder-decoder networks per occluded frame; no cost figures | Offline benchmark | – | not reported |

## Where the claims outrun the evidence

The case for restoration over reliability scoring is made in words (Introduction), not in a table. The competing route has a number on this occluder set, 11.32% at -5 dB for AV-RelScore trained with corruption modelling [[2]](#ref-2), under a different noise and decoder; whether restoration beats it is open, and "no re-training" moves cost rather than removing it, since the restorer is itself trained on LRS2 with the same simulated occluders.

Occluder generalisation is untested. Training and test occluders share one object set and placement rule (Implementation Details), so the 99.74% detection recall measures a matched distribution. Afouras et al. had tested with occluders unseen in training [[7]](#ref-7), and CAV2vec [later] tests hands and pixelated faces [[9]](#ref-9). The claim of "good generalization across datasets" changes speakers, not occluders.

The appearance cue is the nearest occlusion-free frame, which is close by when about 30% of frames are occluded (Implementation Details); Fig. 5 stops near 70%, and a clip occluded throughout is not evaluated.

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

- Dating and population: target first public 2024-03 (AAAI-24 proceedings, published 24 March 2024); prior before 2023-09, [concurrent] 2023-09 to 2024-09, [later] after. One population: audio-visual speech recognition decoders from the shared AVSR topic table (surveys, datasets without decoders, perception, voice activity, visual-only, separation-only and synthesis studies removed, versions merged by title), plus every audio-visual recogniser the target cites (P&U net added; four cited recognisers with no source text in the collection counted as such), target excluded: 278 unique studies (160 prior, 26 [concurrent], 92 [later]).
- M06, occluded-lip-video-restoration-for-avsr. Inclusion rule: each study labelled by how it handles occluded lip frames at recognition time: (a) restoration of the occluded frames before recognition, with or without the audio; (b) evaluation under lip or face occlusion handled inside the recogniser; (c) none named; frame dropping or zeroing for missing video, modality dropout, privacy blurring, pose frontalization and related-work mentions do not count. Counts: 7,345 unique studies slot-filled for M06; 349 unique studies with AVSR keyword matches in the study record. Main-text keyword matches: restoration wording near occlusion wording in 1 prior study (no restoration on reading) and 0 [concurrent]; occlusion wording in 9 prior studies, all read at the matching passage: 3 evaluate under occlusion [[5]](#ref-5) [[6]](#ref-6) [[2]](#ref-2), 6 mention it. Prior labels: audio-conditioned restoration 0 of 160; restoration without audio 1 (as the target describes [[4]](#ref-4)); occlusion handled inside the recogniser 3; none named 156 (pattern match, unique studies). [Concurrent]: 0 of 26 restore frames. Whole-collection recall: the same restoration wording over all lip, face and audio-visual texts outside the population gave 37 records (28 unique works), all decided: no earlier work restores occluded lip frames for recognition; prior matches are speech-driven facial animation naming occlusion filling as a use, enhancement under occlusion [[7]](#ref-7) and pose frontalization. ImagineNet [[8]](#ref-8) (embedding inpainting for speaker extraction) is not in the collection. Known-item recall of the study-record keywords: 9 of 10 recognisers cited by the target (0.9); AV-HuBERT, the one missed, is in the population as a cited work. Read at the matching passage: [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [restoring-speaking-lips-from-occlusion-for-audio-visual-speech-recognition.bib](restoring-speaking-lips-from-occlusion-for-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Wang, J., Pan, Z., Zhang, M., Tan, R. T., Li, H. “Restoring Speaking Lips from Occlusion for Audio-Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2024, 38(17), 19144-19152. doi:[10.1609/aaai.v38i17.29882](https://doi.org/10.1609/aaai.v38i17.29882). Target; AAAI-24, proceedings published 2024-03-24. [wiki: aaai-29882-lips-occlusion-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-29882-lips-occlusion-avsr/article.md)
2. <a id="ref-2"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; cited by the target; LRS2 occlusion results in Table 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
3. <a id="ref-3"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st Workshop and Challenge on Subtle Visual Computing (SVC '25), ACM Multimedia*, 2025. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Later; LRS2 occlusion results under the Hong et al. protocol in Table 2. [later] [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)
4. <a id="ref-4"></a>Yu, J., Zhang, S., Wu, B., Liu, S., Hu, S., Geng, M., et al. “Audio-Visual Multi-Channel Integration and Recognition of Overlapped Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2067-2082. doi:[10.1109/TASLP.2021.3078883](https://doi.org/10.1109/TASLP.2021.3078883). arXiv:[2011.07755](https://arxiv.org/abs/2011.07755). Prior; cited by the target; occluded and inpainted video conditions as the target describes them.
5. <a id="ref-5"></a>Pachoud, S., Gong, S., Cavallaro, A. “Space-Time Audio-Visual Speech Recognition with Multiple Multi-Class Probabilistic Support Vector Machines.” *Auditory-Visual Speech Processing (AVSP)*, 2009. <https://www.isca-archive.org/avsp_2009/pachoud09_avsp.html> Prior; tested under partial lip occlusion. [wiki: isca-pachoud09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pachoud09_avsp/article.md)
6. <a id="ref-6"></a>Yoshida, T., Nakadai, K. “Audio-Visual Speech Recognition System for a Robot.” *Auditory-Visual Speech Processing (AVSP)*, 2010. <https://www.isca-archive.org/avsp_2010/yoshida10_avsp.html> Prior; visual data with face occlusion. [wiki: isca-yoshida10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshida10_avsp/article.md)
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Zisserman, A. “My Lips Are Concealed: Audio-Visual Speech Enhancement Through Obstructions.” *Interspeech*, 2019, 4295-4299. doi:[10.21437/Interspeech.2019-3114](https://doi.org/10.21437/Interspeech.2019-3114). Prior; cited by the target. [wiki: isca-afouras19-concealed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras19-concealed/article.md) [wiki: isca-afouras19_lipsconcealed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras19_lipsconcealed/article.md)
8. <a id="ref-8"></a>Pan, Z., Wang, W., Borsdorf, M., Li, H. “ImagineNet: Target Speaker Extraction with Intermittent Visual Cue Through Embedding Inpainting.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097232](https://doi.org/10.1109/ICASSP49357.2023.10097232). arXiv:[2211.00109](https://arxiv.org/abs/2211.00109). Prior; same group; not cited by the target.
9. <a id="ref-9"></a>Kim, S., Cho, S., Bae, S., Jang, K., Yun, S. “Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2504.18539](https://arxiv.org/abs/2504.18539). Later; evaluates unseen corruption types. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-task-corrupted-prediction-for-learning-robust-audio-visual-speech-representation) [wiki: arxiv-2504.18539](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.18539/article.md)
