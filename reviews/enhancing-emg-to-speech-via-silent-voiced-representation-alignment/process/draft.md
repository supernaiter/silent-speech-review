# Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment

Lee J, Hwang I, Lee J, Kim E, Han D, Lee K. Interspeech 2026. [doi:10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931)

## Verdict

At publication the paper's best system, 25.14% WER on silent speech synthesized from the Gaddy EMG test set (mean of 10 seeds, Whisper medium) [[1]](#ref-1), was level with the best earlier value, 25.74% for the released Gaddy and Klein model scored with Whisper medium.en [[2]](#ref-2), a 0.60-point gap inside the 1-point seed spread the paper itself measures<!--calc-->; today the [concurrent] GETS reaches 11.89% with use-time text guidance [[3]](#ref-3), and no system without such guidance reports a lower value. The silent-voiced alignment loss (training) is standard: MONA aligned silent-EMG latents with the parallel vocalized recording by DTW on the same corpus in 2024 [[4]](#ref-4). The 10-seed protocol with paired tests (evaluation) is standard but the paper's most useful part: 7 of 8 classified earlier studies on this corpus give one value per system (Appendix). The 1.61-point gain over the authors' rerun passes their test<!--calc-->, but is not separated from the two-stage schedule only the alignment models receive.

## Against the field, component by component

### M03 Training: silent-voiced representation alignment

