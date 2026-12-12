# End-to-End Lip-Reading Open Cloud-Based Speech Architecture

Sanghun Jeon, Mun Sang Kim. Sensors 22(8), 2938, 2022. [doi:10.3390/s22082938](https://doi.org/10.3390/s22082938)

## Verdict

On its own kiosk test of 20 spoken commands mixed with eight DEMAND noises, the system [[1]](#ref-1) reached 89.76-95.01% word accuracy against 74.53-93.68% for the Microsoft cloud recogniser alone; no other study reports this test (Appendix), so it has no shared measure, and the nearest result, decision fusion on 10 OuluVS2 phrases with a 3-point gain at 0 dB [[2]](#ref-2), uses another corpus and a matched audio baseline. The one changed component, feeding the cloud recogniser's five-word hypothesis list into the network as a word2vec vector beside the lip features, is standard: it is the logit-level fusion of Wand and Schmidhuber [[3]](#ref-3) with the audio network swapped for a commercial service, a swap absent from 131 earlier decoders (Appendix) whose benefit is never measured. The lip-reading front end is the same group's network published four months earlier [[4]](#ref-4) [concurrent], presented here as new. The evaluation is behind: the audio-only row is open-vocabulary transcription scored by exact match while the fused system is a 20-way classifier, so the gains mix lip information with a vocabulary constraint that earlier word-level studies control [[5]](#ref-5), [[3]](#ref-3), [[2]](#ref-2). The abstract's "average" gain of 14.42% is the best single environment; the eight gains average 7.19 points<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: cloud recogniser hypotheses fused with a lip reader

**Usual approach:** all 131 earlier audio-visual decoders take an acoustic audio stream or fuse recognisers trained in house (Appendix): waveform learning [[5]](#ref-5), audio lattices rescored with visual posteriors [[6]](#ref-6), decision fusion [[2]](#ref-2), and word classification from concatenated logits of frozen audio and video networks [[3]](#ref-3). None of them uses a commercial recogniser's output (Appendix). The paper embeds Microsoft Azure's five returned words with word2vec beside the lip features (Sec. 3, 4.2).

**State of the art:** the kiosk test is private; a [concurrent] 2022 paper by the same group reuses the design for 53 classes [[7]](#ref-7). Today lips are added by opening a strong recogniser: Whisper-Flamingo (2024) feeds visual features into Whisper, 0.76% WER on LRS3 sentences [[8]](#ref-8) [later], not comparable here.

Against [[3]](#ref-3) the change is the provider and the interface: a closed service instead of an own network, word embeddings instead of logits over the task classes. Both discard information: summing the five vectors (Sec. 3) drops rank and confidence, and a misheard command enters only through the news-text neighbourhood of the wrong word, a poor proxy for confusing "off" with "of". The swap pays only if the service beats an in-house recogniser on the same 20 words; none is trained, nor is plain decision fusion [[2]](#ref-2) tried. The practical advantage, adding lips without access to the acoustic model, comes with unreported latency, network dependence and third-party handling of speech. The claim of the first such cloud-recogniser system (Sec. 1) holds as worded (Appendix); the integration is new, the fusion is not. Verdict: standard.

The visual branch is the network of [[4]](#ref-4), called new in Sec. 3; its 95.893% character accuracy (Sec. 5.3, split not stated) becomes 74.54% word accuracy at the kiosk, a gap the authors attribute to uncontrolled conditions (Sec. 5.6).

### M12 Evaluation: an audio baseline outside the task vocabulary

**Usual approach:** earlier word- and phrase-level audio-visual studies train the audio-only baseline on the same vocabulary: 500 LRW words [[5]](#ref-5), 51 GRID words [[3]](#ref-3), 10 OuluVS2 phrases [[2]](#ref-2). Here it is the cloud transcript scored by exact match (Sec. 4.2).

**State of the art:** with a matched audio baseline the fused gain at moderate noise is modest: 1.3 and 3.9 points at 5 and 0 dB on LRW (2018) [[5]](#ref-5), 3 points at 0 dB on ten phrases (2021) [[2]](#ref-2), whose authors note that a 10-class task keeps accuracy in noise high.

The reported gains, 1.33 to 15.23 points (Sec. 5.6), combine lip information with a classifier that can only answer one of 20 words, repairing an "of" for "off" that the audio row counts as an error. Visual-only accuracy, 74.54%, is at or below the audio-only row in every environment<!--calc-->, so the gain beyond the better single stream cannot be credited to the lips until a vocabulary-matched audio row exists. That undoes the claim that vision cut the spread across environments from 19.15 to 5.25 points (Sec. 6). Behind: three earlier studies meet the condition, the closest [[3]](#ref-3) (yardstick: best comparable work).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced commands, 40 speakers | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Word labels only | Labels only | – | standard |
| M03 Training and adaptation | Supervised, collected data | Supervised training | – | standard |
| M04 Use-time action | Voiced commands; audio and video | Voiced articulation | – | standard |
| M05 Sensors | Microphone; camera, kiosk webcam | Microphone plus face video | – | standard |
| M06 Processing and decoding | Cloud word list as word2vec, concatenated with a 3D-CNN lip reader | Acoustic input or in-house recognisers; cloud output in 0 of 131 | – | standard |
| M07 Lexicon and LM | 20 words; unnamed language model | Stated language model | – | not reported |
| M08 Output | One of 20 words | Word or character output | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted keywords | Prompted transcripts | – | standard |
| M12 Evaluation | Kiosk accuracy, eight noises; open-vocabulary audio row | Audio baseline on the same vocabulary | – | behind |
| M13 Device and cost | Parameters; no latency or service cost | Model size reported | – | not reported |

## Where the claims outrun the evidence

- The abstract's "average accuracy rate by 14.42%" is the living-room gain, 77.71% to 92.13% (Sec. 5.6).
- Sec. 6 claims 11.2 M fewer parameters than the baseline; Table 1 lists 4,571,388 and 3,455,857, about 1.12 M fewer<!--calc-->.
- Sec. 3 sums the five word vectors, Sec. 4.2 concatenates them.
- Sec. 3.4 mixes an unnamed language model into the beam search.

## What the field needs next

- M12: the kiosk test with audio baselines restricted to the 20 commands.
- M06: cloud-hypothesis embeddings against logit-level fusion with an in-house recogniser [[3]](#ref-3) on the same data.
- M13: round-trip latency and failure rate of the cloud recogniser at the kiosk.

## Questions for the authors

- How many speakers form the kiosk test, and what does the ± spread cover?
- Were the fusion layers trained on cloud outputs for clean or noisy audio?
- Are the five word vectors summed or concatenated, and which language model enters the beam search?
- How is the 11.05% average in Sec. 5.6 computed?

## Appendix: literature search

**M06, topic avsr-audio-stream-input-representation.** Inclusion rule: audio-visual speech recognition and lip-reading decoders among the studies matched by the topic table's pattern, versions merged, with the decoder decisions of the shared audio-visual population, dated against the target's first public month 2022-04 (Sensors, 12 April 2022): prior before 2021-10, [concurrent] 2021-10 to 2022-10, [later] after; month from the arXiv id, else the venue date. Each prior decoder is labelled by whether the output of an external commercial or cloud recogniser (transcript or hypothesis list) enters the model as the audio stream; a commercial recogniser used only to filter training labels or as a separate audio-only comparison row does not count, and fusion of own-trained single-modality recognisers is a different design. Counts (tier: pattern match, unique studies): 349 keyword matches in the topic table, 7,345 slot-filled; 322 decoders after excluding 27 non-decoders: 131 prior, 16 [concurrent], 175 [later]. Prior designs: external recogniser output as the audio stream 0 of 131; commercial or cloud recogniser terms appear in 22 prior main texts, each read at the matching passage (label filtering, a separate comparison row, affiliations or related work). Keyword search over every source text in the collection that names lip reading or audio-visual speech (speech API, cloud recogniser, commercial or off-the-shelf ASR, Google speech, Watson, Azure, word2vec, word embedding): 52 studies; the same design appears only in the target's two records and the same group's [concurrent] system [[7]](#ref-7). Known-item recall: 1.0 (1 of 1; the JSALT 2000 audio-visual workshop report cited by the target); 0.8 (4 of 5) for the topic table's seed set checked on this population, the missed seed being a 2023 study, [later] here. Read at the matching passage: [[3]](#ref-3), [[6]](#ref-6), [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8).

**M12, evaluation baseline.** No topic table; the three earlier word- or phrase-level audio-visual studies with an audio-only baseline trained on the same vocabulary named in the M12 section were read at the matching passage: [[5]](#ref-5), [[3]](#ref-3), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [end-to-end-lip-reading-open-cloud-based-speech-architecture.bib](end-to-end-lip-reading-open-cloud-based-speech-architecture.bib).

1. <a id="ref-1"></a>Jeon, S., Kim, M. S. “End-to-End Lip-Reading Open Cloud-Based Speech Architecture.” *Sensors*, 2022, 22(8), 2938. doi:[10.3390/s22082938](https://doi.org/10.3390/s22082938). Target. [wiki: doi-10.3390-s22082938](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22082938/article.md) [wiki: pmc-9029225-cloudlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9029225-cloudlip/article.md)
2. <a id="ref-2"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition.” *Future Internet*, 2021, 13(7), 182. doi:[10.3390/fi13070182](https://doi.org/10.3390/fi13070182). Prior; decision fusion of own-trained ASR and VSR on 10 OuluVS2 phrases, 3 points over ASR at 0 dB city-road noise. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-angle-lipreading-with-angle-classification-based-feature-extraction-and-its-application-to-aud) [wiki: mdpi-fi13070182](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-fi13070182/article.md)
3. <a id="ref-3"></a>Wand, M., Schmidhuber, J. “Fusion Architectures for Word-Based Audiovisual Speech Recognition.” *Interspeech 2020*, 2020, 3491-3495. doi:[10.21437/Interspeech.2020-2117](https://doi.org/10.21437/Interspeech.2020-2117). Prior; word classification from concatenated logits of frozen audio and video recognisers, GRID 51 words, speaker-dependent. [wiki: isca-wand20-fusionarch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand20-fusionarch/article.md) [wiki: isca-wand20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand20_interspeech/article.md)
4. <a id="ref-4"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Same group; the three-stage visual front end reused by the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md)
5. <a id="ref-5"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; LRW 500 words with an end-to-end audio-only baseline trained on the same words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
6. <a id="ref-6"></a>Sari, L., Hasegawa-Johnson, M., S, K., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Interspeech 2018*, 2018, 3524-3528. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Prior; visual posteriors rescore audio-only recognition lattices. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md) [wiki: isca-sari18_avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18_avicar/article.md)
7. <a id="ref-7"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Same group; reuses the cloud-recogniser and word2vec design for 53 classes. [concurrent] [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md) [wiki: pmc-9609693-mavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9609693-mavsr/article.md)
8. <a id="ref-8"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Visual features injected into Whisper; 0.76% audio-visual WER on LRS3. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
