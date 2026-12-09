# Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition

Liu, J., Zhang, R., Guimbretière, F., Zhang, C. · arXiv preprint · 2026 · [arXiv:2610.15671](https://arxiv.org/abs/2610.15671)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | V o i c e d   a n d   s i l e n t   r e a d i n g ;   c l o n e d - v o i c e   t e x t | Recorded production |  | ● Standard (Cloning needs 11.7 h of the wearer’s own voiced speech.) |
| M02 Teacher signal | C T C   p l u s   c r o s s - c o n t r a s t   w i t h   s p e e c h   u n i t s | Transcript targets |  | ● Standard (Cross-contrast loss taken from Benster et al.; removing it costs 3.1 points (25.9% to 29.0%).) |
| M03 Train / calibrate | 1 0 4   h   s y n t h e t i c   p r e t r a i n i n g ,   r e a l   f i n e - t u n i n g | Speech-driven generator, of 12 | 8 of 12 | ▲ Ahead (First raw echo profiles generated from text for silent-speech pretraining; closest prior generates ultrasound features from audio [@hu2023uti]; 25.9% to 23.6% at 140 sessions.) |
| M04 Use-time act | S i l e n t   a r t i c u l a t i o n | Silent articulation |  | ● Standard (Same task as the corpus.) |
| M05 Sensing | F M C W   e c h o   p r o f i l e s   f r o m   e y e g l a s s e s | Corpus device |  | ● Standard (Device and front end unchanged from the corpus.) |
| M06 Decoding | R e s N e t - 1 8   a n d   T r a n s f o r m e r   e n c o d e r ,   C T C | Neural encoder with CTC |  | ● Standard (22.4 M parameters.) |
| M07 Runtime aids | T r a i n i n g   l e x i c o n ,   4 - g r a m ,   r e s c o r i n g ,   5 - s e e d   e n s e m b l e | n-gram, grammar or lexicon, of 31 | 17 of 31 | ● Standard (Same ingredients as Benster et al. in a different order; lexicon closed to 4,789 training word forms.) |
| M08 Output | T e x t | Text |  | ● Standard (Word output after normalization.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | S o n i S p e e c h ,   1 6 0   s e s s i o n s | One-speaker paired corpus |  | ● Standard (The 20 recovered sessions with channel duplication are worth 1.4 points.) |
| M12 Evaluation | 1 , 0 0 0   t e s t   s e n t e n c e s ,   o n e   s p e a k e r ,   n o   s p r e a d | Held-out test set |  | ● Standard (Spread matters for the 0.1-point margin under 15% (see text).) |
| M13 Hardware & limits | E y e g l a s s e s   f r o m   t h e   c o r p u s | Wearable prototype |  | ● Standard (Hardware unchanged.) |

</details>

## Verdict

When it appeared the paper [[1]](#ref-1) set the best result on the SoniSpeech silent test set (one speaker, 1,000 sentences): 14.9% WER against the 26.3% of the corpus baseline the same group released two months earlier [[2]](#ref-2), and 23.6% against that 26.3% at the same 140 training sessions without a language model; it is still the only later result on this test set. Of the 2.7 matched points, 2.3 come from synthetic pretraining (M03) and 0.4 from the new recognizer (§5.1)<!--calc-->. M03 is ahead as a first demonstration, as the authors claim (§1, §2.2): of 12 earlier decoders trained on generated input (Appendix), the only active-acoustic one feeds ultrasound features generated from audio to an audio recognizer [[3]](#ref-3); here raw echo profiles are generated from text. The decoder (M07) reuses the silent-EMG ingredients [[4]](#ref-4) and is standard, with a training-word lexicon. The claim to be the first "minimally obtrusive" interface inside the error range users accept rests on a 0.1-point margin under 15%, with no seed spread, and on a line drawn from a study that did not establish it [[5]](#ref-5)<!--calc-->.

## Against the field, component by component

### M03 Training: synthetic echo profiles from text

**Usual approach:** Of 12 earlier decoders trained on generated or assembled input (Appendix), 9 use video or visual features, 1 surface EMG [[6]](#ref-6), 1 wearable lip-and-chin motion [[7]](#ref-7) and 1 ultrasound tongue features [[3]](#ref-3); 8 drive the generator with speech audio and 2 with text [[8]](#ref-8), [[9]](#ref-9).

**State of the art:** On a public benchmark the largest matched gain is SynthVSR's, 36.7% to 27.9% WER on LRS3 with 3,652 h of synthetic video (2023), 24% relative [[10]](#ref-10)<!--calc-->. In wearable sensing, synthetic EMG lowered EMG-to-speech ASR WER from 23.85% to 18.03% [[6]](#ref-6). Here 104 h take 25.9% to 23.6% (§5.1), 9% relative<!--calc-->.

Verdict: ahead under the first-demonstration rule, for silent-speech decoding. The closest prior is [[3]](#ref-3); the group's earlier systems train on recorded profiles (Appendix). The gain repeats across seven pretrained recognizers (23.6–24.6% against 25.9%), while noise and replayed profiles cost 1.7 and 0.3 points (Table 3). It is small and saturates: the last doubling to 104 h adds 0.2 points (§5.1). The text is filtered to the training vocabulary (§3.1.1), and the voice is cloned on 11.7 h of the wearer's voiced speech (§3.1.1), which people who cannot phonate (§1) lack.

### M07 Lexicon and language model: closed lexicon, rescoring, ensemble

**Usual approach:** Of 31 earlier silent-speech recognizers scored by WER on sentences (Appendix), 17 name an n-gram, grammar or lexicon model and 3 apply a large language model to the output, the earliest in 2024 [[4]](#ref-4). The paper restricts beam search to 4,789 training word forms and a 4-gram on the same transcripts (§3.2), then rescores with a pretrained language model and ensembles five seeds (§5.1).

**State of the art:** On the Gaddy silent EMG test, 4-gram beam search gives 22.2% and a large language model over ensemble predictions 12.2% (2024) [[4]](#ref-4). Here the lexicon and 4-gram take 22.2% to 18.8%, and rescoring and ensembling take 18.8% to 14.9% (Table 1): from the 4-gram stage, 3.9 points, 21% relative, against 10.0 points, 45% relative, for the EMG pipeline<!--calc-->.

Verdict: standard; the same ingredients in a different order. The lexicon is closed: 242 of 1,684 test word types are unseen in training (§4), 14% of the types, and the decoder cannot output them<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced and silent reading; cloned-voice text | Recorded production | – | standard |
| M02 Training-only supervision | CTC plus cross-contrast with speech units | Transcript targets | – | standard |
| M03 Training and adaptation | 104 h synthetic pretraining, real fine-tuning | Speech-driven generator, of 12 (8) | 27.9% LRS3 with 3,652 h synthetic video [[10]](#ref-10) | ahead |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | FMCW echo profiles from eyeglasses | Corpus device | – | standard |
| M06 Processing and decoding | ResNet-18 and Transformer encoder, CTC | Neural encoder with CTC | – | standard |
| M07 Lexicon and LM | Training lexicon, 4-gram, rescoring, 5-seed ensemble | n-gram, grammar or lexicon, of 31 (17) | 12.2% silent EMG [[4]](#ref-4) | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | SoniSpeech, 160 sessions | One-speaker paired corpus | – | standard |
| M12 Evaluation | 1,000 test sentences, one speaker, no spread | Held-out test set | – | standard |
| M13 Device and cost | Eyeglasses from the corpus | Wearable prototype | – | standard |

## Where the claims outrun the evidence

- The claim of a "minimally obtrusive SSI" inside the accepted error range (§1), below 15% from an "eyewear-mounted" sensor (§5.1), rests on one five-seed ensemble from one speaker, a corpus author [[2]](#ref-2), with no spread. The cited study injected only word substitutions into short phrases for 12 participants; its post hoc test failed to separate 0–5% from 10–15% error, read by its authors as users being "willing to tolerate more errors in silent speech" [[5]](#ref-5): a null result, not a boundary, which the EMG work also used [[4]](#ref-4).
- "Every term contributes downstream, each worth between 0.4 and 0.9 points" (§5.2) has no spread, although five seeds were trained (§5.1).
- "The generated profiles are as readable as real recordings" (§6) holds for test sentences (29.0% against 30.4%); profiles of the subtitle text used for pretraining read 23 points worse, a gap the authors say "bounds rather than measures" the degradation (§5.2).
- As the authors disclose (Abstract, Table 2), the 14.9% uses sessions the baseline discards; with channel duplication they give 1.4 of the 11.4 points<!--calc-->.

## What the field needs next

- M03: a generator trained on one wearer that pretrains a recognizer for another, and text outside the training vocabulary.
- M07: an open subword or character language model against the closed lexicon, with WER split by in- and out-of-vocabulary words.
- M12: seed spread for Tables 1–3 and a second speaker.

## Questions for the authors

- What is the spread across the five seeds for 22.2% and for each row of Table 3?
- What is the WER on the 242 unseen test word types?
- Which data set the language-model weight, word bonus and checkpoints?
- What does synthetic pretraining give without the cross-contrast loss?

## Appendix: literature search

- M03 synthetic-biosignal-training-data (topic table, appended). Inclusion rule: decoders of speech or text from a non-acoustic speech signal trained on input generated by a model or assembled from other recordings, alone or mixed with real data; augmentation of real recordings, generators not used to train a decoder, human-training studies and reviews excluded; versions once; prior means first public before 2026-04. Counts: 1,526 slot-filled, 13 pattern match (unique studies); with the target's citations and a keyword search of the main text of every paper the table holds 36 entries<!--calc-->: 12 prior included, 13 excluded, 10 merged versions, 1 [concurrent]. Designs among the 12: video or visual 9, EMG 1, wearable motion 1, ultrasound tongue features 1, raw active acoustic or radio 0; driven by speech audio 8, text 2, re-rendered recordings 2. Same-group priors: HPSpeech [[11]](#ref-11) and SoniSpeech [[2]](#ref-2) train on recorded profiles; none generates them. Read in full: [[10]](#ref-10), [[8]](#ref-8), [[9]](#ref-9), [[12]](#ref-12), [[13]](#ref-13), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[11]](#ref-11). Known-item recall: topic table 1.0 (6 of 6); 0.86 (6 of 7) with Hu et al.
- M07 open-vocabulary-silent-speech-use-time-language-model (new). Inclusion rule: text recognizers of silently articulated speech, or of speech sensed at the articulators without a microphone, scored by WER on sentences; voiced or whispered input, voiced-video lip reading, speech-synthesis decoders, brain signals, closed command sets and reviews excluded; versions once; prior means first public before 2026-04. Counts: 119 slot-filled, 110 pattern match (unique studies); 125 entries decided: 31 prior included, 64 excluded, 14 merged versions, 16 [concurrent]. Keyword matches in the main text of the 31: n-gram, grammar or lexicon only 17, large or neural language model named 4 (3 applied to the output), language model of unnamed type 7, none named 3; generated input 0. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, J., Zhang, R., Guimbretière, F., Zhang, C. “Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2610.15671](https://arxiv.org/abs/2610.15671). Target.
2. <a id="ref-2"></a>Zhang, R., Liu, J., Guimbretière, F., Zhang, C. “SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces.” *Proc. Interspeech 2026*, 2026, 849–854. doi:[10.21437/Interspeech.2026-1625](https://doi.org/10.21437/Interspeech.2026-1625). arXiv:[2608.00803](https://arxiv.org/abs/2608.00803). Same group, two months earlier; corpus and 26.3% baseline. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces) [wiki: arxiv-2608.00803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.00803/article.md) [wiki: isca-zhang26y-sonispeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang26y-sonispeech/article.md)
3. <a id="ref-3"></a>Hu, S., Xie, X., Geng, M., Cui, M., Deng, J., Li, G., et al. “Exploiting Cross-Domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech Recognition.” *Interspeech 2023*, 2023, 2313-2317. doi:[10.21437/Interspeech.2023-297](https://doi.org/10.21437/Interspeech.2023-297). arXiv:[2206.07327](https://arxiv.org/abs/2206.07327). Prior; closest prior for M03 (ultrasound tongue features generated from audio). [wiki: arxiv-2206.07327](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07327/article.md)
4. <a id="ref-4"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; state of the art for M07 and source of the cross-contrast loss (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
5. <a id="ref-5"></a>Pandey, L., Hasan, K., Arif, A. S. “Acceptability of Speech and Silent Speech Input Methods in Private and Public.” *Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems*, 2021, 1–13. doi:[10.1145/3411764.3445430](https://doi.org/10.1145/3411764.3445430). Prior; source of the error-tolerance range the target invokes. [wiki: doi-10.1145-3411764.3445430](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3411764.3445430/article.md)
6. <a id="ref-6"></a>Chen, X., Gao, X., Quoy, M., Pitti, A., Chen, N. F. “Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-8. doi:[10.1109/ASRU65441.2025.11434781](https://doi.org/10.1109/ASRU65441.2025.11434781). arXiv:[2506.11862](https://arxiv.org/abs/2506.11862). Prior; deciding prior for M03 (synthetic EMG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling) [wiki: arxiv-2506.11862](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.11862/article.md)
7. <a id="ref-7"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). Prior; deciding prior for M03 (synthesized wearable-sensor sentences); not cited by the target. [wiki: pmc-11204283-wearlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlip/article.md) [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md) [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md) [wiki: pmc-11204283-wearlipiface](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-wearlipiface/article.md)
8. <a id="ref-8"></a>Chen, W., Tan, X., Xia, Y., Qin, T., Wang, Y., Liu, T. “DualLip: A System for Joint Lip Reading and Generation.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 1985–1993. doi:[10.1145/3394171.3413623](https://doi.org/10.1145/3394171.3413623). arXiv:[2009.05784](https://arxiv.org/abs/2009.05784). Prior; text-driven generated lip video for training (M03). [wiki: arxiv-2009.05784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.05784/article.md)
9. <a id="ref-9"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *arXiv preprint*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Prior; TTS-driven synthetic lip video for training (M03). [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
10. <a id="ref-10"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806–18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; deciding prior and state of the art for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
11. <a id="ref-11"></a>Zhang, R., Chen, H., Agarwal, D., Jin, R., Li, K., Guimbretière, F., et al. “HPSpeech: Silent Speech Interface for Commodity Headphones.” *Proceedings of the 2023 International Symposium on Wearable Computers*, 2023, 60-65. doi:[10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365). Prior; same-group echo-sensing system trained on recorded profiles. [wiki: doi-10.1145-3594738.3611365](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3594738.3611365/article.md)
12. <a id="ref-12"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357–4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; re-rendered real lip video for training (M03). [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
13. <a id="ref-13"></a>Scheck, K., Schultz, T. “STE-GAN: Speech-to-Electromyography Signal Conversion using Generative Adversarial Networks.” *Proc. Interspeech 2023*, 2023, 1174–1178. doi:[10.21437/Interspeech.2023-174](https://doi.org/10.21437/Interspeech.2023-174). Prior; speech-unit-conditioned signal generator (M03). [wiki: isca-scheck23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scheck23_interspeech/article.md)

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
- [`components/M07/open-vocabulary-silent-speech-use-time-language-model.csv`](../../components/M07/open-vocabulary-silent-speech-use-time-language-model.csv): M07 topic "open-vocabulary-silent-speech-use-time-language-model", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Cascaded decoding with the pretrained encoder is a strong standard result; the end-to-end audio-LLM path beats the prior end-to-end entry but trails RNN cascades, and the cross-species gain is small.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark confirms earlier reports that LaBraM gains nothing on speech EEG; decoders sit far below same-corpus results; test-subject early stopping.
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score; no SNN ablation.
- [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/) (2026). Behind: 26.61% WER is four times the 6.67% holdout baseline on the same recordings; the T15 best-result claim fails, the scoring split is unnamed and the gaze interface is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
