# Disordered Speech Recognition Using Acoustic and sEMG Signals

Yunbin Deng, Rupal Patel, James T. Heaton, Glen Colby, L. Donald Gilmore, Joao Cabrera, Serge H. Roy, Carlo J. De Luca, Geoffrey S. Meltzner. Proc. Interspeech 2009, pp. 644-647. [doi:10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 41 isolated words (11 digits, 26 NATO alphabet labels, 4 function words), 8 lists per mode | Isolated-word lists of the group's healthy-speaker sEMG study |  | ● Standard |
| M02 Teacher signal | Prompted word labels | Prompted word labels |  | ● Standard |
| M03 Train / calibrate | Per-speaker HMM training on 6 tokens per word; speaker-independent acoustic model from 8 healthy speakers | Speaker-dependent training |  | ● Standard (Speaker-independent and speaker-dependent rows use different test sets.) |
| M04 Use-time act | Vocalized and mouthed words by dysarthric speakers | Vocalized and mouthed modes as in the group's 2008 study |  | ● Standard (Mouthed accuracy 62% against 85% vocalized.) |
| M05 Sensing | 11 bipolar sEMG sensors on face and neck plus headset microphone | The group's 11-sensor layout |  | ● Standard |
| M06 Decoding | Root-compressed MFCC-type sEMG features, word HMMs, top-five decision fusion with acoustic recognizer | Cepstral features and word HMMs of the group's 2008 system (co-activation terms dropped here); audio-EMG fusion cited by the paper |  | ● Standard (Fusion gain over acoustic alone: 94% to 96% mean, one speaker down 8 points.) |
| M07 Runtime aids | Closed 41-word vocabulary | Closed vocabulary |  | ● Standard |
| M08 Output | Word label | Word label |  | ● Standard |
| M09 Confirmation | None (offline study) | None |  | – Not applicable |
| M10 Correction | None (offline study) | None |  | – Not applicable |
| M11 Eval reference | Prompted word as reference | Prompted text |  | ● Standard |
| M12 Evaluation | Word accuracy per speaker, one 6/2 split of 8 lists, no repeated runs | Word accuracy on a held-out split |  | ● Standard (The fusion claim rests on about two test tokens per speaker.) |
| M13 Hardware & limits | Five speakers with dysarthria (four cerebral palsy, one stroke), recorded at home | Acoustic signal only | 10 of 10 | ▲ Ahead (First surface-EMG recognition for speakers with dysarthria.) |

</details>

## Verdict

At publication this was the first surface-EMG word recognizer tested on speakers with dysarthria: five speakers with cerebral palsy or stroke reached 85% mean accuracy on 41 vocalized isolated words from sEMG alone, 62% when mouthed and 96% with acoustic fusion [[1]](#ref-1), where every earlier recognizer for this population found in the search (10; Appendix) used the acoustic signal only; today the best closed-vocabulary result for a speaker with dysarthria is 99.6% on 50 words from intracortical arrays [[2]](#ref-2), and the best wearable one is 4.2% WER on silent sentences from throat strain sensors after language-model correction [[3]](#ref-3), neither on a measure shared with this paper. The changed component, the participant population (M13), is ahead as a first demonstration repeated across five speakers; sensors and recognizer are the group's 2008 healthy-speaker system [[4]](#ref-4), with its channel co-activation features dropped and root compression added for a gain not quantified (§3.2). The fusion claim outruns the data: against acoustic recognition alone the mean gain is 94% to 96% on 82 test tokens per speaker<!--calc-->, and one speaker falls from 98% to 90% (Table 2). The larger mouthed-vocalized gap in dysarthria is measured against another study's healthy speakers.

## Against the field, component by component

### M13 Participants: speakers with dysarthria

**Usual approach:** Every earlier recognizer found for speakers with a neurological motor speech disorder (10; Appendix) used the acoustic signal only, for example [[5]](#ref-5) and one speaker with athetoid cerebral palsy on 210 words [[6]](#ref-6); this paper adds 11 face and neck sEMG channels and tests mouthed as well as vocalized words.

**State of the art:** [later] Intracortical decoding of attempted speech by one man with ALS reached 99.6% on a 50-word vocabulary (2024) [[2]](#ref-2); the best wearable case is 4.2% WER on silent sentences by five stroke patients after language-model correction at the best prompt setting (2024) [[3]](#ref-3). Signal, vocabulary and metric differ from this paper's (Table 2), so no gap is stated.

The capability shown first is word recognition from surface EMG for speakers with dysarthria, at 67% to 100% per speaker when vocalized (Table 2). The closest earlier decoder of impaired speech that adds a non-acoustic signal, audio-visual recognition of one speaker with hearing-loss speech [[7]](#ref-7), concerns a different impairment, but it already fused audio with a second signal and contradicts the authors' statement that disordered-speech recognition "has exclusively focused on recognition of acoustic speech" (§1). In the same window, [concurrent] intracortical vowel synthesis by one locked-in man raised hit rate from 45% to 70% [[8]](#ref-8), and one [concurrent] study stayed acoustic [[9]](#ref-9). Verdict: ahead, by first demonstration.

Mouthed words fall to 62% against 85% vocalized, a 27% relative drop<!--calc-->, while the group's healthy speakers lost 6% relative (92.1% to 86.7% on 65 words) [[4]](#ref-4)<!--calc-->. The authors attribute this to inconsistent mouthed articulation and propose biofeedback practice (§4.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 41 isolated words (11 digits, 26 NATO alphabet labels, 4 function words), 8 lists per mode | Isolated-word lists of the group's healthy-speaker sEMG study | – | standard |
| M02 Training-only supervision | Prompted word labels | Prompted word labels | – | standard |
| M03 Training and adaptation | Per-speaker HMM training on 6 tokens per word; speaker-independent acoustic model from 8 healthy speakers | Speaker-dependent training | – | standard |
| M04 Use-time action | Vocalized and mouthed words by dysarthric speakers | Vocalized and mouthed modes as in the group's 2008 study | – | standard |
| M05 Sensors | 11 bipolar sEMG sensors on face and neck plus headset microphone | The group's 11-sensor layout | – | standard |
| M06 Processing and decoding | Root-compressed MFCC-type sEMG features, word HMMs, top-five decision fusion with acoustic recognizer | Cepstral features and word HMMs of the group's 2008 system (co-activation terms dropped here); audio-EMG fusion cited by the paper | – | standard |
| M07 Lexicon and LM | Closed 41-word vocabulary | Closed vocabulary | – | standard |
| M08 Output | Word label | Word label | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | Prompted word as reference | Prompted text | – | standard |
| M12 Evaluation | Word accuracy per speaker, one 6/2 split of 8 lists, no repeated runs | Word accuracy on a held-out split | – | standard |
| M13 Device and cost | Five speakers with dysarthria (four cerebral palsy, one stroke), recorded at home | Acoustic signal only: 10 of 10 earlier recognizers found for speakers with dysarthria (10) | – | ahead |

## Where the claims outrun the evidence

- **Fusion over acoustic recognition.** §4.3 says fusion "produced notably higher average recognition rates than did either modality alone". Against acoustic recognition the mean rises from 94% to 96%: S2 gains 12 points, S4 loses 8 (Table 2)<!--calc-->. With 2 test tokens per word (§4.1.2), one token is about 1.2 points, so the mean gain is under two tokens per speaker, on one partition<!--calc-->.
- **Healthy comparison.** The statement that the mouthed-vocalized difference "was even more pronounced" for dysarthric speakers (§4.2) compares against a 2008 study with 65 words [[4]](#ref-4); the eight healthy controls (§2.1) get no sEMG result.
- **Test sets of Table 2.** §4.1.1 says the speaker-independent test used "all tokens from the dysarthric speakers", while §4.1.2 says the speaker-dependent test used 2 tokens per word "as was used in the previous test task"; the statements disagree, so it is unclear whether the 54% to 94% step also changes the test set.
- **Speech activity detection.** The sEMG detector of §3.1 has no reported result, and the text does not say whether recognition used it.

## What the field needs next

- M04 and M13: biofeedback practice for mouthed speech, measured across sessions, as the authors propose (§4.2).
- M12 and M06: fusion evaluated with rotation over all eight lists, per-speaker intervals, and acoustic noise.
- M13: sEMG from healthy controls on the same 41 words.
- M05: a sensor subset selected for dysarthric speakers, as the authors propose (§5).

## Questions for the authors

- Did recognition use the sEMG speech activity detector, and what were its error rates?
- Which tokens formed the speaker-independent test set in Table 2, row 1?
- How were training and test lists chosen for speaker 2 (six mouthed lists) and speaker 5 (ten lists)?
- Were sEMG signals recorded from the healthy controls, and what accuracy did they reach on the 41 words?

## Appendix: literature search

**M13, non-acoustic speech recognition in dysarthric speakers.** Inclusion rule: speech recognizers or decoders first public before 2010-03 (prior before 2009-03, [concurrent] 2009-03 to 2010-03) that report results from speakers with a neurological motor speech disorder (dysarthria from cerebral palsy, stroke, ALS, Parkinson's disease or brain injury, or anarthria), labelled by input signal: acoustic only, or including a non-acoustic signal. Excluded: healthy-speaker studies naming dysarthria as motivation, voice-loss studies, assessment without a decoder, perception studies, reviews; versions merged; every work the target cites on disordered or sEMG speech recognition dispositioned. Counts: 157 unique studies with keyword matches in the records (slot-filled 6,075), plus 1,301 further records with keyword matches in the main text only; every candidate and the 16 works of the target's reference list carry a decision. Usual design: acoustic signal only, 10 of 10 prior studies (confirmed; 2 in the collection [[5]](#ref-5), [[6]](#ref-6), 5 from the target's references 1 to 4 and 6, and 3 outside the collection: Hasegawa-Johnson et al. 2006, Hawley et al. 2007, Rudzicz 2007). A second report of the [concurrent] intracortical experiment is merged with it. [Concurrent]: 2 (one acoustic [[9]](#ref-9), one intracortical [[8]](#ref-8)). Later studies listed for the standing only: [[2]](#ref-2), [[3]](#ref-3). Read: [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7) (prior), [[2]](#ref-2), [[3]](#ref-3) (state of the art). Prior-window check: all 45 candidates first public up to 2010 or undated were classified; none is an earlier non-acoustic decoder for this population. Known-item recall: 5 of 5.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). Target. [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md) [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md)
2. <a id="ref-2"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Later; medRxiv 2023-12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
3. <a id="ref-3"></a>Tang, C., Gao, S., Li, C., Yi, W., et al. “Wearable intelligent throat enables natural speech in stroke patients with dysarthria.” *Nature Communications*, 2026, 17, 293. doi:[10.1038/s41467-025-68228-9](https://doi.org/10.1038/s41467-025-68228-9). arXiv:[2411.18266](https://arxiv.org/abs/2411.18266). Later; arXiv 2411.18266 (2024-11). [later] [wiki: doi-10.1038-s41467-025-68228-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-68228-9/article.md) [wiki: arxiv-2411.18266](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.18266/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior; same group, healthy speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md)
5. <a id="ref-5"></a>Wan, V., Carmichael, J. “Polynomial Dynamic Time Warping Kernel Support Vector Machines for Dysarthric Speech Recognition with Sparse Training Data.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-853](https://doi.org/10.21437/Interspeech.2005-853). Prior; acoustic only. [wiki: isca-wan05b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wan05b_interspeech/article.md)
6. <a id="ref-6"></a>Matsumasa, H., Takiguchi, T., Ariki, Y., Li, I., Nakabayashi, T. “Integration of Metamodel and Acoustic Model for Speech Recognition.” *Proc. Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-583](https://doi.org/10.21437/Interspeech.2008-583). Prior; acoustic-only recognition, one speaker with cerebral palsy. [wiki: isca-matsumasa08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matsumasa08_interspeech/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C. “Automatic Speechreading of Impaired Speech.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> Prior; audio-visual, one speaker with hearing-loss speech. [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md) [wiki: isca-potamianos01-impaired](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01-impaired/article.md)
8. <a id="ref-8"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Concurrent; intracortical, one locked-in participant, vowels. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
9. <a id="ref-9"></a>Sharma, H. V., Hasegawa-Johnson, M. “Universal Access: Speech Recognition for Talkers with Spastic Dysarthria.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-444](https://doi.org/10.21437/Interspeech.2009-444). Concurrent; acoustic only. [concurrent] [wiki: isca-sharma09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma09_interspeech/article.md)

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
- [`components/M13/non-acoustic-speech-recognition-in-dysarthric-speakers.csv`](../../components/M13/non-acoustic-speech-recognition-in-dysarthric-speakers.csv): M13 topic "non-acoustic-speech-recognition-in-dysarthric-speakers", every candidate paper with its decision (6075 slot-filled, 157 pattern match, usual design in 10, 6 read in full)


## More reviews in Surface EMG

- [Impact of Different Speaking Modes on EMG-based Speech Recognition](../impact-of-different-speaking-modes-on-emg-based-speech-recognition/) (2009). First sentence-level recognizer of silently mouthed EMG: one practised speaker reached 30.10% error, most stayed above 80%; the practice claim is confounded with more training data.
- [Synthesizing Speech from Electromyography using Voice Transformation Techniques](../synthesizing-speech-from-electromyography-using-voice-transformation-techniques/) (2009). First speech synthesized from muscle signals (EMG) for whole sentences, 15.7% ASR error on one speaker but with pitch copied from real audio; silent-speech output stayed near-unusable.
- [A Spectral Mapping Method for EMG-based Recognition of Silent Speech](../a-spectral-mapping-method-for-emg-based-recognition-of-silent-speech/) (2010). No earlier result shares its test; later same-group systems reach 34.7% to 48.29% silent error on other sessions. Its new mapping of silent toward audible EMG helps three of four setups, not the best.
- [Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition](../impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition/) (2010). Phone-class spectral mapping is new among EMG recognizers, but its 54.52% silent error has no shared measure with prior or later results, and the gain lacks a session-wide control.
- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.
- [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/) (2008). Three-mode test, 11-site array and co-activation HMM are standard; the 86.7% mouthed rate mixes two sessions, and a held-out session gives 38.85% (MFCC SVM) on this corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