**Usual approach:** Of 19 classified earlier decoders trained on silent articulation with overt recordings of the same speakers, 10 use the overt side only to transfer targets or labels by time alignment (Appendix), as in [[5]](#ref-5) and the paper's own baselines [[6]](#ref-6); 4 pool or fine-tune across modes, 2 map silent EMG spectra toward audible EMG [[7]](#ref-7), 1 uses a domain-adversarial mode discriminator [[8]](#ref-8), and 2 add an explicit silent-overt distance [[9]](#ref-9), [[4]](#ref-4). The paper adds an output-level and a per-layer hidden-state distance between silent and voiced EMG passed through the same encoder, on a DTW path (Sec. 3.1).

**State of the art:** On this split the best silent voicing result is 11.89% WER (GETS, 2026, [concurrent]), with no cross-mode loss but synthesis conditioned on a GPT-4-refined recognizer [[3]](#ref-3); TAP-ETS (2026) reaches 19.77% with similar guidance [[10]](#ref-10). The paper's 25.14% is the only voicing result with a silent-voiced term (Appendix).

The closest prior is MONA, which states that "we instead temporally align the silent condition with the vocalized condition in the latent space" (§4.3) [[4]](#ref-4), for EMG-to-text recognition on the same corpus; the paper does not cite it, and its novelty claim (Sec. 1) holds only for synthesis (Appendix). Kashiwagi et al. pull silent lip-reading outputs toward normal-speech distributions with a KL term [[9]](#ref-9). New is the hidden-layer term, and it is the weaker part (hidden-only 26.67% against output-only 25.46%, Mel target, Table 2). The authors credit knowledge distillation and semi-supervised learning for the idea (Sec. 2). Verdict: standard.

### M12 Evaluation: seed spread and paired tests

**Usual approach:** Of 11 earlier studies on silent EMG of this corpus, 7 report one value per system, 1 averages training seeds, 3 are unclassified (Appendix), e.g. [[6]](#ref-6), [[11]](#ref-11).

**State of the art:** 11.89% WER (GETS, 2026), one value [[3]](#ref-3); MONA (2024) averaged 5 seeds on validation only [[4]](#ref-4).

The paper trains 10 seeds per system with validation-selected checkpoints and paired t-tests (Sec. 4.2). Its finding that the seed SD of WER is "approximately 1%" (Sec. 5.1) prices most earlier single-value differences on this split: its own Gaddy rerun, 26.75%, sits 1.01 points above the published 25.74% [[2]](#ref-2)<!--calc-->. Its statement about the works it cites (Sec. 2) is correct; the broader one, a protocol "not been investigated in previous studies" (Sec. 4.2), is not [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted reading, voiced and silent, one speaker | Prompted reading | – | standard |
| M02 Training-only supervision | Voiced audio and phonemes transferred to silent EMG by DTW | Wearer's own audio, DTW-transferred | – | standard |
| M03 Training and adaptation | Silent-voiced alignment loss at output and hidden layers, after voiced-only pretraining | Target transfer by time alignment only (10 of 19 classified) (10) | 11.89% WER, text-guided, no cross-mode loss [[3]](#ref-3) | standard |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | 8 facial and neck EMG channels | Facial sEMG montage | – | standard |
| M06 Processing and decoding | Gaddy and Klein encoder; mel or soft-unit heads; HiFi-GAN | Encoder to spectral or unit targets | – | standard |
| M07 Lexicon and LM | Open vocabulary, no language model | Open vocabulary, no LM | – | standard |
| M08 Output | Recorded speaker's voice | One output voice | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Gaddy test split, 98 utterances | Gaddy test split | – | standard |
| M12 Evaluation | 10 seeds per system, validation-selected checkpoints, paired t-tests, Whisper medium | One value per system (7 of 8 classified) (7) | 11.89% WER, text-guided [[3]](#ref-3) | standard |
| M13 Device and cost | Offline GPU training and inference | Offline | – | standard |

## Where the claims outrun the evidence

- The alignment models are pretrained on voiced EMG and then fine-tuned with the loss (Sec. 3.2); no model with that schedule but without the loss is reported (Table 2 lists only alignment variants), so the 26.75% to 25.14% gain (Table 1) mixes schedule and loss.
- "All SVA variants consistently outperform the baseline" (Sec. 5.2) rests, for hidden-only alignment, on 0.08 points (Mel) and 0.03 points (soft units) against seed SDs of 0.99 and 0.85 (Tables 1 and 2)<!--calc-->; Table 2 gives no SDs or tests.
- "Complementary benefits" of output and hidden alignment (Sec. 5.2) rest on 0.32 and 0.45 points without tests<!--calc-->, and removing the scheduling weight costs 0.06 points (Mel)<!--calc-->.
- Lower SD as "robustness" (Sec. 5.1): 0.90 against 0.99 for the Mel model<!--calc-->, untested.
- The soft-unit baseline "used the pretrained weights" of SU-ETS (Sec. 4.3) yet carries a 10-seed SD (Table 1); what was retrained is not stated.
- Intelligibility is one ASR model on 98 utterances of one speaker (Sec. 4.1), with no listening test.

## What the field needs next

- M03: a control with the same two-stage schedule and no alignment loss, and MONA-style contrastive alignment in the same encoder.
- M12: per-seed WERs released with a fixed Whisper version, so later papers can test against the spread.
- M03 with M07: the loss inside a text-guided synthesizer such as GETS, to see whether its gain survives guidance.

## Questions for the authors

- Was the Gaddy baseline also trained in two stages, voiced first, for the same total epochs?
- Which data chose the loss weights, τ and the scheduling form?
- For SU-ETS, which parts were retrained per seed when its pretrained weights were used?
- Why Whisper medium rather than medium.en, the scorer of the SU-ETS paper?

## Appendix: literature search

- M03 silent-voiced-representation-alignment. Inclusion rule: speech decoders or synthesizers (any signal) trained on silently articulated recordings that also use overt recordings of the same speakers in training, first public before 2026-03 (target 2026-09); classified by how overt data enter: target or label transfer by time alignment, pooled or sequential training, signal-level mapping toward the overt mode, domain-adversarial invariance, or an explicit silent-overt distance; overt-only training tested on silent data, imagined speech, perception, reviews and corpora without a decoder excluded; versions count once. Slot-filled 1,526 unique studies; keyword matches 34 unique studies (main text); studies cited by the target and known priors added. Labels over 23 prior studies: target or label transfer 10, pooled or sequential 4, signal-level mapping 2, domain-adversarial 1, explicit silent-overt distance 2 (lip video 2023, EMG 2024), unclassified 4 (Hou et al. 2024, two Ullah and Kim 2024 papers, Sivasubramaniam 2025). Read: target, [[4]](#ref-4), [[9]](#ref-9), [[8]](#ref-8), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 0.4 (2 of 5); the three missed studies are in the labelled set.
- M12 gaddy-silent-emg-training-run-spread. Inclusion rule: decoders (voicing or text recognition) evaluated on silent EMG of the Gaddy and Klein corpus, first public before 2026-03, classified by whether they report a mean or spread over repeated training runs; voiced-only results, other corpora, speech-to-EMG and reviews excluded. Slot-filled 6,960 unique studies; keyword matches 24 unique studies (main text). Labels over 11 prior studies: one value per system 7, mean over training seeds 1 ([[4]](#ref-4), 5 seeds, validation), unclassified 3. Same-split Whisper values for the Gaddy and Klein model: 25.74% [[2]](#ref-2), 30.0% retrained [[11]](#ref-11), 26.75% over 10 seeds [[1]](#ref-1), 25.12% [[10]](#ref-10). Read: target, [[4]](#ref-4), [[2]](#ref-2), [[11]](#ref-11), [[3]](#ref-3), [[10]](#ref-10). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [enhancing-emg-to-speech-via-silent-voiced-representation-alignment.bib](enhancing-emg-to-speech-via-silent-voiced-representation-alignment.bib).

1. <a id="ref-1"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026, 5419–5423. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). Target. [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
2. <a id="ref-2"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1–5. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Prior; cited by the target as SU-ETS; text reprinted in Scheck's 2026 dissertation.
3. <a id="ref-3"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026, 5414–5418. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). Same first author. [concurrent] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521–5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
6. <a id="ref-6"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021, 175–181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). Prior; the target's mel baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
7. <a id="ref-7"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-Interface 2010)*, 2010, 22–31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). Prior. [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
8. <a id="ref-8"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation by Pseudo Target Generation and Domain Adversarial Training.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1–5. doi:[10.1109/ICASSP49357.2023.10096920](https://doi.org/10.1109/ICASSP49357.2023.10096920). arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). Prior; ultrasound and lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
9. <a id="ref-9"></a>Kashiwagi, S., Tanaka, K., Feng, Q., Morishima, S. “Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning.” *Proc. Interspeech 2023*, 2023, 3397–3401. doi:[10.21437/Interspeech.2023-370](https://doi.org/10.21437/Interspeech.2023-370). arXiv:[2305.14203](https://arxiv.org/abs/2305.14203). Prior; lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning) [wiki: arxiv-2305.14203](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14203/article.md) [wiki: isca-kashiwagi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kashiwagi23_interspeech/article.md) [wiki: isca-kashiwagi23-silentvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kashiwagi23-silentvsr/article.md)
10. <a id="ref-10"></a>Han, D., Hwang, I., Lee, J., Lee, J., Lee, K. “TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis.” *Proc. Interspeech 2026*, 2026, 3610–3614. doi:[10.21437/Interspeech.2026-3485](https://doi.org/10.21437/Interspeech.2026-3485). Same group. [concurrent] [wiki: isca-han26f-tapets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-han26f-tapets/article.md)
11. <a id="ref-11"></a>Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. “Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion.” *Proc. 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2024)*, 2024, 1–4. doi:[10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553). arXiv:[2405.08021](https://arxiv.org/abs/2405.08021). Prior; cited by the target. [wiki: arxiv-2405.08021](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.08021/article.md)
