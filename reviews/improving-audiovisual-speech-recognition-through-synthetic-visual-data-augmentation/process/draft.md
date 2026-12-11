# Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation

Pol Buitrago, Pol Gálvez, Javier Hernando. Preprint (submitted to Elsevier), 2026. [arXiv:2609.31961](https://arxiv.org/abs/2609.31961)

## Verdict

MixedVisual's 8.1%, 12.9% and 15.7% WER on LIP-RTVE, CMU-MOSEAS-es and MuAViC-es [[1]](#ref-1) was below the best on two of the three sets when it appeared and level on the third, against 6.7% (±0.4) and 13.0% (±1.3) for a Branchformer model [[2]](#ref-2) and 8.1% on MuAViC-es for mWhisper-Flamingo [[3]](#ref-3); nothing later has changed that. The one changed component, speech-driven synthetic face video in AVSR training, is standard: Wav2Lip video had been used to train AVSR before [[4]](#ref-4). The paper's own audio-only model on the enlarged data beats its real-data AVSR model (Tables 4, 6), so most of the claimed 16.2% relative gain comes from 512 h of added transcribed audio, not from the video. Table 5 omits every stronger Spanish system, and on MuAViC-es the 0.2-point lead over its baseline sits inside, and the 0.9-point gain just above, the test-set uncertainty that earlier Spanish work reports. The Catalan system's 19.6% trails Whisper-large-v3 at 18.3% on the same benchmark, a figure the same authors give in a [concurrent] preprint [[5]](#ref-5) and leave out here.

## Against the field, component by component

### M03 Training: speech-driven synthetic face video

**Usual approach:** 655 of 666 earlier visual or audio-visual recognisers train on recorded video only (Appendix). Of the eleven that use generated visual input, five are AVSR systems, and two of those, from one group, add Wav2Lip video to LRS2 and LRS3 AVSR training [[4]](#ref-4), the generator family used here (Sec. 2.1). Animating face images with transcribed speech is the SynthVSR recipe for lip reading [[6]](#ref-6); AVSR trained on visual input generated from audio is in [[7]](#ref-7).

**State of the art:** the best Spanish results use recorded video only: 6.7% on LIP-RTVE and 13.0% on CMU-MOSEAS-es (2024) [[2]](#ref-2), 8.1% on MuAViC-es (2025) [[3]](#ref-3). MixedVisual is 1.4 and 7.6 points behind on LIP-RTVE and MuAViC-es<!--calc-->.

The paper calls the transfer of synthetic-video gains to AVSR "an open question" (Sec. 1). He et al. tested it and saw clean LRS3 audio-visual WER rise from 11.3% to 12.6% with Wav2Lip augmentation [[4]](#ref-4); what is new is a positive result, not a design.

That result does not isolate the video. SynthAV-CV brings 512 h of Common Voice audio with transcripts, so MixedVisual trains on 718 h against 206 h (Table 2); the authors concede the sizes are not matched (Sec. 3.1.2). Their audio-only model on the mixed data gets 8.6%, 13.5% and 15.9% (Table 6), already below RealVisual's audio-visual 9.3%, 15.4% and 16.6% (Table 4): of the gains of 1.2, 2.5 and 0.9 points, 0.7, 1.9 and 0.7 need no video<!--calc-->. The video's share is the audio-visual over audio-only margin, 1.3% to 5.8% relative (Table 6). Verdict: standard.

### M12 Evaluation: uncertainty and baselines on the Spanish sets

**Usual approach:** 9 of 17 earlier recognisers on these Spanish test sets report one WER per system and 8 give a 95% interval or run spread (Appendix), including the two strongest LIP-RTVE and CMU-MOSEAS-es systems [[2]](#ref-2), [[8]](#ref-8). The paper reports no interval, seeds or repeated runs (Sec. 3.2).

**State of the art:** [[2]](#ref-2) (2024) gives 95% bootstrap intervals of ±0.4, ±1.3 and ±0.7 on LIP-RTVE, CMU-MOSEAS-es and MuAViC-es.

This undoes one named conclusion: MixedVisual "achieving the lowest WER in every case" (Sec. 4.2). On MuAViC-es (1,012 test utterances) the gain over RealVisual is 0.9 points and the lead over Anwar et al.'s 15.9% [[9]](#ref-9) is 0.2 points, against an interval half-width of about 0.7 reported on that set, which only the gain clears, barely<!--calc-->. The claim also holds only against Table 5's two baselines, which were fine-tuned on the 180 h MuAViC-es training set (Table 1, Sec. 4.2) and so run out of domain on LIP-RTVE and CMU-MOSEAS-es, where RealVisual trains in domain; the 17.6% to 9.3% gap on LIP-RTVE is mainly a domain effect<!--calc-->. Verdict: behind the best comparable work, which reports intervals on these sets.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Real AV corpora plus speech corpora | Recorded voiced-speech corpora | – | standard |
| M02 Training-only supervision | Corpus transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Real AV plus 512 h Wav2Lip video | Recorded video only (655) | 6.7% LIP-RTVE [[2]](#ref-2) | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | Face video and audio | Mouth-region video | – | standard |
| M06 Processing and decoding | AV-HuBERT Large, Transformer decoder | Pretrained AV encoder | – | standard |
| M07 Lexicon and LM | Not stated | Beam search, optional LM | – | not reported |
| M08 Output | Subword text | Subword text | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | Spanish test sets; non-public AV-CAT | Public test partitions | – | not reported |
| M12 Evaluation | One WER per system | One WER per system (9) | 6.7% (±0.4) LIP-RTVE [[2]](#ref-2) | behind |
| M13 Device and cost | Data not released; code public | Public code and data | – | standard |

## Where the claims outrun the evidence

- The abstract credits "augmenting real AV data with synthetic samples" with up to 16.2% relative WER reduction; Table 6 assigns most of it to the added audio, and no model pairs the 718 h with a still, unanimated face.
- "The first AVSR model for Catalan" (Sec. 4.6) comes with no external reference on AV-CAT; the same authors report Whisper-large-v3 at 18.3% there against 19.6% [[5]](#ref-5). Recognition without audio-visual data in the language was shown earlier [[10]](#ref-10). AV-CAT is not released (Data availability), and the LIP-RTVE partition and speaker overlap are not stated (Sec. 3.1.2), while [[2]](#ref-2) uses the speaker-independent partition.
- The 1.87% attribution difference (Sec. 4.4) is read as preserved reliance on vision, but video-only WER is 90.4% to 102% for the real-data model and 97% to 101.9% for the synthetic one (Table 3): both lean equally on a weak visual stream.

## What the field needs next

- M03: train on the 718 h with the Common Voice audio paired to a still face, and an audio-only model on 206 h, to measure the video's share directly.
- M12: report bootstrap intervals or repeated runs, and compare with [[2]](#ref-2) and [[3]](#ref-3), not only [[9]](#ref-9).
- M11: release AV-CAT or a public Catalan test set with Whisper-large-v3 and audio-only baselines.

## Questions for the authors

- Which LIP-RTVE partition is used, and are test speakers disjoint from training speakers?
- How were Anwar et al.'s WERs in Table 5 produced?
- Why is the Whisper-large-v3 result on AV-CAT from your concurrent preprint not reported here?
- The paper selects checkpoints on validation WER, the linked configuration on validation accuracy; which was used, on which validation set?
- Which beam size and language model produce the reported WERs, and were they tuned on test data?

## Appendix: literature search

Target first public 2026-09 (arXiv v1). Prior: first public before 2026-03; [concurrent]: 2026-03 to 2027-03; [later]: after; month from the arXiv id or earliest version, else year (2026 without a month: date unresolved). Versions merged by record key and real title.

- M03, topic synthetic-biosignal-training-data (topic table, appended). Inclusion rule: lip-reading or audio-visual recognisers trained on visual input generated by a model (speech- or text-driven lip or face video, visual features generated from audio, real clips re-rendered in new poses), alone or with recorded video; perception studies, frames used only inside a loss or only at test time, repair of occluded real frames and related-work mentions excluded. Counts across all signals and years: slot-filled 1,526 unique studies; keyword matches 13 unique studies. Lip-reading and audio-visual population: 1,039 unique studies without the target; 856 prior (two undated studies dated by venue; two records of Su et al. merged), 189 removed (130 without a decoding task, 41 dataset or observational only, 14 surveys, 4 perception), leaving 666 decoders. Prior main-text keyword matches among them, 31, every one decided: 11 included (lip or face video from text or speech 7, among them [[4]](#ref-4) and [[6]](#ref-6); re-rendered real clips 1; visual features generated from audio 3, among them [[7]](#ref-7)); 5 of the 11 are audio-visual recognisers; 20 excluded (tool or related-work mentions, test-time-only generation, repair of occluded frames). [concurrent]: 1 included, same authors [[5]](#ref-5). Known-item recall 1.0 (2 of 2 synthetic-video works the target cites). Read: [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3).
- M12, topic spanish-avsr-benchmark-uncertainty-reporting (new topic). Inclusion rule: visual or audio-visual recognisers first public before 2026-03 reporting WER on the Spanish test sets of LIP-RTVE, CMU-MOSEAS or MuAViC (mTEDx-ES), merged by real title, plus every decoder the target cites; translation-only systems, VLRF-only studies, own-test-set studies, datasets, toolkits, surveys and [concurrent] work excluded. Counts: slot-filled 33 and keyword matches 33 unique studies, every one decided: 17 included, 16 excluded. Prior design: one WER per system 9 (among them [[9]](#ref-9) and [[3]](#ref-3)); 95% interval or run spread 8 (among them [[2]](#ref-2) and [[8]](#ref-8)). Best prior per test set: LIP-RTVE 6.7 and CMU-MOSEAS-es 13.0 [[2]](#ref-2); MuAViC-es 8.1 [[3]](#ref-3). Read: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [improving-audiovisual-speech-recognition-through-synthetic-visual-data-augmentation.bib](improving-audiovisual-speech-recognition-through-synthetic-visual-data-augmentation.bib).

1. <a id="ref-1"></a>Buitrago, P., Gálvez, P., Hernando, J. “Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation.” *Preprint submitted to Elsevier*, 2026. arXiv:[2609.31961](https://arxiv.org/abs/2609.31961). Target. [wiki: arxiv-2609.31961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31961/article.md)
2. <a id="ref-2"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Prior; best LIP-RTVE and CMU-MOSEAS-es AVSR results, 95% bootstrap intervals. [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
3. <a id="ref-3"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). Prior; best MuAViC-es AVSR result. [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
4. <a id="ref-4"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). Prior; Wav2Lip augmentation for AVSR training. [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md)
5. <a id="ref-5"></a>Buitrago, P., Hernando, J. “Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios.” *arXiv preprint*, 2026. arXiv:[2603.08249](https://arxiv.org/abs/2603.08249). Concurrent; same authors; Catalan results and Whisper comparison. [concurrent] [wiki: arxiv-2603.08249](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.08249/article.md)
6. <a id="ref-6"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; speech-driven synthetic lip video for VSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
7. <a id="ref-7"></a>Zhang, F., Zhu, Y., Wang, X., Chen, H., Sun, X., Xu, L. “Visual Hallucination Elevates Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2024, 38(17), 19542-19550. doi:[10.1609/aaai.v38i17.29926](https://doi.org/10.1609/aaai.v38i17.29926). Prior; AVSR trained on visual input generated from audio. [wiki: aaai-29926-vishallu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-29926-vishallu/article.md)
8. <a id="ref-8"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition.” *IberSPEECH 2024*, 2024, 166-170. doi:[10.21437/IberSPEECH.2024-34](https://doi.org/10.21437/IberSPEECH.2024-34). Prior; Spanish AVSR with 95% bootstrap intervals. [wiki: ib24-simt-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib24-simt-avsr/article.md) [wiki: iber24-simtavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iber24-simtavsr/article.md)
9. <a id="ref-9"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; the target's baseline. [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md) [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md)
10. <a id="ref-10"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630). arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). Prior; AVSR in languages without audio-visual training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md) [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md)
