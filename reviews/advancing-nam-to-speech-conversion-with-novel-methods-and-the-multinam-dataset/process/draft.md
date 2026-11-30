# Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset

Neil Shah, Shirish Karande, Vineet Gandhi. ICASSP 2025, 2025. DOI: [10.1109/ICASSP49660.2025.10890101](https://doi.org/10.1109/ICASSP49660.2025.10890101) · arXiv: [2412.18839](https://arxiv.org/abs/2412.18839)

## Verdict

The paper [[1]](#ref-1) changes the training target (M02), adding a lip-to-speech diffusion target (Diff-NAM) to forced-alignment TTS targets, and the corpus (M05), adding face video to murmur and whisper; both are standard. Synthesized targets come from the group's two [concurrent] papers [[2]](#ref-2), [[3]](#ref-3), while 16 of 21 prior converters train on recorded, time-aligned speech or whisper (Appendix). Diff-NAM beats the other video routes and per-speaker MFA-TTS, but the NAM-plus-text target pooled over both speakers gives lower converted WER, 26.38% against 32.39% (S1) and 32.61% against 38.94% (S2) (Table II); the authors' [later] paper names StethoSpeech the best simulation [[4]](#ref-4). Its claim to remove reliance on NAMs (§V) overreaches: Diff-NAM is conditioned on NAM embeddings and ground-truth text (§III-C). The claim that methods and datasets overlook video (§I) is contradicted by audiovisual NAM conversion in 2008 [[5]](#ref-5) and audiovisual whisper corpora [[6]](#ref-6). No test split, recognizer size or listener test is given (M12).

## Against the field, component by component

### M02 Training-only supervision: source of the training target

**Usual approach:** Of 21 prior converters of murmur or whisper into speech (pattern match, Appendix), 16 train on recorded speech or whisper time-aligned with the input [[7]](#ref-7), [[8]](#ref-8); 2 use unpaired data, none a synthesized target. Here every target is synthesized: MFA-TTS or Diff-NAM, conditioned on lip video, synthetic-NAM embeddings and ground-truth text (§III-C).

**State of the art:** The group's [later] alignment-free model (2025) reaches 17.85% WER on MultiNAM S1 and 40.10% on S2 (whisper-medium, 5% test split, 83.52 h of pairs including synthetic ones) [[4]](#ref-4); against MFA-TTS pooled over both speakers here, 26.38% and 32.61% (Table II), that is better for S1 and worse for S2 (inference).

Synthesized targets are [concurrent] same-group work, whisper resynthesis [[2]](#ref-2) and NAM–text duration TTS [[3]](#ref-3); the cited prior, Mspec-Net, aligns studio speech by DTW [[9]](#ref-9). The video route loses on its own step to the pooled NAM-plus-text target, simulated WER 17.24% against 12.37% (S1) and 21.73% against 19.64% (S2) (Table II). Its win over per-speaker MFA-TTS is not data-matched, as Diff-NAM's pooling is unstated (§III-C). The authors limit the claim to "lip-to-speech methods" (§IV-B); their [later] paper reports "generalization and intelligibility issues" [[4]](#ref-4). Verdict: standard.

### M05 Sensors: corpus channels

**Usual approach:** Of 23 prior converters and corpora in the same population, 21 record murmur or whisper with an air microphone and no video (pattern match, Appendix); the public NAM corpus used here, CSTR NAM TIMIT Plus, gives 40 minutes from one speaker (§II) [[10]](#ref-10). MultiNAM adds face video and text, 7.96 h from two speakers, with an off-the-shelf stethoscope (§II).

**State of the art:** The [concurrent] StethoText corpus is larger, 4.38 h and 4.18 h from two speakers plus 7 hours from ten others, no video [[4]](#ref-4) (2025); the one audiovisual NAM set in the population has 120 training and 25 test sentences from one speaker [[5]](#ref-5) (Appendix).

Prior work contradicts §I: face markers fused with NAM-microphone whisper cut spectral distortion by 2.3% and voicing error by 16.5% in conversion [[5]](#ref-5), facial video was fused with NAM for recognition [[11]](#ref-11), and audiovisual whisper corpora have 11, 111 and 10 speakers [[6]](#ref-6) (totals: inference); none is cited. Verdict: standard.

### M12 Evaluation: test protocol

**Usual approach:** 14 of the 21 prior converters report a listener rating or dictation test, 4 an ASR error rate (pattern match, Appendix); ten listeners transcribed in [[7]](#ref-7). Here only Whisper WER and CER, model size unstated (§II).

**State of the art:** The [later] same-group paper (2025) states a 5% per-speaker split and whisper-medium and tests unseen speakers, 27.72% WER for StethoText S11 [[4]](#ref-4).

No split, seeds or overlap rule is given (§II–IV), yet AV-HuBERT is fine-tuned on all video–text pairs (§III-C). The per-speaker MFA-TTS rates, 56.65% and 69.45%, equal the speaker-specific StethoSpeech rows of the [later] paper, which suggests its 5% split (inference). HuBERT-HiFi on CSTR gives 23.77% WER and 14.00% CER here (Table I) but 24.73% and 12.43% with a 13% random test split in the [concurrent] paper [[2]](#ref-2), unexplained. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Two healthy speakers, read sentences | Read sentences | – | standard |
| M02 Training-only supervision | Synthesized targets: MFA-TTS or Diff-NAM | Recorded, time-aligned target (pattern match 16) | 17.85% WER S1, 2025 [[4]](#ref-4) | standard |
| M03 Training and adaptation | Per-speaker or pooled; LRS3-pretrained simulators | Per-speaker training | – | standard |
| M04 Use-time action | Murmur with soft whisper | Murmur or whisper | – | standard |
| M05 Sensors | Stethoscope; NAM, whisper, video, text; 7.96 h | Air microphone, no video (pattern match 21) | StethoText, 12 speakers [[4]](#ref-4) | standard |
| M06 Processing and decoding | NAR Seq2Seq to HuBERT space, CTC head | Spectral mapping | – | standard |
| M07 Lexicon and LM | None at use time | None | – | standard |
| M08 Output | Speech, one voice | Speech audio | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Prompt text | Prompt text | – | standard |
| M12 Evaluation | Whisper ASR only; split unstated | Listener test (pattern match 14) | 5% split, unseen speaker [[4]](#ref-4) | not reported |
| M13 Device and cost | Consumer stethoscope; offline | Offline | – | standard |

## Where the claims outrun the evidence

- "To eliminate reliance on NAMs/whispers" (§V): Diff-NAM is conditioned on NAM embeddings, synthesizes NAMs with a decoder trained on recorded NAMs, and uses ground-truth text (§III-C). It removes whisper, not NAM.
- Diff-NAM against Lipvoicer, 17.24% against 27.01% for S1 (Table II), changes encoder, conditioning and settings at once, unablated (§III-C).
- The best target, whisper-based MFA-TTS at 5.84% for S1 (Table I, §IV-A), never reaches converted speech (Table II).
- Mspec-Net is scored on MultiNAM (§IV-B) with no stated target; the group's [concurrent] paper could not train it without studio speech [[2]](#ref-2).

## What the field needs next

- M02: one held-out split comparing recorded, NAM–text TTS and video targets on one converter, and Diff-NAM without NAM conditioning.
- M05: fixed splits, session labels and more speakers, for unseen-speaker tests.
- M12: listener transcription next to ASR WER with a named recognizer, as in [[7]](#ref-7).

## Questions for the authors

- Which split and test count underlie Tables I–II, and were test videos in the AV-HuBERT fine-tuning?
- Which Whisper model and normalisation?
- On which target was Mspec-Net trained for MultiNAM?
- What converted WER do whisper-derived targets give?

## Appendix: literature search

- Population for all topics: systems converting non-audible murmur or whisper into audible speech audio, plus corpora released for that task; electrolaryngeal and other alaryngeal-voiced input, recognizers, analysis studies, normal-to-whisper synthesis, speaker verification and overviews excluded; versions merged. Dated at the target's first public date, 2024-12: prior before 2024-06, [concurrent] 2024-06 to 2025-06.
- M02 whisper-to-normal-training-pairing. Inclusion rule: published table (whisper, NAM or alaryngeal speech converted to voiced speech, classified by supervision), filtered as above and classified by the source of the training target. Ledger: slot-filled 31 unique studies; pattern match 60 unique studies (all years). Filtered prior population 21 unique studies (12 NAM, 9 whisper; Mspec-Net named through the target's reference list): recorded time-aligned target 16, unpaired 2, no voiced target 2, not stated 1, synthesized target 0 (pattern match). [Concurrent]: 5, two of them same-group synthesized targets. Read in full: [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4), target. Known-item recall 1.0 (published seeds); 0.62 for 8 NAM seeds.
- M05 nam-whisper-corpus-paired-channels. Inclusion rule: the same population plus released corpora, classified by channels recorded with the murmur or whisper (air microphone, face or lip video), speakers and duration. Ledger pattern match 215 unique studies (mention count, all years); filtered prior population 23 unique studies: air-microphone channel without video 21, video 2 (pattern match); 2 further audiovisual whisper corpora named through [[6]](#ref-6). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[11]](#ref-11), [[4]](#ref-4), target. Known-item recall 1.0.
- M12 whisper-conversion-evaluation. Inclusion rule: published table (same population as M02, classified by evaluation measure), with this review's filter. Ledger: pattern match 60 unique studies (all years). Filtered prior population 21: listener rating or dictation 14, spectral distance 12, ASR error 4, none stated 3 (pattern match; a study counts under every measure). Read in full: [[7]](#ref-7), [[2]](#ref-2), [[4]](#ref-4), target.

## References

Numbered by first citation. BibTeX in the same order and keys: [advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset.bib](advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset.bib).

1. <a id="ref-1"></a>Shah, N., Karande, S., Gandhi, V. “Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890101](https://doi.org/10.1109/ICASSP49660.2025.10890101). arXiv:[2412.18839](https://arxiv.org/abs/2412.18839). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset) [wiki: arxiv-2412.18839](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.18839/article.md)
2. <a id="ref-2"></a>Shah, N., Karande, S., Gandhi, V. “Towards Improving NAM-to-Speech Synthesis Intelligibility using Self-Supervised Speech Models.” *Proc. Interspeech 2024*, 2024, 2470-2474. doi:[10.21437/Interspeech.2024-672](https://doi.org/10.21437/Interspeech.2024-672). arXiv:[2407.18541](https://arxiv.org/abs/2407.18541). Same group; the target's HuBERT-HiFi baseline. [concurrent] [wiki: arxiv-2407.18541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.18541/article.md) [wiki: isca-shah24-namssl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah24-namssl/article.md)
3. <a id="ref-3"></a>Shah, N., Sahipjohn, N., Tambrahalli, V., Subramanian, R., Gandhi, V. “StethoSpeech: Speech Generation Through a Clinical Stethoscope Attached to the Skin.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2024, 8(3). doi:[10.1145/3678515](https://doi.org/10.1145/3678515). Same group; the target's MFA-TTS baseline (target ref. [14]). [concurrent]
4. <a id="ref-4"></a>Shah, N., Karande, S., Gandhi, V. “NAM-to-Speech Conversion with Multitask-Enhanced Autoregressive Models.” *Proc. Interspeech 2025*, 2025, 5608-5612. doi:[10.21437/Interspeech.2025-1537](https://doi.org/10.21437/Interspeech.2025-1537). Same group. [later] [wiki: isca-shah25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25_interspeech/article.md) [wiki: isca-shah25-nammultitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shah25-nammultitask/article.md)
5. <a id="ref-5"></a>Tran, V., Bailly, G., Loevenbruck, H., Jutten, C. “Improvement to a NAM captured whisper-to-speech system.” *Proc. Interspeech 2008*, 2008, 1465-1468. doi:[10.21437/Interspeech.2008-422](https://doi.org/10.21437/Interspeech.2008-422). [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md)
6. <a id="ref-6"></a>Zhou, J., Hu, Y., Lian, H., Pang, C., Wang, H., Tao, L. “An Audio-Visual Whisper Database in Chinese.” *Journal of Physics: Conference Series*, 2019, 1237, 022106. doi:[10.1088/1742-6596/1237/2/022106](https://doi.org/10.1088/1742-6596/1237/2/022106). [wiki: doi-10.1088-1742-6596-1237.2.022106](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1742-6596-1237.2.022106/article.md)
7. <a id="ref-7"></a>Toda, T., Shikano, K. “NAM-to-Speech Conversion with Gaussian Mixture Models.” *Proc. Interspeech 2005*, 2005, 1957-1960. doi:[10.21437/Interspeech.2005-611](https://doi.org/10.21437/Interspeech.2005-611). [wiki: isca-toda05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toda05_interspeech/article.md)
8. <a id="ref-8"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
9. <a id="ref-9"></a>Malaviya, H., Shah, J., Patel, M., Munshi, J., Patil, H. A. “Mspec-Net: Multi-Domain Speech Conversion Network.” *Proc. IEEE ICASSP 2020*, 2020, 7764-7768. doi:[10.1109/ICASSP40776.2020.9052966](https://doi.org/10.1109/ICASSP40776.2020.9052966). Target ref. [12].
10. <a id="ref-10"></a>Yamagishi, J., Brown, G., Yang, C., Clark, R., King, S. “CSTR NAM TIMIT Plus (Version 0.8).” *University of Edinburgh DataShare*, 2012. doi:[10.7488/ds/2994](https://doi.org/10.7488/ds/2994). [wiki: doi-10.7488-ds-2994](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7488-ds-2994/article.md)
11. <a id="ref-11"></a>Heracleous, P., Hagita, N. “Non-Audible Murmur Recognition Based on Fusion of Audio and Visual Streams.” *Proc. Interspeech 2010*, 2010, 2706-2709. doi:[10.21437/Interspeech.2010-717](https://doi.org/10.21437/Interspeech.2010-717). [wiki: isca-heracleous10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_interspeech/article.md) [wiki: isca-heracleous10-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10-nam/article.md) [wiki: isca-heracleous10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10/article.md)
