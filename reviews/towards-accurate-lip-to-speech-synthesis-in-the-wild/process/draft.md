# Towards Accurate Lip-to-Speech Synthesis in-the-Wild

Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. · ACM Multimedia (MM '23) · 2023 · [doi:10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787) · [arXiv:2403.01087](https://arxiv.org/abs/2403.01087)

## Verdict

At publication in October 2023 this system [[1]](#ref-1) was the best video-to-speech system on in-the-wild sentences by the intrusive measures: LRS3 STOI 0.58 and ESTOI 0.37 against 0.507 and 0.271 for SVTS [[2]](#ref-2), LRS2 0.65 and 0.47 against 0.526 and 0.341 for Multi-task L2S [[3]](#ref-3); today it trails the best system in the one table that re-runs it, 23.1% LRS3 word error against 21.2% for LipAdapter [[4]](#ref-4) ([later]). Both changed components are standard in design: synthesis driven by recognized text (M07) repeats the recognize-then-synthesize route of Hueber et al. [[5]](#ref-5), [[6]](#ref-6) with a far stronger lip reader, and the visual text-to-speech aligner (M06) is the Neural Dubber aligner [[7]](#ref-7). The gain is carried by the pretrained lip reader: with Deep Lip Reading text the pipeline falls to LRS2 ESTOI 0.22, below Multi-task L2S (Table 3). Evaluation (M12) is behind: the claim to the "most accurate" speech rests on time-aligned STOI and ESTOI, on which the unsynchronized text-to-speech cascade scores near zero although listeners rate it more intelligible (Table 2), and ReVISE [[8]](#ref-8) is not compared.

## Against the field, component by component

### M07 Lexicon and LM: lip-reader text at use time

**Usual approach:** 106 of 109 earlier video-to-speech studies synthesize from the video alone (Appendix); the three exceptions, by Hueber et al. [[5]](#ref-5), [[6]](#ref-6), decode phones from tongue ultrasound and lip video of one speaker and synthesize from them, with durations from the recognizer. This paper applies it to in-the-wild video with the VTP lip reader (22.6% WER on LRS2, Table 3).

**State of the art:** LipAdapter (2026, [later]) reaches 21.2% LRS3 word error in a table that re-runs this paper at 23.1% [[4]](#ref-4); SLD-L2S (2026, [later]) re-scores LipVoicer [[9]](#ref-9) ([concurrent]) at 20.62% [[10]](#ref-10).

The premise that "the current lip-to-speech works directly generate speech from the lips" (Sec. 3.1.1) holds only for in-the-wild systems; Hueber et al. stalled at 60% phone accuracy [[5]](#ref-5). What changed is the recognizer: Table 3 shows the output tracking it on LRS2: ESTOI 0.22 with Deep Lip Reading text (51.3% WER), 0.40 with AV-HuBERT (46.1%), 0.47 with VTP, 0.50 with ground truth. The comparison with earlier systems is not label-matched: VTP was trained with text on LRS2 and LRS3 together (Sec. 3.3.3), as the authors concede (Sec. 6), while Multi-task L2S used text only as a training loss on one corpus [[3]](#ref-3). The system advance survives a word-error re-run (23.1% against 28.5% for video-only V2SFlow [[4]](#ref-4)). Verdict: standard, because the route has earlier designs (Appendix) and the gain comes from the pretrained lip reader.

### M06 Processing and decoding: visual text-to-speech aligner

**Usual approach:** Neural Dubber [[7]](#ref-7), cited by the paper, already lets video states query phoneme encodings by scaled dot-product attention, upsamples by the fixed video-to-mel ratio and drops the duration predictor (Appendix).

**State of the art:** LipAdapter (2026, [later]) aligns predicted text to video into a frozen text-to-speech model, 21.2% against 23.1% LRS3 word error [[4]](#ref-4).

The paper calls this alignment "the most important step" (Sec. 3.2.2) and credits the dubbing work only as "this line of work" (Sec. 2). The ablation meant to support the VTP features does not, because its face-crop row is identical to the Deep Lip Reading row of Table 3 (Table 4). Verdict: standard.

### M12 Evaluation: no content measure on the synthesized speech

**Usual approach:** 3 of 4 earlier studies that synthesize from silent LRS2 or LRS3 video score content with a recognizer: word error in ReVISE [[8]](#ref-8) and Multi-task L2S [[3]](#ref-3), DeepSpeech distances in Hegde et al. 2022 [[11]](#ref-11) (Appendix). This paper reports PESQ, STOI, ESTOI and SyncNet scores only.

**State of the art:** ReVISE (2022) reported 33.9% LRS3 word error with a recognizer at 5.6% on real audio [[8]](#ref-8).

This undoes the Table 1 caption's "most accurate (STOI, ESTOI)": the cascade scores LRS3 ESTOI 0.01, yet listeners rate it more intelligible (3.61 against 3.49, Table 2), as the authors concede (Sec. 4.2). The same group wrote in 2022 that PESQ and STOI "are not ideal for evaluating our method" and found the cascade best on content distances [[11]](#ref-11); the 2023 paper drops those distances. Verdict: behind (best comparable work: ReVISE and Multi-task L2S).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRS2, LRS3, TIMIT video | Recorded speech video | – | standard |
| M02 Training-only supervision | Mel targets from paired audio, L1 loss | Paired-audio targets | – | standard |
| M03 Training and adaptation | Frozen VTP lip reader; seeds not stated | Task-specific training | – | standard |
| M04 Use-time action | Overt speech, audio removed | Silent or overt | – | standard |
| M05 Sensors | Face video plus 1-s voice clip | Camera video | – | standard |
| M06 Processing and decoding | Video queries over phonemes, fixed upsampling | Neural Dubber aligner (1) | [[4]](#ref-4): LRS3 WER 21.2% | standard |
| M07 Lexicon and LM | VTP lip-reader text at inference | Video only (106) | [[4]](#ref-4): LRS3 WER 21.2% (target 23.1%) | standard |
| M08 Output | BigVGAN waveform | Neural vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts and official splits | Corpus references | – | standard |
| M12 Evaluation | PESQ, STOI, ESTOI, LSE, MOS; no WER | Recognizer content measure (3) | [[8]](#ref-8): LRS3 WER 33.9% (2022) | behind |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Outperforms the existing multi-speaker lip-to-speech models by a significant margin" (Sec. 1) leaves out ReVISE, earlier on the same LRS3 test set [[8]](#ref-8).
- Inconsistencies: Table 4 repeats a Table 3 row; the AV-HuBERT WER is 46.6 in Sec. 5 and 46.1 in Table 3; Table 1 gives Multi-task L2S LRS3 STOI 0.48 where [[3]](#ref-3) reports 0.497 (its Table 3).
- The ALS patient demonstration (Sec. 4.3) is supported by a lip-to-text WER of about 37% and no speech measure or listener test.

## What the field needs next

- M12: word error of the synthesized speech under one public recognizer for this system, the cascade, ReVISE and SVTS on the LRS3 test list.
- M07: the Table 3 sweep with the visual TTS also trained on lip-reader text, separating robustness to recognition errors from recognizer quality.
- M06: Table 4 rerun with real face-crop features.

## Questions for the authors

- Is the visual TTS trained on ground-truth transcripts or on lip-reader output?
- Is the one-second reference audio (Sec. 3.2.2) cut from the test utterance itself?
- Which Table 4 values belong to the face-crop model?
- How many runs and seeds stand behind Tables 1 to 4?

## Appendix: literature search

**M07 lip-reader-text-guidance-for-video-to-speech.** Inclusion rule: the video-to-speech population of this topic table (165 unique studies by pattern match, 119 slot-filled), classified by whether text or phones recognized from the input are used at inference to drive synthesis; text used only as a training loss or as an evaluation reference does not count. Merged by title into 163 studies and dated against the target (first public 2023-10; prior before 2023-04): 109 prior, 20 [concurrent], 33 later; empty index years resolved from the first page. Keyword matches over the main text (a sentence naming lip reading, visual or phone recognition, phonetic decoding or transcription together with synthesis, TTS, unit selection or a vocoder): 41 prior studies, each given an include or exclude decision. Included: Hueber et al. 2008, 2012 and 2016 (tongue ultrasound and lip video, one speaker each). Usual design: synthesis from the video alone, 106 of 109 prior studies (pattern match). Known-item recall of the keyword rule: 1.0 (4 of 4). Read: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[11]](#ref-11), [[4]](#ref-4); LipVoicer [[9]](#ref-9) is [concurrent].

**M06 text-and-video-to-speech-decoder.** Inclusion rule: studies that synthesize speech from talking-face or lip video together with text, a given script or lip-reader text; plain video-to-speech, talking-head generation and recognition are excluded. Counts: 9 unique studies by pattern match, 7 included plus AlignDiT; dated against 2023-10: none prior with source text in the collection, LipVoicer [concurrent], the rest later. Prior dubbing systems known by name: Neural Dubber, More than Words, HPMDubbing, VisualTTS; Neural Dubber read from its arXiv version [[7]](#ref-7). Usual design: video-frame queries over phonemes with fixed upsampling, 1 of 1 prior system read. Known-item recall (LipVoicer, LipAdapter, Watch Your Speech, the target): 1.0 (4 of 4).

**M12 video-to-speech-output-evaluation.** Inclusion rule: the same video-to-speech population (165 unique studies by pattern match), classified by how synthesized speech is evaluated. Dated against 2023-10: of the 109 prior studies, 4 synthesize from silent LRS2 or LRS3 sentence video (SVTS, Hegde et al. 2022, ReVISE, Multi-task L2S); 3 of the 4 report a recognizer-based content measure (confirmed). Known-item recall (SVTS, ReVISE, Multi-task L2S, Hegde et al. 2022): 1.0 (4 of 4). Read: [[8]](#ref-8), [[3]](#ref-3), [[11]](#ref-11), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-accurate-lip-to-speech-synthesis-in-the-wild.bib](towards-accurate-lip-to-speech-synthesis-in-the-wild.bib).

1. <a id="ref-1"></a>Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. “Towards Accurate Lip-to-Speech Synthesis in-the-Wild.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 5523-5531. doi:[10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787). arXiv:[2403.01087](https://arxiv.org/abs/2403.01087). Target. ACM version online 26 Oct 2023; arXiv v1 2 Mar 2024. [wiki: arxiv-2403.01087](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01087/article.md)
2. <a id="ref-2"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
3. <a id="ref-3"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
4. <a id="ref-4"></a>Ghosh, S., Jawahar, C. V., Namboodiri, V. “LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech.” *Proc. Interspeech 2026*, 2026, 3548. doi:[10.21437/Interspeech.2026-518](https://doi.org/10.21437/Interspeech.2026-518). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipadapter-text-to-video-alignment-is-all-you-need-for-lip-to-speech) [wiki: isca-ghosh26b-lipadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b-lipadapt/article.md) [wiki: isca-ghosh26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b_interspeech/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a segmental vocoder driven by ultrasound and optical images of the tongue and lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
6. <a id="ref-6"></a>Hueber, T., Bailly, G. “Statistical conversion of silent articulation into audible speech using full-covariance HMM.” *Computer Speech & Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
7. <a id="ref-7"></a>Hu, C., Tian, Q., Li, T., Wang, Y., Wang, Y., Zhao, H. “Neural Dubber: Dubbing for Videos According to Scripts.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2110.08243](https://arxiv.org/abs/2110.08243).
8. <a id="ref-8"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18796-18806. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
9. <a id="ref-9"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
10. <a id="ref-10"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
11. <a id="ref-11"></a>Hegde, S. B., Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. “Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild.” *Proceedings of the 30th ACM International Conference on Multimedia*, 2022, 6250-6258. doi:[10.1145/3503161.3548081](https://doi.org/10.1145/3503161.3548081). arXiv:[2209.00642](https://arxiv.org/abs/2209.00642). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild) [wiki: arxiv-2209.00642](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.00642/article.md)
