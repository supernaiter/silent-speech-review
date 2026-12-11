# Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish

Eder del Blanco, David Gimeno-Gómez, Ibon Saratxaga, Eva Navas, Inma Hernáez. Proc. Odyssey 2026, 2026. [doi:10.21437/Odyssey.2026-19](https://doi.org/10.21437/Odyssey.2026-19)

## Verdict

No earlier result shares this paper's measure: it sets the first Whisper character error rate (CER) for silent-speech synthesis on the Spanish ReSSInt sentences, 27.1% from lip video with a pretrained encoder and 61.0% from sEMG [[1]](#ref-1), where the group's earlier sEMG system reported 37.2 to 40.9% CER on three of these speakers with another recognizer and test set [[2]](#ref-2), and today the only other result on these sentences is in word error rate [[3]](#ref-3)<!--calc-->. The one changed component, training (M03), is ahead by design: none of 14 earlier decoders that weight their loss by class or difficulty weights a synthesis loss frame by frame by its phone, or recomputes class weights from the running per-class error (Appendix). The evidence that it helps is weak: the four pooled gains are 1.7 to 3.6 CER points, each below twice the combined standard errors of Table 2, from one training run per row, and 6 of 24 speaker-condition cells get worse<!--calc-->. The claim that the benefit shrinks with pretraining fails in relative terms: the gain is 5.9% of the baseline both from scratch and with the encoder pretrained<!--calc-->.

## Against the field, component by component

### M03 Training: phone-wise adaptive loss weights

**Usual approach:** Of 14 earlier speech decoders that weight their loss by class or difficulty, 6 use fixed class weights [[4]](#ref-4) and 6 focal loss or hard-example mining [[5]](#ref-5), all in classifiers; 2 produce speech, with one fixed feature-weight vector per phone in articulatory-to-acoustic lookup [[6]](#ref-6) or by discarding synthetic samples above a phoneme-error threshold [[7]](#ref-7) (Appendix). The paper weights each frame's reconstruction and phone loss by its phone, recomputed every epoch from that phone's mean unweighted loss (Sec. 4.3), on top of the fixed-weight phone loss of [[8]](#ref-8).

**State of the art:** this paper (2026), 27.1% CER from lip video and 61.0% from sEMG (Table 2); the [concurrent] same-corpus study reports 54.5% WER lip-only and 40.5% fused [[3]](#ref-3); silent sEMG-to-speech on the one-speaker English Gaddy corpus reaches 12.88% CER over 10 seeds [concurrent] [[9]](#ref-9), a gap of corpus and language as much as method<!--calc-->.

Felps et al. weight input articulators per phone, fixed after one fit, cutting cepstral error by 6% [[6]](#ref-6); here the weights act on the output loss and move during training, and CoM2S drops hard samples rather than up-weighting them [[7]](#ref-7). [concurrent] work weights well-aligned sEMG samples up [[9]](#ref-9) or adapts MEG phoneme cross-entropy weights [[10]](#ref-10). The authors relate the design to focal loss (Sec. 4.3) but test it against neither focal loss nor fixed inverse-frequency phone weights, the two defaults above. Verdict: ahead by design; the size of the benefit is unresolved.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paired audible and silent Spanish sentences, six laryngeal speakers | Recorded articulation with paired audio | – | standard |
| M02 Training-only supervision | DTW-transferred mel targets and frame-level phone labels | Paired-audio targets with auxiliary phone loss | – | standard |
| M03 Training and adaptation | Per-phone loss weights recomputed each epoch from running per-phone error | Fixed class weights or focal loss in classifiers; of 14 prior (12) | 27.1% CER, lip video, pretrained encoder [[1]](#ref-1) (2026) | ahead |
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
- Per speaker, 6 of 24 cells get worse, up to 4.8 points for sEMG speaker 006, 83.7% to 88.5% (Table 2)<!--calc-->.
- The text gives a 3.2-point gain from scratch (Sec. 6); the pooled averages of Table 2 give 3.6 (60.8% to 57.2%)<!--calc-->.
- "The impact of the proposed technique diminishes as stronger pretraining is incorporated" (Sec. 6). The baselines start at 60.8%, 58.1% and 28.8%, so the relative gains are 5.9%, 4.0% and 5.9%<!--calc-->; the smaller absolute gain follows the lower starting error, and the low-resource recommendation (Sec. 6) has no data ablation.
- The speaker-dependence claim (Sec. 7) rests on a phone-level analysis of two speakers with lip models trained from scratch (Fig. 2).
- The sEMG baselines for speakers 001, 002 and 005 (48.0%, 56.9%, 72.3% CER) train 30 epochs (Sec. 5.2), against up to 150 in the group's 2024 system [[2]](#ref-2); a weaker baseline leaves more room for any added loss term<!--calc-->.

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

- M03, phone-class-loss-weighting. Inclusion rule: speech decoders or synthesizers whose input is a non-acoustic or articulatory signal (sEMG, lip or face video including audio-visual systems, ultrasound, articulography, EEG, MEG, ECoG or intracortical recordings) and whose training objective or matching cost is weighted per output class or per example by frequency or difficulty. Weights that only balance loss terms, stream fusion weights, ultrasound or MRI segmentation, acoustic-input systems, non-speech tasks, reviews and future-work mentions are excluded. Counts: slot-filled 1,526 unique studies; keyword matches 22 unique studies in the structured records plus 66 records matched in the main text only (focal, class-weighted, class-balanced, weighted cross-entropy, phone-wise or phone-dependent weights, loss re-weighting, inverse frequency, hard-example mining); every one of the 91 candidates, including the target's cited decoders, received a decision. Population: 14 prior unique studies; static class weights 6, difficulty-based weighting 6 (all classifiers), phone-dependent input-feature weights in articulatory-to-acoustic synthesis 1, phone-error-based sample selection in sEMG-to-speech 1 (from the target's reference list; not matched by the keywords); synthesis loss weighted per phone 0 of 14; weights recomputed from running per-class error 0 of 14. [concurrent]: 8 studies, including [[10]](#ref-10) and [[9]](#ref-9). A second search for weighted L1, L2 or reconstruction losses, phone-level weights and self-paced learning found only audio-input systems. Known-item recall 1.0 (4 known items). Read in full: [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8); outside the collection [[2]](#ref-2).
- Same-group priors: [[2]](#ref-2) (sEMG-to-speech on ReSSInt, fixed-weight phone loss); [concurrent] [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [adaptive-phone-wise-weighted-loss-for-silent-speech-restoration-in-continuous-spanish.bib](adaptive-phone-wise-weighted-loss-for-silent-speech-restoration-in-continuous-spanish.bib).

1. <a id="ref-1"></a>del Blanco, E., Gimeno-Gómez, D., Saratxaga, I., Navas, E., Hernáez, I. “Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish.” *Proc. Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 129-135. doi:[10.21437/Odyssey.2026-19](https://doi.org/10.21437/Odyssey.2026-19). [wiki: doi-10.21437-odyssey.2026-19](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-odyssey.2026-19/article.md) [wiki: isca-blanco26-phonewise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-blanco26-phonewise/article.md)
2. <a id="ref-2"></a>del Blanco, E., Salomons, I., García, V., Navas, E., Hernáez, I. “Comparative Analysis of Mono-Speaker and Multi-Speaker Models for EMG-to-Speech Conversion.” *Proc. IberSPEECH 2024*, 2024, 81-85. doi:[10.21437/IberSPEECH.2024-17](https://doi.org/10.21437/IberSPEECH.2024-17).
3. <a id="ref-3"></a>del Blanco, E., Gimeno-Gómez, D., Navas, E., Martínez-Hinarejos, C., Hernáez, I. “Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2606.09667](https://doi.org/10.48550/arXiv.2606.09667). arXiv:[2606.09667](https://arxiv.org/abs/2606.09667). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading) [wiki: arxiv-2606-09667-xmask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-09667-xmask/article.md) [wiki: arxiv-2606.09667](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.09667/article.md)
4. <a id="ref-4"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md)
5. <a id="ref-5"></a>Ren, S., Du, Y., Lv, J., Han, G., He, S. “Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021, 13320-13328. doi:[10.1109/CVPR46437.2021.01312](https://doi.org/10.1109/CVPR46437.2021.01312). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading) [wiki: cvf-ren21-master-kd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ren21-master-kd/article.md) [wiki: cvpr21-ren](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr21-ren/article.md)
6. <a id="ref-6"></a>Felps, D., Geng, C., Berger, M., Richmond, K., Gutierrez-Osuna, R. “Relying on critical articulators to estimate vocal tract spectra in an articulatory-acoustic database.” *Proc. Interspeech 2010*, 2010, 1990-1993. doi:[10.21437/Interspeech.2010-564](https://doi.org/10.21437/Interspeech.2010-564). [wiki: isca-felps10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-felps10_interspeech/article.md)
7. <a id="ref-7"></a>Chen, X., Gao, X., Quoy, M., Pitti, A., Chen, N. F. “Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling.” *arXiv preprint*, 2025. arXiv:[2506.11862](https://arxiv.org/abs/2506.11862). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling) [wiki: arxiv-2506.11862](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.11862/article.md)
8. <a id="ref-8"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. 59th Annual Meeting of the Association for Computational Linguistics (ACL), Short Papers*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
9. <a id="ref-9"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026, 5419-5423. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). [concurrent] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
10. <a id="ref-10"></a>Liang, J., Zhang, Z., Li, S., Zheng, L. “MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification.” *arXiv preprint*, 2026. arXiv:[2603.02254](https://arxiv.org/abs/2603.02254). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mebm-phoneme-multi-scale-enhanced-brainmagic-for-end-to-end-meg-phoneme-classification) [wiki: arxiv-2603.02254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02254/article.md)
