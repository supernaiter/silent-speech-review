# SilentWhisper: Enabling User-Independent Ultra-Low Volume Whispered Speech Recognition

Hirotaka Hiraki, Jun Rekimoto. IEEE Access 13, 168782-168791, 2025. [doi:10.1109/ACCESS.2025.3612004](https://doi.org/10.1109/ACCESS.2025.3612004)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 13 users read the same 100 TIMIT sentences | Prompted read sentences |  | ● Standard (Second-language English speakers.) |
| M02 Teacher signal | Sentence transcripts | Text transcripts |  | ● Standard (Supervised fine-tuning.) |
| M03 Train / calibrate | Whisper large-v3 fine-tuned on 12 users | HMM trained or adapted; prior n = 38 | 24 of 38 | ● Standard (Pretrained-model fine-tuning on whispers predates it.) |
| M04 Use-time act | Whisper held to 45-50 dB by a level bar | Murmur or ordinary whisper; prior n = 38 | 17 of 38 | ▲ Ahead (No distance or level reference stated; faint whisper recognized before.) |
| M05 Sensing | Gaming headset microphone | Air or body-conducted microphone |  | ● Standard (Distance to mouth not stated.) |
| M06 Decoding | Whisper large-v3 encoder-decoder | Pretrained recognizer lineage |  | ● Standard (Base model unchanged.) |
| M07 Runtime aids | Open-vocabulary decoding of the base model | Open vocabulary |  | ● Standard (No out-of-vocabulary test.) |
| M08 Output | Text | Text |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (No online adaptation.) |
| M10 Correction | None | None |  | – Not applicable (No confirmation step.) |
| M11 Eval reference | Prompted text as labels | Prompted labels |  | ● Standard (Off-band takes re-recorded.) |
| M12 Evaluation | Held-out users, sentences seen in training | Test text absent from training; prior n = 5 | 4 of 5 | ▼ Behind (Gain vanishes on unseen sentences.) |
| M13 Hardware & limits | Headset microphone; A100 GPU, 1-2 s per file | Laboratory evaluation |  | ● Standard (Sub-200 ms latency asserted, not measured.) |

</details>

## Verdict

The headline, 7.3% CER (9.6% WER) for 13 users held out of training [[1]](#ref-1), has no shared measure before or since; the nearest earlier results are one speaker's faint whisper at 40 dB(A) on 15 Japanese phrases, read by untuned Whisper at mostly below 10% WER [[2]](#ref-2), and 9.22% WER on whispers of speakers whose normal speech, with the same texts, was in training [[3]](#ref-3). On sentences absent from training, fine-tuning gives no gain for the three users tested (9.1% CER against 8.5% untuned, Fig. 4), so the 17.0% to 7.3% gain is not shown to extend beyond the 100 sentences every training user read; this undercuts the claim that fine-tuning learned general features of quiet whispers (§VI.A-B). Evaluation (M12) is behind: such overlap cut whisper phone error from 35.9% to 13.7% in [[4]](#ref-4), and 4 of 5 earlier trained recognizers whose split was read test on unseen sentences (Appendix). The training recipe (M03) is standard: fine-tuning a large pretrained speech model on whispers predates it [[5]](#ref-5), [[3]](#ref-3). The speaking mode (M04) is ahead by design: 0 of 38 earlier recognizers hold the speaker to a measured loudness band with live feedback (Appendix), the bar's dB(A) values have no stated microphone distance or sound-level reference (§III.B) and its effect on recognition is not measured.

## Against the field, component by component

### M12 Evaluation: held-out users, shared sentences

**Usual approach:** 4 of 5 earlier trained recognizers of whispered or soft speech whose split was read test on sentences absent from training [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7), [[5]](#ref-5) (Appendix). Here held-out users are tested on the 100 TIMIT sentences every user read (§IV.B, §IV.D.1).

**State of the art:** on wTIMIT whispers one recognizer reached 13.7% phone error with sentence overlap and 35.9% without, while holding out speakers "degraded the performance by relatively 10%" (2020) [[4]](#ref-4).

Chang and Lin keep speakers in both training and test and Jou adapts per speaker; the target holds out users but gives up sentence disjointness, which the closest prior, DualVoice, kept (53.33% WER on held-out users' unseen phrases) [[5]](#ref-5). For P14-P16, fine-tuning takes seen texts from 7.3% to 2.0% CER but unseen texts from 8.5% to 9.1% (§IV.D.2, Fig. 4), 7% relative worse than untuned Whisper<!--calc-->. The authors concede no strict out-of-vocabulary test was run (§VI.C.1), yet claim fine-tuning captures universal features and scales to new users (§VI.A-B). Verdict: behind on sentence disjointness, met by the four priors above.

### M03 Training: fine-tuning a pretrained recognizer on pooled users

**Usual approach:** 24 of 38 earlier quiet-speech recognizers train or adapt an HMM, 9 train a neural network, 2 fine-tune a large pretrained speech model and 2 use one untuned (Appendix). The paper fine-tunes Whisper large-v3 on about 1,300 utterances per fold (§IV.C.1).

**State of the art:** a fine-tuned WavLM reached 9.22% WER against 18.8% for untuned Whisper large-v2 on whispers of speakers whose normal speech, with the same texts, was in training (2024) [[3]](#ref-3); [later], on US-English wTIMIT whispers (official partition, sentences shared with training), fine-tuning Whisper large-v3 moved WER from 8.20% to 7.95%, with 5.92% best (2026) [[8]](#ref-8).

Uncited same-lab work came first: DualVoice fine-tuned wav2vec 2.0 and HuBERT on whispers and judged it "not sufficient for an unspecified speaker whisper recognizer" [[5]](#ref-5). The leave-one-user-out folds are sounder, but the gain is not label-matched: only the fine-tuned side saw the test sentences. Verdict: standard.

### M04 Speaking mode: whisper held to 45-50 dB

**Usual approach:** of 38 earlier quiet-speech recognizers, 17 use murmur through a body-conducted microphone, as from 2003 [[9]](#ref-9), 17 ordinary whisper and 2 soft or faint whisper (Appendix). The paper holds whisper into a headset microphone to 45-50 dB with a live level bar (§III.B).

**State of the art:** one speaker whispering 15 Japanese phrases at 40 dB(A) at 1 m into an in-ear microphone was recognized by untuned Whisper large-v3 at mostly below 10% WER (2024) [[2]](#ref-2).

Soft whisper was recognized from a throat microphone in 2004 [[6]](#ref-6), but none of the 38 holds loudness to a measured band with live feedback (Appendix). No result is reported at the 50-60 dB natural-whisper band, and the level is microphone input in dB(A) with no stated distance or sound-level reference (§III.B), unlike the 41-53 dB(A) at 30 cm it cites. Verdict: ahead by design, against Jou and Whisphone.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 13 users read the same 100 TIMIT sentences | Prompted read sentences | – | standard |
| M02 Training-only supervision | Sentence transcripts | Text transcripts | – | standard |
| M03 Training and adaptation | Whisper large-v3 fine-tuned on 12 users | HMM trained or adapted; prior n = 38 (24) | – | standard |
| M04 Use-time action | Whisper held to 45-50 dB by a level bar | Murmur or ordinary whisper; prior n = 38 (17) | – | ahead |
| M05 Sensors | Gaming headset microphone | Air or body-conducted microphone | – | standard |
| M06 Processing and decoding | Whisper large-v3 encoder-decoder | Pretrained recognizer lineage | – | standard |
| M07 Lexicon and LM | Open-vocabulary decoding of the base model | Open vocabulary | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted text as labels | Prompted labels | – | standard |
| M12 Evaluation | Held-out users, sentences seen in training | Test text absent from training; prior n = 5 (4) | – | behind |
| M13 Device and cost | Headset microphone; A100 GPU, 1-2 s per file | Laboratory evaluation | – | standard |

## Where the claims outrun the evidence

- Fig. 4's caption claims "consistent improvement" on untrained texts; its own numbers show 9.1% against 8.5% (§IV.D.2).
- §IV.B calls P14-P16's set "additional 240 sentences", yet Fig. 4 numbers them 1-240, including the 100 trained; §IV.C.1 states about 1,300 utterances per fold, where 12 users give 1,200<!--calc-->.
- §III.B puts the level "clearly above the absolute threshold of hearing"; §VII says "below the human auditory threshold at a 30cm distance", with no listener test.
- Latency "of less than 200ms" (§III.A) is asserted; timing is reported only as 1-2 s per file on an A100 (§IV.C.2).

## What the field needs next

- M12: test held-out users on sentences no training user read, against untuned Whisper.
- M04: record the same users at 50-60 dB and 45-50 dB, measured at a fixed distance, with a listener audibility test.

## Questions for the authors

- Which data chose the lowest-WER checkpoint in each fold (§IV.C.1)?
- Are P14-P16 among the 13, and which users trained the model of Fig. 5?
- At what distance and sound-level reference were the 45-50 dB levels read?

## Appendix: literature search

Population for all three topics; inclusion rule: speech recognizers with text output whose test input is an acoustic recording of unvoiced or quiet speech (whisper at any loudness, soft or faint whisper, non-audible murmur, ingressive or subvocal speech) from an air, throat, in-ear or body-conducted microphone; versions merged by real title; every recognizer the target cites decided; conversion, enhancement, speaker recognition, mode detection, analysis studies, corpora without a recognizer, reviews, neural recordings and non-acoustic silent-speech decoders excluded. Candidates: 196 unique studies (177 by keyword matches on titles and component text, the rest from the target reference list); 42 included, 154 excluded with a reason. Dating: target first public 2025-09; prior before 2025-03-19 (38 studies), [concurrent] to 2026-03-19 (3), [later] after (1).

M04 quiet-speech-recognition-production-mode. Inclusion rule: the population above, classified by speaking mode at test and by whether loudness is held to a measured target. Slot-filled 5,595 unique studies in the collection; keyword matches 177 unique studies; 38 prior included. Non-audible murmur through a body-conducted microphone 17, whisper at ordinary loudness 17, soft or faint whisper 2, other quiet modes 2 (confirmed, unique studies). Loudness held to a measured band with live feedback: 0 of 38; murmur utterance training by advice: 1 (2010). Keyword search of the main text of 1,697 records for loudness targets and level feedback: 48 keyword matches, 0 with the same design; nearest, a live volume indicator in a 2025 intracranial speech-decoding study, not a quiet-speech recognizer. Read in full: [[6]](#ref-6), [[2]](#ref-2), [[10]](#ref-10). Known-item recall 1.0 (3 of 3 cited recognizers with a record).

M03 whispered-speech-recognizer-training-and-test-speakers. Inclusion rule: the population above, classified by how the recognizer is obtained. Slot-filled 1,526 unique studies; keyword matches 177 unique studies; 38 prior included. HMM trained or adapted 24, neural network trained on the corpus 9, large pretrained speech model fine-tuned 2, large pretrained recognizer without adaptation 2, not determined 1 (confirmed, unique studies). Read in full: [[5]](#ref-5), [[3]](#ref-3), [[10]](#ref-10), [[8]](#ref-8). Known-item recall 1.0.

M12 quiet-speech-recognition-test-sentence-overlap. Inclusion rule: the prior studies of the population above whose split was read, classified by whether test sentences occur in training. Slot-filled 6,960 unique studies; keyword matches 177 unique studies; split read for 7 prior studies, 5 of them trained: sentence-disjoint test 4, test texts shared with training in another speaking style 1; 2 used a recognizer without training; 31 of 38 prior studies not classified for split (confirmed, unique studies). Read in full: [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7), [[3]](#ref-3), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hiraki, H., Rekimoto, J. “SilentWhisper: Enabling User-Independent Ultra-Low Volume Whispered Speech Recognition.” *IEEE Access*, 2025, 13, 168782-168791. doi:[10.1109/ACCESS.2025.3612004](https://doi.org/10.1109/ACCESS.2025.3612004). Target. Published 2025-09-19. [wiki: doi-10.1109-access.2025.3612004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2025.3612004/article.md)
2. <a id="ref-2"></a>Fukumoto, M. “Whisphone: Whispering Input Earbuds.” *arXiv preprint (English version of a WISS 2024 paper)*, 2025. arXiv:[2501.01636](https://arxiv.org/abs/2501.01636). Prior; faint whisper at 40 dB(A), in-ear microphone, untuned Whisper large-v3. [wiki: arxiv-2501.01636](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.01636/article.md)
3. <a id="ref-3"></a>Farhadipour, A., Asadi, H., Dellwo, V. “Leveraging Self-Supervised Models for Automatic Whispered Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2407.21211](https://arxiv.org/abs/2407.21211). Prior; WavLM fine-tuned on wTIMIT whispers and CHAINS normal speech; CHAINS whispers of the same speakers and texts tested. [wiki: arxiv-2407.21211](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21211/article.md)
4. <a id="ref-4"></a>Chang, H., Liu, A. H., Lee, H., Lee, L. “End-to-End Whispered Speech Recognition with Frequency-Weighted Approaches and Pseudo Whisper Pre-training.” *IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021. arXiv:[2005.01972](https://arxiv.org/abs/2005.01972). Prior; sentence overlap against sentence-disjoint partition of wTIMIT. [wiki: arxiv-2005.01972](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.01972/article.md)
5. <a id="ref-5"></a>Rekimoto, J. “DualVoice: Speech Interaction that Discriminates between Normal and Whispered Voice Input.” *Proc. ACM UIST 2022*, 2022. doi:[10.1145/3526113.3545685](https://doi.org/10.1145/3526113.3545685). Prior; same group; wav2vec 2.0 / HuBERT fine-tuned on whispers. [wiki: doi-10.1145-3526113.3545685](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3526113.3545685/article.md) [wiki: arxiv-2208.10499](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.10499/article.md)
6. <a id="ref-6"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. Interspeech (ICSLP) 2004*, 2004, 1493-1496. doi:[10.21437/Interspeech.2004-565](https://doi.org/10.21437/Interspeech.2004-565). Prior; soft whisper, throat microphone, sentence-disjoint test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-for-soft-whisper-recognition-using-a-throat-microphone) [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md)
7. <a id="ref-7"></a>Lin, Z., Patel, T., Scharenborg, O. “Improving Whispered Speech Recognition Performance Using Pseudo-Whispered Based Data Augmentation.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU 2023)*, 2023. arXiv:[2311.05179](https://arxiv.org/abs/2311.05179). Prior; cited by the target as [41]; sentence-disjoint wTIMIT split. [wiki: arxiv-2311.05179](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.05179/article.md)
8. <a id="ref-8"></a>Xu, G., Wang, Z., Xue, Z., Xia, Y., Yao, H. “Whisper-Aware LLM: Self-Supervised Uncertainty Learning for Robust Whispered Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2608.10836](https://arxiv.org/abs/2608.10836). Later; wTIMIT whispered test, Whisper large-v3 zero-shot and fine-tuned rows. [later] [wiki: arxiv-2608.10836](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.10836/article.md)
9. <a id="ref-9"></a>Nakajima, Y., Kashioka, H., Shikano, K., Campbell, N. “Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin.” *Proc. IEEE ICASSP 2003*, 2003. doi:[10.1109/ICASSP.2003.1200069](https://doi.org/10.1109/ICASSP.2003.1200069). Prior; cited by the target as [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin) [wiki: doi-10.1109-icassp.2003.1200069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2003.1200069/article.md) [wiki: isca-nakajima03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakajima03_eurospeech/article.md)
10. <a id="ref-10"></a>Hiraki, H., Kanazawa, S., Miura, T., Yoshida, M., Mochimaru, M., Rekimoto, J. “WhisperMask: A Noise Suppressive Mask-Type Microphone for Whisper Speech.” *Proc. Augmented Humans International Conference (AHs 2024)*, 2024. doi:[10.1145/3652920.3652925](https://doi.org/10.1145/3652920.3652925). Prior; same first author; untuned Whisper large on whispers of 9 participants. [wiki: doi-10.1145-3652920.3652925](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3652920.3652925/article.md) [wiki: arxiv-2408.12500](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.12500/article.md)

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
- [`components/M03/whispered-speech-recognizer-training-and-test-speakers.csv`](../../components/M03/whispered-speech-recognizer-training-and-test-speakers.csv): M03 topic "whispered-speech-recognizer-training-and-test-speakers", every candidate paper with its decision (1526 slot-filled, 177 pattern match, usual design in 24, 4 read in full)
- [`components/M04/quiet-speech-recognition-production-mode.csv`](../../components/M04/quiet-speech-recognition-production-mode.csv): M04 topic "quiet-speech-recognition-production-mode", every candidate paper with its decision (5595 slot-filled, 177 pattern match, usual design in 17, 3 read in full)
- [`components/M12/quiet-speech-recognition-test-sentence-overlap.csv`](../../components/M12/quiet-speech-recognition-test-sentence-overlap.csv): M12 topic "quiet-speech-recognition-test-sentence-overlap", every candidate paper with its decision (6960 slot-filled, 177 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
