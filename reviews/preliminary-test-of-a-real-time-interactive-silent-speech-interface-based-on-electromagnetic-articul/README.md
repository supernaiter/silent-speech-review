# Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph

Jun Wang, Ashok Samal, Jordan R. Green. Proc. 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT), 38-45, 2014. [doi:10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent phrases, two per phrase before testing | Prompted articulation with repeated samples |  | ● Standard (Live prior used one pass [@denby2011tests].) |
| M02 Teacher signal | Phrase labels typed in the interface | Prompt labels |  | ● Standard (No audio used.) |
| M03 Train / calibrate | Speaker-dependent templates, retraining on demand | Speaker-dependent training |  | ● Standard (No normalization (§5).) |
| M04 Use-time act | Silent articulation, button-triggered | Silent or overt articulation |  | ● Standard (Three-minute practice (§3.2).) |
| M05 Sensing | Wave EMA, 4 articulator sensors plus head sensor, 100 Hz | EMA coil tracking |  | ● Standard (x dropped after S01 (§4).) |
| M06 Decoding | DTW against one averaged template per phrase | HMM recognizer; DTW in 2 magnet recognizers | 4 of 12 | ● Standard (Group measured DTW at 1287.5 ms vs 0.5 ms SVM [@wang2012whole].) |
| M07 Runtime aids | Closed set of 60 phrases, no language model | Closed vocabulary |  | ● Standard (Set limited by a one-hour session (§4).) |
| M08 Output | Phrase text and synthesized speech | Text or stored audio |  | ● Standard (Voice switchable (§2.2).) |
| M09 Confirmation | None; display and playback together | None in offline recognizers; user confirmation in a live prior [@saitoh2011development] |  | ● Standard (Display and playback together (§3.2).) |
| M10 Correction | Add up to two samples or delete samples after errors | Adding samples in a live register mode [@saitoh2011development] |  | ● Standard (Effect on scores not stated.) |
| M11 Eval reference | Prompted phrase as reference | Prompt labels |  | ✕ Not reported (Scoring rule and judge not stated.) |
| M12 Evaluation | Live trials, 3 speakers, trained phrases, no trial count | Offline scoring of recorded data | 7 of 7 | ● Standard (Feature set changed after S01 (§4).) |
| M13 Hardware & limits | Wired EMA, TCP/IP to a PC, 1.403-3.086 s latency | Offline scoring of recorded data | 12 of 12 | ● Standard (Latency not decomposed (§4).) |

</details>

## Verdict

At publication the paper was level with the best live result on the same task: 96.67% to 100% on 60 trained silent phrases for three speakers at 1.403 to 3.086 s latency (Table 1) [[1]](#ref-1), against 57/60 and 60/60 for two healthy speakers (50/60 for a laryngectomee) on 60 silent phrases with DTW and playback after "a few seconds" from ultrasound and lip video [[2]](#ref-2), a test that states its denominator where this paper does not; the closest live closed-set system today reaches 98.8% on 30 commands [[3]](#ref-3) [later]. It is the first live test driven by an electromagnetic articulograph or implanted magnets (0 of 12 earlier, Appendix), but the live loop (M13) is standard because the task had already been run live with other sensors. The DTW template classifier (M06) is standard and works against the latency claim: the group had measured DTW at 1287.5 ms per word against 0.5 ms for an SVM of similar accuracy [[4]](#ref-4). The evaluation (M12) does not support the paper's x-coordinate conclusions: lower latency and lower accuracy without x are each confounded with the change of speaker, and accuracy has no trial count and no rule for phrases retrained after an error (§3.2).

## Against the field, component by component

### M13 Device and runtime: a live loop with a stated latency

**Usual approach:** All 12 earlier recognizers driven by articulography, magnets or palatal sensors scored recorded data (Appendix); the group's own timed recognizer reported 0.79 s per word on recorded sequences [[4]](#ref-4).

**State of the art:** In 2023 a phone recognized 30 user-defined commands from lip video at 98.8% with five samples per command, using a pre-trained lip encoder, and about 422 ms for feature extraction plus classification [[3]](#ref-3) [later]; signal and vocabulary differ.

The capability predates the paper: 60 silent phrases live from ultrasound and lip video [[2]](#ref-2), which the authors cite (§1), 10 silent digits live [[5]](#ref-5), and 50 lip-read phrases live at 81% with 0.161 s recognition time and voice output ending 2.15 s after the utterance, after ten registration samples per phrase and with the speaking mode unstated [[6]](#ref-6). The 1.403 to 3.086 s is not decomposed, as the authors concede (§4). Verdict: standard.

### M06 Processing: DTW against one template per phrase

**Usual approach:** HMMs lead the 12 earlier recognizers with 4 [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10); 2 magnet recognizers already matched pre-recorded templates by DTW [[11]](#ref-11), [[12]](#ref-12), and the group used SVMs [[4]](#ref-4) (Appendix). DTW also ran live before [[2]](#ref-2), [[6]](#ref-6).

**State of the art:** – on this task; in 2023 the closest live system classified pre-trained lip embeddings, 81.7% from one sample and 98.8% from five [[3]](#ref-3) [later].

The paper chooses DTW "because of its rapid execution" (§3.2), yet the group's 2012 study found 92.69% against 93.71% and 1287.5 ms against 0.5 ms per word for DTW and SVM [[4]](#ref-4), about 2,600 times slower<!--calc-->; the authors concede the point (§4). Verdict: standard.

### M12 Evaluation: live trials without a denominator

**Usual approach:** The 7 earlier word or phrase recognizers in the setting scored recorded data offline, the 3 read with rotated folds within each speaker [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10) (Appendix). The paper scores live trials on its 60 training phrases (§3.2).

**State of the art:** The 2011 ultrasound test already reported n/60 per speaker, included a laryngectomee and retested one speaker after 0, 2 and 3 weeks [[2]](#ref-2).

Two conclusions fail on the protocol. Only S01 used x (§4), so the latency drop from 3.086 s to 1.403 and 1.524 s, called "significant" without a test, and the lower accuracy with more training samples without x, both confound feature set with speaker and order; the authors themselves say more subjects are needed for the accuracy point (§4). The 96.67% equals 58 of 60 if each phrase was tested once<!--calc-->, but no trial count is given, and a misrecognized phrase could receive two more training samples (§3.2) with no statement on rescoring. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent phrases, two per phrase before testing | Prompted articulation with repeated samples | – | standard |
| M02 Training-only supervision | Phrase labels typed in the interface | Prompt labels | – | standard |
| M03 Training and adaptation | Speaker-dependent templates, retraining on demand | Speaker-dependent training | – | standard |
| M04 Use-time action | Silent articulation, button-triggered | Silent or overt articulation | – | standard |
| M05 Sensors | Wave EMA, 4 articulator sensors plus head sensor, 100 Hz | EMA coil tracking | – | standard |
| M06 Processing and decoding | DTW against one averaged template per phrase | HMM recognizer; DTW in 2 magnet recognizers (4) | – | standard |
| M07 Lexicon and LM | Closed set of 60 phrases, no language model | Closed vocabulary | – | standard |
| M08 Output | Phrase text and synthesized speech | Text or stored audio | – | standard |
| M09 Confirmation | None; display and playback together | None in offline recognizers; user confirmation in a live prior [[6]](#ref-6) | – | standard |
| M10 Correction | Add up to two samples or delete samples after errors | Adding samples in a live register mode [[6]](#ref-6) | – | standard |
| M11 Reference construction | Prompted phrase as reference | Prompt labels | – | not reported |
| M12 Evaluation | Live trials, 3 speakers, trained phrases, no trial count | Offline scoring of recorded data (7) | n/60 per speaker, 3 speakers incl. a laryngectomee, retest at 0, 2, 3 weeks, 2011 [[2]](#ref-2) | standard |
| M13 Device and cost | Wired EMA, TCP/IP to a PC, 1.403-3.086 s latency | Offline scoring of recorded data (12) | Closest live system, lip video: 98.8%, 30 commands, pre-trained encoder, 2023 [[3]](#ref-3) | standard |

## Where the claims outrun the evidence

- "To our best knowledge, this is the first conversational demo using a SSI" (§4): one participant chose among trained phrases, with no accuracy, rate or listener score.
- "Relatively short" latency (§4) is longer than the 0.161 s recognition time of the live lip reader [[6]](#ref-6) and comparable to the "few seconds" of the ultrasound system [[2]](#ref-2).
- "Feasibility" (§4) rests on trained phrases, three healthy speakers (as the authors state) and no chance level, which is 1.7%<!--calc-->.

## What the field needs next

1. M12: fixed trial counts per phrase, scored before added training samples, with the feature set held constant across speakers.
2. M13: a latency breakdown into transfer, preprocessing and classification on stated hardware.
3. M06: DTW against the group's SVM in the same live loop.

## Questions for the authors

- How many test trials per phrase entered Table 1, and were retrained phrases rescored?
- What do the latency values measure: from the end of articulation, the button press or the start of playback?

## Appendix: literature search
Setting for all three topics: recognizers that output phones, words or phrases (as text or played-back speech) from sensors that track or touch the articulators (EMA coils, magnets read by magnetometers, palatal contact or optical distance); acoustic input at test, acoustic-to-articulatory inversion, synthesis without recognition, displays, corpora, tools and reviews excluded; versions merged by title, and the Speech Communication 2013 journal version merged with [[9]](#ref-9). Live operation is also checked across ultrasound and lip imaging, EMG and neural recordings. Prior = first public before 2013-12 (target first public 2014-06, SLPAT at ACL 2014); [concurrent] 2013-12 to 2014-12; [later] after 2014-12. Prior population: 12 unique studies. Readable papers: [[7]](#ref-7), [[13]](#ref-13), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[14]](#ref-14), [[10]](#ref-10). From the target's reference list, with designs taken from their abstracts and the target's §1: [[11]](#ref-11), [[12]](#ref-12), and three same-group EMA recognizers (Wang et al. 2009, vowels; 2012a, sentences; 2013c, words), which the target describes as offline or as simulated online on recorded data. Not counted: Zlokarnik 1995 and Frankel and King 2001 (from reference lists of earlier studies, unresolved), Heracleous and Hagita 2011 (sensor unresolved), Rudzicz et al. 2012 (acoustic input). Same-group designs: [[4]](#ref-4) and the three above prior; [[15]](#ref-15) [concurrent], offline.

- **M13 / articulatory-signal-recognizer-runtime.** Inclusion rule: recognizers in the setting, classified by whether a user is tested live and whether recognizer timing is reported; live tests across signals recorded separately. Counts: 287 unique studies pattern match in the topic table (29 prior recognizers across signals before 2011-02, none timing the recognizer). At the target time: live test 0 of 12; timing reported 1 of the 7 readable ([[4]](#ref-4), recorded sequences); simulated online on recorded data 2 more (Wang 2012a, 2013c). Live closed-set tests across signals before the cut: 3 ([[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6)); [[16]](#ref-16) times decoding only. Read: [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0 (6 of 6 known live or timed systems matched by the live-operation keywords in the main text).
- **M06 / articulatory-signal-speech-recognizer.** Inclusion rule: recognizers in the setting, by recognizer family. Counts: 118 unique studies pattern match. At the target time, of 12: HMM 4, SVM 2, DTW 2, linear dynamic models 1, feed-forward network 1, unresolved 2 (Wang 2009, 2012a); DTW also compared in [[4]](#ref-4). Read: [[4]](#ref-4), [[17]](#ref-17), [[2]](#ref-2), [[6]](#ref-6); abstracts: [[11]](#ref-11), [[12]](#ref-12). Known-item recall 0.43 (3 of 7 readable flesh-point recognizers in the candidate list; 0.5 for the topic's original seeds).
- **M12 / articulator-sensor-recognizer-test-protocol.** Inclusion rule: word or phrase recognizers in the setting, by test protocol (speakers, rotated or fixed split, live test, re-attachment, chance level). Counts: 6960 slot-filled, 92 unique studies pattern match. At the target time: 7 prior; offline scoring of recorded data 7 of 7, rotated folds within speaker in the 3 read, live 0. Read: [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10), [[2]](#ref-2). Known-item recall 1.0 (7 of 7 readable flesh-point recognizers; 0.8 for the topic's original seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proceedings of the 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Target. [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
2. <a id="ref-2"></a>Denby, B., Cai, J., Roussel, P., Dreyfus, G., Crevier-Buchman, L., Pillot-Loiseau, C., et al. “Tests of an Interactive, Phrasebook-Style Post-Laryngectomy Voice-Replacement System.” *Proc. 17th International Congress of Phonetic Sciences (ICPhS XVII)*, 2011, 572-575. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS2011/OnlineProceedings/RegularSession/Denby/Denby.pdf> Prior; cited by the target; live 60-phrase silent test with DTW; best prior result on the same task.
3. <a id="ref-3"></a>Su, Z., Fang, S., Rekimoto, J. “LipLearner: Customizable Silent Speech Interactions on Mobile Devices.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*, 2023. doi:[10.1145/3544548.3581465](https://doi.org/10.1145/3544548.3581465). arXiv:[2302.05907](https://arxiv.org/abs/2302.05907). Later; live closed-set recognition on a phone; state of the art for M13 and M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices) [wiki: arxiv-2302-05907-liplearner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302-05907-liplearner/article.md) [wiki: arxiv-2302.05907](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.05907/article.md) [wiki: doi-10.1145-3544548.3581465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3544548.3581465/article.md)
4. <a id="ref-4"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Proc. Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). Prior; same group; timed recognizer on recorded EMA; deciding prior for M13, M06 and M12. [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md) [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md)
5. <a id="ref-5"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP)*, 2011. <https://www.gipsa-lab.grenoble-inp.fr/~thomas.hueber/mes_documents/Denby_et_al_ISSP_2011_Montreal.pdf> Prior; live silent digit test with DTW. [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
6. <a id="ref-6"></a>Saitoh, T. “Development of Communication Support System using Lip Reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2011)*, 2011. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Prior; live lip-reading phrase recognizer with user confirmation before output. [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
7. <a id="ref-7"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; in the population of earlier articulography recognizers. [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
8. <a id="ref-8"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Prior; in the population of earlier articulography recognizers. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
9. <a id="ref-9"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Prior; in the population of earlier articulography recognizers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
10. <a id="ref-10"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). Prior; PMA recognizer, offline folds within speaker. [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md) [wiki: isca-hofe13-mvocaspeakers](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13-mvocaspeakers/article.md)
11. <a id="ref-11"></a>Fagan, M. J., Ell, S. R., Gilbert, J. M., Sarrazin, E., Chapman, P. M. “Development of a (silent) speech recognition system for patients following laryngectomy.” *Medical Engineering & Physics*, 2008, 30(4), 419-425. doi:[10.1016/j.medengphy.2007.05.003](https://doi.org/10.1016/j.medengphy.2007.05.003). Prior; cited by the target; magnet recognizer with DTW against recorded training data (abstract).
12. <a id="ref-12"></a>Gilbert, J. M., Rybchenko, S. I., Hofe, R., Ell, S. R., Fagan, M. J., Moore, R. K., et al. “Isolated word recognition of silent speech using magnetic implants and sensors.” *Medical Engineering & Physics*, 2010, 32(10), 1189-1197. doi:[10.1016/j.medengphy.2010.08.011](https://doi.org/10.1016/j.medengphy.2010.08.011). Prior; magnet recognizer with DTW templates (abstract).
13. <a id="ref-13"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *Proc. ICSLP 2000*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). Prior; in the population of earlier articulography recognizers. [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
14. <a id="ref-14"></a>Birkholz, P., Dächert, P., Neuschaefer-Rube, C. “Advances in combined electro-optical palatography.” *Proc. Interspeech 2012*, 2012, 703-706. doi:[10.21437/Interspeech.2012-220](https://doi.org/10.21437/Interspeech.2012-220). Prior; palatal vowel classifier. [wiki: isca-birkholz12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-birkholz12_interspeech/article.md)
15. <a id="ref-15"></a>Wang, J., Samal, A., Green, J. R. “Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition.” *Proc. Interspeech 2014*, 2014, 1179-1183. doi:[10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299). Concurrent; same group; offline speaker-independent recognizer. [concurrent] [wiki: isca-wang14g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g_interspeech/article.md) [wiki: isca-wang14g-crossspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g-crossspeaker/article.md)
16. <a id="ref-16"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Prior; decoding speed only, recorded data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface) [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md)
17. <a id="ref-17"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; DTW recognition of silent words from ultrasound and lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/articulatory-signal-speech-recognizer.csv`](../../components/M06/articulatory-signal-speech-recognizer.csv): M06 topic "articulatory-signal-speech-recognizer", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 5 read in full)
- [`components/M12/articulator-sensor-recognizer-test-protocol.csv`](../../components/M12/articulator-sensor-recognizer-test-protocol.csv): M12 topic "articulator-sensor-recognizer-test-protocol", every candidate paper with its decision (6960 slot-filled, 92 pattern match, usual design in 5, 8 read in full)
- [`components/M13/articulatory-signal-recognizer-runtime.csv`](../../components/M13/articulatory-signal-recognizer-runtime.csv): M13 topic "articulatory-signal-recognizer-runtime", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Resolution limits on visual speech recognition](../resolution-limits-on-visual-speech-recognition/) (2014). Resolution sweep is standard: block sizes compared before, resilience replicated, but tracking stays at full resolution and Table 4 barely backs the 4-pixel threshold for T2.
- [Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions](../robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions/) (2014). No shared benchmark: only this group used its XM2VTS isolated-digit test. The stream weighting repeats the authors' 2007 method, and its 'significant' edge over another dynamic method is untested.
- [Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?](../which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading/) (2014). Below whole-word lip-reading on the same alphabet data (about 42% vs 83-92%); its per-talker visemes help only 2 of 4 talkers, and its 'Lee is best' ranking conflicts with its own table.
- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
