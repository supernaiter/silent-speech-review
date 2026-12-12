# Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading

Luo, S., Yang, S., Shan, S., Chen, X. · British Machine Vision Conference (BMVC 2023) · 2023 · [arXiv:2310.05058](https://arxiv.org/abs/2310.05058)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID, LRW-ID; new Mandarin news set | Read or broadcast speech |  | ● Standard (New set: one held-out host, no access location.) |
| M02 Teacher signal | Text labels plus speaker-identity triplet losses | Text labels |  | ● Standard (Speaker labels added in training (Sec. 3.2).) |
| M03 Train / calibrate | Speaker-predicted unit scaling; full fine-tuning per speaker | No adaptation design named | 284 of 384 | ▲ Ahead (First lip-reading use of speaker-driven unit scaling; audio f-LHUC prior.) |
| M04 Use-time act | Offline clips | Offline clips |  | ● Standard (Unchanged.) |
| M05 Sensing | Grayscale mouth crops | Mouth RoI |  | ● Standard (Unchanged.) |
| M06 Decoding | ResNet-18 + BiGRU (same group) | Published backbones |  | ● Standard (The group's earlier lip reader.) |
| M07 Runtime aids | CTC on GRID, decoding unstated | Closed vocabulary |  | ✕ Not reported (Beam or language model not stated.) |
| M08 Output | Words, sentences, Mandarin characters | Words or sentences |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW-ID speaker labels from earlier work | Recording-protocol labels |  | ● Standard (Labels from the padding paper.) |
| M12 Evaluation | One run per cell; one random draw | Speaker-independent test |  | ● Standard (One run per cell; gaps not shown beyond run spread.) |
| M13 Hardware & limits | Full model copy per speaker | Per-speaker parameters |  | ● Standard (Full model per speaker; cost not quantified.) |

</details>

## Verdict

When posted in October 2023 the paper [[1]](#ref-1) held the best LRW-ID result for 5-minute speaker adaptation, 90.45% against 89.99% for prompt tuning [[2]](#ref-2), and tied the best GRID result, 3.59% WER against 3.60% for full fine-tuning in that same paper, though 0.37 of the 0.46-point LRW-ID lead is already present without adaptation (87.91% against 87.54%) <!--calc-->; [concurrent] He et al. [[3]](#ref-3) now report 91.17% and 2.73% on the same speakers and minutes. Speaker adaptation (M03) is ahead as a first demonstration for lip reading: none of the 384 earlier lip-reading decoders scales visual hidden units with weights predicted from speaker features (Appendix), although audio recognition already had LHUC transforms driven by speaker-level spectral features [[4]](#ref-4). The gain is real but small, 0.40 to 0.69 points over the paper's own fine-tuned baseline on LRW-ID (Table 4), and it comes with a full model copy per speaker, while the prompt baseline it beats keeps the model frozen. The abstract's "consistently outperforms existing methods" fails on GRID without labelled adaptation data (Table 5), and the ablations rest on gaps of 0.08 to 0.18 points from one run each.

## Against the field, component by component

### M03 Training and adaptation: speaker-predicted hidden-unit scaling

**Usual approach:** Of 384 earlier lip-reading decoders, 284 name no speaker-adaptation design; 53 name normalisation and 23 MLLR or MAP [[5]](#ref-5), [[6]](#ref-6); 13 remove speaker information adversarially [[7]](#ref-7); one feeds visual i-vectors to the hidden layers [[8]](#ref-8); two learn per-speaker inputs for a frozen lip reader [[9]](#ref-9), [[2]](#ref-2) (Appendix), and the latter also trains a speaker-code network on a lip reader, codes learned per speaker (89.08% on LRW-ID at 5 minutes, its Table 9). LHUC appears in this population only on the acoustic side [[10]](#ref-10); the closest prior overall is audio: Geng et al. drive LHUC transforms with speaker-level spectral features [[4]](#ref-4), cited by the target (its ref. 13). The paper instead predicts enhancement weights (at least 1, first ResNet layer) and suppression weights (at most 1, 14th layer) from a speaker-verification branch over the same clip (Sec. 3.1), so unlike i-vectors [[8]](#ref-8) it needs no enrolment data; the new step is this transfer to visual layers with separate enhancement and suppression.

**State of the art:** [Concurrent] He et al. (2024) [[3]](#ref-3) reach 91.17% on LRW-ID and 2.73% WER on GRID at 5 minutes, from unadapted 88.48% and 9.73%, averaging five draws. The paper is 0.72 points behind on LRW-ID and 0.86 points behind on GRID today <!--calc-->.

Against the label-matched own baseline (same backbone, minutes and fine-tuning) the conditioning adds 0.66 points unadapted and 0.69, 0.40 and 0.49 points at 1, 3 and 5 minutes on LRW-ID <!--calc-->: the gain survives adaptation. The comparison with earlier methods is not matched in what is adapted. Prompt tuning [[2]](#ref-2) keeps the model frozen with 155.75K prompt values per LRW-ID speaker for its best (P+C) setting; its full fine-tuning row, 691.21M parameters for 20 speakers, scores 89.91% at 5 minutes (its Tables 4, 9), and against it the paper leads by 0.54 points on LRW-ID and 0.01 points on GRID (3.59% against 3.60%) <!--calc-->. With labels withheld, the paper borrows the padding paper's pseudo-label scheme and reaches 6.99% against 7.2% for that scheme [[9]](#ref-9) (Table 5); adaptation from untranscribed target data is older still, in lip reading [[7]](#ref-7) and EMG [[11]](#ref-11). Verdict ahead as the first lip-reading demonstration of speaker-driven unit scaling; by result it ties earlier full fine-tuning on GRID and leads by about half a point on LRW-ID, with no repeated runs.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID, LRW-ID; new Mandarin news set | Read or broadcast speech | – | standard |
| M02 Training-only supervision | Text labels plus speaker-identity triplet losses | Text labels | – | standard |
| M03 Training and adaptation | Speaker-predicted unit scaling; full fine-tuning per speaker | No adaptation design named (284) | [[3]](#ref-3) (2024): LRW-ID 91.17%, GRID 2.73% WER, 5 min | ahead |
| M04 Use-time action | Offline clips | Offline clips | – | standard |
| M05 Sensors | Grayscale mouth crops | Mouth RoI | – | standard |
| M06 Processing and decoding | ResNet-18 + BiGRU (same group) | Published backbones | – | standard |
| M07 Lexicon and LM | CTC on GRID, decoding unstated | Closed vocabulary | – | not reported |
| M08 Output | Words, sentences, Mandarin characters | Words or sentences | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRW-ID speaker labels from earlier work | Recording-protocol labels | – | standard |
| M12 Evaluation | One run per cell; one random draw | Speaker-independent test | – | standard |
| M13 Device and cost | Full model copy per speaker | Per-speaker parameters | – | standard |

## Where the claims outrun the evidence

- "Our approach consistently outperforms existing methods" (Abstract) and "superior performance, both with and without extra adaptation data" (Sec. 2): on GRID with no target-speaker data its 9.59% trails DVSR-Net at 7.8% and TVSR-Net at 9.1% in its own Table 5; with unlabelled test-speaker data it reaches 6.99%, below visual i-vectors at 7.3%, which need about 25 minutes of the new speaker's video [[8]](#ref-8).
- The supplement claims a win "across all speakers" (Supp. Sec. 2.3.1), yet its Table 1 has padding lower on speakers 1 and 2 (17.04% against 17.96%, 9.02% against 9.20%) and swaps the DVSR-Net and TVSR-Net values of Table 5.
- "Removing either loss results in consistent performance degradation" (Sec. 4.2.2) rests on drops of 0.16 and 0.17 points from 87.91% (Table 1), about 48 to 51 of the roughly 29,800 LRW-ID test clips (9.6 hours of 1.16-second clips per [later] [[12]](#ref-12) and [[9]](#ref-9)) <!--calc-->. Each loss alone adds only 0.01 to 0.02 points over neither (87.73%), so the effect appears only for the pair <!--calc-->. With one run each, while the padding paper averaged 5 folds [[9]](#ref-9), these gaps are not shown to exceed run-to-run variation.
- CAS-VSR-S68 holds out one host (Sec. 4.1), so its 0.83-point CER gain at 5 minutes is one speaker's result <!--calc-->; no access location is given for the "released" set.

## What the field needs next

- M03: speaker-predicted unit scaling with a parameter-efficient adaptation on one backbone, against He et al. at equal minutes [[3]](#ref-3).
- M12: repeated draws of adaptation clips and settings fixed on development speakers.
- M01: CAS-VSR-S68 released with more than one held-out speaker.

## Questions for the authors

- What WER does the baseline reach on GRID after 1, 3 and 5 minutes of fine-tuning?
- At test time, is the speaker feature computed per clip or pooled over a speaker's clips?
- On which data were the triplet margins and insertion layers chosen?
- Was GRID decoded with a beam or a language model?

## Appendix: literature search

Population (one): lip-reading, VSR or AVSR decoders with camera input whose classification text or title names the task, plus 22 decoders from an earlier recall check of source texts; versions merged by key and real title; non-decoders (perception, neuroimaging, education, speaker identification or verification, synthesis and talking heads, tracking, voice activity detection, corpora, enhancement, separation, toolboxes, surveys) removed by a checked list and a recognizer-term filter; target excluded. Dating against 2023-10 (arXiv v1 2023-10-08): prior before 2023-04, [concurrent] 2023-04 to 2024-04, [later] after; months from arXiv ids, else year. Result: 384 prior, 59 [concurrent], 244 [later], 57 date unresolved. Counts are mention counts in the source texts, related-work mentions included (upper bounds).

**M03, visual-speech-speaker-adaptation** (topic table, appended). Inclusion rule: the population classified by the speaker-adaptation design its text names: normalisation, MLLR or MAP, speaker adaptation named, fine-tuning on target-speaker data, speaker vectors or adaptors (i-vectors, speaker codes or embeddings, LHUC, user-dependent padding), hidden-unit scaling or feature modulation from a speaker representation, adversarial speaker removal, learned padding or input prompts, adapters or low-rank adaptation, adaptation from unlabelled target data. Counts: slot-filled M03 1526 unique studies; pattern match 76 unique studies. Prior (384): no design named 284, normalisation 53, speaker adaptation named 47, MLLR or MAP 23, adversarial 13, speaker vectors or adaptors 12, hidden-unit scaling or modulation 5, learned padding or prompt 3, unlabelled target adaptation 3, fine-tuning on target speaker 2, adapters or low-rank adaptation 1. The 14 studies matching speaker vectors, adaptors or modulation, each read at the matching passage: 1 visual-only lip reader with additive i-vectors [[8]](#ref-8); 2 per-speaker inputs on a frozen lip reader [[9]](#ref-9), [[2]](#ref-2); 4 acoustic or joint audio-visual adaptation, LHUC among them [[10]](#ref-10); 1 speaker-verification probe; 4 speaker embeddings used for other purposes; 2 false matches. None scales visual hidden units from the clip's speaker features; outside the population, feature-driven LHUC in audio recognition [[4]](#ref-4) is the closest prior. [Concurrent] (59): speaker vectors or adaptors 8, modulation 3 (enhancement, target speech extraction, lip-to-speech synthesis), learned padding or prompt 6, adapters or low-rank adaptation 3. [Later] (244): adapters or low-rank adaptation 47, speaker vectors or adaptors 28, learned padding or prompt 20, modulation 17. Usual design: none named (284 of 384); most named design normalisation, 53 of 384 (pattern match). Read priors: [[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2), [[10]](#ref-10), [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6); state of the art [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Target. [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
2. <a id="ref-2"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2025, 47(2), 1042-1055. doi:[10.1109/TPAMI.2024.3484658](https://doi.org/10.1109/TPAMI.2024.3484658). arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Prompt tuning of a frozen lip reader; arXiv v1 2023-02-16 (Tables 4-9 as in the journal version); full fine-tuning baselines on the same GRID and LRW-ID splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/prompt-tuning-of-deep-neural-networks-for-speaker-adaptive-visual-speech-recognition) [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
3. <a id="ref-3"></a>He, Y., Yang, L., Wang, H., Zhu, Y., Wang, S. “Speaker-Adaptive Lipreading Via Spatio-Temporal Information Learning.” *Proc. IEEE ICASSP 2024*, 2024, 10411-10415. doi:[10.1109/ICASSP48485.2024.10447378](https://doi.org/10.1109/ICASSP48485.2024.10447378). Convolutional LoRA, temporal weighting and an adapter on a frozen lip reader; same GRID and LRW-ID speakers and minutes; five random draws of adaptation data. [concurrent]
4. <a id="ref-4"></a>Geng, M., Xie, X., Su, R., Yu, J., Ye, Z., Liu, X., et al. “On-the-fly Feature Based Speaker Adaptation for Dysarthric and Elderly Speech Recognition.” *arXiv preprint*, 2022. arXiv:[2203.14593](https://arxiv.org/abs/2203.14593). Audio ASR; LHUC transforms driven by speaker-level spectral features (f-LHUC); cited by the target as ref. 13.
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Automatic speechreading of impaired speech.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Speaker-independent audio-visual HMMs adapted to one subject with MLLR and MAP; separate training, adaptation and test sets. [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md) [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
6. <a id="ref-6"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Speaker-dependent visual digit models built by per-speaker MLLR adaptation of the HMMs. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
7. <a id="ref-7"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Domain-adversarial adaptation to unseen GRID speakers from untranscribed target data; development and evaluation speakers separate; paired t-tests. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
8. <a id="ref-8"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Visual i-vectors as additional hidden-layer input in training and test; GRID speakers 1, 2, 20, 22 held out. [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
9. <a id="ref-9"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision -- ECCV 2022, Lecture Notes in Computer Science*, 2022, 576-593. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Kim, Kim and Ro (KAIST); arXiv 2022-08-09, 14 months before the target; per-speaker learned padding in a frozen lip reader; LRW-ID speaker labels; 5 folds of adaptation samples. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)
10. <a id="ref-10"></a>Liu, S., Geng, M., Hu, S., Xie, X., Cui, M., Yu, J., et al. “Recent Progress in the CUHK Dysarthric Speech Recognition System.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 2267-2281. doi:[10.1109/TASLP.2021.3091805](https://doi.org/10.1109/TASLP.2021.3091805). arXiv:[2201.05845](https://arxiv.org/abs/2201.05845). LHUC-based speaker adaptive training of the acoustic DNN in a dysarthric ASR and AVSR system. [wiki: arxiv-2201.05845](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.05845/article.md)
11. <a id="ref-11"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). Unsupervised MLLR session adaptation of an EMG recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
12. <a id="ref-12"></a>Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W., et al. “Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language.” *Proc. AAAI Conference on Artificial Intelligence (AAAI 2025)*, 2025. arXiv:[2409.00986](https://arxiv.org/abs/2409.00986). Lists the LRW-ID adaptation and test sets at 9.6 hours each for 20 speakers. [later] [wiki: arxiv-2409.00986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00986/article.md)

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

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition](../av-cpl-continuous-pseudo-labeling-for-audio-visual-speech-recognition/) (2023). Well below the best LRS3 lip-reading result of its time (45.3% vs 23.1% WER); new in relabelling unlabelled video during training, but with no shown accuracy gain over offline labelling.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation](../av-transpeech-audio-visual-robust-speech-to-speech-translation/) (2023). First direct speech-to-speech translation from lip and audio-visual input (45.2 / 33.6 BLEU), since passed by AV2AV (50.9 / 41.4); low-resource gains rest on extra audio data and pre-training.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
