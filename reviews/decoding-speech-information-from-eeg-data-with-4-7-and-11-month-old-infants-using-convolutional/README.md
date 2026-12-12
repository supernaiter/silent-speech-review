# Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models

Mahmoud Keshavarzi, Áine Ní Choisdealbha, Adam Attaheri, Sinead Rocha, Perrine Brusini, Samuel Gibbon, Panagiotis Boutris, Natasha Mead, Helen Olawole-Scott, Henna Ahmed, Sheila Flanagan, Kanad Mandke, Usha Goswami. Journal of Neuroscience Methods 403:110036, 2024; first public 2021 as a PsyArXiv preprint. [doi:10.1016/j.jneumeth.2023.110036](https://doi.org/10.1016/j.jneumeth.2023.110036) · [PsyArXiv doi:10.31234/osf.io/a6qfw](https://doi.org/10.31234/osf.io/a6qfw)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening (as at use) | Passive listening to speech |  | ● Standard (–) |
| M02 Teacher signal | Stimulus envelope, 1–8 Hz | Stimulus envelope as target |  | ● Standard (–) |
| M03 Train / calibrate | One model per infant, age and band | Per-listener models |  | ● Standard (Per-infant data is about 83 phrases of 3.5–6 s.) |
| M04 Use-time act | Infants at 4, 7, 11 months; 83 sung nursery-rhyme phrases | Adult listeners, continuous speech |  | ● Standard (Authors note the sung stimulus may drive the delta advantage (Sec. 5).) |
| M05 Sensing | 64-channel EGI net, 60 channels, 1000 Hz | Scalp EEG, 32–128 channels |  | ● Standard (–) |
| M06 Decoding | Per-infant CNN, per-channel MI, ridge backward decoder | Linear backward decoder or CCA, of 32 earlier decoders | 27 of 32 | ● Standard (Networks in 3 of 32 earlier decoders, none on infant EEG; no matched gain over the linear decoder.) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | Reconstructed envelope; MI score | Reconstructed envelope |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Envelope of the presented stimulus | Stimulus envelope |  | ● Standard (–) |
| M12 Evaluation | One split per infant; negative r set to 0; 100 permutations | Per-listener cross-validation, permutation null |  | ● Standard (Ridge parameter chosen on all trials including test; CNN split unit and tuning data not stated.) |
| M13 Hardware & limits | Offline; data on request, no code | Offline |  | ● Standard (–) |

</details>

## Verdict

The headline, above-chance envelope decoding from infant EEG, shares no measure with earlier work: against permuted trials the CNN gained 0.012 Pearson r and the backward linear decoder 0.005 (theta band, 4 months; Tables 3 and 2) [[1]](#ref-1), the earlier decoder on an overlapping cohort was linear [[2]](#ref-2), and the same project's [later] 113-infant follow-up still uses the linear decoder [[3]](#ref-3). The one changed component, the decoder (M06), is standard: per-listener network regressors already appear in 3 of 32 earlier envelope decoders (Appendix), and moving one to infant EEG brings no gain the paper's statistics can show. The strongest overreach is the abstract's claim that all three models decode delta-band speech from 4 months, which the CNN's own group test contradicts (§4.2). The CNN's claim that its delta advantage holds for real data only rests on a table row that carries the linear model's t and p, and its own band-by-type test is null (Tables 1–3). The mutual-information score has no held-out test, and "relatively hard-wired" (§5) rests on absent age effects with no equivalence test.

## Against the field, component by component

### M06 Decoder: CNN and mutual information beside the backward linear decoder

**Usual approach:** 27 of 32 earlier decoders that reconstruct the speech envelope from scalp EEG during listening are linear backward decoders or CCA, usually one ridge model per listener [[4]](#ref-4); the one earlier infant decoder, on an overlapping cohort, is linear too [[2]](#ref-2) (Appendix). The paper adds a per-infant CNN (one convolution layer of 30 filters, a 75-unit dense layer; §3.2) and a per-channel mutual-information (MI) score.

**State of the art:** For infants the best later work is still linear: the same project's 2024 analysis of 113 infants uses a backward model [[3]](#ref-3) ([later]), and no later infant decoder in the Appendix uses a network.

Per-listener network regressors predate the paper in 3 of the 32 earlier decoders, all on adult EEG [[5]](#ref-5), [[6]](#ref-6), and 0 of the 32 apply a network to infant or child EEG (Appendix); the same project had already applied a CNN classifier to infant EEG [[7]](#ref-7) ([concurrent]), as §1 notes. A first demonstration does not earn ahead here: the network is the adult per-listener regressor unchanged, and the infant evidence is one marginal participant-level effect with the 4-month delta group test failing (§4.2).

The paper does not show that the CNN decodes better. Its real-minus-permuted effect, 0.012 r (p = 0.047; theta band, 4 months, the model's base case; Table 3), sits on a chance intercept of 0.101, the linear decoder's 0.005 (plus 0.014 in delta, Table 2) on 0.04, so the scores are not on one scale: the models use different splits and correlation segments (§3.1–3.2). Negative per-trial correlations are set to zero (§3.1), and the permuted scores are computed by the same method (§3.4), so neither absolute score is a reconstruction accuracy like adult values <!--calc-->. MI needs no training or testing (§1) and ranks infants like the CNN only at 4 months (ρ = 0.305, Table 5), so the one score above chance at every age (§4.3) picks out other infants.

Verdict: standard; infant envelope decoding already existed [[2]](#ref-2).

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

- The abstract says all three models decode delta "from 4 months", but the CNN's 4-month delta group score is not above chance (§4.2); as the authors' §4.2 and §5 state, and the linear decoder's 7-month scores fail in both bands (§4.1).
- Table 3 gives the CNN's delta-by-real row as β = 0.003, SE = 0.006 with t = 2.275, p = 0.023, the t and p of the linear row in Table 2, although 0.003/0.006 gives t = 0.5 <!--calc-->; with the CNN's own band-by-type test null (F = 0.33, Table 1), its "real data only" claim (§4.2) is unsupported. Table 4's MI SE of 0.007 reads as a misprint for 0.0007, its neighbours' SE, which reproduces t = 7.243 <!--calc-->; Table 1 confirms that interaction (F = 167.92).
- "Relatively hard-wired" (§5) is inferred from non-significant age terms (Table 1) in 35 infants with all three ages (§2.1), with no equivalence bound, although the earlier linear analysis of an overlapping cohort reported age effects (§5).
- The ridge parameter is selected over all trials, then the model is trained on about 80% (§3.1), so test trials enter selection; CNN settings and the 1.5 s frame were chosen on unstated data (§3.2).
- "Linear and CNN most similar" (§5) rests on two of nine uncorrected correlations (Table 5).
- The authors credit three limits themselves (§5): parameter sensitivity, the sung stimulus and 50 infants.

## What the field needs next

- M06: CNN and linear decoders scored on the same held-out phrases with one chance procedure and no clipping, with the paired difference and its spread.
- M12: ridge and CNN settings selected within training phrases, and splits by phrase, not by overlapping 2 s frames.
- M04: the same decoders on unsung infant-directed speech, to separate the delta advantage from the beat.
- M03: training pooled across infants; each infant has at most 83 phrases of 3.5–6 s.

## Questions for the authors

- Were the CNN's 70/10/20 sets split by phrase or by overlapping frame (§3.2)?
- Which data selected the CNN settings and the 75-sample frame?
- Did each of the 100 permutations re-select the ridge parameter and retrain the CNN (§3.4)?
- What are the correct t and p values for the CNN's delta-by-real row in Table 3?
- Were negative correlations also set to zero for the permuted scores, and what are the unclipped means per age and band?

## Appendix: literature search

M06, topic eeg-speech-envelope-decoder-architecture (topic table shared with other reviews; this review's entries carry its slug).

- Inclusion rule: decoders that reconstruct the speech envelope, or relate continuous speech features to EEG, from scalp or ear EEG during listening (linear backward decoders and CCA, neural-network reconstruction, neural-network match/mismatch); forward-only encoding, cross-correlation or phase analyses, classifiers without a speech input, MEG, intracranial recordings, reviews and toolboxes excluded; versions merged; infant and child studies flagged. Prior = first public before 2021-05; [concurrent] 2021-05 to 2022-05; [later] after 2022-05.
- Counts: 7,345 unique studies slot-filled for M06; 165 unique studies by pattern match on the main text, screened study by study. Earlier population: 32 unique decoders (26 in the collection, 6 known without source text: 3 cited by the target, 3 listed in the topic table), 1 further cited study unclassified; 11 [concurrent].
- Designs among the 32 earlier decoders (pattern match, screened): linear backward decoder or CCA 27; neural-network envelope reconstruction 3; neural network on EEG and speech (match/mismatch) 2; infant participants 1; child participants 1; network on infant or child EEG 0. MI analyses fall outside the rule; the target cites earlier adult MI work (§1).
- Every decoder the target cites was decided: 5 in-rule (Attaheri 2022a, Crosse 2015, O'Sullivan 2015 prior; Jessen 2021 and a same-group study in children with dyslexia [concurrent]), 0 of them in the collection; the rest excluded as forward-only, cross-correlation, intracranial, MEG, review, toolbox or classifier. Every title in the collection naming infants or children was checked against the rule (10 decided).
- Papers read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (prior); [[3]](#ref-3) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Keshavarzi, M., Ní Choisdealbha, Á., Attaheri, A., Rocha, S., Brusini, P., Gibbon, S., et al. “Decoding speech information from EEG data with 4-, 7- and 11-month-old infants: Using convolutional neural network, mutual information-based and backward linear models.” *Journal of Neuroscience Methods*, 2024, 403, 110036. doi:[10.1016/j.jneumeth.2023.110036](https://doi.org/10.1016/j.jneumeth.2023.110036). Target; first public as PsyArXiv preprint 10.31234/osf.io/a6qfw (2021-11-26); journal version online 2023-12 [wiki: doi-10.1016-j.jneumeth.2023.110036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.jneumeth.2023.110036/article.md) [wiki: doi-10.31234-osf.io-a6qfw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31234-osf.io-a6qfw/article.md)
2. <a id="ref-2"></a>Attaheri, A., Ní Choisdealbha, Á., Di Liberto, G. M., Rocha, S., Brusini, P., Mead, N., et al. “Delta- and theta-band cortical tracking and phase-amplitude coupling to sung speech by infants.” *NeuroImage*, 2022, 247, 118698. doi:[10.1016/j.neuroimage.2021.118698](https://doi.org/10.1016/j.neuroimage.2021.118698). Prior; bioRxiv 10.1101/2020.10.12.329326 (2020-10-12); cited by the target
3. <a id="ref-3"></a>Attaheri, A., Ní Choisdealbha, Á., Rocha, S., Brusini, P., Di Liberto, G. M., Mead, N., et al. “Infant low-frequency EEG cortical power, cortical tracking and phase-amplitude coupling predicts language a year later.” *PLoS ONE*, 2024, 19(12), e0313274. doi:[10.1371/journal.pone.0313274](https://doi.org/10.1371/journal.pone.0313274). Later; bioRxiv 10.1101/2022.11.02.514963 (2022-11-03) [later] [wiki: pmc-11620356-infanteeglang](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11620356-infanteeglang/article.md) [wiki: doi-10.1371-journal.pone.0313274](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0313274/article.md)
4. <a id="ref-4"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
5. <a id="ref-5"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9, 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
6. <a id="ref-6"></a>Zhang, Z., Zhang, G., Dang, J., Wu, S., Zhou, D., Wang, L. “EEG-based Short-time Auditory Attention Detection using Multi-task Deep Learning.” *Proc. Interspeech 2020*, 2020, 2517-2521. doi:[10.21437/Interspeech.2020-2013](https://doi.org/10.21437/Interspeech.2020-2013). [wiki: isca-zhang20t_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhang20t_interspeech/article.md)
7. <a id="ref-7"></a>Gibbon, S., Attaheri, A., Ní Choisdealbha, Á., Rocha, S., Brusini, P., Mead, N., et al. “Machine learning accurately classifies neural responses to rhythmic speech vs. non-speech from 8-week-old infant EEG.” *Brain and Language*, 2021, 220, 104968. doi:[10.1016/j.bandl.2021.104968](https://doi.org/10.1016/j.bandl.2021.104968). Concurrent; same project; cited by the target [concurrent]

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
- [`components/M06/eeg-speech-envelope-decoder-architecture.csv`](../../components/M06/eeg-speech-envelope-decoder-architecture.csv): M06 topic "eeg-speech-envelope-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
