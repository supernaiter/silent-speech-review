# Lip Reading Sentences in the Wild

Joon Son Chung, Andrew Senior, Oriol Vinyals, Andrew Zisserman. CVPR 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367) · arXiv:[1611.05358](https://arxiv.org/abs/1611.05358)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading), not only lip-reading papers.

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ordinary voiced speech BBC broadcast | Voiced speech recorded for training | 3,882 of 8,995 | ● Standard (Inherited from the LRW pipeline; broadcast voiced speech is the field default.) |
| M02 Teacher signal | Subtitles force-aligned Filtered by IBM Watson ASR | Paired transcripts as labels | 31 of 8,995 | ● Standard (Automatic subtitle-aligned labels inherited from LRW; standard for broadcast data.) |
| M03 Train / calibrate | Word-to-sentence length curriculum Scheduled sampling to 0.25 Uniform modality selection | Length curriculum for sequence decoders | 18 of 8,995 | ● Standard (First length curriculum in the wiki and widely copied, but the 76.5 to 61.1% WER gain is one run and was later attributed to sub-sequence augmentation, so not ahead.) |
| M04 Use-time act | Ordinary voiced speech TV video at test | Voiced speech at use time | 5,595 of 8,995 | ● Standard (Inherited; voiced speech at use time is the field default.) |
| M05 Sensing | Mouth crop 120 px grey, 25 Hz 5-frame early fusion 13-dim MFCC | Camera mouth ROI plus microphone | 7,329 of 8,995 | ● Standard (Inherited from LRW; camera mouth ROI plus microphone is the field default.) |
| M06 Decoding | LSTM encoders x2 Dual attention char decoder Beam 4 | Attention seq2seq decoding from non-audio signals | 36 of 8,995 | ● Standard (LAS imported from audio ASR; no decoder comparison on LRS and LRW/GRID results are fine-tunes of the LRS model, so method and data scale are confounded and it is not ahead.) |
| M07 Runtime aids | No external LM Decoder-internal LM Beam width 4 | External LM in beam search | 745 of 8,995 | ● Standard (No external LM with beam 4 is ordinary practice for attention decoders.) |
| M08 Output | Characters (45 symbols) Text | Text output | 3,268 of 8,995 | ● Standard (Character output is standard.) |
| M09 Confirmation | None | Confirmation in online systems only | 82 of 8,995 | – Not applicable (Offline benchmark study; confirmation does not apply.) |
| M10 Correction | None | Correction in online systems only | 82 of 8,995 | – Not applicable (Offline benchmark study; correction does not apply.) |
| M11 Eval reference | LRS (BBC, 118k sentences) Split by broadcast date Speaker overlap unstated | In-the-wild sentence test sets; speaker-disjoint only in some | 5 of 8,995 | ✕ Not reported (LRS made in-the-wild sentence lipreading measurable, but train/test speaker overlap is not reported and BBC presenters recur across broadcasts.) |
| M12 Evaluation | CER, WER, unigram BLEU; one run Professional lipreader on 200 clips Machine subset unstated | Machine vs human lipreader on the same material | 7 of 8,995 | ✕ Not reported (The machine beats the lipreader in direction, but whether 50.2% was scored on the same 200 clips and run-to-run variance are not reported.) |
| M13 Hardware & limits | 1 Titan X GPU, ~10 days Release promised in arXiv v2 only; never released | Compute and data availability reported | 6,075 of 8,995 | ● Standard (Compute is reported; the dataset release promised in arXiv v2 was dropped from the CVF version and LRS stayed unreleased.) |

</details>

## Verdict

The paper [[1]](#ref-1) changed three components: a dual-attention character decoder (M06), a word-to-sentence length curriculum (M03) and an automatically built BBC sentence benchmark (M11). M11 is its lasting contribution: its pipeline became LRS2-BBC and LRS3-TED [[2]](#ref-2), although LRS itself was never released [[3]](#ref-3). The decoder is standard: LAS carried over from ASR. On LSVSR data a phoneme-CTC system with an external language model later reached 40.9% against 76.8% WER for an attention model [[4]](#ref-4), but units, front end and decoding differ, so the decoder's share is unknown. The curriculum is standard: its 76.5% to 61.1% WER gain is one run, later attributed to sub-sequence augmentation [[5]](#ref-5). "Better than a professional lipreader" holds in direction (50.2% against 73.8% WER), but the conditions are unequal, the machine is not shown to have read the same 200 clips, and speaker independence is asserted, not shown.

## Against the field, component by component

### M06 Decoding: dual-attention character decoder (standard)

**Usual approach:** in 2016 non-audio decoders were classifiers or CTC, as in concurrent LipNet [[6]](#ref-6); the paper imports LAS attention decoding from audio ASR and adds a second attention for audio.

**State of the art:** Conformer encoders: Auto-AVSR [[7]](#ref-7) (2023, hybrid CTC/attention) 14.6% WER on LRS2, 19.1% on LRS3; LP-Conformer [[8]](#ref-8) (2023, RNN-T, 100k hours) 12.8% on LRS3. WAS itself scored 70.4% on LRS2-BBC [[3]](#ref-3).

36 confirmed works use it on non-audio input: none prior or concurrent, 35 later, including EEG [[9]](#ref-9) and acoustic sensing [[10]](#ref-10); cortical decoding dropped the attention [[11]](#ref-11). No decoders are compared on LRS; LRW (23.8% against 38.9%) and GRID (3.0%) are fine-tunes of the LRS model (§5.3–5.4), GRID on the speaker-overlapping split behind LipNet's 4.8%. Method and data scale stay confounded; with no repeated effect, not ahead.

### M03 Training: length curriculum (standard)

**Usual approach:** train on full sequences from the start; the paper starts from single words and lengthens to sentences.

**State of the art:** VTP [[5]](#ref-5) (2022, §4.4) trains on all sub-sequences at once, matches the curriculum (30.92% against 30.91% WER) and credits augmentation, not ordering.

18 confirmed works use the curriculum: none prior or concurrent, 17 later, including Deep Lip Reading [[12]](#ref-12) and Deep AVSR [[3]](#ref-3). The authors say it "presumably" acts as augmentation (§3.1) and show no convergence curves; the 15.4-point gain is one unattributed run, so standard, not ahead.

### M11 Ground truth: the LRS benchmark (not reported)

**Usual approach:** GRID (51 words) or word-level LRW [[13]](#ref-13) (500 words); concurrent Miao and Metze [[14]](#ref-14) used scene features of YouTube video, often without the speaker in view. LRS is the first in-the-wild sentence set of talking faces (17,428 words) of five confirmed (Appendix).

**State of the art:** LRS3-TED [[2]](#ref-2) (2018) splits by source video and argues, without labelling identities, that TED speakers rarely recur; no confirmed benchmark reports identity overlap.

LRS splits by broadcast date, but LRW §2 [[13]](#ref-13) says BBC presenters recur and the LRS3 paper says the same of LRS2-BBC. Of 6,882 test words, 6,641 (96.5%) appear in the audio-only text that also trains the decoder, so its internal language model has seen nearly the whole test vocabulary. Not reported means speaker overlap is never stated, not that the benchmark is weak.

### M12 Evaluation: machine against a human lipreader (not reported)

**Usual approach:** controlled material: letters A–F against 17 students [[15]](#ref-15), VCV syllables [[16]](#ref-16), GRID with three hearing-impaired people [[6]](#ref-6), slowly uttered sentences with 24 participants in VLRF [[17]](#ref-17). The paper is the first of seven confirmed to test a professional on in-the-wild sentences.

**State of the art:** Jain and Harte [[18]](#ref-18) (2026) score models and humans on identical material (65% against 83% WER) and ask whether the errors are human-like; LSVSR [[4]](#ref-4) reported professionals at 86.4% and 92.9%.

Not reported: the paper does not say whether 50.2% was scored on the lipreader's 200 clips; every number is one run.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training behaviour | Broadcast voiced speech | Voiced (3,882 / 7,388) | Same | standard |
| M02 Training labels | Aligned subtitles | Transcripts (31) | — | standard |
| M03 Training | Length curriculum | Full sequences (18 curricula) | Augmentation (2022) | standard |
| M04 Use-time behaviour | Broadcast voiced speech | Voiced speech (5,595) | Same | standard |
| M05 Sensing | 120 px mouth crop, 25 Hz; MFCC | Camera ROI (7,329) | Same | standard |
| M06 Decoding | Dual-attention seq2seq | CTC (36 attention, later) | CTC/attention Conformer (2023) | standard |
| M07 Use-time aids | No LM, beam 4 | LM in beam (745) | — | standard |
| M08 Output | Characters | Text (3,268) | Sub-words | standard |
| M09 Confirmation | None | Online only (82) | — | not applicable |
| M10 Correction | None | Online only (82) | — | not applicable |
| M11 Ground truth | LRS, date split | Word sets (5 sentence sets) | LRS3 (2018) | not reported |
| M12 Evaluation | One lipreader, 200 clips | Controlled tests (7) | Identical material (2026) | not reported |
| M13 Hardware | One GPU; data unreleased | Compute reported (6,075) | Public data | standard |

## Where the claims outrun the evidence

- **Lipreader comparison.** The lipreader saw the full face, knew the programme and had ten times the clip length (§5.2); the machine also learned from 342,644 audio-only sentences. The 73.8% excludes declined clips (87.6% with them). One lipreader, one pass: the direction holds, the margin does not.
- **"Lips help on clean audio"** holds in direction (13.9% WER against 16.8% for retrained Kaldi, Table 5), but its gain is over a weaker 17.7% audio-only baseline; noisy tests (62.9% to 42.0% at 0 dB) reuse the training SNRs with the noise type unstated.
- **Inconsistencies.** CVF §5.1 text gives CER 16.2% to 13.3%, Table 5 10.4% to 7.9%; §5.1 divides character edits by reference words, so CER is not per character; Table 3 gives LRW 400,000 (arXiv v2) or 450,000 (CVF) utterances.
- **Release.** arXiv v2 §1 promises the data; the CVF version drops it, and LRS stayed unreleased [[3]](#ref-3).

## What the field needs next

1. **M03:** ordering against sub-sequence augmentation, several seeds.
2. **M06:** attention, CTC and hybrid decoders on identical data, as LSVSR [[4]](#ref-4) began.
3. **M11:** test speakers disjoint by labelled identity, with overlap counts.
4. **M12:** humans and machine on identical clips with matched context and several lipreaders.

## Questions for the authors

- What is the WER on the 200 clips, with and without declined ones?
- Was each Table 5 row a separate run with the same stopping rule?
- How many test speakers appear in training?
- Was the test noise white, as in training?

## Appendix: literature search

Scan: 8,995 ledger folders (7,388 unique papers) at wiki commit `730b0b4`; candidates from ledger and full-text regular expressions, decisions from the source text. Concurrent means within ±6 months of first public release (arXiv v1, 2016-11). Counts include the target.

| Topic | Slot-filled | Pattern match | Confirmed | Read / unread | Known-item recall | Recall estimate |
|---|---:|---:|---:|---|---|---|
| M06 attention seq2seq decoding | 7,345 | 210 | 36 | 115 / 441 | 7/7 | 0.33 (6 of 30 full-text-only sample) |
| M03 length curriculum | 1,526 | 39 | 18 | 71 / 5 | 5/5 | 0.78 (4 of 30) |
| M11 in-the-wild sentence benchmark | 234 | 271 | 5 | 49 / 293 | 6/6 | 0.6 (2 of 19) |
| M12 human lipreader baseline | 6,960 | 64 | 7 | 116 / 0 | 4/5 | 0.81 (1 of 30) |

- **M06.** Inclusion: non-audio input (video, biosignals, neural, or audio-visual) decoded autoregressively into symbols by an attention encoder-decoder, with results; CTC-only and speech-feature outputs excluded. Confirmed: the target; later Deep Lip Reading [[12]](#ref-12), LSVSR [[4]](#ref-4), Deep AVSR [[3]](#ref-3), EEG [[9]](#ref-9), acoustic sensing [[10]](#ref-10), sub-word VTP [[5]](#ref-5) and 29 others (Can DNNs Learn to Lipread Full Sentences?, Modality Attention, Hearing Lips, hybrid CTC/attention AVSR, Conformer AVSR, LiRA, AVATAR, SSR7000 ultrasound, among them). All candidates first public before 2017-05 were read. LRW [[13]](#ref-13) was excluded (word classifier), Makin et al. [[11]](#ref-11) (no attention).
- **M03.** Inclusion: decoder training that starts from short units and lengthens the input as training proceeds; noise-level, difficulty or data-order curricula excluded. Confirmed: the target and 17 later, including Deep Lip Reading [[12]](#ref-12), Deep AVSR [[3]](#ref-3), LiRA and AV-RelScore. Prajwal et al. [[5]](#ref-5) excluded (augmentation replaces the curriculum).
- **M11.** Inclusion: sentence- or phrase-level audio-visual data built from uncontrolled video with automatic transcripts and a defined test split; word-level sets excluded. Confirmed: LRS (target), LSVSR [[4]](#ref-4), LRS3-TED [[2]](#ref-2), VoxLRS-SA, ViCocktail. Miao and Metze [[14]](#ref-14) excluded as a boundary case; LRW-Persian excluded (word-level).
- **M12.** Inclusion: machine and human lipreaders on the same data with the same metric; human scores quoted from literature excluded. Confirmed: Hilder et al. [[15]](#ref-15), Ma and Leijon [[16]](#ref-16) (prior); LipNet [[6]](#ref-6), VLRF [[17]](#ref-17) (concurrent); LSVSR [[4]](#ref-4), Jain and Harte [[18]](#ref-18) (later); the target. Potamianos et al. 2001 excluded (no visual-only human condition).

## References

Numbered by first citation; BibTeX in [refs.bib](refs.bib) with the same order and keys.

1. <a id="ref-1"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *Proc. IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444–3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). [[review]](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [[wiki: arxiv-1611.05358]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [[wiki: cvf-chung17-lipreadwild]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Zisserman, A. “LRS3-TED: a large-scale dataset for visual speech recognition.” *arXiv preprint*, 2018. arXiv:[1809.00496](https://arxiv.org/abs/1809.00496). [later] [[wiki: arxiv-1809.00496]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00496/article.md)
3. <a id="ref-3"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108v2](https://arxiv.org/abs/1809.02108v2). [later] [[review]](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [[wiki: arxiv-1809.02108]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [[wiki: doi-10.1109-tpami.2018.2889052]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
4. <a id="ref-4"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). [later] [[wiki: arxiv-1807.05162]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [[wiki: isca-shillingford19-largescale]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19-largescale/article.md) [[wiki: isca-shillingford19_interspeech]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
5. <a id="ref-5"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Sub-word Level Lip Reading With Visual Attention.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022. arXiv:[2110.07603](https://arxiv.org/abs/2110.07603). [later] [[review]](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sub-word-level-lip-reading-with-visual-attention) [[wiki: arxiv-2110.07603]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2110.07603/article.md) [[wiki: cvf-prajwal22-subword-vtp]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal22-subword-vtp/article.md) [[wiki: cvpr22-prajwal]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr22-prajwal/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [concurrent] [[review]](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [[wiki: arxiv-1611.01599]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [later] [[wiki: arxiv-2303.14307]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
8. <a id="ref-8"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). [later] [[wiki: arxiv-2302.10915]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
9. <a id="ref-9"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). [later] [[wiki: arxiv-1908.05743-eegasr]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
10. <a id="ref-10"></a>Luo, J., Wang, J., Cheng, N., Jiang, G., Xiao, J. “End-to-End Silent Speech Recognition with Acoustic Sensing.” *arXiv preprint*, 2020. arXiv:[2011.11315](https://arxiv.org/abs/2011.11315). [later] [[review]](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing) [[wiki: arxiv-2011.11315]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.11315/article.md)
11. <a id="ref-11"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder–decoder framework.” *Nature Neuroscience*, 2020, 23, 575–582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [later] [[wiki: pmc-10560395-makin]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
12. <a id="ref-12"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018. arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). [later] [[wiki: arxiv-1806.06053]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md) [[wiki: isca-afouras18b-deeplip]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b-deeplip/article.md) [[wiki: isca-afouras18b_deeplipread]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_deeplipread/article.md) [[wiki: isca-afouras18b_interspeech]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-afouras18b_interspeech/article.md)
13. <a id="ref-13"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Proc. Asian Conference on Computer Vision (ACCV 2016), LNCS 10112*, 2016, 87–103. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). [concurrent] [[wiki: w2594690981-lrw]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [[wiki: doi-10.1007-978-3-319-54184-6_6]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
14. <a id="ref-14"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Proc. Interspeech 2016*, 2016. doi:[10.21437/Interspeech.2016-412](https://doi.org/10.21437/Interspeech.2016-412). [concurrent] [[wiki: isca-miao16-opendomain]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16-opendomain/article.md)
15. <a id="ref-15"></a>Hilder, S., Harvey, R., Theobald, B. “Comparison of human and machine-based lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP)*, 2009. <https://www.isca-archive.org/avsp_2009/hilder09_avsp.html> [[wiki: isca-hilder09_avsp]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder09_avsp/article.md)
16. <a id="ref-16"></a>Ma, Z., Leijon, A. “Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-60](https://doi.org/10.21437/Interspeech.2009-60). [[wiki: isca-ma09_avcon]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma09_avcon/article.md) [[wiki: isca-ma09_avconsonant]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma09_avconsonant/article.md) [[wiki: isca-ma09_interspeech]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma09_interspeech/article.md)
17. <a id="ref-17"></a>Fernandez-Lopez, A., Martinez, O., Sukno, F. M. “Towards Estimating the Upper Bound of Visual-Speech Recognition: The Visual Lip-Reading Feasibility Database.” *arXiv preprint*, 2017. arXiv:[1704.08028](https://arxiv.org/abs/1704.08028). [concurrent] [[wiki: arxiv-1704.08028]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08028/article.md)
18. <a id="ref-18"></a>Jain, R., Harte, N. “The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?” *arXiv preprint*, 2026. arXiv:[2606.07435](https://arxiv.org/abs/2606.07435). [later] [[wiki: arxiv-2606.07435]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435/article.md) [[wiki: arxiv-2606-07435-lipgap]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07435-lipgap/article.md) [[wiki: arxiv-2606.07435-lipgap]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435-lipgap/article.md) [[wiki: isca-jain26_interspeech]](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jain26_interspeech/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`components/M03/length-curriculum.csv`](../../components/M03/length-curriculum.csv): M03 topic "length-curriculum", every candidate paper with its decision (18 confirmed, 71 candidates read, 5 unread)
- [`components/M06/attention-seq2seq-decoding.csv`](../../components/M06/attention-seq2seq-decoding.csv): M06 topic "attention-seq2seq-decoding", every candidate paper with its decision (36 confirmed, 115 candidates read, 441 unread)
- [`components/M11/in-the-wild-sentence-benchmark.csv`](../../components/M11/in-the-wild-sentence-benchmark.csv): M11 topic "in-the-wild-sentence-benchmark", every candidate paper with its decision (5 confirmed, 49 candidates read, 293 unread)
- [`components/M12/human-lipreader-baseline.csv`](../../components/M12/human-lipreader-baseline.csv): M12 topic "human-lipreader-baseline", every candidate paper with its decision (6960 slot-filled, 64 pattern match, usual design in 40, 116 read in full)


## More reviews in Lip & face video

- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM (M06), which became the field default, and per-step training (M03) are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features (M06) are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.
- [Improved Speech Reconstruction from Silent Video](../improved-speech-reconstruction-from-silent-video/) (2017). Optical-flow tower (M05) and mel-to-linear post-net (M06) are standard: no flow gain in Table 5; trails Le Cornu on S3; no listener test (M12); Lip2Wav's re-run: 27.83% vs 14.08% WER.
- [Seeing Through Noise: Visually Driven Speaker Separation and Enhancement](../seeing-through-noise-visually-driven-speaker-separation-and-enhancement/) (2017). Uses visual speech predictions from face video to build masks that separate or enhance a target speaker from audio mixtures, beating audio-only separation on GRID and TCD-TIMIT. Not an SSI paper.
- [Vid2speech: Speech Reconstruction from Silent Video](../vid2speech-speech-reconstruction-from-silent-video/) (2017). Raw-face CNN to LSP (M05, M06) is standard: 82.6% vs 40.0% over Le Cornu and Milner mixes in forced-choice listening (M12); as a whole system it later scores 44.92% vs 14.08% GRID WER (Lip2Wav).
- [Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture](../audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture/) (2018). No earlier sentence-level AVSR study in the ledger trains hybrid CTC/attention (0 of 32), but no CTC- or attention-only result, LRW under the no-external-data claim, one run: standard.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
