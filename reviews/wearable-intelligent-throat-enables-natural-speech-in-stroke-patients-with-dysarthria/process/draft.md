# Wearable intelligent throat enables natural speech in stroke patients with dysarthria

Chenyu Tang, Shuo Gao, Cong Li, et al. Nature Communications 17, 293, 2026. [doi:10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9) · [arXiv:2411.18266](https://arxiv.org/abs/2411.18266)

## Verdict

This is the first body-worn decoder of silently mouthed sentences from people with dysarthria: 4.2% WER and 2.9% SER on 20 fixed Chinese sentences built from 47 words, in five stroke patients [[1]](#ref-1), where the only earlier dysarthric silent-speech decoder reached a mean 62% on 41 mouthed isolated words with sEMG [[2]](#ref-2), and no later comparable result exists (Appendix). The cohort and sentence task (M01) are ahead as a first demonstration; the token decoder (M06) and the LLM correction and expansion (M07) are standard, since continuous decoding was common and LLM correction of silent speech existed [[3]](#ref-3). The main overreach is the error rate: no test set is defined, the prompt was tuned on the reported condition, and no WER is given without the LLM, so how much of the 4.2% the sensor earns is unknown.

## Against the field, component by component

### M01 Data: dysarthric stroke patients, closed 47-word corpus

**Usual approach:** Unimpaired speakers only, in 54 of 60 earlier body-worn silent-speech decoders with a stated cohort (Appendix); six tested impaired speakers, four after laryngectomy [[4]](#ref-4), and one dysarthric speakers, on isolated words [[2]](#ref-2).

**State of the art:** No decoder of dysarthric silent sentences exists before or after the target (Appendix). The best sentence-level silent result from impaired speakers is still Meltzner et al. (2017): 10.3% WER on phrases from a 2,500-word vocabulary, 8 people after laryngectomy, 8 sEMG sensors [[4]](#ref-4), from speakers with intact articulators.

Deng et al.'s five speakers, with dysarthria after stroke or cerebral palsy, all found mouthing difficult [[2]](#ref-2). The target moves this population to sentences, with 92.2% token accuracy after fine-tuning on 25 repetitions per word (Fig. 3d). The authors' statement that most systems were tested on healthy participants (§ Introduction) holds, but Deng et al. go uncited. Healthy pretraining with patient fine-tuning, presented as new (§ Results), was used for laryngectomees before [[5]](#ref-5). Verdict: ahead, as a first demonstration, within the authors' caveat of a defined vocabulary and a small cohort (§ Discussion).

### M06 Decoder: 144 ms token classification

**Usual approach:** Sentence, phrase or continuous decoding is named in 32 of 60 earlier body-worn silent-speech decoders (Appendix), from HMM phoneme models on running speech [[4]](#ref-4) to CTC [[6]](#ref-6); fixed-window isolated words dominate only among skin strain and triboelectric sensors (Appendix).

**State of the art:** For closed-set silent Chinese phrases, Chen et al. (2023) reach 97.17% phrase accuracy and 3.11% CER on 33 phrases from 15 healthy subjects with 256-channel HD-sEMG [[6]](#ref-6); the target's 2.9% SER (97.1% sentence accuracy<!--calc-->) is level with it on fewer sentences and one channel.

The claim that current systems use fixed 1–3 s windows (§ Results) fits the cited strain-sensor works, not the field (Appendix). The token scheme is frame-wise classification with a blank class, 48 outputs in the released code (config.yaml); over 90% of its errors are blank-versus-word confusions (§ Results) left for the LLM, an alignment CTC learns inside the model [[6]](#ref-6). Verdict: standard.

### M07 Language model: GPT-4o-mini synthesis and expansion

**Usual approach:** No large language model at use time in 58 of 59 earlier decoders with source text (Appendix); MONA LISA [[3]](#ref-3) uses one to rescore outputs.

**State of the art:** MONA LISA (2024) reaches 12.2% WER on open-vocabulary silent EMG [[3]](#ref-3); expansion of decoded words into longer sentences appears in none of 59 earlier decoders (Appendix).

The 4.2% WER is reported under "optimal prompt conditions" after tuning prompt length, five worked examples and token-count constraints (Fig. 5b-d); whether the prompt lists the 47 words or the 20 sentences is not stated, and the released code holds no LLM component. The expansion's 55% satisfaction gain rests on a questionnaire without respondent counts or statistics (§ Results); the authors plan objective metrics (§ Discussion). Verdict: standard; the expansion's benefit is not supported well enough to call.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Five dysarthric stroke patients; 47 words, 20 sentences | Unimpaired speakers only (54) | – | ahead |
| M02 Training-only supervision | Word and blank token labels | Word or sentence labels | – | standard |
| M03 Training and adaptation | Healthy pretraining, patient fine-tuning | Per-speaker training | – | standard |
| M04 Use-time action | Silent mouthing; ends after five blank tokens | Silent articulation | – | standard |
| M05 Sensors | Two-channel textile strain choker | Multi-channel skin sensors | – | standard |
| M06 Processing and decoding | 144 ms tokens, 15-token context, ResNet-18 | Sentence, phrase or continuous decoding (32) | – | standard |
| M07 Lexicon and LM | GPT-4o-mini synthesis and expansion | No large language model at use time (58) | 12.2% WER, open-vocabulary silent EMG [[3]](#ref-3) | standard |
| M08 Output | Text and speech playback | Text | – | standard |
| M09 Confirmation | Two nods select expansion | None | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued prompts; induced emotions | Cued prompts | – | standard |
| M12 Evaluation | WER, SER; no defined test set | One value per system | – | not reported |
| M13 Device and cost | About 1 s to playback; cloud LLM | Offline or unreported latency | – | standard |

## Where the claims outrun the evidence

- "sets a new benchmark in wearable silent speech systems" (§ Discussion): a closed 20-sentence set is not comparable with a 2,500-word vocabulary [[4]](#ref-4) or open-vocabulary silent EMG [[3]](#ref-3).
- "fluency and naturalness comparable to that of healthy individuals" (§ Introduction): no fluency or naturalness measure is compared with healthy speakers (§ Results).
- Test protocol (§ Methods): no held-out recordings, sessions or sentences and no per-patient values for WER, SER or token accuracy; the released code tests a file whose construction is undocumented (config.yaml).
- Emotion decoding (§ Methods): 5 s windows overlap by 50% with no stated split, so overlapping windows may straddle train and test of the 83.2%.

## What the field needs next

- M07: WER without the LLM and with the vocabulary hidden from the prompt, on sentences absent from its examples.
- M01: held-out sentences from a larger vocabulary, per-patient WER, mouthed against vocalized input as in [[2]](#ref-2).
- M12: session-held-out tests and recording-level emotion splits.

## Questions for the authors

- Which recordings and repetitions form the test set behind 4.2% WER, 2.9% SER and 92.2% token accuracy?
- Does the token synthesis prompt contain the 47 words, the 20 sentences or test utterances among its examples?
- How many patients answered the satisfaction questionnaire, and with which test?

## Appendix: literature search

Target first public 2024-11 (arXiv:2411.18266 v1; Nature Communications 2026). Prior: first public before 2024-05; [concurrent]: 2024-05 to 2025-05; [later]: after; month from the arXiv id, else the publisher year, with year-only 2024 and 2025 records settled by publisher month. One population serves all three topics.

Population (inclusion rule): silent-speech or impaired-speech decoders that read body-worn non-acoustic articulatory sensors (surface or intramuscular EMG, skin strain, vibration or triboelectric sensors, magnetic articulography, electropalatography), merged by real title, plus every such decoder the target cites; reviews, datasets without a decoder, kinematic or perception studies, implanted neural interfaces, contactless radar and records with an unsettled date are excluded; works without source text are decided on the citing paper's description. Candidates: keyword matches on these sensor modalities with silent, mouthed, subvocal or impaired speech in titles and component records, 129 unique studies, plus 8 from the target reference list; every one decided: 64 prior included (59 with source text), 8 [concurrent], 30 [later], the target; 34 excluded<!--calc-->. Known-item recall: 6 of 6 body-worn decoders the target cites that have a record in the collection (1.0).

- M01, topic wearable-silent-speech-impaired-speaker-cohort (new topic). Inclusion rule: the population above, classified by whether people with a speech impairment supplied test data. Counts: slot-filled 3,882 unique studies in the collection; keyword matches 129 unique studies. Prior, 60 with a stated cohort: unimpaired speakers only 54; impaired speakers 6 (laryngectomy 4 including [[4]](#ref-4) and [[5]](#ref-5), dysarthria 1 [[2]](#ref-2), speech impairment with hearing loss 1 [[7]](#ref-7)); sentence-level silent decoding by dysarthric speakers 0. Cohort keywords (laryngectomy, dysarthria, stroke patients, speech-impaired, loss of voice, aphonia, ALS patients) were searched in the main text of every prior decoder and each match read at the matching passage. Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7). Known-item recall 1.0.
- M06, topic wearable-silent-speech-continuous-decoding (new topic). Inclusion rule: the population above, classified by continuous sentence or phrase decoding against isolated units in a fixed window. Counts: slot-filled 7,345 unique studies in the collection; keyword matches 129 unique studies. Prior, 60 with a component record: sentence, phrase or continuous-decoding keywords (sentence, phrase, continuous, running speech, CTC, HMM, sequence-to-sequence) in 32, an upper bound (Deng 2009 matches on HMM but decodes isolated words); among the 5 prior skin strain, vibration and triboelectric decoders with source text, 4 decode isolated words. Read: [[6]](#ref-6), [[4]](#ref-4). Known-item recall 1.0.
- M07, topic wearable-silent-speech-llm-output-expansion (new topic). Inclusion rule: the population above, classified by use-time language model: none, a large language model that corrects or rescores, or one that expands decoded words with added context. Counts: slot-filled 119 unique studies in the collection; keyword matches 129 unique studies. Prior, 59 with source text: large-language-model keywords (LLM, GPT, ChatGPT, large language model) in 1 [[3]](#ref-3); expansion 0. Expansion wording (sentence expansion, expand the sentence, keyword-to-sentence) searched in the main text of every record in the collection that names an LLM: the target and one EEG keyword-to-sentence decoder from 2026 [later]. Read: [[3]](#ref-3). Known-item recall 1.0.
- Target references: 9 are body-worn speech decoders (included, 4 without source text in the collection); 4 are implanted neural interfaces or reviews (excluded); the rest are not decoders.

## References

Numbered by first citation. BibTeX in the same order and keys: [wearable-intelligent-throat-enables-natural-speech-in-stroke-patients-with-dysarthria.bib](wearable-intelligent-throat-enables-natural-speech-in-stroke-patients-with-dysarthria.bib).

1. <a id="ref-1"></a>Tang, C., Gao, S., Li, C., Yi, W., Jin, Y., Zhai, X., et al. “Wearable intelligent throat enables natural speech in stroke patients with dysarthria.” *Nature Communications*, 2026, 17, 293. doi:[10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9). arXiv:[2411.18266](https://arxiv.org/abs/2411.18266). Target. First public as arXiv:2411.18266 (November 2024). [wiki: pmc-12816716-intelligent-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12816716-intelligent-throat/article.md) [wiki: doi-10.1038-s41467-025-68228-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-68228-9/article.md) [wiki: arxiv-2411.18266](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.18266/article.md)
2. <a id="ref-2"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Prior; deciding prior for the dysarthric cohort; not cited by the target. [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)
3. <a id="ref-3"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). Prior; LLM correction of silent EMG decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). Prior; best sentence-level silent result from impaired speakers; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
5. <a id="ref-5"></a>Cao, B., Teplansky, K., Sebkhi, N., Bhavsar, A., Inan, O. T., Samlan, R., et al. “Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees.” *Proc. Interspeech 2022*, 2022, 3653-3657. doi:[10.21437/Interspeech.2022-10868](https://doi.org/10.21437/Interspeech.2022-10868). Prior; healthy-speaker pretraining with fine-tuning on alaryngeal speakers. [wiki: isca-cao22b-ssaugment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cao22b-ssaugment/article.md)
6. <a id="ref-6"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 2069-2078. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). Prior; closed-set silent Chinese phrase recognition with CTC. [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md)
7. <a id="ref-7"></a>Al-Mowafy, A. S., Abd El-Aty, M. M., Morsy, A. A. “Myo-Speech: A System for Recognizing Word Utterances of the Speech Impaired.” *Proc. 8th World Congress on Electrical Engineering and Computer Systems and Sciences (EECSS 2022)*, 2022, ICBES 141. doi:[10.11159/icbes22.141](https://doi.org/10.11159/icbes22.141). Prior; speech-impaired cohort, vocalized words. [wiki: doi-10.11159-icbes22.141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.11159-icbes22.141/article.md)
