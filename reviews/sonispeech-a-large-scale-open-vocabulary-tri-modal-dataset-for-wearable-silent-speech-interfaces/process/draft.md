# SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces

Zhang, R., Liu, J., Guimbretière, F., Zhang, C. · Proc. Interspeech 2026 · 2026 · [doi:10.21437/Interspeech.2026-1625](https://doi.org/10.21437/Interspeech.2026-1625) · [arXiv:2608.00803](https://arxiv.org/abs/2608.00803)

## Verdict

When it appeared, the paper [[1]](#ref-1) gave the first open-vocabulary word error rate for silent speech sensed by inaudible acoustic echoes, 26.3% on 1,000 silent test sentences from one speaker without a language model, where earlier acoustic sensing stopped at 54 closed sentences (8.4% WER) [[2]](#ref-2); today the same test set stands at 22.2% without and 14.9% with a lexicon, 4-gram, LLM rescoring and a five-model ensemble [[3]](#ref-3). The advance is carried by the corpus (M11) and by taking eyewear echo sensing (M05) from command sets to open sentences, both ahead: none of the earlier acoustic-sensing studies in the Appendix decodes open sentences. Its findings on voiced-to-silent transfer (M04) and on adding voiced data (M03) are standard: silent EMG showed both in 2020 [[4]](#ref-4). The weak point is the test design (M12, behind): one speaker, one quiet room and held-out sessions rather than users, so the conclusion that open-vocabulary wearable silent speech is tractable (§6) is shown for one speaker. The authors call 26.3% a deliberately clean lower bound, and it is: decoding additions alone later took 5.1 points off a 22.2% system [[3]](#ref-3)<!--calc-->.

## Against the field, component by component

### M05 Sensors: echo sensing at open vocabulary

**Usual approach:** Of 28 unique studies decoding speech from an emitted acoustic signal (Appendix), 16 use Doppler features and 12 FMCW or echo profiles, and the earlier ones decode closed sets, the largest 54 sentences [[2]](#ref-2). The paper takes FMCW echo profiles from EchoSpeech, a 31-command eyewear system (Table 1, §3.5) and departs by decoding open sentences.

**State of the art:** At publication its 26.3% silent WER over 5,356 word types (Table 2, Table 3) was the only open-vocabulary result for acoustic sensing; on the same 1,000-sentence silent test set a [concurrent] system from the same group reaches 22.2% without a language model and 14.9% with one (2026) [[3]](#ref-3).

Verdict: ahead, as a first demonstration. None of the other 27 studies in the population (Appendix) recognizes open vocabulary from echoes<!--calc-->; one speaker limits how far 26.3% transfers, not whether the capability exists.

### M11 Corpus: paired voiced and silent sentences on eyewear

**Usual approach:** Of 110 unique studies with silent sentence material and a WER (Appendix), 62 name surface EMG, 54 video, 21 ultrasound tongue imaging and 4 acoustic sensing; 36 name a single speaker, as here (§6). Of the four acoustic-sensing ones, the only earlier decoding corpus is the 54-sentence set [[2]](#ref-2); this one pairs echoes, audio and video in both modes (Table 2).

**State of the art:** The one-speaker silent EMG benchmark [[4]](#ref-4) stands at 22.2% WER with a 4-gram language model and 12.2% with LLM rescoring (2024) [[5]](#ref-5); this corpus stands at 18.8% and 14.9% under similar decoding (2026) [[3]](#ref-3), which does not rank the modalities, since sensor, speaker and text differ.

SSR7000 released 7,484 silent utterances from one speaker [[6]](#ref-6); the EMG corpus has 3.6 hours of parallel silent speech and 9,828 word types [[4]](#ref-4). SoniSpeech's 9,000 silent utterances (Table 2) are 1.2 times SSR7000 and, at 5.41 s each, about 13.5 hours, 3.8 times the EMG silent data, with fewer word types<!--calc-->. Verdict: ahead by design: none of the earlier corpora among the 110 (Appendix) pairs open-vocabulary silent and voiced sentences with acoustic sensing, and its silent portion exceeds both reference corpora.

### M03 Training: pooling voiced and silent data

**Usual approach:** Among 354 unique studies naming overt and silent production (Appendix), paired audio is the most frequent supervision (31 of 138, text prompts 23); the paper pools both modes with no cross-mode term (§4.2).

**State of the art:** A [concurrent] silent-voiced alignment loss lowers silent EMG-to-speech WER from 26.75% to 25.14%, over 10 seeds, p = 0.002 (2026) [[7]](#ref-7).

Adding voiced data cuts silent WER from 33.7% to 26.3% (Table 3; 22% relative)<!--calc-->. In silent EMG, dropping vocalized-only data raised ASR WER on synthesized audio from 68.0% to 71.6% in 2020 [[4]](#ref-4). The voiced-only model's 78.4% silent WER (Table 3) repeats the transfer gap known from silent EMG [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced and silent reading | Recorded production | – | standard |
| M02 Training-only supervision | Transcripts as CTC targets | Text or audio targets | – | standard |
| M03 Training and adaptation | Pooled voiced and silent | Paired audio (31) | 25.14% WER, 10 seeds [[7]](#ref-7) | standard |
| M04 Use-time action | Voiced-only model on silent | Overt speech | – | standard |
| M05 Sensors | FMCW echoes on glasses | Doppler features (16) | 22.2% no LM; 14.9% with LM, same test set [[3]](#ref-3) | ahead |
| M06 Processing and decoding | ResNet-34, CTC, greedy | Neural encoder | – | standard |
| M07 Lexicon and LM | No language model | Language model | 18.8% with lexicon and 4-gram [[3]](#ref-3) | standard |
| M08 Output | Subword text | Text | – | standard |
| M09 Confirmation | Not described | None | – | not applicable |
| M10 Correction | Not described | None | – | not applicable |
| M11 Reference construction | One-speaker paired corpus | Surface EMG corpus (62) | 14.9% on this corpus [[3]](#ref-3); 12.2% EMG [[5]](#ref-5) | ahead |
| M12 Evaluation | Held-out sessions, one speaker | User-held-out test (7) | 14.22–19.05% cross-user [[8]](#ref-8) | behind |
| M13 Device and cost | Glasses tethered to laptop | Wearable prototype | – | not reported |

## Where the claims outrun the evidence

- §6 concludes that 26.3% shows open-vocabulary wearable silent speech to be tractable. The authors chose one speaker by design (§6), but the test holds out sessions, not users (§3.3), while 7 of 22 acoustic-sensing studies (Appendix) name a user-held-out test, as do [[9]](#ref-9), [[2]](#ref-2), [[8]](#ref-8); hence M12 behind.
- The abstract's 34 hours is session time (34.1 h, Table 2); valid utterances total 26.7 hours (§3.4).
- Baselines use 140 of 160 training sessions per mode after a microphone channel failed (§3.3); in a [concurrent] system the 20 discarded silent sessions are worth 0.8 points [[3]](#ref-3).
- No WER is given on the 242 unseen test word types (Table 2, Table 3).
- Robustness to walking, noise and other users is cited from the 31-command EchoSpeech (§6), not measured.

## What the field needs next

- M12: held-out speakers and re-worn sessions on this hardware.
- M03: a cross-mode alignment loss [[7]](#ref-7) against pooling on the paired data.
- M05: echo, video and fused models on one split.

## Questions for the authors

- How many seeds, and what spread per Table 3 value?
- Which data selected the checkpoint?
- How is text normalized before WER scoring?

## Appendix: literature search

- M05 active-acoustic-speech-sensing (topic table, appended). Inclusion rule: studies that emit an acoustic signal and decode speech or mouth state from its reflection or Doppler shift; B-mode ultrasound, RF radar, Wi-Fi and laser excluded; reviews and datasets without decoding counted as keyword matches only. Counts: 7,329 slot-filled, 22 pattern match (unique studies); topic population 28, the target included once. Usual design: Doppler features, 16 (pattern match); FMCW or echo profile 12. Earlier vocabularies range from mouth state and commands to 54 sentences [[2]](#ref-2). Read in full: [[2]](#ref-2), [[9]](#ref-9), [[1]](#ref-1), [[3]](#ref-3).
- M11 open-vocabulary-silent-speech-corpus (new). Inclusion rule: silent speech, sentence-level or open-vocabulary material and a WER, any signal; imagined speech and silent reading stay in the upper-bound count; closed command sets excluded; versions once. Counts: 234 slot-filled, 110 pattern match (unique studies). Usual design: surface EMG, 62 (pattern match); single speaker 36; acoustic sensing 4 (the target, the 54-sentence system [[2]](#ref-2), a depth-sensing study and an ultrasound tongue imaging benchmark). Read in full: [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2). Known-item recall 0.75 (3 of 4).
- M03 overt-silent-joint-training (topic table, appended). Inclusion rule: how overt recordings enter the training of a silent-speech decoder (pooled, fine-tuned, target transfer, adversarial, explicit cross-mode distance). Counts: 1,526 slot-filled, 354 pattern match (unique studies); population 138. Usual design: paired audio supervision, 31 (slot-filled). Read in full: [[4]](#ref-4), [[7]](#ref-7). Known-item recall 1.0.
- M12 acoustic-sensing-test-split (topic table, appended). Inclusion rule: the M05 population; design compared is a user-held-out, session-held-out or random test split. Counts: 6,960 slot-filled, 22 pattern match (unique studies). Usual design: user-held-out test, 7 (pattern match); random 6, session-held-out 3. Read in full: [[9]](#ref-9), [[2]](#ref-2), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces.bib](sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces.bib).

1. <a id="ref-1"></a>Zhang, R., Liu, J., Guimbretière, F., Zhang, C. “SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces.” *Proc. Interspeech 2026*, 2026, 849–854. doi:[10.21437/Interspeech.2026-1625](https://doi.org/10.21437/Interspeech.2026-1625). arXiv:[2608.00803](https://arxiv.org/abs/2608.00803). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces) [wiki: arxiv-2608.00803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.00803/article.md) [wiki: isca-zhang26y-sonispeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang26y-sonispeech/article.md)
2. <a id="ref-2"></a>Luo, J., Wang, J., Cheng, N., Jiang, G., Xiao, J. “End-to-End Silent Speech Recognition with Acoustic Sensing.” *arXiv preprint*, 2020. arXiv:[2011.11315](https://arxiv.org/abs/2011.11315). Prior; deciding prior for M05, M11 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing) [wiki: arxiv-2011.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.11315/article.md)
3. <a id="ref-3"></a>Liu, J., Zhang, R., Guimbretière, F., Zhang, C. “Synthesizing Ultrasonic Echo Profiles from Text for Open-Vocabulary Silent Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2610.15671](https://arxiv.org/abs/2610.15671). Concurrent, same group; state of the art for M05, M07 and M11 on this corpus. [concurrent]
4. <a id="ref-4"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521–5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). Prior; deciding prior for M03, M04 and M11. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
5. <a id="ref-5"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; state of the art for M11 (EMG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
6. <a id="ref-6"></a>Kimura, N., Su, Z., Saeki, T., Rekimoto, J. “SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition.” *Proceedings of the 13th Language Resources and Evaluation Conference (LREC 2022)*, 2022, 6866–6873. doi:[10.63317/2b659u3p6oeh](https://doi.org/10.63317/2b659u3p6oeh). Prior; deciding prior for M11. [wiki: lrec22-ssr7000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-ssr7000/article.md) [wiki: doi-10.63317-2b659u3p6oeh](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.63317-2b659u3p6oeh/article.md)
7. <a id="ref-7"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. INTERSPEECH 2026*, 2026. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). Concurrent; state of the art for M03. [concurrent] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
8. <a id="ref-8"></a>Zhou, M., Chen, Y., Xue, G. “M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces.” *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)*, 2025. doi:[10.1145/3706598.3714174](https://doi.org/10.1145/3706598.3714174). Prior; state of the art for M12. [wiki: doi-10.1145-3706598.3714174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3706598.3714174/article.md)
9. <a id="ref-9"></a>Zhu, B., Hazen, T. J., Glass, J. R. “Multimodal Speech Recognition with Ultrasonic Sensors.” *Proc. INTERSPEECH 2007*, 2007. doi:[10.21437/Interspeech.2007-284](https://doi.org/10.21437/Interspeech.2007-284). Prior; deciding prior for M05 and M12. [wiki: isca-zhu07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhu07_interspeech/article.md)
