# Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language

Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W.-H., Ro, Y. M. · AAAI 2025 · 2025 · [doi:10.1609/aaai.v39i9.33026](https://doi.org/10.1609/aaai.v39i9.33026) · [arXiv:2409.00986](https://arxiv.org/abs/2409.00986)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Talking-face video; per-speaker adaptation clips | Read or broadcast speech |  | ● Standard (LRS3 and VoxCeleb2 interviews.) |
| M02 Teacher signal | Transcripts; Whisper labels for VoxCeleb2 | Human transcripts |  | ● Standard (Automatic labels follow Auto-AVSR practice.) |
| M03 Train / calibrate | Padding prompt + LoRA in the encoder; speaker prompt at the frozen LLM input | Encoder-side or whole-model adaptation, of 9 | 8 of 9 | ▲ Ahead (0 of 9 adapt a language model alone; the vision part trails full fine-tuning.) |
| M04 Use-time act | Offline clips | Offline clips |  | ● Standard (Unchanged.) |
| M05 Sensing | 96x96 mouth crops from web video | Mouth RoI |  | ● Standard (Unchanged.) |
| M06 Decoding | Conformer encoder, projector, frozen LLaMA3-8B | Conformer with CTC/attention decoder |  | ● Standard (The group's own LLM lip reader.) |
| M07 Runtime aids | No external LM; per-speaker input prompt | No external LM or LM fusion |  | ● Standard (Prompt counted under M03.) |
| M08 Output | Sentences | Sentences |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Whisper labels for adaptation, cleaned test labels | Human transcripts |  | ● Standard (Adaptation and test labels differ in style.) |
| M12 Evaluation | 20 unseen speakers, 1 to 45 min, mean WER | Unseen-speaker adaptation and test sets |  | ● Standard (No spread; LoRA set-up examined on test speaker S1.) |
| M13 Hardware & limits | 0.74M parameters per speaker; 8B decoder | Not reported |  | ● Standard (Parameter count only.) |

</details>

## Verdict

The paper [[1]](#ref-1) opens a benchmark rather than beating one, so it shares no measure with earlier work: on 20 unseen VoxLRS-SA speakers its adaptation lowers mean WER from 47.3% to 40.9% with 45 minutes per speaker (Table 4), with no English in-the-wild speaker-adaptation result before or since (Appendix), while the setting was already reached in Spanish, 24.9% WER [[2]](#ref-2), and Chinese, 16.72% CER [[3]](#ref-3). Speaker adaptation (M03) is ahead for lip reading on its language-level half: a per-speaker prompt at the input of a frozen LLM decoder, encoder frozen, has no counterpart among 9 earlier neural speaker-adaptive lip readers (Appendix). Its vision-level half, padding prompts plus LoRA, recombines the group's prompts [[4]](#ref-4) with LoRA, as the authors state (Introduction), and trails full encoder fine-tuning (41.5% against 40.0% WER, Table 3). The strongest confound is that the language-level gain (47.3% to 44.1%) is never shown to be speaker-specific: no prompt trained on another speaker is tested, and over vision adaptation it adds 0.6 points<!--calc-->. The paper leaves unclear whether the LLM-LoRA setting in its implementation details belongs to the method or to the LLM-LoRA baseline, and misreads Table 4 (18 of 20 speakers improve at 5 minutes, not 19<!--calc-->).

## Against the field, component by component

### M03 Training and adaptation: vision- and language-level speaker adaptation

**Usual approach:** Of 9 earlier neural lip readers adapted with a target speaker's data, 8 adapt the visual encoder or the whole model and 1 retrains only a closed-set command classifier over a frozen encoder [[5]](#ref-5) (Appendix): 3 learn a small per-speaker parameter set on a frozen network, as padding [[6]](#ref-6), prompts [[4]](#ref-4) or adapters [[2]](#ref-2); 2 adapt the decoder only with the encoder [[7]](#ref-7), [[2]](#ref-2); 3 test on broadcast sentences, all Spanish or Chinese; none uses an LLM.

**State of the art:** The paper's 40.9% WER (2024) is the only result on VoxLRS-SA (Appendix). The closest earlier in-the-wild results, LIP-RTVE at 24.9% WER after two-step fine-tuning and 32.9% with adapters (2023) [[2]](#ref-2) and CAS-VSR-S68 at 16.72% CER from 17.55% (2023) [[3]](#ref-3), differ in language, data and starting point (and metric for CAS-VSR-S68), so no gap can be read off them.

Language level. With the encoder frozen, a 0.04M-parameter prompt lowers WER from 47.3% to 44.1%, better than LoRA in the LLM at 44.7% (Table 3). None of the 475 earlier lip-reading decoders adapts a language model or open-vocabulary decoder alone to a speaker (Appendix); outside lip reading, speaker-specific language models appear in acoustic recognition and in dialogue-act segmentation, which the paper cites (Kolář et al. 2007). The closest prior, per-speaker adapters in every decoder layer [[2]](#ref-2), adapts the decoder jointly with the encoder and is not cited. Verdict ahead for lip reading, by design (Appendix); the gain is a 20-speaker mean on one dataset.

Vision level. Padding prompt plus LoRA reaches 41.5%, against 42.5% for LoRA and 42.9% for the padding prompt; fine-tuning the back-end gives 40.2% (Table 3). The prompt baseline is the 2022 padding [[6]](#ref-6), not the group's later back-end prompts [[4]](#ref-4). With no spread, this is an efficiency result: 0.7M against 181.3M parameters.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Talking-face video; per-speaker adaptation clips | Read or broadcast speech | – | standard |
| M02 Training-only supervision | Transcripts; Whisper labels for VoxCeleb2 | Human transcripts | – | standard |
| M03 Training and adaptation | Padding prompt + LoRA in the encoder; speaker prompt at the frozen LLM input | Encoder-side or whole-model adaptation, of 9 (8) | – | ahead |
| M04 Use-time action | Offline clips | Offline clips | – | standard |
| M05 Sensors | 96x96 mouth crops from web video | Mouth RoI | – | standard |
| M06 Processing and decoding | Conformer encoder, projector, frozen LLaMA3-8B | Conformer with CTC/attention decoder | – | standard |
| M07 Lexicon and LM | No external LM; per-speaker input prompt | No external LM or LM fusion | – | standard |
| M08 Output | Sentences | Sentences | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Whisper labels for adaptation, cleaned test labels | Human transcripts | – | standard |
| M12 Evaluation | 20 unseen speakers, 1 to 45 min, mean WER | Unseen-speaker adaptation and test sets | – | standard |
| M13 Device and cost | 0.74M parameters per speaker; 8B decoder | Not reported | – | standard |

## Where the claims outrun the evidence

- The first public version (arXiv v1, 2024-09, Abstract and Baselines for comparisons) claimed this validation "for the first time" with no language qualifier, after Spanish [[7]](#ref-7), [[2]](#ref-2) and Chinese [[3]](#ref-3) results; v2 (2025-01) added "in English" and cited LIP-RTVE. Contribution 1 (Introduction), which joins this setting to vision- and language-level adaptation, holds as a conjunction (Appendix).
- The language-level gain is credited to "individual linguistic patterns" (Introduction), but adaptation transcripts are Whisper labels of the speaker's interviews and test transcripts are manually cleaned (VoxLRS-SA section), so the prompt can learn topic or label style; it adds 0.4 points over full fine-tuning (39.6% against 40.0%, Table 3)<!--calc-->; the authors concede the adapted model can follow "individual speaking styles rather than the actual spoken words" (Failure Cases).
- Implementation details apply "the LoRA configuration ... to the attention layers of the LLM" under language-level adaptation, while the Method, Fig. 1 (LLM frozen) and Table 3 credit a 0.04M input prompt; it likely sets the LLM-LoRA baseline, unlabelled.
- At 5 minutes S7 rises from 41.9% to 43.9% and S12 from 37.0% to 37.7% (Table 4); the 1-minute gain is 1.1 points, not 1.2; 0.74M is 0.4% of 181.3M, not "less than 0.1%"<!--calc-->.
- LoRA placement and rank were compared on speaker S1 (Table 5, v2 only), apparently on its test clips, since its 42.2% baseline matches S1's test WER in Table 4; the setting used is not the best there (rank 2 gives 38.4%, rank 8 38.6%). With no spread, the 1.0-point lead over LoRA alone (42.5%, Table 3) does not show that the method "surpasses previous methods"<!--calc-->.

## What the field needs next

- M03: a speaker-mismatched prompt (trained on speaker A, tested on B) and a prompt pooled over all 20 speakers.
- M03: the group's full prompt set [[4]](#ref-4) and decoder adapters [[2]](#ref-2) on VoxLRS-SA at equal minutes.
- M12: settings chosen on the validation split, paired per-speaker tests and repeated runs for every Table 3 row.

## Questions for the authors

- Did the language-level step train the input prompt, LoRA on the LLM, or both?
- What does the "overlap ratio" row of Table 2 measure?
- Were the Table 5 settings fixed before the Table 3 runs?

## Appendix: literature search

Population: lip-reading, VSR or AVSR decoders with camera input whose index text or title names the task, plus 22 decoders from an earlier recall check; versions merged by key and real title (mdpi-app13116521_sa and doi-10.3390-app13116521 counted once); non-decoders removed by a checked list and a recognizer-term filter; the target excluded. Dating against 2024-09 (arXiv v1, 2024-09-02): prior before 2024-03, [concurrent] 2024-03 to 2025-03, [later] after; months from arXiv ids, else year. Result: 475 prior, 61 [concurrent], 146 [later], 76 date unresolved.

**M03, visual-speech-speaker-adaptation** (topic table, appended). Inclusion rule: the population scanned for the speaker-adaptation designs its main text names, then every prior study that adapts a trained neural visual-speech recognizer to a target speaker with that speaker's data labelled by design (what is adapted, whether decoder or language-side parameters are adapted, test material); HMM-era MLLR, MAP and speaker-adaptive-training pipelines counted in the keyword tally only; acoustic-only adaptation excluded. Topic counts: slot-filled M03 1526 unique studies; keyword matches 76 unique studies. Keyword matches over the 475 prior decoders (main text, upper bounds): speaker adaptation named 58, speaker vectors or adaptors 24, learned padding or prompts 11, fine-tuning on a target speaker 6, LoRA or adapters 5, speaker- or user-specific language or vocabulary 5 (none adapts a language model to a speaker), decoder-side speaker adaptation 0. Design labels (confirmed, 9 prior neural speaker-adaptive lip readers): small per-speaker parameters on a frozen network 3, closed-set classifier head alone 1, open-vocabulary broadcast sentences 3, decoder adapted with the encoder 2, language model or open-vocabulary decoder alone 0, LLM decoder 0. Cited by the target and absent from the collection: He et al. 2024 (ICASSP, [concurrent], LoRA in the visual encoder), Almajai et al. 2016, Li et al. 2024. [Concurrent] in the collection: Zhang et al. 2025 (arXiv 2502.05758, target-speaker adaptation, Chinese). Whole-collection check for speaker-specific language models (8,995 documents, all signals): 31 hits in 20 unique studies, 14 prior hits read at the matching passage; speaker-specific language models only in acoustic recognition (2004), none in lip reading. Known-item recall: 4 of 4 cited speaker-adaptive lip readers in the collection found (1.0). Read for this topic: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5); earlier reads of the topic table: [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W., et al. “Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2025, 39(9), 9472-9480. doi:[10.1609/aaai.v39i9.33026](https://doi.org/10.1609/aaai.v39i9.33026). arXiv:[2409.00986](https://arxiv.org/abs/2409.00986). Target. [wiki: arxiv-2409.00986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00986/article.md)
2. <a id="ref-2"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Comparing Speaker Adaptation Methods for Visual Speech Recognition for Continuous Spanish.” *Applied Sciences*, 2023, 13(11), 6521. doi:[10.3390/app13116521](https://doi.org/10.3390/app13116521). Per-speaker fine-tuning and adapters in every encoder and decoder layer; LIP-RTVE, 20 speakers, about 15 minutes each. [wiki: mdpi-app13116521_sa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-app13116521_sa/article.md) [wiki: doi-10.3390-app13116521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app13116521/article.md)
3. <a id="ref-3"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). CAS-VSR-S68 Chinese broadcast sentences, one unseen host, CER at 1-5 minutes; LRW-ID and GRID. [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
4. <a id="ref-4"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2025, 47(2), 1042-1055. doi:[10.1109/TPAMI.2024.3484658](https://doi.org/10.1109/TPAMI.2024.3484658). arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Same group; addition, padding and concatenation prompts tuned on target-speaker adaptation data. [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
5. <a id="ref-5"></a>Su, Z., Fang, S., Rekimoto, J. “LipLearner: Customizable Silent Speech Interactions on Mobile Devices.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*, 2023. doi:[10.1145/3544548.3581465](https://doi.org/10.1145/3544548.3581465). arXiv:[2302.05907](https://arxiv.org/abs/2302.05907). Per-user few-shot command enrollment; only the linear classifier is updated. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices) [wiki: arxiv-2302.05907](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.05907/article.md)
6. <a id="ref-6"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision -- ECCV 2022, Lecture Notes in Computer Science*, 2022, 576-593. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Same group; learned padding of a frozen front end per speaker. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)
7. <a id="ref-7"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Speaker-Adapted End-to-End Visual Speech Recognition for Continuous Spanish.” *Proc. IberSPEECH 2022*, 2022, 41-45. doi:[10.21437/IberSPEECH.2022-9](https://doi.org/10.21437/IberSPEECH.2022-9). arXiv:[2311.12480](https://arxiv.org/abs/2311.12480). Whole-model fine-tuning per speaker on LIP-RTVE. [wiki: ib22-vsr-sat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ib22-vsr-sat/article.md) [wiki: arxiv-2311.12480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.12480/article.md)
8. <a id="ref-8"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *British Machine Vision Conference (BMVC 2021)*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). Personal closed vocabulary, one-shot, word level. [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
9. <a id="ref-9"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Domain-adversarial adaptation to unseen GRID speakers from untranscribed target data; development and evaluation speakers separate; paired t-tests. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
10. <a id="ref-10"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors as additional hidden-layer input in training and test; GRID speakers 1, 2, 20, 22 held out. [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
11. <a id="ref-11"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Speaker-independent audio-visual HMMs adapted to one subject with MLLR and MAP; separate training, adaptation and test sets. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
12. <a id="ref-12"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Speaker-dependent visual digit models built by per-speaker MLLR adaptation of the HMMs. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
13. <a id="ref-13"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC-based speaker adaptive training of the acoustic DNN in a dysarthric ASR and AVSR system. [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)
14. <a id="ref-14"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). Unsupervised session and speaker adaptation of an EMG recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)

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
- [`components/M03/visual-speech-speaker-adaptation.csv`](../../components/M03/visual-speech-speaker-adaptation.csv): M03 topic "visual-speech-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
