# Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation

Pol Buitrago, Pol Gálvez, Javier Hernando. Preprint (submitted to Elsevier), 2026. [arXiv:2609.31961](https://arxiv.org/abs/2609.31961)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Real AV corpora plus speech corpora | Recorded voiced-speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Corpus transcripts | Transcripts |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Real AV plus 512 h Wav2Lip video | Recorded video only | 655 of 666 | ● Standard (AVSR on audio-generated video shown before [@yang2024audiovsr]; gain mostly from added audio.) |
| M04 Use-time act | Voiced speech, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Face video and audio | Mouth-region video |  | ● Standard (AV-HuBERT recipe.) |
| M06 Decoding | AV-HuBERT Large, Transformer decoder | Pretrained AV encoder |  | ● Standard (Lineage of [@anwar2023muavic].) |
| M07 Runtime aids | Not stated | Beam search, optional LM |  | ✕ Not reported (Beam and LM not given.) |
| M08 Output | Subword text | Subword text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Spanish test sets; non-public AV-CAT | Public test partitions |  | ● Standard (AV-CAT not public; LIP-RTVE partition not stated.) |
| M12 Evaluation | One WER per system | One WER per system | 9 of 17 | ● Standard (No intervals or runs; MuAViC-es lead over Anwar et al. 0.2 points.) |
| M13 Hardware & limits | Data not released; code public | Public code and data |  | ● Standard (Third-party licensing.) |

</details>

## Verdict

MixedVisual's 8.1%, 12.9% and 15.7% WER on LIP-RTVE, CMU-MOSEAS-es and MuAViC-es [[1]](#ref-1) was below the best on two of the three sets when it appeared and level on the third, against 6.7% (±0.4) and 13.0% (±1.3) for a Branchformer model [[2]](#ref-2) and 8.1% on MuAViC-es for mWhisper-Flamingo [[3]](#ref-3); nothing later has changed that. The LIP-RTVE and CMU-MOSEAS-es results, the audio-only control and every Catalan number were first public in March 2026 in the same group's earlier [concurrent] preprint [[4]](#ref-4) (reviewed [here](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/bootstrapping-audiovisual-speech-recognition-in-zero-av-resource-scenarios)); this paper adds MuAViC-es, the baseline comparison, video-only and attribution analyses, and Spanish noise tests. The one changed component, speech-driven synthetic video in AVSR training, is standard: AudioVSR had already trained AVSR on video generated from audio and reported a gain [[5]](#ref-5). The authors themselves flag the added audio as a possible source of the gain (Sec. 3.1.2); their own audio-only model on the enlarged data beats their real-data AVSR model (Tables 4, 6), so most of the 16.2% relative gain needs no video. The Catalan system's 19.6% trails Whisper-large-v3 at 18.3% on the same benchmark, a figure the authors reported in March 2026 and drop here.

## Against the field, component by component

### M03 Training: speech-driven synthetic face video

**Usual approach:** 655 of 666 earlier visual or audio-visual recognisers train on recorded video only (Appendix). Of the eleven that use generated visual input, five are AVSR systems. The closest is AudioVSR, which the paper cites: it turns audio-only data into Wav2Lip-style video, mixes it with real video, and reports AVSR WER of 5.4% against 6.3% for OpenSR with no target-domain video in training (Table 2) [[5]](#ref-5). He et al. re-render the existing LRS2 and LRS3 clips with Wav2Lip, adding no audio [[6]](#ref-6); SynthVSR animates face images with transcribed speech for lip reading [[7]](#ref-7); [[8]](#ref-8) trains AVSR on visual input generated from audio.

**State of the art:** the best Spanish results use recorded video only: 6.7% on LIP-RTVE and 13.0% on CMU-MOSEAS-es (2024) [[2]](#ref-2), 8.1% on MuAViC-es (2025) [[3]](#ref-3). MixedVisual is 1.4 and 7.6 points behind on LIP-RTVE and MuAViC-es<!--calc-->.

Neither the design nor a positive AVSR result is new (Appendix); what is new is the Spanish and Catalan setting at 512 h of synthetic video.

The authors' caveat is the right one. In their March 2026 report they wrote that some of the improvement "could stem from the additional acoustic coverage" [[4]](#ref-4), and here they concede the sizes are not matched (Sec. 3.1.2): MixedVisual trains on 718 h against 206 h (Table 2). What the review adds is the size of the effect. The audio-only model on the mixed data gets 8.6%, 13.5% and 15.9% (Table 6), already below RealVisual's audio-visual 9.3%, 15.4% and 16.6% (Table 4): of the gains of 1.2, 2.5 and 0.9 points, at least 0.7, 1.9 and 0.7 need no video, since that comparison also drops the real video<!--calc-->. The synthetic video's share is at most the audio-visual over audio-only margin, 1.3% to 5.8% relative (Table 6), which also contains the real video of the 206 h. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Real AV corpora plus speech corpora | Recorded voiced-speech corpora | – | standard |
| M02 Training-only supervision | Corpus transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Real AV plus 512 h Wav2Lip video | Recorded video only (655) | 6.7% LIP-RTVE, clean, recorded video, external LM [[2]](#ref-2) | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | Face video and audio | Mouth-region video | – | standard |
| M06 Processing and decoding | AV-HuBERT Large, Transformer decoder | Pretrained AV encoder | – | standard |
| M07 Lexicon and LM | Not stated | Beam search, optional LM | – | not reported |
| M08 Output | Subword text | Subword text | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | Spanish test sets; non-public AV-CAT | Public test partitions | – | standard |
| M12 Evaluation | One WER per system | One WER per system (9) | 95% bootstrap intervals [[2]](#ref-2) | standard |
| M13 Device and cost | Data not released; code public | Public code and data | – | standard |

## Where the claims outrun the evidence

- Synthetic-video transfer to AVSR is called "an open question" (Sec. 1), yet the paper cites AudioVSR, which had answered it for AVSR [[5]](#ref-5).
- The abstract credits "augmenting real AV data with synthetic samples" with up to 16.2% relative WER reduction; Table 6 assigns most of it to the added audio, and no model pairs the 718 h with a still, unanimated face.
- MixedVisual "achieving the lowest WER in every case" (Sec. 4.2) holds only against Table 5's two baselines. On MuAViC-es its lead over Anwar et al.'s 15.9% [[9]](#ref-9) is 0.2 points, within the ±0.7 single-system interval reported on that test set [[2]](#ref-2) (not a paired test). The monolingual baseline was fine-tuned only on MuAViC-es (180 h, Sec. 4.2) and the multilingual one on MuAViC, so both run out of domain on LIP-RTVE and CMU-MOSEAS-es, where RealVisual trains in domain; much of the 17.6% to 9.3% gap on LIP-RTVE is likely a domain effect.
- "The first AVSR model for Catalan" (Sec. 4.6) comes with no external reference on AV-CAT here, although the authors reported Whisper-large-v3 at 18.3% on it in March 2026 [[4]](#ref-4). AV-CAT is not released (Data availability).
- The 1.87% attribution difference (Sec. 4.4) is read as preserved reliance on vision, but video-only WER is 90.4% to 102% for the real-data model and 97% to 101.9% for the synthetic one (Table 3): both lean equally on a weak visual stream.

## What the field needs next

- M03: train on the 718 h with the Common Voice audio paired to a still face, and an audio-only model on 206 h, to measure the video's share directly.
- M12: report paired bootstrap tests or repeated runs, and compare with [[2]](#ref-2) and [[3]](#ref-3), not only [[9]](#ref-9).
- M11: release AV-CAT or a public Catalan test set with Whisper-large-v3 and audio-only baselines.

## Questions for the authors

- Which LIP-RTVE partition is used (the speaker-dependent test is the easier one [[10]](#ref-10)), and are test speakers disjoint from training speakers?
- How were Anwar et al.'s WERs in Table 5 produced?
- Why is the Whisper-large-v3 result on AV-CAT from your March 2026 preprint not reported here?
- The paper selects checkpoints on validation WER, the linked configuration on validation accuracy; which was used?
- Which beam size and language model produce the reported WERs, and were they tuned on test data?

## Appendix: literature search

Target first public 2026-09-25 (arXiv v1); its LIP-RTVE and CMU-MOSEAS-es results, audio-only control and Catalan results first appeared in the same group's arXiv:2603.08249v1 (2026-03-09), which is therefore a prior report. Population bins (month level, so arXiv:2603.08249 carries the [concurrent] label): prior before 2026-03; [concurrent]: 2026-03 to 2027-03; [later]: after; month from the arXiv id or earliest version, else year (2026 without a month: date unresolved). Versions merged by record key and real title.

- M03, topic synthetic-biosignal-training-data (topic table, appended). Inclusion rule: lip-reading or audio-visual recognisers trained on visual input generated by a model (speech- or text-driven lip or face video, visual features generated from audio, real clips re-rendered in new poses), alone or with recorded video; perception studies, frames used only inside a loss or only at test time, repair of occluded real frames and related-work mentions excluded. Counts across all signals and years: slot-filled 1,526 unique studies; keyword matches 13 unique studies. Lip-reading and audio-visual population: 1,039 unique studies without the target; 856 prior (two undated studies dated by venue; two records of Su et al. merged), 189 removed (130 without a decoding task, 41 dataset or observational only, 14 surveys, 4 perception), leaving 666 decoders. Prior main-text keyword matches among them, 31, every one decided: 11 included (lip or face video from text or speech 7, among them [[6]](#ref-6) and [[7]](#ref-7); re-rendered real clips 1; visual features generated from audio 3, among them [[8]](#ref-8)); 5 of the 11 are audio-visual recognisers; 20 excluded (tool or related-work mentions, test-time-only generation, repair of occluded frames). Same group: arXiv:2603.08249 (v1 2026-03-09, in the 2026-03 population bin) included as the earlier report of these results [[4]](#ref-4). Known-item recall 1.0 (2 of 2 synthetic-video works the target cites). Read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[11]](#ref-11), [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3).
- M12, topic spanish-avsr-benchmark-uncertainty-reporting (new topic). Inclusion rule: visual or audio-visual recognisers first public before 2026-03 reporting WER on the Spanish test sets of LIP-RTVE, CMU-MOSEAS or MuAViC (mTEDx-ES), merged by real title, plus every decoder the target cites; translation-only systems, VLRF-only studies, own-test-set studies, datasets, toolkits, surveys and [concurrent] work excluded. Counts: slot-filled 33 and keyword matches 33 unique studies, every one decided: 17 included, 16 excluded. Prior design: one WER per system 9 (among them [[9]](#ref-9) and [[3]](#ref-3)); 95% interval or run spread 8 (among them [[2]](#ref-2) and [[12]](#ref-12)). Best prior per test set: LIP-RTVE 6.7 and CMU-MOSEAS-es 13.0 [[2]](#ref-2); MuAViC-es 8.1 [[3]](#ref-3). Read: [[2]](#ref-2), [[12]](#ref-12), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Buitrago, P., Gálvez, P., Hernando, J. “Improving Audiovisual Speech Recognition through Synthetic Visual Data Augmentation.” *Preprint submitted to Elsevier*, 2026. arXiv:[2609.31961](https://arxiv.org/abs/2609.31961). Target. [wiki: arxiv-2609.31961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.31961/article.md)
2. <a id="ref-2"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Prior; best LIP-RTVE and CMU-MOSEAS-es AVSR results, 95% bootstrap intervals. [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
3. <a id="ref-3"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). Prior; best MuAViC-es AVSR result. [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
4. <a id="ref-4"></a>Buitrago, P., Hernando, J. “Bootstrapping Audiovisual Speech Recognition in Zero-AV-Resource Scenarios.” *arXiv preprint*, 2026. arXiv:[2603.08249](https://arxiv.org/abs/2603.08249). Same group; earlier report (v1 2026-03-09) of the Spanish augmentation, audio-only control and Catalan results; v2 (2026-09-29) cites the target. [concurrent] [wiki: arxiv-2603.08249](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.08249/article.md)
5. <a id="ref-5"></a>Yang, X., Cheng, X., Duan, J., Qiu, H., Hong, M., Fang, M., et al. “AudioVSR: Enhancing Video Speech Recognition with Audio Data.” *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2024, 15352-15361. doi:[10.18653/v1/2024.emnlp-main.858](https://doi.org/10.18653/v1/2024.emnlp-main.858). Prior; AVSR trained on video generated from audio, cited by the target. [wiki: acl-2024emnlp858-audiovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2024emnlp858-audiovsr/article.md)
6. <a id="ref-6"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). Prior; Wav2Lip augmentation for AVSR training. [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md)
7. <a id="ref-7"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; speech-driven synthetic lip video for VSR. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
8. <a id="ref-8"></a>Zhang, F., Zhu, Y., Wang, X., Chen, H., Sun, X., Xu, L. “Visual Hallucination Elevates Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2024, 38(17), 19542-19550. doi:[10.1609/aaai.v38i17.29926](https://doi.org/10.1609/aaai.v38i17.29926). Prior; AVSR trained on visual input generated from audio. [wiki: aaai-29926-vishallu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-29926-vishallu/article.md)
9. <a id="ref-9"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; the target's baseline. [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md) [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md)
10. <a id="ref-10"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “LIP-RTVE: An Audiovisual Database for Continuous Spanish in the Wild.” *Proceedings of the Thirteenth Language Resources and Evaluation Conference (LREC)*, 2022, 2750-2758. arXiv:[2311.12457](https://arxiv.org/abs/2311.12457). Prior; speaker-dependent and speaker-independent partitions. [wiki: arxiv-2311.12457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12457/article.md) [wiki: lrec22-liprtve](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-liprtve/article.md)
11. <a id="ref-11"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/ICCV51701.2025.00630](https://doi.org/10.1109/ICCV51701.2025.00630). arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). Prior; AVSR in languages without audio-visual training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md) [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md)
12. <a id="ref-12"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Towards Parameter-Efficient Non-Autoregressive Spanish Audio-Visual Speech Recognition.” *IberSPEECH 2024*, 2024, 166-170. doi:[10.21437/IberSPEECH.2024-34](https://doi.org/10.21437/IberSPEECH.2024-34). Prior; Spanish AVSR with 95% bootstrap intervals. [wiki: ib24-simt-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib24-simt-avsr/article.md) [wiki: iber24-simtavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iber24-simtavsr/article.md)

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
- [`components/M03/synthetic-biosignal-training-data.csv`](../../components/M03/synthetic-biosignal-training-data.csv): M03 topic "synthetic-biosignal-training-data", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)
- [`components/M12/spanish-avsr-benchmark-uncertainty-reporting.csv`](../../components/M12/spanish-avsr-benchmark-uncertainty-reporting.csv): M12 topic "spanish-avsr-benchmark-uncertainty-reporting", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
