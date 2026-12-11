# Subject-Invariant Cross-Modal Decoding of Perceived Speech from Brain Recordings

Zhang, A., Chen, J. · arXiv preprint · 2026 · [arXiv:2609.30832](https://arxiv.org/abs/2609.30832)

## Verdict

On perceived-speech segment retrieval with a 128-segment test set (§3.2) in the 12-listener Chinese fMRI and MEG dataset, SICMD's 82.7% Top-10 accuracy [[1]](#ref-1) was the best result when it appeared, 10.1 points above the 72.6% that the same group's fMMF published with 128 negatives [[2]](#ref-2), and no later result on this dataset exists; fMMF trains on one listener, SICMD on all twelve. It joins cross-listener pretraining with a CorrCA-initialised subject layer from CPSD [[3]](#ref-3) to the fMRI and MEG fusion of fMMF; the training component is ahead as a first demonstration, the sensor component standard. Contrary to §1, two-modality decoders had already been tested on held-out participants [[4]](#ref-4) and pooled across all twelve listeners of this dataset [[5]](#ref-5). The 10.1-point lead is not credited to the training recipe: SICMD trained a multi-listener model (§3.3.1) but reports no accuracy for it, and in CPSD plain pooling alone added 18 to 35 points of Top-10 [[3]](#ref-3). Table 1's chance row is internally inconsistent and the ± values and test pairing are undefined, so the 1.7-point rank-accuracy gain carries no weight.

## Against the field, component by component

### M03 Training: cross-listener pretraining and personal specialisation

**Usual approach:** of 61 earlier studies that test or transfer a speech decoder to a new participant (Appendix), 52 apply a pooled decoder zero-shot and 5 fine-tune with the new participant's labelled data, as SICMD does, for example after CCA alignment to a target patient [[6]](#ref-6) or with a linear transform or brief fine-tuning [[7]](#ref-7). SICMD initialises the target's subject layer from CorrCA components of the source layers (§2.2.2), taken from CPSD [[3]](#ref-3).

**State of the art:** the best earlier value on this dataset is fMMF's 72.6% Top-10 (2025), trained within listener [[2]](#ref-2); SICMD's 82.7% leads by 10.1 points with eleven extra listeners and remains the best today [[1]](#ref-1).

PESA and the CorrCA initialisation are not credited with the gain: §3.3.1 reports 5,595.5 training steps for a multi-subject stage but no accuracy for that model. In the same group's CPSD, pooling all subjects raised Brainmagic's Top-10 from 17.4% to 52.7%, 20.8% to 39.1% and 17.7% to 39.2% on three datasets, and pooled CPSD beat its leave-one-out version [[3]](#ref-3); a 10.1-point lead over a one-listener model is smaller than any of those pooling gains<!--calc-->. Table 1 does not separate the two changes either: its rows differ in encoder as well as training regime, and CPSD's own encoder follows Brainmagic [[3]](#ref-3). Verdict: ahead as a first demonstration: none of 9 earlier two-modality speech decoders adapts to a held-out participant with that participant's data (Appendix), and SICMD does so at the best level on its benchmark; the fine-tuning design itself has 5 earlier precedents.

### M05 Sensors: two brain-recording modalities in one decoder

**Usual approach:** 9 earlier speech decoders combine two brain-recording modalities (Appendix): 5 train and test within each participant, 3 pool all participants with every test participant in training [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5), 1 scores held-out participants zero-shot [[4]](#ref-4). SICMD keeps fMMF's modality pair and fusion rule (§2.3).

**State of the art:** fMMF's 72.6% Top-10 (2025) [[2]](#ref-2) was the best earlier two-modality result on this task; SICMD's 82.7% is the best today.

UniDecoder already fused fMRI and MEG of these twelve listeners by weighted averaging in one multi-subject text decoder, with no listener held out [[5]](#ref-5). Qin et al. fused non-simultaneous EEG and fMRI and tested leave-one-participant-out; their Table 6 gives the fused model 47.2% against 47.3% for the best baseline on social words, although their text claims a 4.6-point lead [[4]](#ref-4). A 2018 hybrid EEG and fNIRS thesis proposed fine-tuning "a general model based on data from all participants" with "a small dataset from each new participant" [[8]](#ref-8), the recipe SICMD implements. Verdict: standard; the pair and the fusion are fMMF's [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to continuous Chinese speech | Passive listening | – | standard |
| M02 Training-only supervision | wav2vec2 targets, CLIP loss | Self-supervised speech targets | – | standard |
| M03 Training and adaptation | Pretraining on eleven listeners, CorrCA-initialised subject layer, fine-tuning on the held-out listener | Zero-shot on an unseen participant (52) | 72.6% Top-10, fMMF 2025, one listener [[2]](#ref-2); 82.7% today | ahead |
| M04 Use-time action | Perceived speech | Perceived speech | – | standard |
| M05 Sensors | 306-channel MEG and fMRI, asynchronous fusion, PESA | Fusion within each participant (5) | 72.6% Top-10, fMMF 2025 [[2]](#ref-2) | standard |
| M06 Processing and decoding | ConvConcatNet MEG encoder, MLP fMRI encoder | Convolutional MEG encoder | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Rank of the true segment among candidates | Segment retrieval | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Speech segments of the public dataset | Stimulus segments | – | standard |
| M12 Evaluation | Trial-index split 70/10/20, leave-one-listener-out | Retrieval accuracy on held-out segments | – | standard |
| M13 Device and cost | One RTX 3090; scanner and MEG per listener | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- §1 says earlier work addressed spatiotemporal richness and cross-subject generalisation only separately; neither Qin et al. [[4]](#ref-4) nor UniDecoder [[5]](#ref-5) is cited.
- All listeners heard the same 60 trials (§3.1), and SICMD does not state that source pretraining excludes the target's test trials (§2.2, §3.2). The group's CPSD applies the same trial split to source and target subjects [[3]](#ref-3), so this is a reporting gap rather than a likely bias.
- The random row gives Top-10 7.8%, matching 10 of 128 candidates, but Top-1 0.1% where 128 candidates give 0.8%<!--calc-->; Rankacc is never defined (§3.2).
- The "10.6%, 10.1%, and 1.7%" gains are percentage points over fMMF (Table 1), and the t-test pairing unit is not given; with Rankacc spreads of ± 5.0 to ± 5.9 the 1.7-point gain rests on it.
- The authors defer an EEG and fNIRS version to future work (§4).

## What the field needs next

- M03: the multi-listener fMRI and MEG model of §3.3.1 scored on the same test trials, beside SICMD.
- M03: Top-10 against minutes of target data, down to zero, to compare with the zero-shot design [[4]](#ref-4).

## Questions for the authors

- Does source pretraining use the same trial split as the target, as in CPSD?
- Why is Top-1 chance 0.1% with 128 test segments?
- What do the ± values denote, and what is the t-test pairing unit?
- How much target data enters personal specialisation, and which data select early stopping?

## Appendix: literature search

M03, held-out-participant-adaptation-for-brain-speech-decoding. Inclusion rule: speech or language decoders from brain recordings (ECoG, sEEG, intracortical, EEG, MEG, fMRI, fNIRS) scored on a participant whose labelled data did not train the shared decoder, or that transfer a decoder to a new participant, first public before 2026-03; perceived, produced, imagined and read language all count; encoding-only studies count only when they also identify stimulus segments in the held-out participant; models whose participant-specific layers are trained on every test participant, reviews, theses whose experiments appear in a journal version and dataset papers are excluded; versions of one study count once. Candidates: keyword matches in the study records for held-out, cross-subject, subject-independent and alignment terms (339 unique studies), main-text keyword matches for alignment terms (33 further records) and two studies found through the M05 search; slot-filled M03 records across the collection: 1,526 unique studies. Every candidate received a decision: 61 included prior studies, 36 merged versions, 209 excluded, 98 [concurrent] or later, 46 first public in 2026 with the month unresolved and not counted as prior, 2 target records. Designs among the 61 prior studies (pattern match, unique studies): zero-shot 52; trained or fine-tuned with the new participant's labelled data 5; alignment only from responses to a shared stimulus with the decoder frozen 3; frozen shared core with a participant-specific input layer 1. Read at the deciding passages: [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[2]](#ref-2) (abstract), and the [concurrent] same-group study [[3]](#ref-3).

M05, multi-modality-brain-recording-fusion-for-speech-decoding. Inclusion rule: speech or language decoders whose input combines two or more brain-recording modalities (EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) in one decoder, as fused features or decisions or with one modality as a prior for the other, first public before 2026-03; a brain recording combined with a non-brain signal is excluded, as are studies that decode each modality separately, neuroscience mapping studies, non-speech BCI tasks, reviews and dataset papers; versions count once; works cited by the target are included when they meet the rule. Candidates: keyword matches in the study records for modality pairs and hybrid terms (118 unique studies), main-text keyword matches for the same pairs (530 further records), fMMF from the target's reference list, and UniDecoder found outside the collection; slot-filled M05 records: 7,329 unique studies. Decisions: 9 included prior studies, 4 merged versions, 669 excluded, 2 target records. Designs among the 9 (pattern match, unique studies): trained and tested within each participant 5; pooled with every test participant in training 3; held-out participant zero-shot 1; adapted to a held-out participant with its own data 0. A random sample of 30 main-text keyword matches was checked for the absence of the last design; none is a two-modality speech decoder. Read at the deciding passages: [[4]](#ref-4), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9), [[5]](#ref-5), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, A., Chen, J. “Subject-Invariant Cross-Modal Decoding of Perceived Speech from Brain Recordings.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.30832](https://doi.org/10.48550/arXiv.2609.30832). arXiv:[2609.30832](https://arxiv.org/abs/2609.30832). Target, arXiv v1. [wiki: arxiv-2609-30832-xmodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-30832-xmodal/article.md) [wiki: arxiv-2609.30832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.30832/article.md)
2. <a id="ref-2"></a>Zhang, A., Wang, B., Wu, X., Chen, J. “A Novel Multimodal Method for Decoding Speech Perception from Brain Activities.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889637](https://doi.org/10.1109/ICASSP49660.2025.10889637). Prior; fMMF, same group; cited by the target as [10].
3. <a id="ref-3"></a>Zhang, A., Wang, B., Wu, X., Cheng, H., Chen, J. “Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.22420](https://doi.org/10.48550/arXiv.2608.22420). arXiv:[2608.22420](https://arxiv.org/abs/2608.22420). Concurrent; CPSD, same group; cited by the target as [13]. [concurrent] [wiki: arxiv-2608.22420](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.22420/article.md)
4. <a id="ref-4"></a>Qin, J., Zong, L., Liu, F. “Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI.” *Applied Sciences*, 2024, 14(17), 7720. doi:[10.3390/app14177720](https://doi.org/10.3390/app14177720). Prior; fused EEG-fMRI decoder tested on held-out participants. [wiki: applsci-14177720-crossperc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/applsci-14177720-crossperc/article.md) [wiki: doi-10.3390-app14177720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app14177720/article.md)
5. <a id="ref-5"></a>Guo, Y., Dong, Y., Ng, M. K., Wang, S. “A Pre-trained Framework for Multilingual Brain Decoding Using Non-invasive Recordings.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2506.03214](https://doi.org/10.48550/arXiv.2506.03214). arXiv:[2506.03214](https://arxiv.org/abs/2506.03214). Prior; UniDecoder, fMRI and MEG of the same twelve listeners fused in one multi-subject decoder.
6. <a id="ref-6"></a>Spalding, Z., Duraivel, S., Rahimpour, S., Wang, C., Barth, K., Schmitz, C., et al. “Shared latent representations of speech production for cross-patient speech decoding.” *bioRxiv*, 2025. doi:[10.1101/2025.08.21.671516](https://doi.org/10.1101/2025.08.21.671516). Prior; CCA alignment of other patients to a target patient. [wiki: doi-10.1101-2025.08.21.671516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.21.671516/article.md) [wiki: pmc-12393509-crosspatient-cca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12393509-crosspatient-cca/article.md)
7. <a id="ref-7"></a>Boccato, T., Olak, M., Ferrante, M. “Cross-subject decoding of human neural data for speech Brain Computer Interfaces.” *bioRxiv*, 2026. doi:[10.64898/2026.02.27.708564](https://doi.org/10.64898/2026.02.27.708564). Prior; adaptation to unseen participants. [wiki: doi-10.64898-2026.02.27.708564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.02.27.708564/article.md)
8. <a id="ref-8"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; hybrid EEG-fNIRS imagined-speech classifier. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
9. <a id="ref-9"></a>Hons, M., Kober, S. E., Wriessnegger, S. C., Wood, G. “Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech.” *Frontiers in Neuroergonomics*, 2026, 7, 1696865. doi:[10.3389/fnrgo.2026.1696865](https://doi.org/10.3389/fnrgo.2026.1696865). Prior; pooled hybrid EEG-fNIRS classification. [wiki: doi-10.3389-fnrgo.2026.1696865](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2026.1696865/article.md) [wiki: pmc-12929534-fnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-fnirs/article.md) [wiki: pmc-12929534-hybrideegfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-hybrideegfnirs/article.md)
10. <a id="ref-10"></a>Wilson, H., Wellington, S., Simistira Liwicki, F., Gupta, V., Saini, R., De, K., et al. “Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2306.10854](https://doi.org/10.48550/arXiv.2306.10854). arXiv:[2306.10854](https://arxiv.org/abs/2306.10854). Prior; intra-subject EEG-fMRI fusion. [wiki: arxiv-2306.10854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10854/article.md)
