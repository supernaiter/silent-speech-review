# DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding

Choi, J., Hong, J., Ro, Y. M. · ICCV 2023 · [doi:10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718) · [arXiv:2308.07787](https://arxiv.org/abs/2308.07787)

## Verdict

From silent LRS3 video without reference audio, DiffV2S [[1]](#ref-1) reached 39.2% WER (Table 1), behind the 33.9% of the uncited ReVISE [[2]](#ref-2), which speaks in one fixed voice and whose recognizer scores shared SVTS samples more harshly (81.5% against 78.0%); today V2SFlow-V reaches 28.5% in a table that lists DiffV2S at 39.2% [[3]](#ref-3). The decoder (M06) is ahead as the first diffusion model in video-to-speech (none of 26 classified earlier systems, Appendix); the video-derived speaker embedding (M07) is standard after Facetron [[4]](#ref-4). No experiment sets diffusion against another decoder on the same AV-HuBERT LARGE features, so the WER lead cannot be credited to diffusion: the same group's [concurrent] Intelligible fell from 50.2% to 29.8% by adding AV-HuBERT alone [[5]](#ref-5). The speaker embedding moves SECS only from 0.608 to 0.625, against 0.770 with the real speaker's embedding (Table 4). Its claimed win over audio-embedding baselines is 0.625 against 0.623, scored by the encoder that trained it.

## Against the field, component by component

### M06 Decoder: conditional diffusion over mel-spectrograms

**Usual approach:** All 26 classified video-to-speech systems first public before February 2023 decode without diffusion (Appendix); DiffV2S denoises mel-spectrograms conditioned on concatenated AV-HuBERT features and a speaker embedding (Sec. 3.2.1).

**State of the art:** [later] V2SFlow-V (2024), same first author: 28.5% LRS3 WER on the same split, speaker from video, no text, against 39.2% for DiffV2S in the same table [[3]](#ref-3). Under Whisper Medium, [later] Faces-to-Voices reaches 30.45% against 41.07% for the official DiffV2S code [[6]](#ref-6).

The first-use claim (Sec. 1) holds: no earlier system in the population uses diffusion, and a keyword search of the whole collection finds none before 2023 (Appendix); [concurrent] LipVoicer [[7]](#ref-7) trained a diffusion mel generator two months earlier. Verdict: ahead, as a first demonstration repeated on LRS2 and LRS3.

What diffusion buys is not shown: no row of Table 4 swaps the decoder (Sec. 5.3). ReVISE reached lower WER from the same AV-HuBERT LARGE front end with a unit vocoder [[2]](#ref-2), and V2SFlow lost 0.4 points when its rectified flow was replaced by DDIM (28.9% against 28.5%) and 0.6 points with concatenation in place of adaLN-Zero (29.1%, Table IV) [[3]](#ref-3)<!--calc-->.

### M07 Speaker input: speaker embedding from the silent video

**Usual approach:** Of 26 classified earlier systems, 19 take no speaker input at use time, 5 an embedding from reference audio and 2 one derived from the face or video (Appendix). Facetron predicted speaker features "using a face encoder trained through cross-modal learning with a pre-trained acoustic model" [[4]](#ref-4); DiffV2S trains prompts in frozen AV-HuBERT toward GE2E embeddings of the real audio (Sec. 3.1.2) and adds speaker-similarity guidance while sampling (Sec. 3.2.2).

**State of the art:** [later] V2SFlow-V (2024): SECS 0.664 with its video-derived embedding, 0.587 without, against 0.627 for DiffV2S in the same table [[3]](#ref-3); Faces-to-Voices 0.650 against 0.621 (GE2E) [[6]](#ref-6).

The supervision scheme is Facetron's; prompt tuning and guidance are new, but Table 4 does not isolate them and the guidance scale stays at 1000 (Sec. 4.2.3). In Table 4 the embedding moves SECS from 0.608 to 0.625 and WER from 40.7% to 39.2%, while the real speaker's embedding gives 0.770 and 38.4%, so the video embedding closes about a tenth of the similarity gap<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 and LRS3 overt speech video, paired audio | Recorded overt speech video | – | standard |
| M02 Training-only supervision | Mel targets; GE2E embeddings of the real audio as speaker targets | Acoustic targets from paired audio | – | standard |
| M03 Training and adaptation | One training run, seeds not stated | Single training schedule, runs rarely stated | – | standard |
| M04 Use-time action | Overt speech, audio muted | Overt speech video | – | standard |
| M05 Sensors | 88 x 88 lip crop, frozen AV-HuBERT LARGE | Lip or face crop | – | standard |
| M06 Processing and decoding | Transformer diffusion over mel, 1000 DDIM steps | Non-diffusion acoustic decoder (26) | [[3]](#ref-3) (2024): LRS3 WER 28.5% vs 39.2% here, same table and split | ahead |
| M07 Lexicon and LM | Video speaker embedding (prompt tuning), similarity guidance | No use-time speaker input (5 audio, 2 face or video) (19) | [[3]](#ref-3) (2024): SECS 0.664 vs 0.627 here, same table | standard |
| M08 Output | Mel spectrogram, HiFi-GAN | Spectrogram plus neural vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts; SVTS split for LRS3 | Corpus references | – | standard |
| M12 Evaluation | WER (recognizer unnamed), SECS, MOS on 20 samples | Listener test plus objective scores | – | standard |
| M13 Device and cost | One A6000 GPU; 1000 sampling steps | Hardware and cost | – | standard |

## Where the claims outrun the evidence

- "Achieves the state-of-the-art performance" (Abstract): Table 1 omits ReVISE [[2]](#ref-2), and its audio-embedding rows (SVTS 78.0%, Multi-task 65.8% on LRS3) are the values of the authors' [concurrent] Intelligible, whose recognizer gives 2.5% on real LRS3 audio and whose own 29.8% is left out [[5]](#ref-5), though the paper cites it (Sec. 2.1).
- "This clearly proves that the proposed vision-guided speaker embedding well extracts the speaker representations" (Sec. 5.1.3) rests on a 0.002 SECS lead over SVTS with audio (Table 3) from one run<!--calc-->, scored by the speaker encoder that supervised the extractor (Secs. 3.1.2, 4.3); with no embedding the model reaches 0.608 (Table 4).
- Sec. 5.3 says the video embedding beats the real-audio one on WER; Table 4 gives 39.2% against 38.4%.
- Sec. 5.1.1 gives 52.3% WER on LRS2, Table 1 52.7%. The LRS2 ESTOI of 0.283, called "comparable", is below four of five baseline rows (Table 1); the authors state that they weight content quality (Sec. 5.1.1).
- No WER recognizer is named (Sec. 4.3).

## What the field needs next

- M06: diffusion against regression and flow decoders on identical AV-HuBERT features and targets, with several seeds.
- M07: speaker similarity from an encoder not used in training, and the guidance scale swept from zero.
- M12: the WER recognizer named, with intervals on the LRS2 and LRS3 test sets.

## Questions for the authors

- Which recognizer produced Table 1, and is it the one Intelligible used?
- What does the speaker guidance add when the embedding is kept but the guidance scale is zero?
- How were the 20 listening-test samples drawn, and were the 15 raters blind to the system?

## Appendix: literature search

- Population (all topics): 188 candidate entries with include or exclude decisions (the video-to-speech topic tables), 79 included and merged by title into 54 systems; against the target's first public date (2023-08): 25 prior systems in the collection plus VisageSynTalk 2022 and Hong et al. 2021 (both cited by the target, outside the collection) give 27 prior systems, 26 classified; the target; 10 [concurrent]; 18 [later]. The 12 video-to-speech systems the target cites are all included; its diffusion, TTS, vocoder, prompt-tuning and speaker-verification references are excluded as other tasks. Known-item recall over those 12: 10 found (0.83); the two outside the collection are added above.
- M06, video-to-speech-diffusion-decoder (new topic; population counts from the topic table video-to-speech-one-to-many-decoder). Inclusion rule: video-to-speech systems of the population, labelled by whether the acoustic generator is a diffusion (denoising, score-based) model, using the main text without its reference list; related-work and future-work mentions do not count after checking; versions count once. Counts: 7,345 unique studies slot-filled for M06; 165 unique studies pattern match (main text). Labelled design counts (confirmed, prior): diffusion decoder 0 of 26, non-diffusion 26; [concurrent]: diffusion decoder 1 (LipVoicer). Whole-collection keyword search for video-to-speech with diffusion terms: 38 entries, none first public before 2023-02. Known-item recall 0.83. Read in full: [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6).
- M07, reference-speaker-conditioning-at-inference (topic table, appended). Inclusion rule: the same population, labelled by the speaker information supplied at use time (embedding from reference audio, embedding derived from the face or lip video, or none); embeddings used only in training or only for scoring do not count. Counts: 119 unique studies slot-filled for M07; 165 unique studies pattern match (main text). Labelled design counts (confirmed, prior, 26 classified): none 19, reference-audio embedding 5, face- or video-derived 2 (Facetron 2021, VisageSynTalk 2022). Known-item recall 1.0 for the topic table's own seeds, 0.83 for this review's. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [diffv2s-diffusion-based-video-to-speech-synthesis-with-vision-guided-speaker-embedding.bib](diffv2s-diffusion-based-video-to-speech-synthesis-with-vision-guided-speaker-embedding.bib).

1. <a id="ref-1"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 7778-7787. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). Target. Read as arXiv v1 (15 Aug 2023); the ICCV open-access text is identical. [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
2. <a id="ref-2"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Enhancement.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18796-18806. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). Prior; best earlier LRS3 video-to-speech WER, no speaker input; deciding prior for M06; not cited by the target. Proceedings title ends in Speech Regeneration. [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
3. <a id="ref-3"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *ICASSP 2025 - IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). State of the art for M06 and M07 (speaker from video); shares the first author of the target. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
4. <a id="ref-4"></a>Um, S., Kim, J., Lee, J., Kang, H. “Facetron: A Multi-Speaker Face-to-Speech Model Based on Cross-Modal Latent Representations.” *Proc. 31st European Signal Processing Conference (EUSIPCO)*, 2023, 281-285. doi:[10.23919/EUSIPCO58844.2023.10290115](https://doi.org/10.23919/EUSIPCO58844.2023.10290115). arXiv:[2107.12003](https://arxiv.org/abs/2107.12003). Prior; deciding prior for M07 (face-derived speaker features supervised by a pre-trained acoustic model); not cited by the target. [wiki: arxiv-2107.12003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.12003/article.md)
5. <a id="ref-5"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Same group; cited by the target as its ref. 7 but absent from its tables. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
6. <a id="ref-6"></a>Kim, J., Choi, J., Kim, J., Jung, C., Chung, J. S. “From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2025, 15874-15884. doi:[10.1109/CVPR52734.2025.01480](https://doi.org/10.1109/CVPR52734.2025.01480). arXiv:[2503.16956](https://arxiv.org/abs/2503.16956). Re-runs the official DiffV2S code under Whisper Medium. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/from-faces-to-voices-learning-hierarchical-representations-for-high-quality-video-to-speech) [wiki: arxiv-2503.16956](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.16956/article.md) [wiki: cvf-kim25-facesvoices](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim25-facesvoices/article.md)
7. <a id="ref-7"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Diffusion mel generator conditioned on video. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
