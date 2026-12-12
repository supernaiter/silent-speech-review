# Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates

Heelan C, Lee J, O'Shea R, Lynch L, Brandman DM, Truccolo W, Nurmikko AV. Communications Biology 2:466, 2019 (first public as a bioRxiv preprint, April 2019). [doi:10.1038/s42003-019-0707-9](https://doi.org/10.1038/s42003-019-0707-9)

## Verdict

This is the first acoustic reconstruction of heard speech from intracortical spiking in a primate (Appendix): test mel-band correlation 0.79 and ESTOI 0.54 on five synthetic words that also occur in training [[1]](#ref-1), against a mean correlation of 0.28 (0.43 with dense grids) for the earlier human ECoG reconstruction scored the same way on out-of-sample words [[2]](#ref-2); it has no spike-based successor (Appendix), and the best heard-speech reconstruction today, from ECoG on unseen sentences, reaches ESTOI 0.377 and 71.6% word recognition [[3]](#ref-3) [later].
The recording (M05) is ahead as a first demonstration: all 5 earlier heard-speech reconstructions decoded human intracranial field potentials, and the one earlier array study in macaque parabelt decoded vocalization identity barely above chance [[4]](#ref-4).
The decoder (M06) is standard: nonlinear decoders had beaten linear ones on this task before [[5]](#ref-5), [[6]](#ref-6), and the LSTM's lead rests on one array and is not significant against the GRU.
The evaluation (M12) is behind and undoes the claimed advantage over human ECoG: 4 of 5 earlier studies scored stimuli absent from training (Appendix), whereas here each word is one synthetic token replayed 40–60 times and present in training, validation and test.
Parabelt spiking separates and times five words; transfer to new words is not shown (0.65 and 0.56 for two of three unseen words).

## Against the field, component by component

### M05 Sensors: intracortical spiking in macaque parabelt

**Usual approach:** All 5 earlier heard-speech reconstructions (2012–2018) decoded intracranial field potentials, mostly high-gamma ECoG, in human patients [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6); this paper decodes multiunit threshold crossings from chronic 96-channel arrays, three arrays in two macaques.
**State of the art:** No later spike-based heard-speech reconstruction (Appendix); the best ECoG system (2024) reaches ESTOI 0.377 on unseen sentences [[3]](#ref-3) [later], a harder test than this paper's 0.54.

Linear spectrogram reconstruction from neurons in mammalian primary auditory cortex predates the paper [[2]](#ref-2), [[9]](#ref-9). The closest same-species prior, cited by the authors, classified macaque vocalizations from arrays in rostral parabelt and stayed within 15% of chance there [[4]](#ref-4). Intelligible reconstructions from all three arrays here (Fig. 6) are a capability no earlier system showed, repeated in two animals: ahead, by first demonstration.

### M06 Decoder: recurrent network against linear filters

**Usual approach:** Linear regression to a spectrogram in 3 of 5 earlier studies, a feedforward network in 2, a recurrent decoder in none (Appendix) [[5]](#ref-5), [[6]](#ref-6); the paper searches 12,779 models over seven decoders [[10]](#ref-10) and keeps a one-layer LSTM to 128 mel bands.
**State of the art:** A pre-trained encoder-decoder from ECoG, 71.6% of words recognized on unseen sentences (2024) [[3]](#ref-3) [later].

The ranking (validation correlation: Kalman 0.57, Wiener 0.60, GRU 0.85, LSTM 0.88; Fig. 2) repeats on spikes what Akbari et al. showed on ECoG, where the network-and-vocoder system was recognized 67% more often than the linear baseline [[6]](#ref-6), as the authors note (Discussion). Recurrence is the new part, and it is tested on one array of one animal (Fig. 2), with no significant LSTM–GRU difference on any metric (Discussion). Standard.

### M12 Evaluation: test words seen in training

**Usual approach:** 4 of 5 earlier studies scored stimuli absent from training: out-of-sample words [[2]](#ref-2), unseen talkers and phrases [[7]](#ref-7), filters from a separate corpus [[8]](#ref-8), unseen digits and speakers [[6]](#ref-6) (Appendix); here every test word is a replay of a training token.
**State of the art:** Listener transcription of unseen sentences, 71.6% of words (2024) [[3]](#ref-3) [later].

This undoes the Discussion's claim of higher correlation and ESTOI than human ECoG work, which scored 47 out-of-sample words and sentences or unseen digits [[2]](#ref-2), [[6]](#ref-6). With one fixed waveform per word, a decoder that only identifies which of five words played, and when, can output a near-perfect spectrogram<!--calc-->. The paper's own tests agree: a 17-word model scores 0.90 on its training words but 0.88, 0.65 and 0.56 on three unseen words (Table 2), and the macaque call raised correlation from 0.88 to 0.95 while ESTOI fell from 0.59 to 0.56. Behind, judged against the best comparable work [[6]](#ref-6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening, 5 synthetic words | Cued listening trials | – | standard |
| M02 Training-only supervision | The played audio as mel targets | Paired stimulus audio | – | standard |
| M03 Training and adaptation | Per array; sequential 80/10/10 split | Within subject | – | standard |
| M04 Use-time action | Passive listening, macaques | Passive listening, humans | – | standard |
| M05 Sensors | Multiunit spikes, 3 arrays, 2 macaques | Human field potentials, 5 of 5 (5) | [[3]](#ref-3) (2024): ECoG, ESTOI 0.377 | ahead |
| M06 Processing and decoding | LSTM to mel, 7 decoders compared | Linear regression, 3 of 5 (3) | [[3]](#ref-3) (2024): 71.6% words recognized | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram and audio | Spectrogram or vocoder audio | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Spectrogram of the played token | Stimulus spectrogram | – | standard |
| M12 Evaluation | Test words seen in training | Unseen test stimuli, 4 of 5 (4) | [[3]](#ref-3) (2024): 71.6%, unseen sentences | behind |
| M13 Device and cost | Chronic wireless implant | Clinical implants, offline | – | standard |

## Where the claims outrun the evidence

- "High intelligibility" (Abstract) is ESTOI against the identical played token (Fig. 3); no listener test, unlike [[6]](#ref-6).
- The LSTM's significant lead (Fig. 2) is tested on validation values of models ranked on that same set; the headline 0.88 and ESTOI 0.59 are selection-set values, test values are 0.79 and 0.54 [[1]](#ref-1).
- No chance level: no shuffled-label or time-shifted control for correlation or ESTOI [[1]](#ref-1).

## What the field needs next

- M12: score on words, tokens and voices absent from training, with listener transcription and a shuffled-label null.
- M05: decode spikes and high-gamma field potentials from the same broadband arrays on the same held-out words; the claimed spatially distributed code (Fig. 6) needs arrays recorded and decoded jointly.
- M06: compare LSTM, linear and feedforward decoders on all three arrays, with repeated runs and test values.

## Questions for the authors

- How many test presentations per word does each array have after the sequential 80/10/10 split, and what are the per-word test values?
- Were the unseen words in Table 2 synthesized with the training voice, and how were they aligned for scoring?

## Appendix: literature search

Dating: first public as bioRxiv 10.1101/614248 on 2019-04-20 (version of record 2019-12-11), so prior before 2018-10-20, [concurrent] to 2019-10-20, [later] after. One population serves all three topics: decoders that reconstruct a spectral acoustic representation of heard speech (spectrogram, mel or vocoder features, or audio) from neural recordings of any kind and species; envelope-only trackers, talker-selection attention decoders, classifiers, non-speech sounds, produced or imagined speech, analyses without a decoder and reviews excluded; versions count once. 5 prior studies: [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6); one [concurrent] study (Han et al. 2019, ECoG). Read in full: these five; state of the art [[3]](#ref-3). Works the target cites outside the collection: [[4]](#ref-4) (array classification in macaque, no reconstruction) and Chan et al. 2014 (human anterior STG units, no reconstruction); [[9]](#ref-9) is cited by [[2]](#ref-2).

**M05, heard-speech-reconstruction-recording-type.** Inclusion rule: the population above; design compared: the signal decoded (field potentials or spiking) and species. Counts: 7,329 slot-filled unique studies; 236 keyword matches (unique, main text), screened with the target's versions and cited works, 285 candidates each decided; 5 prior studies (confirmed): human intracranial field potentials 5 of 5, intracortical spiking 0 of 5, non-human 0 of 5. Recall sample: a main-text search over the whole collection for a spiking term within 600 characters of a reconstruction phrase and a listening term returned 54 records; the only spike-based heard-speech reconstruction among them is the target, in two versions [[1]](#ref-1). Known-item recall: 1.0 (2 of 2 heard-speech decoders cited by the target).

**M06, heard-speech-reconstruction-target-representation.** Inclusion rule: the population above; design compared: the neural-to-acoustic decoder. Topic table counts: 7,345 slot-filled unique studies; 64 keyword matches (unique); its usual target is a spectrogram (24 keyword matches, all years). In the 5 prior studies (confirmed): linear only 3 of 5, feedforward network with a linear baseline 2 of 5, recurrent 0 of 5. Known-item recall: 1.0 (2 of 2).

**M12, neural-speech-reconstruction-identification-test.** Inclusion rule: the population above; design compared: whether the scored test stimuli were absent from training. Topic table counts: 6,960 slot-filled unique studies; 173 keyword matches (unique); its usual measure is correlation (122 keyword matches). In the 5 prior studies (confirmed): test stimuli absent from training 4 of 5, not stated 1 of 5 [[5]](#ref-5), all test stimuli seen in training 0 of 5; the target: all seen. Known-item recall: 1.0 for this review's seeds (2 of 2); the topic table's earlier seed set: 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no.bib](decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no.bib).

1. <a id="ref-1"></a>Heelan, C., Lee, J., O'Shea, R., Lynch, L., Brandman, D. M., Truccolo, W., et al. “Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates.” *Communications Biology*, 2019, 2, 466. doi:[10.1038/s42003-019-0707-9](https://doi.org/10.1038/s42003-019-0707-9). Target. Published 2019-12-11 (received 2019-06-07); first public as bioRxiv 10.1101/614248 (2019-04-20), 'Decoding Complex Sounds Using Broadband Population Recordings from Secondary Auditory Cortex of Macaques'. [wiki: doi-10.1038-s42003-019-0707-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-019-0707-9/article.md) [wiki: pmc-6906475-spikedec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6906475-spikedec/article.md)
2. <a id="ref-2"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). Prior; deciding prior (heard speech, ECoG, linear spectrogram reconstruction). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md)
3. <a id="ref-3"></a>Li, J., Guo, C., Chang, E. F., Li, Y. “Natural speech re-synthesis from direct cortical recordings using a pre-trained encoder-decoder framework.” *bioRxiv*, 2024. doi:[10.1101/2024.12.16.628596](https://doi.org/10.1101/2024.12.16.628596). Later; heard-speech state of the art. [later] [wiki: doi-10.1101-2024.12.16.628596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.12.16.628596/article.md)
4. <a id="ref-4"></a>Smith, E., Kellis, S., House, P., Greger, B. “Decoding stimulus identity from multi-unit activity and local field potentials along the ventral auditory stream in the awake primate: implications for cortical neural prostheses.” *Journal of Neural Engineering*, 2013, 10(1), 016010. doi:[10.1088/1741-2560/10/1/016010](https://doi.org/10.1088/1741-2560/10/1/016010). Prior; cited by the target (ref. 38); macaque AI and rostral parabelt arrays, vocalization classification.
5. <a id="ref-5"></a>Yang, M., Sheth, S. A., Schevon, C. A., McKhann, G. M., Mesgarani, N. “Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks.” *Proc. Interspeech 2015*, 2015. doi:[10.21437/Interspeech.2015-478](https://doi.org/10.21437/Interspeech.2015-478). Prior; deciding prior (heard speech, ECoG, DNN versus linear regression). [wiki: isca-yang15c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang15c_interspeech/article.md)
6. <a id="ref-6"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). Prior (bioRxiv 10.1101/350124, 2018-06); deciding prior and best comparable work for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md) [wiki: pmc-6351601-intelligible](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-intelligible/article.md)
7. <a id="ref-7"></a>Mesgarani, N., Chang, E. F. “Selective cortical representation of attended speaker in multi-talker speech perception.” *Nature*, 2012, 485(7397), 233-236. doi:[10.1038/nature11020](https://doi.org/10.1038/nature11020). Prior; heard-speech spectrogram reconstruction from ECoG. [wiki: doi-10.1038-nature11020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-nature11020/article.md)
8. <a id="ref-8"></a>Leonard, M. K., Baud, M. O., Sjerps, M. J., Chang, E. F. “Perceptual restoration of masked speech in human cortex.” *Nature Communications*, 2016, 7, 13619. doi:[10.1038/ncomms13619](https://doi.org/10.1038/ncomms13619). Prior; heard-speech linear spectrogram reconstruction from ECoG. [wiki: pmc-5187421-restoration](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5187421-restoration/article.md)
9. <a id="ref-9"></a>Mesgarani, N., David, S. V., Fritz, J. B., Shamma, S. A. “Influence of Context and Behavior on Stimulus Reconstruction From Neural Activity in Primary Auditory Cortex.” *Journal of Neurophysiology*, 2009, 102(6), 3329-3339. doi:[10.1152/jn.91128.2008](https://doi.org/10.1152/jn.91128.2008). Prior; linear spectrogram reconstruction from neuronal population responses in primary auditory cortex; cited by Pasley et al. 2012.
10. <a id="ref-10"></a>Glaser, J. I., Benjamin, A. S., Chowdhury, R. H., Perich, M. G., Miller, L. E., Kording, K. P. “Machine learning for neural decoding.” *arXiv*, 2017. arXiv:[1708.00909](https://arxiv.org/abs/1708.00909). Prior; the decoder library the target uses (ref. 52).
