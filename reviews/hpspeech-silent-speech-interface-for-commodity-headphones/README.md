# HPSpeech: Silent Speech Interface for Commodity Headphones

Ruidong Zhang, Hao Chen, Devansh Agarwal, Richard Jin, Ke Li, François Guimbretière, Cheng Zhang. Proceedings of the 2023 International Symposium on Wearable Computers (ISWC '23), 2023. [doi:10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent commands, 21 sessions per user | Prompted silent commands |  | ● Standard (Remount between sessions; first session practice.) |
| M02 Teacher signal | Command labels | Class labels |  | ● Standard (No audio or other training-only signal.) |
| M03 Train / calibrate | Per-user models; cross-user model fine-tuned | Per-user training |  | ● Standard (Cross-user model alone 46.9%; four sessions of fine-tuning reach 80.0%.) |
| M04 Use-time act | Exaggerated silent articulation | Silent articulation |  | ● Standard (Exaggeration instructed; authors call it a fundamental limitation.) |
| M05 Sensing | Headphone drivers emit 20-24 kHz FMCW; added cup microphones | Purpose-built ear sensors | 6 of 6 | ▲ Ahead (No earlier ear-worn decoder uses an over-ear headphone's own transducers; concurrent earphone work used the earphone's speaker; built-in microphones not yet used.) |
| M06 Decoding | Echo profiles, ResNet-18 classifier | Reflection profiles with a CNN |  | ● Standard (Processing taken from EarIO.) |
| M07 Runtime aids | None, closed set | None |  | ● Standard (Closed set of 8 commands.) |
| M08 Output | Command label | Class label |  | ● Standard (Offline classification.) |
| M09 Confirmation | None, offline | None |  | – Not applicable (No online use.) |
| M10 Correction | None, offline | None |  | – Not applicable (No online use.) |
| M11 Eval reference | 8 music-player commands | Prompted labels |  | ● Standard (Similar to the group's earlier camera set.) |
| M12 Evaluation | 10-fold over held-out session pairs | Held-out sessions |  | ● Standard (Headphones compared across separate participant groups.) |
| M13 Hardware & limits | Teensy 4.1 at 50 kHz, offline; ANC off | Laboratory hardware |  | ● Standard (Signal below 75 dB; some audible leakage reported.) |

</details>

## Verdict

At publication this was the first silent-command decoder that uses an over-ear headphone's own loudspeakers, sensing the jaw joint outside the ear canal (Appendix), at 90.3% (10 participants, Bose QC 45) and 91.6% (8 participants, Xtream G1) on 8 music-player commands with per-user models [[1]](#ref-1), against 84.7% for the closest earlier ear-worn system on such commands, the group's ear-mounted cameras (9 participants, six of eight commands shared in function) [[2]](#ref-2)<!--calc-->; no later headphone result uses acoustic sensing, and later headphone-shaped sensors report 94.2% on 12 commands with an IMU plus electrodes [[3]](#ref-3), 96% on 10 words with earmuff EMG [[4]](#ref-4) and 85.95% on 12 commands with magnetometers [[5]](#ref-5). The one changed component, the sensor (M05), is ahead by design: none of seven earlier ear-worn silent-speech decoders uses the transducers built into an over-ear headphone (Appendix), while the [concurrent] EarSSR used an earphone's own speaker with an added microphone in the ear canal [[6]](#ref-6). The 8-command vocabulary is far smaller than those of earlier ear-worn systems [[7]](#ref-7), [[8]](#ref-8). The deployment claim outruns the hardware tested (Sec. 2.3, Sec. 3.2, Sec. 4), and easy adaptation across headphones rests on two different participant groups (Sec. 3, Sec. 3.3).

## Against the field, component by component

### M05 Sensors: the headphone's own loudspeaker as the acoustic emitter

**Usual approach:** All seven earlier ear-worn decoders of silent or imagined speech (Appendix) add a sensor made for the purpose: proximity sensors that see the ear canal deform with the jaw [[9]](#ref-9), [[10]](#ref-10), cameras at the ear [[2]](#ref-2), ear-EEG [[11]](#ref-11), jaw motion sensors [[12]](#ref-12), [[7]](#ref-7), or a custom earbud emitting into the ear canal [[8]](#ref-8), as a later paper describes its hardware [[13]](#ref-13). HPSpeech plays 20-24 kHz FMCW through the headphone drivers, mixed into music, and reads its reflection off the skin over the jaw joint with a microphone in the cup (Sec. 2.1, Sec. 2.3).

**State of the art:** In 2022 the best ear-worn command results used larger vocabularies: 94.8% on 100 unvoiced words from jaw IMUs (20 subjects) [[7]](#ref-7) and 10.02% WER on 32 commands from in-canal acoustics [[8]](#ref-8); in 2024 earbud ultrasound reached 89.3% on 100 unseen spelled words [[14]](#ref-14). Later headphone-shaped systems: QuietSync (IMU plus electrodes) reports 94.2% on 12 commands for 9 participants [[3]](#ref-3), about 80% for its headphone form, user-dependent, per [[5]](#ref-5); earmuff EMG 96% on 10 words from a random split of four subjects [[4]](#ref-4); magnetometers 85.95% on 12 commands in a shielded room [[5]](#ref-5). None matches HPSpeech's session-held-out test (Sec. 3.3).

The difference is real and narrow. The authors' priority claim for headphones (Sec. 1) holds for over-ear headphones only (Appendix). Smartphone systems had used a device's own speaker for silent speech [[15]](#ref-15), the [concurrent] EarSSR did so on earphones, attaching a microphone at the speaker [[6]](#ref-6), and the processing follows EarIO (Sec. 2.1) [[16]](#ref-16), as does the group's [concurrent] EchoSpeech on glasses (4.5% WER on 31 commands) [[17]](#ref-17). It holds across two headphone models and 18 participants (Sec. 3.2): ahead by design. The claim that silent speech on headphones "has not been explored" (Sec. 1) holds only for acoustic sensing: C-Face built cameras into headphones, though its silent-command test used earphones [[2]](#ref-2). Microphone position (93.0% to 94.2%) was tested only on three researchers (Sec. 2.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent commands, 21 sessions per user | Prompted silent commands | – | standard |
| M02 Training-only supervision | Command labels | Class labels | – | standard |
| M03 Training and adaptation | Per-user models; cross-user model fine-tuned | Per-user training | – | standard |
| M04 Use-time action | Exaggerated silent articulation | Silent articulation | – | standard |
| M05 Sensors | Headphone drivers emit 20-24 kHz FMCW; added cup microphones | Purpose-built ear sensors (6) | 84.7%, 8 music commands, ear cameras [[2]](#ref-2) | ahead |
| M06 Processing and decoding | Echo profiles, ResNet-18 classifier | Reflection profiles with a CNN | – | standard |
| M07 Lexicon and LM | None, closed set | None | – | standard |
| M08 Output | Command label | Class label | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | 8 music-player commands | Prompted labels | – | standard |
| M12 Evaluation | 10-fold over held-out session pairs | Held-out sessions | – | standard |
| M13 Device and cost | Teensy 4.1 at 50 kHz, offline; ANC off | Laboratory hardware | – | standard |

## Where the claims outrun the evidence

- The abstract concedes "modified commodity hardware" but not the added microphones (the built-in Bose microphone was inaccessible, Sec. 2.3), the 50 kHz Teensy board or that noise cancellation was off (Sec. 3.2); its "with and without active noise cancellation" names headphone models, yet it calls sensing "as simple as a firmware update for ANC headsets". The 20-24 kHz band lies at or above the Nyquist limit of the 44.1 or 48 kHz microphones the authors name, so the band would have to be lowered or the sampling changed; the authors themselves link the interference they saw with noise cancellation to this mismatch (Sec. 4)<!--calc-->.
- "HPSpeech can easily adapt to different headphones" (Sec. 3.3) rests on F(1, 16) = 0.146, p = 0.71 between two separate participant groups (10 and 8, with different age profiles; Sec. 3). Headphone and group are confounded, and a non-significant difference with 18 people is not evidence of equivalence.
- Exaggerated mouthing was instructed (Sec. 3.2) and is a limitation the authors concede (Sec. 4); no natural condition was run, and the participant who barely moved her jaw reached 67.7% (Sec. 3.3).
- No earlier system is used as a reference, although C-Face reported 84.7% on a similar command set [[2]](#ref-2); the 5.6-point gain mixes sensor, commands, participants and protocol<!--calc-->.

## What the field needs next

- M05: run on the built-in feedback microphones at their native sampling rate with noise cancellation on; this decides the deployment claim.
- M04: test natural, non-exaggerated silent articulation against the instructed condition.
- M12: have the same participants wear both headphones and test model transfer across them.
- M11: enlarge the vocabulary toward the 32 to 100 commands of earlier ear-worn systems [[8]](#ref-8), [[7]](#ref-7).

## Questions for the authors

- Were the 21 sessions of a participant recorded on one day, and did the same song ever play in a training and a test session?
- How does accuracy change when the signal is captured at 44.1 or 48 kHz?
- What are the per-fold accuracies, and did any participant take part in both studies?

## Appendix: literature search

- M05, topic "ear-worn-sensor-speech-production-decoding". Inclusion rule: decoders of silently articulated or imagined words or commands whose sensors are worn at, in or around the ear, any signal, dated against 2023-10 (prior before 2023-04, concurrent 2023-04 to 2024-04); the design compared is the sensing principle and whether the transducers are those built into a consumer headphone; whispered and murmured speech, perception decoding, facial tracking without speech decoding, smartphones, reviews and sensors on the neck, chin, glasses or inside the mouth excluded; versions once. Counts: slot-filled 7,329 unique studies; pattern match 123 unique studies plus 1,267 main-text keyword matches; each of the 1,400 candidates decided (7 included, none first public before 2023-04); each work the target cites decided (5 included), plus the earlier ear-worn work of the MuteIt group. Filtered population: 7 prior [[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2), [[11]](#ref-11), [[12]](#ref-12), [[8]](#ref-8), [[7]](#ref-7) (MuteIt's 2022 demonstration counted with it), 1 concurrent [[6]](#ref-6), 9 later, among them [[14]](#ref-14), [[3]](#ref-3), [[18]](#ref-18), [[4]](#ref-4), [[5]](#ref-5), [[13]](#ref-13). Prior designs: proximity sensors at the ear canal 2, cameras 1, ear-EEG 1, in-canal acoustics 1, jaw motion sensors 2; transducers built into an over-ear headphone 0 of 7 (confirmed). Read at the matching passage: [[2]](#ref-2), [[6]](#ref-6); the other priors decided from their abstracts. Known-item recall 1.0 (3 known items).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, R., Chen, H., Agarwal, D., Jin, R., Li, K., Guimbretière, F., et al. “HPSpeech: Silent Speech Interface for Commodity Headphones.” *Proceedings of the 2023 International Symposium on Wearable Computers*, 2023, 60-65. doi:[10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365). [wiki: doi-10.1145-3594738.3611365](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3594738.3611365/article.md)
2. <a id="ref-2"></a>Chen, T., Steeper, B., Alsheikh, K., Tao, S., Guimbretière, F., Zhang, C. “C-Face: Continuously Reconstructing Facial Expressions by Deep Learning Contours of the Face with Ear-mounted Miniature Cameras.” *Proceedings of the 33rd Annual ACM Symposium on User Interface Software and Technology (UIST '20)*, 2020, 112-125. doi:[10.1145/3379337.3415879](https://doi.org/10.1145/3379337.3415879).
3. <a id="ref-3"></a>Srivastava, T., Winters, R. M., Gable, T. M., Wang, Y., LaScala, T., Tashev, I. “Whispering Wearables: Multimodal Approach to Silent Speech Recognition with Head-Worn Devices.” *Proceedings of the 26th International Conference on Multimodal Interaction (ICMI '24)*, 2024, 214-223. doi:[10.1145/3678957.3685720](https://doi.org/10.1145/3678957.3685720). [later]
4. <a id="ref-4"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *arXiv preprint*, 2025. arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md)
5. <a id="ref-5"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-with-wearable-magnetometers) [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
6. <a id="ref-6"></a>Sun, X., Xiong, J., Feng, C., Li, H., Wu, Y., Fang, D., et al. “EarSSR: Silent Speech Recognition via Earphones.” *IEEE Transactions on Mobile Computing*, 2024, 23(8), 8493-8507. doi:[10.1109/TMC.2024.3356719](https://doi.org/10.1109/TMC.2024.3356719). [concurrent]
7. <a id="ref-7"></a>Srivastava, T., Khanna, P., Pan, S., Nguyen, P., Jain, S. “MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(3), 1-26. doi:[10.1145/3550281](https://doi.org/10.1145/3550281).
8. <a id="ref-8"></a>Jin, Y., Gao, Y., Xu, X., Choi, S., Li, J., Liu, F., et al. “EarCommand: "Hearing" Your Silent Speech Commands In Ear.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(2), 57. doi:[10.1145/3534613](https://doi.org/10.1145/3534613). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/earcommand-hearing-your-silent-speech-commands-in-ear)
9. <a id="ref-9"></a>Sahni, H., Bedri, A., Reyes, G., Thukral, P., Guo, Z., Starner, T., et al. “The Tongue and Ear Interface: A Wearable System for Silent Speech Recognition.” *Proceedings of the 2014 ACM International Symposium on Wearable Computers (ISWC '14)*, 2014, 47-54. doi:[10.1145/2634317.2634322](https://doi.org/10.1145/2634317.2634322).
10. <a id="ref-10"></a>Bedri, A., Sahni, H., Thukral, P., Starner, T., Byrd, D., Presti, P., et al. “Toward Silent-Speech Control of Consumer Wearables.” *Computer*, 2015, 48(10), 54-62. doi:[10.1109/MC.2015.310](https://doi.org/10.1109/MC.2015.310).
11. <a id="ref-11"></a>Kaongoen, N., Choi, J., Jo, S. “Speech-imagery-based brain-computer interface system using ear-EEG.” *Journal of Neural Engineering*, 2021, 18(1), 016023. doi:[10.1088/1741-2552/abd10e](https://doi.org/10.1088/1741-2552/abd10e).
12. <a id="ref-12"></a>Khanna, P., Srivastava, T., Pan, S., Jain, S., Nguyen, P. “JawSense: Recognizing Unvoiced Sound using a Low-cost Ear-worn System.” *Proceedings of the 22nd International Workshop on Mobile Computing Systems and Applications (HotMobile '21)*, 2021. doi:[10.1145/3446382.3448363](https://doi.org/10.1145/3446382.3448363).
13. <a id="ref-13"></a>Dong, X., Xu, L., He, L., Han, Z., Christofferson, K., Chen, Y., et al. “Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning.” *Adjunct Proceedings of UbiComp/ISWC 2025 (UbiComp Companion '25), poster*, 2025. doi:[10.1145/3714394.3754429](https://doi.org/10.1145/3714394.3754429). arXiv:[2512.16518](https://arxiv.org/abs/2512.16518). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult) [wiki: arxiv-2512.16518](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.16518/article.md)
14. <a id="ref-14"></a>Dong, X., Chen, Y., Nishiyama, Y., Sezaki, K., Wang, Y., Christofferson, K., et al. “ReHEarSSE: Recognizing Hidden-in-the-Ear Silently Spelled Expressions.” *Proceedings of the CHI Conference on Human Factors in Computing Systems*, 2024. doi:[10.1145/3613904.3642095](https://doi.org/10.1145/3613904.3642095). [later]
15. <a id="ref-15"></a>Gao, Y., Jin, Y., Li, J., Choi, S., Jin, Z. “EchoWhisper: Exploring an Acoustic-based Silent Speech Interface for Smartphone Users.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2020, 4(3), 1-27. doi:[10.1145/3411830](https://doi.org/10.1145/3411830).
16. <a id="ref-16"></a>Li, K., Zhang, R., Liang, B., Guimbretière, F., Zhang, C. “EarIO: A Low-Power Acoustic Sensing Earable for Continuously Tracking Detailed Facial Movements.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(2), 62. doi:[10.1145/3534621](https://doi.org/10.1145/3534621).
17. <a id="ref-17"></a>Zhang, R., Li, K., Hao, Y., Wang, Y., Lai, Z., Guimbretière, F., et al. “EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*, 2023, 852. doi:[10.1145/3544548.3580801](https://doi.org/10.1145/3544548.3580801). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic)
18. <a id="ref-18"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors.” *Sensors*, 2024, 24(22), 7368. doi:[10.3390/s24227368](https://doi.org/10.3390/s24227368). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi) [wiki: doi-10.3390-s24227368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24227368/article.md)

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
- [`components/M05/ear-worn-sensor-speech-production-decoding.csv`](../../components/M05/ear-worn-sensor-speech-production-decoding.csv): M05 topic "ear-worn-sensor-speech-production-decoding", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Acoustic, whisper & wearable motion sensors

- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.
- [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/) (2023). WESPER cuts cloud-ASR WER on whisper from 44.7% to 26.7%, with no shared test against earlier converters; pair-free training was not new, and a recognizer fine-tuned on whisper gets 13.8%.
- [Decoding Semantics from Dynamic Brain Activation Patterns: From Trials to Task in EEG/MEG Source Space](../decoding-semantics-from-dynamic-brain-activation-patterns-from-trials-to-task-in-eeg/) (2024). No earlier result shares its measure: semantic categories of read words decode below 0.55 AUC from source-space EEG/MEG, and repeated words across folds leave category and word identity unseparated.
- [Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding](../transcranial-magnetic-stimulation-facilitates-neural-speech-decoding/) (2024). Reports only Bayes factors for differences between stimulation sites, with no absolute decoding accuracy; 2 of 14 tests reach 3, so the claim that TMS helps decoding is not shown.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor and decoder: one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.
- [Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables](../unvoiced-designing-an-llm-assisted-unvoiced-user-interface-using-earables/) (2024). Twin-IMU earable captures jaw motion during unvoiced speech; spectrograms are transcribed by Whisper and gaps filled by GPT-4, giving 93-99% task completion and 0.07-0.14 WER across 19 users.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
