# Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish

Eder del Blanco, David Gimeno-Gómez, Ibon Saratxaga, Eva Navas, Inma Hernáez. Proc. Odyssey 2026, 2026. [doi:10.21437/Odyssey.2026-19](https://doi.org/10.21437/Odyssey.2026-19)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Paired audible and silent Spanish sentences, six laryngeal speakers | Recorded articulation with paired audio |  | ● Standard (ReSSInt corpus; 70 training sentences per speaker.) |
| M02 Teacher signal | DTW-transferred mel targets and frame-level phone labels | Paired-audio targets with auxiliary phone loss |  | ● Standard (Lineage of [@gaddy2021improved].) |
| M03 Train / calibrate | Per-phone loss weights recomputed each epoch from running per-phone error | Fixed class weights or focal loss in classifiers (of 10 prior) | 8 of 10 | ▲ Ahead (No earlier synthesis loss weighted per phone (Appendix); gains within unpaired error bars.) |
| M04 Use-time act | Silent articulation | Silent or overt articulation |  | ● Standard (Test on silent utterances only.) |
| M05 Sensing | Eight bipolar sEMG channels or mouth video at 30 fps | Sensor per study |  | ● Standard (Two single-signal models; no fusion.) |
| M06 Decoding | ResNet front end, 12-layer E-Branchformer, mel and phone heads | Encoder with regression head |  | ● Standard (Shared core for both signals.) |
| M07 Runtime aids | None in synthesis | Lexicon or language model in recognition |  | – Not applicable (Whisper only scores outputs.) |
| M08 Output | 80-band mel spectrogram, frozen HiFTNet | Spectrogram plus neural vocoder |  | ● Standard (Audio output.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No live use.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No live use.) |
| M11 Eval reference | Reference text and same-session audible audio; forced-aligned phones | Corpus references |  | ● Standard (Montreal Forced Aligner labels.) |
| M12 Evaluation | Whisper Large-V3 CER, bootstrap errors, one run per row | ASR-scored intelligibility |  | ● Standard (Gains below twice the combined standard errors; no seeds or paired test.) |
| M13 Hardware & limits | Laboratory amplifier and RealSense camera | Laboratory equipment |  | ● Standard (No wearable or latency data.) |

</details>

## Verdict

No earlier result shares this paper's measure: it sets the first Whisper character error rate (CER) for silent-speech synthesis on the Spanish ReSSInt sentences, 27.1% from lip video with a pretrained encoder and 61.0% from sEMG [[1]](#ref-1); on three of these speakers its sEMG figures (46.9 to 65.8%) are higher than the 37.2 to 40.9% of the group's earlier system, which used another recognizer and test set [[2]](#ref-2), and today the only other result on these sentences is in word error rate [[3]](#ref-3)<!--calc-->. The one changed component, training (M03), is ahead by design: none of 10 earlier production decoders that weight their loss by class or difficulty weights a synthesis loss frame by frame by its phone, or recomputes class weights from the running per-class error (Appendix). The evidence that it helps is weak: the four pooled gains are 1.7 to 3.6 CER points, each below twice the combined standard errors of Table 2 (an unpaired comparison; the paper gives no paired test), from one training run per row, and 6 of 24 speaker-condition cells get worse<!--calc-->. The claim that the benefit shrinks with pretraining fails in relative terms: the relative gain is 5.9% from scratch (5.3% with the 3.2 points stated in Sec. 6) and 5.9% with the encoder pretrained<!--calc-->.

## Against the field, component by component

### M03 Training: phone-wise adaptive loss weights

**Usual approach:** silent-speech synthesizers weight every frame equally, with a fixed-weight phone loss in the lineage of [[4]](#ref-4) and [[2]](#ref-2). Among 10 earlier production decoders that do weight their loss by class or difficulty, 3 use fixed class weights [[5]](#ref-5) and 5 focal loss or hard-example mining [[6]](#ref-6), all in classifiers; 2 produce speech, with one fixed feature-weight vector per phone in articulatory-to-acoustic lookup [[7]](#ref-7) or by discarding synthetic samples above a phoneme-error threshold [[8]](#ref-8) (Appendix). The paper weights each frame's reconstruction and phone loss by its phone, recomputed every epoch from that phone's mean unweighted loss (Sec. 4.3).

**State of the art:** this paper (2026) holds the only CER on this test (Appendix), 27.1% from lip video (Table 2); the [concurrent] same-corpus study (2026) reports 40.5% WER fused [[3]](#ref-3), and English one-speaker silent sEMG-to-speech (2026) reaches 12.88% CER over 10 seeds [concurrent] [[9]](#ref-9), a gap likely of corpus and language as much as method.

Felps et al. weight input articulators per phone, fixed after one fit, cutting cepstral error by 6% [[7]](#ref-7); here the weights act on the output loss and move during training, and CoM2S drops hard samples rather than up-weighting them [[8]](#ref-8). [concurrent] silent sEMG-to-speech weights well-aligned samples up [[9]](#ref-9). The authors relate the design to focal loss (Sec. 4.3) but test it against neither focal loss nor fixed inverse-frequency phone weights, the two defaults above. Verdict: ahead by design; the size of the benefit is unresolved.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paired audible and silent Spanish sentences, six laryngeal speakers | Recorded articulation with paired audio | – | standard |
| M02 Training-only supervision | DTW-transferred mel targets and frame-level phone labels | Paired-audio targets with auxiliary phone loss | – | standard |
| M03 Training and adaptation | Per-phone loss weights recomputed each epoch from running per-phone error | Fixed class weights or focal loss in classifiers (of 10 prior) (8) | – | ahead |
| M04 Use-time action | Silent articulation | Silent or overt articulation | – | standard |
| M05 Sensors | Eight bipolar sEMG channels or mouth video at 30 fps | Sensor per study | – | standard |
| M06 Processing and decoding | ResNet front end, 12-layer E-Branchformer, mel and phone heads | Encoder with regression head | – | standard |
| M07 Lexicon and LM | None in synthesis | Lexicon or language model in recognition | – | not applicable |
| M08 Output | 80-band mel spectrogram, frozen HiFTNet | Spectrogram plus neural vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Reference text and same-session audible audio; forced-aligned phones | Corpus references | – | standard |
| M12 Evaluation | Whisper Large-V3 CER, bootstrap errors, one run per row | ASR-scored intelligibility | – | standard |
| M13 Device and cost | Laboratory amplifier and RealSense camera | Laboratory equipment | – | standard |

## Where the claims outrun the evidence

- "Consistently improves the intelligibility of the synthesized speech in most scenarios" (Sec. 1): pooled gains of 2.7 CER points for sEMG and 3.6, 2.3 and 1.7 for lip video (Table 2) are each below twice the combined bootstrap standard error<!--calc-->, with no significance test and one training run per row (Sec. 5.2); the bootstrap covers test sentences only, while seed spread alone reaches 0.76 CER points in English sEMG-to-speech [concurrent] [[9]](#ref-9). The authors call the gains modest (Sec. 1).
- Per speaker, 6 of 24 cells get worse, by up to 6.1 points (lip video from scratch, speaker 006, 62.1% to 68.2%; sEMG speaker 006 worsens by 4.8; Table 2)<!--calc-->.
- The text gives a 3.2-point gain from scratch (Sec. 6); Table 2's Average gives 3.6 (60.8% to 57.2%) and the per-speaker mean 2.7, and the Average weights the three-session speakers 001, 002 and 005 more heavily<!--calc-->.
- "The impact of the proposed technique diminishes as stronger pretraining is incorporated" (Sec. 6). The baselines start at 60.8%, 58.1% and 28.8%, so the relative gains are 5.9%, 4.0% and 5.9%<!--calc-->; the smaller absolute gain follows the lower starting error. The low-resource recommendation has no data ablation.
- The speaker-dependence claim (Sec. 7) rests on a phone-level analysis of two speakers with lip models trained from scratch (Fig. 2).
- The sEMG baselines for speakers 001, 002 and 005 (48.0%, 56.9%, 72.3% CER) train 30 epochs (Sec. 5.2), against up to 150 in the group's 2024 system [[2]](#ref-2); the shorter training may leave a weaker baseline, though the recognizer also differs.

## What the field needs next

- M03: adaptive phone weights against focal loss and fixed inverse-frequency phone weights in the same model, over several seeds, with paired tests.
- M03: a per-speaker training-data ablation to test the low-resource claim directly, and multi-speaker training, which the authors list as open (Sec. 6).
- M12: seed spread and paired bootstrap differences per speaker, and a listener test beside Whisper CER.

## Questions for the authors

- How many training runs stand behind each row of Table 2, and is the bootstrap paired across systems?
- Is the Average column pooled over utterances, and which values give the 3.2-point gain (Sec. 6)?
- Which Whisper language setting and text normalization precede CER?
- Do the phone weights converge, and how far apart do they end?

## Appendix: literature search

Target first public 2026-06 (Odyssey 2026 proceedings; no preprint); prior means first public before 2025-12, [concurrent] 2025-12 to 2026-12. One population, versions and protocol reports of one study merged by title.

- M03, phone-class-loss-weighting. Inclusion rule: speech decoders or synthesizers whose input is a non-acoustic or articulatory signal (sEMG, lip or face video including audio-visual systems, ultrasound, articulography, EEG, MEG, ECoG or intracortical recordings) and whose training objective or matching cost is weighted per output class or per example by frequency or difficulty. Weights that only balance loss terms, stream fusion weights, ultrasound or MRI segmentation, acoustic-input systems, non-speech tasks, reviews and future-work mentions are excluded. Perceived-speech decoders (listening or viewing) and active speaker detection are excluded, since the target is a production study. Counts: slot-filled 1,526 unique studies; 91 candidate records, all decided: 23 records (22 unique studies, the two target records counted once) by keyword matches in the structured records, 66 records by keyword matches in the main text only (focal, class-weighted, class-balanced, weighted cross-entropy, phone-wise or phone-dependent weights, loss re-weighting, inverse frequency, hard-example mining), 1 from the target's reference list and 1 from a concurrent paper read for run spread. Population: 10 prior unique studies; static class weights 3, difficulty-based weighting 5 (all classifiers), phone-dependent input-feature weights in articulatory-to-acoustic synthesis 1, phone-error-based sample selection in sEMG-to-speech 1 (from the target's reference list; not matched by the keywords); synthesis loss weighted per phone 0 of 10; weights recomputed from running per-class error 0 of 10. [concurrent]: 4 studies, including [[9]](#ref-9). A second search for weighted L1, L2 or reconstruction losses, phone-level weights and self-paced learning found only audio-input systems. Known-item recall 1.0 (4 known items). Read in full: [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[4]](#ref-4); outside the collection [[2]](#ref-2).
- Same-group priors: [[2]](#ref-2) (sEMG-to-speech on ReSSInt, fixed-weight phone loss); [concurrent] [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>del Blanco, E., Gimeno-Gómez, D., Saratxaga, I., Navas, E., Hernáez, I. “Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish.” *Proc. Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 129-135. doi:[10.21437/Odyssey.2026-19](https://doi.org/10.21437/Odyssey.2026-19). [wiki: doi-10.21437-odyssey.2026-19](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-odyssey.2026-19/article.md) [wiki: isca-blanco26-phonewise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-blanco26-phonewise/article.md)
2. <a id="ref-2"></a>del Blanco, E., Salomons, I., García, V., Navas, E., Hernáez, I. “Comparative Analysis of Mono-Speaker and Multi-Speaker Models for EMG-to-Speech Conversion.” *Proc. IberSPEECH 2024*, 2024, 81-85. doi:[10.21437/IberSPEECH.2024-17](https://doi.org/10.21437/IberSPEECH.2024-17).
3. <a id="ref-3"></a>del Blanco, E., Gimeno-Gómez, D., Navas, E., Martínez-Hinarejos, C., Hernáez, I. “Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2606.09667](https://doi.org/10.48550/arXiv.2606.09667). arXiv:[2606.09667](https://arxiv.org/abs/2606.09667). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading) [wiki: arxiv-2606-09667-xmask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-09667-xmask/article.md) [wiki: arxiv-2606.09667](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.09667/article.md)
4. <a id="ref-4"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. 59th Annual Meeting of the Association for Computational Linguistics (ACL), Short Papers*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
5. <a id="ref-5"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md)
6. <a id="ref-6"></a>Ren, S., Du, Y., Lv, J., Han, G., He, S. “Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021, 13320-13328. doi:[10.1109/CVPR46437.2021.01312](https://doi.org/10.1109/CVPR46437.2021.01312). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading) [wiki: cvf-ren21-master-kd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ren21-master-kd/article.md) [wiki: cvpr21-ren](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr21-ren/article.md)
7. <a id="ref-7"></a>Felps, D., Geng, C., Berger, M., Richmond, K., Gutierrez-Osuna, R. “Relying on critical articulators to estimate vocal tract spectra in an articulatory-acoustic database.” *Proc. Interspeech 2010*, 2010, 1990-1993. doi:[10.21437/Interspeech.2010-564](https://doi.org/10.21437/Interspeech.2010-564). [wiki: isca-felps10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-felps10_interspeech/article.md)
8. <a id="ref-8"></a>Chen, X., Gao, X., Quoy, M., Pitti, A., Chen, N. F. “Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling.” *arXiv preprint*, 2025. arXiv:[2506.11862](https://arxiv.org/abs/2506.11862). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling) [wiki: arxiv-2506.11862](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.11862/article.md)
9. <a id="ref-9"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026, 5419-5423. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). [concurrent] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)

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
- [`components/M03/phone-class-loss-weighting.csv`](../../components/M03/phone-class-loss-weighting.csv): M03 topic "phone-class-loss-weighting", every candidate paper with its decision (1526 slot-filled, 22 pattern match, usual design in 12, 5 read in full)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse and a live 21-day test depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 studies (output, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/) (2026). Best result on its own new 24-word silent-speech EEG set (42%, 10 subjects), but its ablation shows the brain-region experts help only with distillation; the dataset is unreleased.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.
- [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/) (2026). Speech synthesis from fused sEMG and lip video is without precedent (sensing, ahead); span masking adds a non-significant clean gain; seen speakers only (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
