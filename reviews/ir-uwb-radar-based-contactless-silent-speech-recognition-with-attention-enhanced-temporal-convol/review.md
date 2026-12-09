# IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks

Sunghwa Lee, Jaewon Yu. IEEE/IEIE ICCE-Asia, 2025. [DOI](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683) · [arXiv](https://arxiv.org/abs/2509.26409)

## Verdict

On closed-set recognition of 50 words from radio sensing at the mouth with whole sessions held out, the paper's 91.1% from one participant [[1]](#ref-1) was level with the best when it appeared in September 2025: the one earlier such result, 88.87% from two speakers with antennas taped to the face [[2]](#ref-2), is 2.2 points lower, inside the paper's own fold standard deviation of 3.3 points<!--calc-->. No earlier contactless closed-set study reaches 50 isolated words (Appendix), but contactless mmWave radar already decoded words within 1,000 sentences at 9.5% WER [[3]](#ref-3), and the [concurrent] Wi-Fi backscatter system Lip-Siri reaches 85.61% word accuracy over a 3,398-word lexicon with 15 participants [[4]](#ref-4), so the target is not the strongest contactless word recognizer today. The changed component, a learned network on lightly cleaned radar frames (M06), is standard: learned networks on radio signals were as common as engineered features (Appendix), and the 74.0% to 91.1% gain, in 19 of 20 sessions, is over the authors' own re-run of their 2023 chain, not over a prior result<!--calc-->. The paper labels the recordings silent speech data but states no articulation instruction and no audio check (§II-A), unlike the 2023 protocol on the same testbed [[5]](#ref-5), and every word follows a correlation-gated alignment to a stored lip position. Holding out whole sessions goes beyond the field's usual within-session test (Appendix), but for one user.

## Against the field, component by component

### M06 Processing and decoding: learned network on radar frames

**Usual approach:** Of 15 earlier recognizers from radio or active acoustic sensing with source text, 8 use engineered features or a classical classifier and 7 feed a minimally processed signal to a learned network (Appendix); this group's IR-UWB word studies used engineered features [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), as the authors note (§I). The paper feeds clutter-removed frames of 100 range bins to a dilated temporal convolutional network with attention blocks (§II-B, §II-C).

**State of the art:** [concurrent] (2026) Lip-Siri decodes silently articulated sentences from Wi-Fi backscatter with a learned encoder-decoder, 85.61% word accuracy and 81.5% to 85.5% on three new users [[4]](#ref-4); on a 50-word closed set the paper's 91.1% remains the highest radio value, from one person.

On these recordings the gain is large and consistent: 17.1 points, error from 26.0% to 8.9%, 66% relative<!--calc-->, with session 7 alone favouring the baseline, 94% to 92% (Table I). It also overturns the 2023 conclusion that clutter-reduced frames are ineffective (48.13% on vowels with a DNN–HMM [[5]](#ref-5)), though on words rather than vowels. The narrow §I statement about the group's own studies is accurate; the broader one, "Unlike previous approaches that rely on hand-crafted features followed by separate classification models" (§I), is not: a pretrained VGG16 on IR-UWB spectrograms reached 85.94% on five vowels plus rest with three participants (Table 3) [[8]](#ref-8), and a BiLSTM on transmission spectra reached 88.87% on 50 words across sessions [[2]](#ref-2). Neither was run on these recordings and the baseline's tuning is not described (§III), so the result shows that learning beats this group's hand-crafted chain, not that it beats prior learned networks or that the attention blocks matter. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 20 sessions, one prompted repetition of each word per session | Prompted repetition | – | standard |
| M02 Training-only supervision | Word labels only | Prompt labels | – | standard |
| M03 Training and adaptation | One participant, per-participant training | Speaker-dependent training | – | standard |
| M04 Use-time action | Mode not stated; positioning aid before each word | Stated silent articulation | – | not reported |
| M05 Sensors | One IR-UWB module 5-10 cm in front of the lips | Contactless radar at the lips | – | standard |
| M06 Processing and decoding | Dilated TCN with self-attention and squeeze-and-excitation on 100-bin frames | Engineered features or classical classifier, of 15 (8) | 85.61% word prediction, 3,398-word lexicon, 15 participants [[4]](#ref-4) [concurrent] | standard |
| M07 Lexicon and LM | None | No lexicon or language model | – | not applicable |
| M08 Output | 50-word closed-set label | Closed-set label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word, phonetically balanced list | Prompted labels | – | standard |
| M12 Evaluation | Leave-one-session-out, one participant, 20 folds | Within sessions and speakers, of 15 (4 unstated) (8) | 81.5-85.5% words, three new users [[4]](#ref-4) [concurrent] | standard |
| M13 Device and cost | Model size and latency not reported | Device constraints stated | – | not reported |

## Where the claims outrun the evidence

- Speaking mode. Without an articulation instruction or audio check (§II-A), it is open whether the words were mouthed or voiced; if voiced, the result is closer to the voiced 50-word comparator [[2]](#ref-2) and says less about silent use.
- Attention credit. §IV credits self-attention and squeeze-and-excitation, but no variant without them, nor an alternative network on the same frames, is reported (§IV).
- "Significantly" (Abstract, §IV) has no test behind it; 19 of 20 paired folds favour the network, which supports the direction<!--calc-->.
- Practicality (§V). Session timing is not stated and the lips are re-aligned before every word (§II-A); the motivation cites TCN efficiency (§I), but model size and latency are not reported.

## What the field needs next

- M12: several participants with users held out, sessions on separate days, and chance (2% at 50 words) stated<!--calc-->.
- M06: ablations on the same folds without self-attention or squeeze-and-excitation, and a BiLSTM on the same frames as in [[2]](#ref-2).
- M04: an audio-checked silent condition and a test without per-word alignment.
- M13: parameter count and per-word latency on device hardware.

## Questions for the authors

- Were the participants instructed to mouth without voicing, and was audio recorded to check?
- Were the 20 sessions on different days, with the participant re-seated and reference positions re-captured?
- Was the DNN–HMM baseline trained and validated on the same sessions per fold, with a comparable tuning budget?
- How many parameters does the network have, and what is its per-word latency?

## Appendix: literature search

**M06, contactless-sensing-word-recognition-front-end.** Inclusion rule: recognizers of speech units (words, commands, phrases, sentences, syllables or phonemes) from radio sensing (radar, mmWave, Wi-Fi, RFID, microwave) or active acoustic sensing (ultrasonic Doppler, inaudible echoes) of articulator motion, silent or voiced, contactless, worn or skin-attached; vibration-to-waveform recovery, synthesis without recognition, activity detection, authentication, reviews and unevaluated recordings excluded; versions merged by title; prior means first public before 2025-03, [concurrent] 2025-03 to 2026-03. Counts: slot-filled 7,345 unique studies; keyword matches 49 unique studies (pattern match), plus 16 records from references and keyword misses: 80 records, 42 included and 38 excluded, forming 25 studies: 19 prior, 4 [concurrent], 2 [later] (the 2026 Wi-Fi corpus [[9]](#ref-9): 30 voiced utterances, 74.12%). Of the 19 prior studies, 15 have source text (9 contactless; the 2014 multimodal system with skin EMG counts as contact) and 4 have none: [[7]](#ref-7), [[10]](#ref-10), [[3]](#ref-3) and TWLip (2024, through-wall radar, 20 words); they are excluded from the design counts. Design at the target date (slot-filled, 15 prior studies): engineered features or classical classifier 8; learned network on a minimally processed signal 7 (4 of the 9 contactless). Known-item recall 1.0 (6 seeds). Read in full: [[5]](#ref-5), [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6), [[4]](#ref-4).

**M12, contactless-sensing-word-recognition-split.** Inclusion rule: the same population and window as the M06 topic; a study counts under every split it reports. Counts: slot-filled 6,960 unique studies; keyword matches 49 unique studies (pattern match). Design at the target date (slot-filled, 15 prior studies): training and testing within the same sessions and speakers 8; a whole session held out 4; speakers or users held out 3; split not stated 4. Known-item recall 1.0. Read in full: [[2]](#ref-2), [[11]](#ref-11), [[4]](#ref-4), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *2025 IEEE/IEIE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025, 1–5. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)
2. <a id="ref-2"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md) [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md)
3. <a id="ref-3"></a>Zeng, S., Wan, H., Shi, S., Wang, W. “mSilent: Towards General Corpus Silent Speech Recognition Using COTS mmWave Radar.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2023, 7(1), 1–28. doi:[10.1145/3580838](https://doi.org/10.1145/3580838).
4. <a id="ref-4"></a>Tian, Y., Du, H., Gu, C., Zhang, J., Wang, S., Zhou, H., et al. “Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter.” *arXiv preprint*, 2026. arXiv:[2601.18177](https://arxiv.org/abs/2601.18177). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter) [wiki: arxiv-2601.18177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.18177/article.md) [wiki: arxiv-2601-18177-lipsiri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601-18177-lipsiri/article.md)
5. <a id="ref-5"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844–144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md)
6. <a id="ref-6"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
7. <a id="ref-7"></a>Lee, S., Seo, J. “Word Error Rate Comparison between Single and Double Radar Solutions for Silent Speech Recognition.” *2019 19th International Conference on Control, Automation and Systems (ICCAS)*, 2019, 1211–1214. doi:[10.23919/ICCAS47443.2019.8971653](https://doi.org/10.23919/ICCAS47443.2019.8971653). cited by the target as [25]
8. <a id="ref-8"></a>Hameed, H., Usman, M., Tahir, A., Hussain, A., Abbas, H., Cui, T. J., et al. “Pushing the limits of remote RF sensing by reading lips under the face mask.” *Nature Communications*, 2022, 13, 5168. doi:[10.1038/s41467-022-32231-1](https://doi.org/10.1038/s41467-022-32231-1). [wiki: pmc-9452506-rflip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflip/article.md) [wiki: doi-10.1038-s41467-022-32231-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-32231-1/article.md) [wiki: pmc-9452506-rflipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflipread/article.md)
9. <a id="ref-9"></a>Alazrai, R., Qaryouti, H. F., Al-Sarayreh, M., Qaadan, S., Alsaify, B. A. “A large-scale Wi-Fi channel state information dataset for contactless human speech recognition.” *Data in Brief*, 2026, 67, 113066. doi:[10.1016/j.dib.2026.113066](https://doi.org/10.1016/j.dib.2026.113066). [later] [wiki: pmc-13382169-wificsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13382169-wificsi/article.md)
10. <a id="ref-10"></a>Zhang, Q., Wang, D., Zhao, R., Yu, Y. “SoundLip: Enabling Word and Sentence-level Lip Interaction for Smart Devices.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2021, 5(1), 1–28. doi:[10.1145/3448087](https://doi.org/10.1145/3448087).
11. <a id="ref-11"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md) [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md)
