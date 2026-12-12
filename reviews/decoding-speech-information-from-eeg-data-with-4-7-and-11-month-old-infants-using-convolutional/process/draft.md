# Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models

Mahmoud Keshavarzi, Áine Ní Choisdealbha, Adam Attaheri, Sinead Rocha, Perrine Brusini, Samuel Gibbon, Panagiotis Boutris, Natasha Mead, Helen Olawole-Scott, Henna Ahmed, Sheila Flanagan, Kanad Mandke, Usha Goswami. Journal of Neuroscience Methods 403:110036, 2024; first public 2021 as a PsyArXiv preprint. [doi:10.1016/j.jneumeth.2023.110036](https://doi.org/10.1016/j.jneumeth.2023.110036) · [PsyArXiv doi:10.31234/osf.io/a6qfw](https://doi.org/10.31234/osf.io/a6qfw)

## Verdict

The headline, above-chance envelope decoding from infant EEG, shares no measure with earlier work: against permuted trials the CNN gained 0.012 Pearson r and the backward linear decoder 0.005 (theta band, 4 months; Tables 3 and 2) [[1]](#ref-1), the earlier decoder on an overlapping cohort was linear [[2]](#ref-2), and the same project's [later] 113-infant follow-up still uses the linear decoder [[3]](#ref-3). The one changed component, the decoder (M06), is standard: per-listener network regressors already appear in 3 of 32 earlier envelope decoders (Appendix), and moving one to infant EEG brings no gain the paper's statistics can show. The strongest overreach is the abstract's claim that all three models decode delta-band speech from 4 months, which the CNN's own group test contradicts (§4.2). The CNN's delta advantage rests on a table row that carries the linear model's t and p (Tables 2 and 3). The mutual-information score has no held-out test, and the "relatively hard-wired" conclusion (§5) rests on absent age effects with no equivalence test.

## Against the field, component by component

### M06 Decoder: CNN and mutual information beside the backward linear decoder

**Usual approach:** 27 of 32 earlier decoders that reconstruct the speech envelope from scalp EEG during listening are linear backward decoders or CCA, usually one ridge model per listener [[4]](#ref-4); the one earlier infant decoder, on an overlapping cohort, is linear too [[2]](#ref-2) (Appendix). The paper keeps that decoder and adds a per-infant CNN (one convolution layer of 30 filters, a 75-unit dense layer; §3.2) and a per-channel mutual-information (MI) score.

**State of the art:** For infants the best later work is still linear: the same project's 2024 analysis of 113 infants uses a backward model [[3]](#ref-3) ([later]), and no later infant decoder in the Appendix uses a network. In adults one subject-independent network reaches a mean r of 0.167 on DTU trials [[5]](#ref-5) ([later], 2024), a different population and protocol.

Per-listener network regressors predate the paper in 3 of the 32 earlier decoders, all on adult EEG [[6]](#ref-6), [[7]](#ref-7), and 0 of the 32 apply a network to infant or child EEG (Appendix), as the authors themselves state for CNNs (§1).

The paper does not show that the CNN decodes better. Its real-minus-permuted effect, 0.012 r (p = 0.047, Table 3), sits on a chance intercept of 0.101, the linear decoder's 0.005 (plus 0.014 in delta, Table 2) on 0.04, and the authors concede the outputs cannot be compared directly (§1). Negative per-trial correlations are set to zero for real and permuted data (§3.1), so neither absolute score is a reconstruction accuracy comparable to adult values. MI needs no training or testing (§1) and ranks infants like the CNN only at 4 months (ρ = 0.305, Table 5), so the one score above chance at every age (§4.3) does not pick out the same infants.

Verdict: standard. A known design moves to a new population, infant envelope decoding already existed [[2]](#ref-2), and the CNN shows no matched gain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening (as at use) | Passive listening to speech | – | standard |
| M02 Training-only supervision | Stimulus envelope, 1–8 Hz | Stimulus envelope as target | – | standard |
| M03 Training and adaptation | One model per infant, age and band | Per-listener models | – | standard |
| M04 Use-time action | Infants at 4, 7, 11 months; 83 sung nursery-rhyme phrases | Adult listeners, continuous speech | – | standard |
| M05 Sensors | 64-channel EGI net, 60 channels, 1000 Hz | Scalp EEG, 32–128 channels | – | standard |
| M06 Processing and decoding | Per-infant CNN, per-channel MI, ridge backward decoder | Linear backward decoder or CCA, of 32 earlier decoders (27) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Reconstructed envelope; MI score | Reconstructed envelope | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Envelope of the presented stimulus | Stimulus envelope | – | standard |
| M12 Evaluation | One split per infant; negative r set to 0; 100 permutations | Per-listener cross-validation, permutation null | – | standard |
| M13 Device and cost | Offline; data on request, no code | Offline | – | standard |

## Where the claims outrun the evidence

- The abstract says all three models decode delta-band activity "from 4 months", but the CNN's 4-month delta group score does not exceed chance (§4.2), and the linear decoder's 7-month scores exceed chance in neither band (§4.1).
- Table 3 gives the CNN's delta-by-real row as β = 0.003, SE = 0.006 with t = 2.275, p = 0.023, the t and p of the linear row in Table 2, although 0.003/0.006 gives t = 0.5 <!--calc-->. The MI row in Table 4 (β = 0.005, SE = 0.007, t = 7.243) has the same mismatch, and the CNN's "delta better for real data only" conclusion (§4.2) rests on the first.
- "Relatively hard-wired" processing (§5) is inferred from non-significant age terms (Table 1) in 35 infants with all three ages (§2.1), with no equivalence bound, although the earlier linear analysis of an overlapping cohort reported age effects (§5).
- The ridge parameter is chosen by leave-one-trial-out over all trials before the 80/20 split (§3.1), so test trials enter selection; CNN settings and the 1.5 s frame were chosen by performance on unstated data (§3.2).
- "Linear and CNN most similar" (§5) rests on two of nine uncorrected rank correlations (Table 5).
- The authors credit three limits themselves (§5): parameter sensitivity, the sung stimulus and 50 infants.

## What the field needs next

- M06: CNN and linear decoders scored on the same held-out infant phrases with one chance procedure and no clipping, reporting the paired difference and its spread.
- M12: ridge and CNN settings selected within training phrases, and splits by phrase rather than by overlapping 2 s EEG frames.
- M04: the same decoders on spoken, unsung infant-directed speech, to separate the delta advantage from the beat the authors name as a confound.
- M03: training pooled across infants, since each per-infant model has at most 83 phrases of 3.5–6 s.

## Questions for the authors

- Were the CNN's 70/10/20 sets split by phrase or by overlapping frame (§3.2)?
- Which data selected the CNN settings and the 75-sample envelope frame?
- Did each of the 100 permutations re-select the ridge parameter and retrain the CNN (§3.4)?
- What are the correct t and p values for the delta-by-real rows of Tables 3 and 4?
- What are the unclipped mean correlations per age and band?

## Appendix: literature search

M06, topic eeg-speech-envelope-decoder-architecture (topic table shared with other reviews; this review's entries carry its slug).

- Inclusion rule: decoders that reconstruct the speech envelope, or relate continuous speech features to EEG, from scalp or ear EEG during listening (linear backward decoders and CCA, neural-network reconstruction, neural-network match/mismatch); forward-only encoding, cross-correlation or phase analyses, classifiers without a speech input, MEG, intracranial recordings, reviews and toolboxes excluded; versions merged; infant and child studies flagged. Prior = first public before 2021-05; [concurrent] 2021-05 to 2022-05; [later] after 2022-05.
- Counts: 7,345 unique studies slot-filled for M06; 165 unique studies by pattern match on the main text, screened study by study. Earlier population: 32 unique decoders (26 in the collection, 6 known without source text: 3 cited by the target, 3 listed in the topic table), 1 further cited study unclassified; 11 [concurrent].
- Designs among the 32 earlier decoders (pattern match, screened): linear backward decoder or CCA 27; neural-network envelope reconstruction 3; neural network on EEG and speech (match/mismatch) 2; infant participants 1; child participants 1; network on infant or child EEG 0; MI score in place of a decoder 0.
- Every decoder the target cites was decided: 5 in-rule (Attaheri 2022a, Crosse 2015, O'Sullivan 2015 prior; Jessen 2021 and a same-group study in children with dyslexia [concurrent]), 0 of them in the collection; the rest excluded as forward-only, cross-correlation, intracranial, MEG, review, toolbox or classifier. Every title in the collection naming infants or children was checked against the rule (10 decided).
- Papers read at the matching passage: [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7) (prior); [[3]](#ref-3), [[5]](#ref-5) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-speech-information-from-eeg-data-with-4-7-and-11-month-old-infants-using-convolutional.bib](decoding-speech-information-from-eeg-data-with-4-7-and-11-month-old-infants-using-convolutional.bib).

1. <a id="ref-1"></a>Keshavarzi, M., Ní Choisdealbha, Á., Attaheri, A., Rocha, S., Brusini, P., Gibbon, S., et al. “Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models.” *Journal of Neuroscience Methods*, 2024, 403, 110036. doi:[10.1016/j.jneumeth.2023.110036](https://doi.org/10.1016/j.jneumeth.2023.110036). Target; first public as PsyArXiv preprint 10.31234/osf.io/a6qfw (2021-11-26); journal version online 2023-12 [wiki: doi-10.1016-j.jneumeth.2023.110036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.jneumeth.2023.110036/article.md) [wiki: doi-10.31234-osf.io-a6qfw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31234-osf.io-a6qfw/article.md)
2. <a id="ref-2"></a>Attaheri, A., Ní Choisdealbha, Á., Di Liberto, G. M., Rocha, S., Brusini, P., Mead, N., et al. “Delta- and theta-band cortical tracking and phase-amplitude coupling to sung speech by infants.” *NeuroImage*, 2022, 247, 118698. doi:[10.1016/j.neuroimage.2021.118698](https://doi.org/10.1016/j.neuroimage.2021.118698). Prior; bioRxiv 10.1101/2020.10.12.329326 (2020-10-12); cited by the target
3. <a id="ref-3"></a>Attaheri, A., Ní Choisdealbha, Á., Rocha, S., Brusini, P., Di Liberto, G. M., Mead, N., et al. “Infant low-frequency EEG cortical power, cortical tracking and phase-amplitude coupling predicts language a year later.” *PLoS ONE*, 2024, 19(12), e0313274. doi:[10.1371/journal.pone.0313274](https://doi.org/10.1371/journal.pone.0313274). Later; bioRxiv 10.1101/2022.11.02.514963 (2022-11-03) [later] [wiki: pmc-11620356-infanteeglang](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11620356-infanteeglang/article.md) [wiki: doi-10.1371-journal.pone.0313274](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0313274/article.md)
4. <a id="ref-4"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
5. <a id="ref-5"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28, 23312165241282872. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). [later] [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md)
6. <a id="ref-6"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9, 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
7. <a id="ref-7"></a>Zhang, Z., Zhang, G., Dang, J., Wu, S., Zhou, D., Wang, L. “EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning.” *Proc. Interspeech 2020*, 2020, 2517-2521. doi:[10.21437/Interspeech.2020-2013](https://doi.org/10.21437/Interspeech.2020-2013). [wiki: isca-zhang20t_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang20t_interspeech/article.md)
