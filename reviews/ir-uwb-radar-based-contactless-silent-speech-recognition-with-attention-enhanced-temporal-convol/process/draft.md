# IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks

Sunghwa Lee, Jaewon Yu. IEEE/IEIE ICCE-Asia, 2025. [DOI](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683) · [arXiv](https://arxiv.org/abs/2509.26409)

## Verdict

When it appeared in September 2025, 91.1% on 50 words with whole sessions held out [[1]](#ref-1) was the best contactless radar word result at that vocabulary: earlier contactless radar peaked at 88.95% on 25 words within speaker [[2]](#ref-2), and the one earlier 50-word result with held-out sessions, 88.87%, used antennas taped to the face and voiced speech [[3]](#ref-3); no later contactless study reports a closed set of 50 or more words (Appendix), so it still stands, but on one participant, whereas contactless acoustic sensing had reached 91.2% on 20 words with users held out [[4]](#ref-4). The changed component, a learned network on lightly cleaned radar frames (M06), is ahead on result: on the same recordings it lifts the authors' best earlier chain, hand-crafted features with a DNN–HMM, from 74.0% to 91.1% and wins in 19 of 20 held-out sessions (Table I), though learned networks on IR-UWB spectrograms predate it [[5]](#ref-5) and the attention blocks are untested<!--calc-->. The weakest point is the input condition: the title says silent, the method says only that the participant "pronounced" each word (§II-A), and each word follows a correlation-gated alignment to a stored lip position. Holding out whole sessions beats the field's usual within-session test (Appendix), but for one user (§II-A).

## Against the field, component by component

### M06 Processing and decoding: learned network on radar frames

**Usual approach:** Of 16 earlier recognizers that read speech from radio or active acoustic sensing, 8 use engineered features or a classical classifier and 8 feed a minimally processed signal to a learned network (Appendix); this group's IR-UWB word studies used engineered features with template or HMM matching [[6]](#ref-6), [[2]](#ref-2). The paper feeds clutter-removed frames of 100 range bins to a dilated temporal convolutional network with attention blocks (§II-B, §II-C).

**State of the art:** [concurrent] (2025) acoustic sensing from directional speakers reaches 92.13% mean per-word accuracy over a 41-word set with 20 participants [[7]](#ref-7); for IR-UWB radar the best is this paper's 91.1%.

The gain over the matched baseline is large and consistent: 17.1 points, an error reduction from 26.0% to 8.9%, or 66% relative<!--calc-->. Session 7 alone favours the baseline, 94% to 92%, and the weakest learned fold, 84%, is above the baseline mean (Table I). It reverses the 2023 case against raw input, a DNN–HMM on raw frames (44.38% on vowels) [[2]](#ref-2). The claim that earlier IR-UWB recognition "primarily relied on hand-crafted features" (§I) holds for this group's line, not for the field: a pretrained VGG16 on IR-UWB Doppler spectrograms reached about 95% on vowels with three participants [[5]](#ref-5), and a BiLSTM on transmission spectra reached 88.87% on 50 words across sessions [[3]](#ref-3). The baseline differs in both features and classifier (§III), so the result shows that learning helps, not that the attention blocks do. Verdict: ahead under the result rule, repeated over 20 held-out sessions of one speaker; the deciding priors are the 2023 chain and the two learned networks above.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 20 sessions, one prompted repetition of each word per session | Prompted repetition | – | standard |
| M02 Training-only supervision | Word labels only | Prompt labels | – | standard |
| M03 Training and adaptation | One participant, per-participant training | Speaker-dependent training | – | standard |
| M04 Use-time action | Mode not stated; positioning aid before each word | Stated silent articulation | – | not reported |
| M05 Sensors | One IR-UWB module 5-10 cm in front of the lips | Contactless radar at the lips | – | standard |
| M06 Processing and decoding | Dilated TCN with self-attention and squeeze-and-excitation on 100-bin frames | Engineered features or classical classifier (tied with learned networks), of 16 (8) | 92.13% per word, 41 words, 20 participants [[7]](#ref-7) [concurrent] | ahead |
| M07 Lexicon and LM | None | No lexicon or language model | – | not applicable |
| M08 Output | 50-word closed-set label | Closed-set label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word, phonetically balanced list | Prompted labels | – | standard |
| M12 Evaluation | Leave-one-session-out, one participant, 20 folds | Within sessions and speakers, of 16 (10) | 91.2%, 20 words, users held out [[4]](#ref-4) | standard |
| M13 Device and cost | Model size and latency not reported | Device constraints stated | – | not reported |

## Where the claims outrun the evidence

- Speaking mode. The paper does not state whether the words were mouthed, whispered or voiced (§II-A, §III), although the title claims silent recognition; the 2023 paper on the same testbed instructed repetition "without vocalization" [[2]](#ref-2). The standing holds only for silent words.
- Attention credit. §IV credits self-attention and squeeze-and-excitation, but no variant without them, nor an alternative network on the same frames, is reported (§IV).
- "Significantly" (Abstract, §IV) has no test behind it. The conclusion survives, since 19 of 20 paired folds favour the network<!--calc-->.
- The baseline is described only by citation (§III): whether it used the same 16 training and 3 validation sessions, and how either system was tuned, is not stated.
- Practicality (§V). A session is one repetition of each word, its timing is not stated, and the lips are re-aligned before every word (§II-A); efficiency is claimed (§I) but model size and latency are not reported.

## What the field needs next

- M12: the comparison over several participants with users held out, sessions on separate days, and chance (2% at 50 words) stated, as contactless acoustic work has done [[4]](#ref-4).
- M06: ablations on the same folds without self-attention, without squeeze-and-excitation, and a BiLSTM on the same frames as in [[3]](#ref-3).
- M04: a stated and audio-checked silent condition, and a test with the per-word alignment switched off.
- M13: parameter count and per-word latency on device hardware.

## Questions for the authors

- Were the words mouthed, whispered or voiced, and was audio recorded to check?
- Were the 20 sessions on different days, with the participant re-seated and reference positions re-captured?
- Was the DNN–HMM baseline trained and validated on the same sessions per fold, with a comparable tuning budget?
- What is accuracy without self-attention, without squeeze-and-excitation, and with neither?
- How many parameters does the network have, and what is its latency per word?

## Appendix: literature search

**M06, contactless-sensing-word-recognition-front-end.** Inclusion rule: recognizers of speech units (words, commands, phrases, sentences, syllables or phonemes) from radio sensing (impulse or continuous-wave radar, mmWave, Wi-Fi, RFID backscatter, microwave) or active acoustic sensing (ultrasonic Doppler, inaudible echoes) of articulator motion, silent or voiced, contactless, worn or skin-attached; waveform recovery from vibration, synthesis without recognition, voice-activity or mouth-state detection, authentication, physical modelling, reviews and recordings without an evaluated recognizer excluded; versions merged by title; studies the target cites that are absent from the collection counted as having no source text; prior means first public before 2025-03, [concurrent] 2025-03 to 2026-03. Counts: slot-filled 7,345 unique studies; keyword matches 49 unique studies (pattern match), plus 13 records added from the target's references, the closest comparators and keyword misses: 77 records, 39 included and 38 excluded, forming 22 studies, 17 prior (16 with source text, 10 of them contactless), 3 [concurrent], 2 [later] (the 2026 Wi-Fi corpus [[8]](#ref-8): 30 voiced utterances, 74.12%). Design at the target date (slot-filled, 16 prior studies): engineered features or classical classifier 8; learned network on a minimally processed signal 8 (5 of the 10 contactless). Known-item recall 1.0 (6 seeds). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).

**M12, contactless-sensing-word-recognition-split.** Inclusion rule: the same population and window as the M06 topic; a study counts under every split it reports. Counts: slot-filled 6,960 unique studies; keyword matches 49 unique studies (pattern match). Design at the target date (slot-filled, 16 prior studies): training and testing within the same sessions and speakers 10; a whole session held out 4; speakers or users held out 4. Known-item recall 1.0. Read in full: [[3]](#ref-3), [[9]](#ref-9), [[8]](#ref-8); state of the art: [[4]](#ref-4) (Abstract).

## References

Numbered by first citation. BibTeX in the same order and keys: [ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol.bib](ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol.bib).

1. <a id="ref-1"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *2025 IEEE/IEIE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025, 1–5. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)
2. <a id="ref-2"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844–144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md)
3. <a id="ref-3"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md) [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md)
4. <a id="ref-4"></a>Zhang, Q., Wang, D., Zhao, R., Yu, Y. “SoundLip: Enabling Word and Sentence-level Lip Interaction for Smart Devices.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2021, 5(1), 1–28. doi:[10.1145/3448087](https://doi.org/10.1145/3448087).
5. <a id="ref-5"></a>Hameed, H., Usman, M., Tahir, A., Hussain, A., Abbas, H., Cui, T. J., et al. “Pushing the limits of remote RF sensing by reading lips under the face mask.” *Nature Communications*, 2022, 13, 5168. doi:[10.1038/s41467-022-32231-1](https://doi.org/10.1038/s41467-022-32231-1). [wiki: pmc-9452506-rflip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflip/article.md) [wiki: doi-10.1038-s41467-022-32231-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-32231-1/article.md) [wiki: pmc-9452506-rflipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflipread/article.md)
6. <a id="ref-6"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
7. <a id="ref-7"></a>Zhou, J., Ding, D., Li, Y., Lu, Y., Wang, Y., Zhang, Y., et al. “M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces.” *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems*, 2025, 1–19. doi:[10.1145/3706598.3714174](https://doi.org/10.1145/3706598.3714174). [concurrent] [wiki: doi-10.1145-3706598.3714174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3706598.3714174/article.md)
8. <a id="ref-8"></a>Alazrai, R., Qaryouti, H. F., Al-Sarayreh, M., Qaadan, S., Alsaify, B. A. “A large-scale Wi-Fi channel state information dataset for contactless human speech recognition.” *Data in Brief*, 2026, 67, 113066. doi:[10.1016/j.dib.2026.113066](https://doi.org/10.1016/j.dib.2026.113066). [later] [wiki: pmc-13382169-wificsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13382169-wificsi/article.md)
9. <a id="ref-9"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md) [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md)
