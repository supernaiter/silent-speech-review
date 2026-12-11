# Speech Reception Threshold Estimation via EEG-Based Continuous Speech Envelope Reconstruction

Borges HB, Zaar J, Alickovic E, Christensen CB, Kidmose P. European Journal of Neuroscience, 2025 (bioRxiv 2024). [doi:10.1111/ejn.70083](https://doi.org/10.1111/ejn.70083)

## Verdict

At first public, this paper's 15 of 20 listeners within 2 dB of the behavioral speech reception threshold, and all 20 within 3 dB, with an envelope decoder on audiobook speech [[1]](#ref-1), was below the best earlier EEG estimate, 89% of 19 listeners within 2 dB with matrix sentences and a spectrogram-plus-phonetic-feature model [[2]](#ref-2); today the only newer result is the same group's, on the same protocol: all older listeners within 3 dB, SD 1.2 dB [[3]](#ref-3). The one changed component is the EEG material (M04), continuous speech instead of the test sentences that 4 of 6 earlier studies used (Appendix), and it is standard: story tracking was already shown to follow intelligibility in noise [[4]](#ref-4), and the threshold method is Vanthornhout's [[5]](#ref-5). The decisive weakness is evaluation (M12, not reported): the noise levels are centred on each listener's behavioral threshold and those thresholds span only 2.72 dB, so a constant estimate at the group mean would also be within 3 dB of all 20 listeners, with a difference SD of at most 1.40 dB against the 1.45 dB reported<!--calc-->. No across-listener correlation is given, although 2 of the 3 earlier per-listener studies report one (Appendix). The group-level agreement holds; an individual estimate is not yet shown.

## Against the field, component by component

### M04 Use-time action: continuous speech as the EEG material

**Usual approach:** 4 of 6 earlier EEG studies relating neural tracking in noise to measured intelligibility used test sentences as the EEG material, including all 3 that estimated a per-listener threshold (Appendix) [[2]](#ref-2), [[6]](#ref-6). Here one-minute audiobook excerpts are played at five noise levels around each listener's behavioral threshold, plus clean speech (Sec. 2.2.4).

**State of the art:** The best earlier per-listener result is 89% within 2 dB (2019), matrix sentences at noise levels fixed across listeners [[2]](#ref-2). The only later result uses this protocol: all older listeners within 3 dB, SD 1.2 dB (2025, [later]) [[3]](#ref-3).

Verschueren et al. had used a natural story in noise and concluded natural speech is feasible for the objective measure [[4]](#ref-4); Van Hirtum et al. used a continuous story at -8 to 8 dB SNR with preschoolers [[7]](#ref-7). The new step is a per-listener threshold on continuous speech, which none of the 3 earlier per-listener studies took (Appendix). Its gain over sentences is unmeasured: behavioral test, language and noise grid all differ from the comparison study at once (Sec. 4.1). The authors note the approach presumes a behavioral threshold (Sec. 4.1), which excludes the non-responsive listeners that motivate it (Sec. 1). Verdict: standard.

### M12 Evaluation: what agreement within 3 dB can show

**Usual approach:** 2 of the 3 earlier per-listener threshold studies report an across-listener correlation between EEG and behavioral thresholds, r = 0.69 for Vanthornhout et al. [[5]](#ref-5) and a significant one for Lesenfants et al. [[8]](#ref-8) (Appendix). This paper reports shares within 2 and 3 dB and the median and SD of the difference (Sec. 3.1), and no correlation.

**State of the art:** The later same-protocol study (2025) again reports the within-3-dB share and a 1.2 dB difference SD, in older listeners whose behavioral thresholds span -5.4 to -4.0 dB [[3]](#ref-3).

The five noise levels are centred on each listener's behavioral threshold (Sec. 2.2.4), so the sigmoid midpoint is fitted on a grid whose centre is the answer. The authors tested this by shifting a simulated grid for one representative participant (p = 0.20, Sec. 4.1). Behavioral thresholds range from -6.00 to -3.28 dB, mean -5.35 dB (Sec. 3.1), so the group mean is within 2.07 dB of every listener<!--calc-->. Verdict: not reported, an across-listener correlation and a constant-estimate baseline. This undoes the claim that the threshold was estimated for individual listeners; the group-level result stands.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Clean audiobook, 16 one-minute trials per listener | Per-listener recordings of clean speech | – | standard |
| M02 Training-only supervision | Stimulus envelope, 1-8 Hz | Stimulus envelope as target | – | standard |
| M03 Training and adaptation | Per-listener linear decoder on clean trials | Per-listener decoder trained on clean speech | – | standard |
| M04 Use-time action | Audiobook at five noise levels centred on each behavioral threshold | Test sentences as EEG material, of 6 prior (4) | Same protocol [later]: all older listeners within 3 dB [[3]](#ref-3) | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG, 64 channels | – | standard |
| M06 Processing and decoding | Linear backward decoder | Linear backward decoder | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Sigmoid midpoint of accuracy versus noise level | Sigmoid midpoint | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Danish HINT adaptive threshold | Behavioral threshold from a speech test | – | standard |
| M12 Evaluation | Shares within 2 and 3 dB; no correlation | Across-listener correlation reported, of 3 prior (2) | Same protocol [later]: SD of difference 1.2 dB [[3]](#ref-3) | not reported |
| M13 Device and cost | Laboratory | Laboratory | – | standard |

## Where the claims outrun the evidence

- "Within 3 dB of the behavioral SRT for all participants" (Abstract) is met by a constant estimate under the same spread<!--calc-->; the authors ask for tests with a wider threshold range (Sec. 4.3).
- The near-zero bias (median difference 0.38 dB) is expected from a grid centred on the behavioral threshold<!--calc-->; the authors call it possibly "coincidental" (Sec. 4.1).
- The comparison with Lesenfants et al. (8 of 19 within 2 dB, Sec. 4.1) uses their envelope-only model; their best reached 89% [[2]](#ref-2).

## What the field needs next

- M12: listeners with hearing loss and a wide spread of behavioral thresholds, with the across-listener correlation and a constant-estimate baseline.
- M04: noise levels fixed across listeners or set without the behavioral threshold, as the no-response use case requires; matrix sentences and audiobook speech in the same listeners.

## Questions for the authors

- What is the across-listener correlation between EEG and behavioral thresholds?
- Is each listener's EEG estimate closer to their own behavioral threshold than to the group mean?
- Does the grid-shift result hold for participants other than the representative one?

## Appendix: literature search

Population for both topics: EEG or MEG studies relating neural tracking of speech at several noise levels to behaviorally measured intelligibility, first public before 2023-12 (target first public 2024-06, bioRxiv v1; [concurrent] 2023-12 to 2024-12). Keyword matches in EEG and MEG records (title and component text, plus main text): 60 unique studies (78 records), all decided; works on the topic in the target's reference list were added and decided. 6 prior studies included: 2 in the collection [[5]](#ref-5), [[8]](#ref-8) and 4 from the reference list [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7).

- M04 eeg-intelligibility-threshold-speech-material. Inclusion rule: the population above; design compared is the speech material during EEG. Counts: slot-filled 1,553 unique EEG or MEG studies (M04); keyword matches 60 unique studies. Among the 6 prior (confirmed): test sentences only 4, sentences and a story 1 [[4]](#ref-4), continuous story only 1 [[7]](#ref-7); per-listener threshold estimated 3, all with test sentences; Verschueren et al. not classified for a per-listener threshold. Read: [[5]](#ref-5), [[8]](#ref-8) (prior), [[3]](#ref-3) (state of the art); the four reference-list studies at the abstract.
- M12 eeg-intelligibility-threshold-agreement-reporting. Inclusion rule: the 3 prior per-listener threshold studies of the population above; design compared is how agreement with the behavioral threshold is reported. Counts: slot-filled 1,590 unique EEG or MEG studies (M12); keyword matches 60 unique studies. Among the 3 (confirmed): across-listener correlation reported 2, not classified 1 [[6]](#ref-6); noise levels fixed across listeners 1, near each listener's threshold 1, not classified 1; comparison with a constant estimate 0. Read: as above.

## References

Numbered by first citation. BibTeX in the same order and keys: [speech-reception-threshold-estimation-via-eeg-based-continuous-speech-envelope-reconstruction.bib](speech-reception-threshold-estimation-via-eeg-based-continuous-speech-envelope-reconstruction.bib).

1. <a id="ref-1"></a>Borges, H. B., Zaar, J., Alickovic, E., Christensen, C. B., Kidmose, P. “Speech Reception Threshold Estimation via EEG-Based Continuous Speech Envelope Reconstruction.” *European Journal of Neuroscience*, 2025, 61(6), e70083. doi:[10.1111/ejn.70083](https://doi.org/10.1111/ejn.70083). Target; bioRxiv 10.1101/2024.06.26.600765 (v1 2024-06-27). [wiki: doi-10.1111-ejn.70083](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1111-ejn.70083/article.md) [wiki: pmc-11948451-srtest](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11948451-srtest/article.md)
2. <a id="ref-2"></a>Lesenfants, D., Vanthornhout, J., Verschueren, E., Decruy, L., Francart, T. “Predicting individual speech intelligibility from the cortical tracking of acoustic- and phonetic-level speech representations.” *Hearing Research*, 2019, 380, 1-9. doi:[10.1016/j.heares.2019.05.006](https://doi.org/10.1016/j.heares.2019.05.006). Prior; best earlier per-listener threshold result.
3. <a id="ref-3"></a>Borges, H. B., Alickovic, E., Christensen, C. B., Kidmose, P., Zaar, J. “Age-Related Differences in EEG-Based Speech Reception Threshold Estimation Using Scalp and Ear-EEG.” *Trends in Hearing*, 2025, 29, 23312165251372462. doi:[10.1177/23312165251372462](https://doi.org/10.1177/23312165251372462). Later; same group and protocol. [later] [wiki: pmc-12378310-agesrt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12378310-agesrt/article.md)
4. <a id="ref-4"></a>Verschueren, E., Vanthornhout, J., Francart, T. “The Effect of Stimulus Choice on an EEG-Based Objective Measure of Speech Intelligibility.” *Ear and Hearing*, 2020, 41(6), 1586-1597. doi:[10.1097/AUD.0000000000000875](https://doi.org/10.1097/AUD.0000000000000875). Prior; story and matrix sentences in noise.
5. <a id="ref-5"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Prior; origin of the sigmoid-midpoint threshold. [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
6. <a id="ref-6"></a>Muncke, J., Kuruvila, I., Hoppe, U. “Prediction of Speech Intelligibility by Means of EEG Responses to Sentences in Noise.” *Frontiers in Neuroscience*, 2022, 16, 876421. doi:[10.3389/fnins.2022.876421](https://doi.org/10.3389/fnins.2022.876421). Prior; TRF-shape threshold.
7. <a id="ref-7"></a>Van Hirtum, T., Somers, B., Verschueren, E., Dieudonné, B., Francart, T. “Delta-band neural envelope tracking predicts speech intelligibility in noise in preschoolers.” *Hearing Research*, 2023, 434, 108785. doi:[10.1016/j.heares.2023.108785](https://doi.org/10.1016/j.heares.2023.108785). Prior; continuous story in noise, children.
8. <a id="ref-8"></a>Vanthornhout, J., Decruy, L., Francart, T. “Effect of Task and Attention on Neural Tracking of Speech.” *Frontiers in Neuroscience*, 2019, 13, 977. doi:[10.3389/fnins.2019.00977](https://doi.org/10.3389/fnins.2019.00977). Prior; same laboratory, group-level threshold. [wiki: pmc-6756133-taskatt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6756133-taskatt/article.md)
