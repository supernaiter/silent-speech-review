# Two-stage visual speech recognition for intensive care patients

Hendrik Laux, Ahmed Hallawa, Julio Cesar Sevarolli Assis, Anke Schmeink, Lukas Martin, Arne Peine. Scientific Reports 13, 928, 2023. [doi:10.1038/s41598-022-26155-5](https://doi.org/10.1038/s41598-022-26155-5)

## Verdict

The headline 6.3% WER is on the authors' own intensive-care corpus with no earlier comparator; on the shared benchmark, GRID with speakers seen in training, its 4.6% WER [[1]](#ref-1) trailed the best prior 1.011% [[2]](#ref-2), still the lowest labelled as WER ([later] SIFLip lists 0.79 under a CER label [[3]](#ref-3)). The changed decoder, a recognizer reading audio features predicted from video (M06), is standard: LipSound took the same route on GRID in 2019 and, also trained on GRID alone without a language model, reached 4.215% WER [[4]](#ref-4) against 5.1% here, a comparison the paper omits. Evaluation (M12) is behind and undoes the main conclusion: the system is meant for patients, who are unseen speakers by definition, yet both datasets are split at random by video, whereas 13 of 28 earlier GRID decoders report a held-out-speaker result (Appendix). On the new corpus the 6.3% measures 238 known sentences from known faces, not "free-text lip-reading". The corpus (M01) is small, voiced and from healthy young adults, as the authors state.

## Against the field, component by component

### M06 Decoding: text recognized from audio features predicted from video

**Usual approach:** GRID lip readers map video to characters in one network, as LipNet does [[5]](#ref-5); this paper predicts MFCCs from video and decodes them with a CTC recognizer fine-tuned on the predictions. LipSound had already trained its recognizer on mel spectrograms generated from GRID video [[4]](#ref-4); LipSound2 added pre-training and a recognizer pre-trained on LibriSpeech and AISHELL-2 [[6]](#ref-6).

**State of the art:** with GRID speakers seen in training, Jeon et al. reach 1.011% WER end to end (2021) [[2]](#ref-2); through generated speech, LipSound2 reaches 1.9% (2021) [[6]](#ref-6) and LipSound 2.525% with a LibriSpeech-pretrained recognizer [[4]](#ref-4). The paper's 4.6% trails all three.

The matched comparison is LipSound without external audio (GRID only, no language model, seen speakers): it reaches 4.215% WER [[4]](#ref-4); this paper's fine-tuned system without its spell model reaches 5.1% (Table 2) [[1]](#ref-1). The paper's own additions are internal: MFCC targets beat Mel targets, 5.5% against 13% average CER (Results), a gap large enough to hold on one split, and the system beats the authors' LipNet reimplementation on VSRICU, 6.3% against 12.7% WER, with no significance test (Results). Verdict: standard, the route of LipSound [[4]](#ref-4), with a higher GRID error than its matched figure.

### M12 Evaluation: random video splits for a system meant for unseen patients

**Usual approach:** 15 of 28 earlier GRID decoders test only speakers seen in training (Appendix), as this paper does on both datasets with a random video split (Methods); the other 13 hold speakers out, most often LipNet's four [[5]](#ref-5).

**State of the art:** on held-out GRID speakers, 5.059% WER against 1.011% on seen speakers (2021) [[2]](#ref-2); LipNet has 11.4% against 4.8% [[5]](#ref-5).

On GRID alone this would be a table entry, but the conclusion concerns patients: "The fully trained system achieves a word error rate of 6.3%, which we assume to be sufficient to restore the essential patient-to-clinician communication for speech-impaired patients" (Conclusion). Patients are unseen speakers, and on GRID the unseen-speaker error is 2.4 to 5 times the seen-speaker error in both read papers<!--calc-->. On VSRICU, six speakers read 238 sentences "multiple times" each, about 4.8 recordings per speaker and sentence<!--calc-->, so a random 10% test set almost certainly holds no sentence and no speaker absent from training<!--calc-->. The spell model picks words from "the entire corpus of the current dataset" (Methods), test sentences included. Verdict: behind against the best comparable work, Jeon et al. [[2]](#ref-2), one of the 13.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 238 ICU sentences read aloud by 6 healthy speakers; GRID | Read sentences from public corpora | – | standard |
| M02 Training-only supervision | Ground-truth MFCCs as training-only target | Video-text pairs | – | standard |
| M03 Training and adaptation | Supervised training per dataset; frame augmentation | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced reading by healthy young adults; no patient | Voiced speech video | – | standard |
| M05 Sensors | Two near-frontal webcams; dlib mouth crop | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Video to predicted MFCCs, then CTC recognizer fine-tuned on predictions | One network from video to characters [[5]](#ref-5) | GRID seen speakers: LipSound2 1.9% WER (2021) [[6]](#ref-6) | standard |
| M07 Lexicon and LM | Unigram edit-distance spell model over the whole corpus | Word-level language model or lexicon from training text | – | standard |
| M08 Output | Characters: 26 English letters, space, pad, blank | Characters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Scripted sentence text | Corpus transcripts | – | standard |
| M12 Evaluation | Random 10% video test split on both datasets; one seed | Held-out-speaker GRID result: 13 of 28 earlier decoders (13) | GRID held-out speakers 5.059% WER, seen 1.011% (2021) [[2]](#ref-2) | behind |
| M13 Device and cost | Offline; hardware prototype planned | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Free text.** "Free-text lip-reading" (Introduction) is tested only on the 238 training sentences with a corpus-bound spell model [[1]](#ref-1); the authors concede a "bias towards these sentences" (Conclusion), but the headline does not carry it.
- **Patients.** No patient was recorded (Ethics) and the speakers "are young and healthy adults" (Conclusion) [[1]](#ref-1); the authors state both, yet offer 6.3% as sufficient for patients.
- **The route.** The two-stage framework is listed as the first contribution (Introduction) [[1]](#ref-1); its reference 17, LipSound, is described only as spectrogram reconstruction, though it decoded GRID text this way with a lower error [[4]](#ref-4).
- **Inconsistencies.** 6900 videos in the text, 6916 in Table 1; half the sentences are German, yet the alphabet is "the 26 characters of the English alphabet" plus three symbols (Methods).

## What the field needs next

- M12: VSRICU with speakers and sentences held out; GRID on LipNet's held-out speakers.
- M04: silent articulation by ventilated or tracheotomised patients at the bedside.
- M06: MFCC against LipSound's spectrogram route on one GRID split, with a recognizer pre-trained on a large speech corpus, as the authors propose (Conclusion).

## Questions for the authors

- How many recordings exist per speaker and sentence, and does any test video carry a sentence or speaker absent from training?
- Was the spell model's corpus restricted to training sentences?
- How are German umlauts and the sharp s written with a 26-letter alphabet?

## Appendix: literature search

- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: GRID text-output decoders taking lip or face video, first public before 2022-07 (target 2023-01, Scientific Reports online 2023-01-17, no preprint; [concurrent] 2022-07 to 2023-07); per-study split labels kept from the topic's 2023-02 dating, which includes earlier unseen-speaker results listed in read papers' tables and LipSound2; LipSound added because the target uses the same route; lip readers cited by the target without a GRID result are excluded. Counts: slot-filled 6,960 unique studies; keyword matches 93 unique studies. Population: 28 prior decoders; held-out-speaker result 13 (8 on LipNet's speakers 1, 2, 20 and 22), no held-out-speaker test 15. Tier: confirmed (design labels per study). Read: [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[3]](#ref-3). Known-item recall: 1.0 (3 of 3: the target's references 17, 22 and 23).
- **M06 recognition through predicted audio features.** No topic tally; deciding priors read: [[4]](#ref-4), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [two-stage-visual-speech-recognition-for-intensive-care-patients.bib](two-stage-visual-speech-recognition-for-intensive-care-patients.bib).

1. <a id="ref-1"></a>Laux, H., Hallawa, A., Assis, J. C. S., Schmeink, A., Martin, L., Peine, A. “Two-stage visual speech recognition for intensive care patients.” *Scientific Reports*, 2023, 13, 928. doi:[10.1038/s41598-022-26155-5](https://doi.org/10.1038/s41598-022-26155-5). Target. Received 2022-03-09, published 2023-01-17. [wiki: doi-10.1038-s41598-022-26155-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-26155-5/article.md) [wiki: pmc-9844948-vsricu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-vsricu/article.md) [wiki: pmc-9844948-icuvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-icuvsr/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior; online 2021-12-23. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). Later; GRID seen 0.79, unseen 6.23 on LipNet's division (columns labelled CER, text names WER). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-speaker-invariant-visual-features-for-lipreading) [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
4. <a id="ref-4"></a>Qu, L., Weber, C., Wermter, S. “LipSound: Neural Mel-Spectrogram Reconstruction for Lip Reading.” *Proc. Interspeech 2019*, 2019, 2768-2772. doi:[10.21437/Interspeech.2019-1393](https://doi.org/10.21437/Interspeech.2019-1393). Prior; the target's reference 17. GRID text through a recognizer trained on mel spectrograms generated from video. [wiki: isca-qu19-lipsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19-lipsound/article.md) [wiki: isca-qu19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19_interspeech/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's reference 22 and its end-to-end baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; arXiv v1 2021-12-09. Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading) [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
