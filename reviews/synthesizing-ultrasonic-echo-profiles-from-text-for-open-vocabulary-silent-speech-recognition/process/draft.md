# Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition

Liu, J., Zhang, R., Guimbretière, F., Zhang, C. · arXiv preprint · 2026 · [arXiv:2610.15671](https://arxiv.org/abs/2610.15671)

## Verdict

When it appeared the paper [[1]](#ref-1) set the best result on the SoniSpeech silent test set (one speaker, 1,000 sentences): 14.9% WER against the 26.3% the same group reported two months earlier [[2]](#ref-2), and 23.6% against that 26.3% at the same 140 training sessions without a language model; it is still the only later result on this test set. The matched gain comes from synthetic pretraining (M03), ahead as a first demonstration: none of the 11 earlier decoders trained on generated or assembled input (Appendix) generates an active acoustic signal. The recipe is assembled from earlier generators [[3]](#ref-3), [[4]](#ref-4) and buys 2.3 points, under a third of the 7.3 points that decoding and ensembling remove<!--calc-->. That decoder (M07) repeats the silent-EMG pipeline [[5]](#ref-5) and is standard, but its lexicon holds training words only. The claim to be the first wearable interface inside the error range users accept rests on a 0.1-point margin under 15%, with no seed spread, and on a threshold the cited study did not establish [[6]](#ref-6)<!--calc-->.

## Against the field, component by component

### M03 Training: synthetic echo profiles from text

**Usual approach:** Of 11 earlier decoders trained on generated or assembled input (Appendix), 9 use video or visual features, 1 surface EMG [[7]](#ref-7) and 1 wearable lip-and-chin motion [[8]](#ref-8); 7 drive the generator with speech audio and 2 with text [[9]](#ref-9), [[10]](#ref-10). The paper takes unit conditioning from STE-GAN (§3.1.1) and the perceptual loss and decoder from SynthVSR (§3.1.2), and departs by generating echo profiles.

**State of the art:** The largest gain from generated input is still SynthVSR's, 36.7% to 27.9% WER on LRS3 with 3,652 h of synthetic video (2023), 24% relative [[3]](#ref-3)<!--calc-->. In wearable sensing, synthetic EMG lowered EMG-to-speech ASR WER from 23.85% to 18.03% [[7]](#ref-7), and concatenated word recordings trained a lip-motion decoder to 92.0% on 93 sentences [[8]](#ref-8). Here 104 h take 25.9% to 23.6% (§5.1), 9% relative<!--calc-->.

Verdict: ahead, as a first demonstration for active acoustic sensing. The controls are the strongest part: noise and replayed real profiles make the recognizer worse by 1.7 and 0.3 points (Table 3), so the gain comes from generated content. It is small and saturates: 26 h already give 24.6%, and the last doubling to 104 h adds 0.2 points (§5.1). The text is filtered to the training vocabulary (§3.1.1), so it adds no words, and the voice is cloned on 11.7 h of the wearer's voiced recordings (§3.1.1), which people who cannot phonate, the first users the paper names (§1), do not have.

### M07 Lexicon and language model: closed lexicon, rescoring, ensemble

**Usual approach:** Of 31 earlier silent-speech recognizers scored by WER on sentences (Appendix), 17 name an n-gram, grammar or lexicon model and 3 apply a large language model to the output, the earliest in 2024 [[5]](#ref-5). The paper restricts beam search to 4,789 training word forms and a 4-gram on the same transcripts (§3.2), then rescores with a pretrained language model and ensembles five seeds (§5.1).

**State of the art:** On the Gaddy silent EMG test, 4-gram beam search gives 22.2% and a large language model over ensemble predictions 12.2% (2024) [[5]](#ref-5). Here 22.2% falls to 18.8%, 17.1% and 14.9% (Table 1): 7.3 points, 33% relative, against 10.0 points, 45% relative, for the EMG pipeline from the same start<!--calc-->.

Verdict: standard; the pipeline matches the EMG one step for step. What differs is the lexicon: 242 of 1,684 test word types are unseen in training (§4), 14% of the types, and the decoder cannot output them<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced and silent reading; cloned-voice text | Recorded production | – | standard |
| M02 Training-only supervision | CTC plus cross-contrast with speech units | Transcript targets | – | standard |
| M03 Training and adaptation | 104 h synthetic pretraining, real fine-tuning | Speech-driven generator, of 11 (7) | 27.9% LRS3 with 3,652 h synthetic video [[3]](#ref-3) | ahead |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | FMCW echo profiles from eyeglasses | Corpus device | – | standard |
| M06 Processing and decoding | ResNet-18 and Transformer encoder, CTC | Neural encoder with CTC | – | standard |
| M07 Lexicon and LM | Training lexicon, 4-gram, rescoring, 5-seed ensemble | n-gram, grammar or lexicon, of 31 (17) | 12.2% silent EMG [[5]](#ref-5) | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | SoniSpeech, 160 sessions | One-speaker paired corpus | – | standard |
| M12 Evaluation | 1,000 test sentences, one speaker, no spread | Held-out test set | – | standard |
| M13 Device and cost | Eyeglasses from the corpus | Wearable prototype | – | standard |

## Where the claims outrun the evidence

- The claim that 14.9% is inside the error range users accept (Abstract, §5.1) rests on one five-seed ensemble from one speaker, an author of the corpus paper [[2]](#ref-2), with no spread (Tables 1–3). The cited study injected word substitutions for 12 participants in a Wizard-of-Oz task, and its post hoc test failed to separate 0–5% from 10–15% error for silent speech [[6]](#ref-6): a null result, not a boundary at 15%.
- "Every term contributes downstream, each worth between 0.4 and 0.9 points" (§5.2) rests on differences reported without a spread, although five seeds were trained (§5.1).
- "The generated profiles are as readable as real recordings" (§6) holds for test sentences (29.0% against 30.4%); profiles of the subtitle text used for pretraining read 23 points worse, a gap the authors say "bounds rather than measures" the degradation (§5.2).
- The 14.9% includes 20 sessions the baseline discards (§5.1), worth 0.8 points.

## What the field needs next

- M03: a generator trained on one wearer that pretrains a recognizer for another, and text outside the training vocabulary.
- M07: an open subword or character language model against the closed lexicon, with WER split by in- and out-of-vocabulary words.
- M12: seed spread for Tables 1–3 and a second speaker.

## Questions for the authors

- What is the spread across the five seeds for 22.2% and for each row of Table 3?
- How are the five runs combined in the ensemble?
- What is the WER on the 242 unseen test word types?
- Which data set the language-model weight, word bonus and checkpoints?
- Are the judged test-sentence profiles generated from cloned-voice audio or from the real voiced test recordings?
- What does synthetic pretraining give without the cross-contrast loss?

## Appendix: literature search

- M03 synthetic-biosignal-training-data (topic table, appended). Inclusion rule: decoders of speech or text from a non-acoustic speech signal trained on input generated by a model or assembled from other recordings, alone or mixed with real data; augmentation of real recordings, generators not used to train a decoder, human-training studies and reviews excluded; versions once; prior means first public before 2026-04. Counts: 1,526 slot-filled, 13 pattern match (unique studies); with the target's citations and a keyword search of the main text of every paper (21 matches, all decided) the table holds 35 entries: 11 prior included, 13 excluded, 10 merged versions, 1 [concurrent]. Designs among the 11: video or visual features 9, surface EMG 1, wearable lip and chin motion 1, active acoustic or radio sensing 0; generator driven by speech audio 7, by text 2, re-rendered or concatenated recordings 2; frozen-recognizer perceptual loss 1. Read in full: [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8). Known-item recall 1.0 (6 of 6).
- M07 open-vocabulary-silent-speech-use-time-language-model (new). Inclusion rule: text recognizers of silently articulated speech, or of speech sensed at the articulators without a microphone, scored by WER on sentences; voiced or whispered input, voiced-video lip reading, speech-synthesis decoders, brain signals, closed command sets and reviews excluded; versions once; prior means first public before 2026-04. Counts: 119 slot-filled, 110 pattern match (unique studies); 125 entries decided: 31 prior included, 64 excluded, 14 merged versions, 16 [concurrent]. Keyword matches in the main text of the 31: n-gram, grammar or lexicon only 17, large or neural language model named 4 (3 applied to the output), language model of unnamed type 7, none named 3; generated input 0. Read in full: [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [synthesizing-ultrasonic-echo-profiles-from-text-for-open-vocabulary-silent-speech-recognition.bib](synthesizing-ultrasonic-echo-profiles-from-text-for-open-vocabulary-silent-speech-recognition.bib).

1. <a id="ref-1"></a>Liu, J., Zhang, R., Guimbretière, F., Zhang, C. “Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2610.15671](https://arxiv.org/abs/2610.15671). Target.
2. <a id="ref-2"></a>Zhang, R., Liu, J., Guimbretière, F., Zhang, C. “SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces.” *Proc. Interspeech 2026*, 2026, 849–854. doi:[10.21437/Interspeech.2026-1625](https://doi.org/10.21437/Interspeech.2026-1625). arXiv:[2608.00803](https://arxiv.org/abs/2608.00803). Same group, two months earlier; corpus and 26.3% baseline. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces) [wiki: arxiv-2608.00803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.00803/article.md) [wiki: isca-zhang26y-sonispeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang26y-sonispeech/article.md)
3. <a id="ref-3"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806–18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; deciding prior and state of the art for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
4. <a id="ref-4"></a>Scheck, K., Schultz, T. “STE-GAN: Speech-to-Electromyography Signal Conversion using Generative Adversarial Networks.” *Proc. Interspeech 2023*, 2023, 1174–1178. doi:[10.21437/Interspeech.2023-174](https://doi.org/10.21437/Interspeech.2023-174). Prior; speech-unit-conditioned signal generator (M03). [wiki: isca-scheck23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scheck23_interspeech/article.md)
5. <a id="ref-5"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; state of the art for M07 and source of the cross-contrast loss (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
6. <a id="ref-6"></a>Pandey, L., Hasan, K., Arif, A. S. “Acceptability of Speech and Silent Speech Input Methods in Private and Public.” *Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems*, 2021, 1–13. doi:[10.1145/3411764.3445430](https://doi.org/10.1145/3411764.3445430). Prior; source of the error-tolerance range the target invokes. [wiki: doi-10.1145-3411764.3445430](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3411764.3445430/article.md)
7. <a id="ref-7"></a>Chen, X., Gao, X., Quoy, M., Pitti, A., Chen, N. F. “Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/ASRU65441.2025.11434781](https://doi.org/10.1109/ASRU65441.2025.11434781). arXiv:[2506.11862](https://arxiv.org/abs/2506.11862). Prior; deciding prior for M03 (synthetic EMG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling) [wiki: arxiv-2506.11862](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.11862/article.md)
8. <a id="ref-8"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). Prior; deciding prior for M03 (synthesized wearable-sensor sentences); not cited by the target. [wiki: pmc-11204283-wearlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlip/article.md) [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md) [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md) [wiki: pmc-11204283-wearlipiface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlipiface/article.md)
9. <a id="ref-9"></a>Chen, W., Tan, X., Xia, Y., Qin, T., Wang, Y., Liu, T. “DualLip: A System for Joint Lip Reading and Generation.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 1985–1993. doi:[10.1145/3394171.3413623](https://doi.org/10.1145/3394171.3413623). arXiv:[2009.05784](https://arxiv.org/abs/2009.05784). Prior; text-driven generated lip video for training (M03). [wiki: arxiv-2009.05784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.05784/article.md)
10. <a id="ref-10"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *arXiv preprint*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Prior; TTS-driven synthetic lip video for training (M03). [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
11. <a id="ref-11"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357–4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; re-rendered real lip video for training (M03). [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
