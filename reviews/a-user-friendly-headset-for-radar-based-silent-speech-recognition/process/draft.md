# A user-friendly headset for radar-based silent speech recognition

Pouriya Amini Digehsara, João Vítor Possamai de Menezes, Christoph Wagner, Michael Bärhold, Petr Schaffer, Dirk Plettemeier, Peter Birkholz. Proc. Interspeech 2022, 4835–4839. [DOI](https://doi.org/10.21437/Interspeech.2022-10090)

## Verdict

The headset system's 76.50% held-out-session accuracy on 40 words over five speakers [[1]](#ref-1) has no matched earlier benchmark: the closest prior radar result with a held-out session is 81.79% for one speaker on 13 words with a contactless radar [[2]](#ref-2), the same group's [concurrent] taped three-antenna system reached 88.87% on 50 words for two speakers [[3]](#ref-3), and today a contactless radar reaches 91.1% on 50 words with sessions held out, for one participant [[4]](#ref-4). The one changed component is the antenna holder (M05), a 69 g 3D-printed headset that replaces adhesive tape; it is standard, because a head-worn fixture is the field's usual answer to sensor repositioning, as the authors themselves say (§1), and sEMG work had already compared a positioning mask with tape across sessions in 2005 [[5]](#ref-5). The test protocol (M12), leave-one-session-out after remounting, is right and above the radar habit of the time, but not new outside radar. The abstract's claim, that headset repositioning is "not worse" than tape, holds; reading the 8.32-point gain as better stability does not, because one speaker carries half of it (Table 3). The paper never says whether the words were voiced or mouthed, and it records audio alongside the radar (§3.2).

## Against the field, component by component

### M05 Sensors: how the face antennas are held

**Usual approach:** Five of the 7 earlier RF word or phoneme recognizers sense at a distance with no contact (Appendix), as in contactless IR-UWB [[6]](#ref-6) and FMCW radar [[2]](#ref-2); the two that put antennas on the skin come from this group and use adhesive tape [[7]](#ref-7), as did its [concurrent] 50-word study [[3]](#ref-3). The paper replaces tape with a 69 g headset holding two cheek antennas (§2).

**State of the art:** [later] (2025) contactless IR-UWB with sessions held out reaches 91.1% on 50 words, one participant [[4]](#ref-4); no later study in the Appendix reports a worn radar holder with a held-out-session test.

None of the 7 earlier RF recognizers used a head-worn mount (Appendix), but the idea is old elsewhere: the authors cite headsets for ultrasound, glasses for magnets and a gypsum mask for sEMG (§1), and Maier-Hein et al. found the mask gave "slightly more reliable across-sessions results than using tape" [[5]](#ref-5). The [concurrent] taped study had already proposed integrating the hardware "into some form of headset" [[3]](#ref-3). The headset keeps the cheek-to-cheek path, which that study found more informative than cheek-to-chin [[3]](#ref-3), so dropping the chin antenna is sound. The paper asserts that the antennas "always come to rest on the same part of the face" (§2) but never measures placement error for either holder; stability is inferred from accuracy alone. Verdict: standard; it brings radar in line with other worn sensors.

### M04 Production: voiced or mouthed

**Usual approach:** The group's [concurrent] radar study recorded voiced words and says its results "currently apply to vocalized recordings" [[3]](#ref-3); the contactless prior used silently spoken words [[6]](#ref-6).

**State of the art:** as of 2026, no radar study in the Appendix compares voiced and mouthed words under the same holder.

The paper records radar and audio "simultaneously" and segments words with MATLAB's detectSpeech (§3.2), a function that operates on audio; it never states the speaking mode. If the words were voiced and segmented from audio, the 76.50% measures a silent speech interface on speech it would not see in use<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 10 repetitions of 40 words in each of 8 sessions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Prompt labels; audio recorded alongside | Prompt labels | – | standard |
| M03 Training and adaptation | Per-speaker BiLSTM trained on 3 sessions of the same holder; no normalization or adaptation | Speaker-dependent training | – | standard |
| M04 Use-time action | Voiced or mouthed not stated | Silent articulation | – | not reported |
| M05 Sensors | 3D-printed 69 g headset holding two cheek antennas, 1–6 GHz SFCW, replacing tape | Contactless radar or RF sensing at a distance (5) | Held-out sessions: 91.1%, 50 words, one participant, contactless [[4]](#ref-4) (2025) | standard |
| M06 Processing and decoding | Magnitude of the cheek-to-cheek spectrum and its delta, one-layer BiLSTM | Spectral features with a recurrent classifier | – | standard |
| M07 Lexicon and LM | None | No lexicon or LM | – | not applicable |
| M08 Output | 40 isolated German words | Closed-set word labels | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Prompted word; segmentation by detectSpeech | Prompted labels | – | standard |
| M12 Evaluation | Leave-one-session-out after remounting, 4 sessions per holder, 5 speakers, 20 repeats of the train/validation split | Within speaker, one session (3) | Held-out sessions: 91.1%, 50 words, one participant [[4]](#ref-4) (2025) | standard |
| M13 Device and cost | Custom SFCW board at 100 Hz; 69 g headset, printable parts public | Laboratory hardware | – | standard |

## Where the claims outrun the evidence

- The gain rests on speaker 3. Per-speaker gains are 10.40, −0.61, 21.50, 7.44 and 2.87 points (Table 3)<!--calc-->; without speaker 3 the mean gain falls from 8.32 to 5.03 points, 72.74% against 67.72%<!--calc-->. With 4 of 5 speakers improving, a sign test gives p = 0.375<!--calc-->. The authors themselves stop at "not worse" (Abstract) and concede that speaker factors are "yet unknown" (§5).
- The comparison with 76.2% for sEMG and 79.5% for radar (§5) mixes vocabularies, speakers and sensors.
- The reported feature set was chosen because it "achieved the highest mean accuracy" (§4), apparently on test sessions; the choice is shared by both holders, so it inflates both levels, not the gap<!--calc-->.
- §4 gives the tape mean as 68.1%, the Abstract and Table 3 as 68.18%.
- "Convenient" rests on no reported discomfort (§5); no rating was collected.

## What the field needs next

- M05: measure antenna displacement between remounts for headset and tape, and relate it to accuracy per speaker.
- M04: record the same corpus voiced and mouthed with the headset and segment from radar alone.
- M03: add session normalization or adaptation, which recovered 76.2% to 87.1% in sEMG [[5]](#ref-5).
- M12: more speakers with counterbalanced session order and a paired test of headset against tape.

## Questions for the authors

- Were the words voiced, whispered or mouthed, and which signal did detectSpeech segment?
- In which order were headset and tape sessions recorded, and on how many days?
- Was the feature set chosen on validation or on test accuracy?

## Appendix: literature search

**Population (both topics).** Inclusion rule: recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), versions merged by title, plus every work the target cites. Excluded: acoustic sonar and ultrasonic sensing, throat microphones, neural telemetry, articulator characterization or movement detection without speech items, voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and cited works that use other signals or have no recognizer. Chronology from 2022-09: prior before 2022-03, concurrent 2022-03 to 2023-03, later after. Population: 70 candidate records, 29 included records, 17 included studies besides the target: 7 prior, 3 concurrent, 7 later. Four prior studies have no source text in the collection and are labelled from the passages that cite them: Eid and Wallace 2009 and Birkholz et al. 2018 [[3]](#ref-3), [[1]](#ref-1), Amini Digehsara et al. 2021 [[1]](#ref-1), Wang et al. 2016 [[8]](#ref-8).

**M05, rf-articulator-sensing-placement.** Inclusion rule: the population above. Whole-collection totals, not design counts: slot-filled 7,329 unique studies; keyword matches 33 unique studies, main text. Design compared: where the RF antennas sit and what holds them. Usual design: contactless at a distance, 5 of 7 prior studies (confirmed); skin-contact antennas held by tape 1; skin-contact, holder not stated 1; worn mount 0 of 7. Known-item recall in this review 1.0 (2 seeds: Shin and Seo 2016 and Wagner et al. 2022, the RF recognizers the target cites that are in the collection); stored in the topic table, 0.75 (4 seeds). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5) (sEMG, outside the population), [[4]](#ref-4).

**M12, radar-word-recognition-test-protocol.** Inclusion rule: the population above. Whole-collection totals, not design counts: slot-filled 6,960 unique studies; keyword matches 35 unique studies, main text. Design compared: whether sessions are held out and antennas remounted. Usual design: within speaker inside one session, 3 of 7 prior studies (confirmed); held-out session without remounting 1 (contactless); not stated 3; held-out session after remounting skin antennas 0 of 7. Known-item recall in this review 1.0 (same 2 seeds); stored in the topic table, 1.0 (4 seeds). Read in full: as for M05.

## References

Numbered by first citation. BibTeX in the same order and keys: [a-user-friendly-headset-for-radar-based-silent-speech-recognition.bib](a-user-friendly-headset-for-radar-based-silent-speech-recognition.bib).

1. <a id="ref-1"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835–4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
2. <a id="ref-2"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md) [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md)
3. <a id="ref-3"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [concurrent] [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md) [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md)
4. <a id="ref-4"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *IEEE/IEIE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session independent non-audible speech recognition using surface electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331–336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-contactless-silent-speech-recognition-based-on-detection-of-active-and-visible-articulators) [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
7. <a id="ref-7"></a>Birkholz, P., Stone, S., Wolf, K., Plettemeier, D. “Non-Invasive Silent Phoneme Recognition Using Microwave Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(12), 2404–2411. doi:[10.1109/TASLP.2018.2865609](https://doi.org/10.1109/TASLP.2018.2865609).
8. <a id="ref-8"></a>Hameed, H., Usman, M., Tahir, A., Hussain, A., Abbas, H., Cui, T. J., et al. “Pushing the limits of remote RF sensing by reading lips under the face mask.” *Nature Communications*, 2022, 13, 5168. doi:[10.1038/s41467-022-32231-1](https://doi.org/10.1038/s41467-022-32231-1). [concurrent] [wiki: doi-10.1038-s41467-022-32231-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-32231-1/article.md) [wiki: pmc-9452506-rflipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflipread/article.md) [wiki: pmc-9452506-rflip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9452506-rflip/article.md)
