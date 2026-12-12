# HPSpeech: Silent Speech Interface for Commodity Headphones

Ruidong Zhang, Hao Chen, Devansh Agarwal, Richard Jin, Ke Li, François Guimbretière, Cheng Zhang. Proceedings of the 2023 International Symposium on Wearable Computers (ISWC '23), 2023. [doi:10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365)

## Verdict

At publication this was the first silent-command decoder that uses a consumer headphone's own loudspeakers as the emitter (Appendix), at 90.3% (10 participants, Bose QC 45) and 91.6% (8 participants, Xtream G1) on 8 music-player commands with per-user models [[1]](#ref-1), against 84.7% for the closest earlier ear-worn system on such commands, the group's ear-mounted cameras (9 participants, six of eight commands shared in function) [[2]](#ref-2)<!--calc-->; no later headphone result uses acoustic sensing, and later headphone-shaped sensors report 96% on 10 words with earmuff EMG [[3]](#ref-3) and 85.95% on 12 commands with magnetometers [[4]](#ref-4). The one changed component, the sensor (M05), is ahead by design: none of six earlier ear-worn silent-speech decoders reuses the transducers already in a headphone (Appendix). The sensing method comes from the group's EarIO [[5]](#ref-5), and the 8-command vocabulary is far smaller than those of earlier ear-worn systems [[6]](#ref-6), [[7]](#ref-7). The deployment claim outruns the hardware tested (added microphones, 50 kHz external board, noise cancellation off; Sec. 2.3, Sec. 4), and the claim of easy adaptation across headphones rests on two different participant groups and a non-significant test (Sec. 3, Sec. 3.3).

## Against the field, component by component

### M05 Sensors: the headphone's own loudspeaker as the acoustic emitter

**Usual approach:** All six earlier ear-worn decoders of silent or imagined speech (Appendix) add a sensor made for the purpose: proximity sensors in earmolds or earphones that see the ear canal deform with the jaw [[8]](#ref-8), [[9]](#ref-9), miniature cameras at the ear [[2]](#ref-2), ear-EEG [[10]](#ref-10), an earphone emitting into the ear canal [[7]](#ref-7), or two IMUs on the jaw [[6]](#ref-6). HPSpeech plays 20-24 kHz FMCW through the headphone drivers, mixed into music, and reads its reflection off the skin over the jaw joint with a microphone in the cup (Sec. 2.1, Sec. 2.3); the authors note that in-canal sensing does not fit over-ear cups (Sec. 1).

**State of the art:** In 2022 the strongest ear-worn command results used larger vocabularies: 94.8% on 100 unvoiced words from jaw IMUs (20 subjects) [[6]](#ref-6) and 10.02% WER on 32 word commands from in-canal acoustics [[7]](#ref-7). In 2024 earbud ultrasound recognised 100 unseen spelled words at 89.3% [[11]](#ref-11). The 2025 headphone-shaped results, 96% on 10 words from earmuff EMG with a random split of pooled samples from four subjects [[3]](#ref-3) and 85.95% on 12 commands from magnetometers in a shielded room [[4]](#ref-4), do not match HPSpeech's session-held-out per-user test (Sec. 3.3).

The difference is real and narrow. The processing follows EarIO, a facial-movement tracker (Sec. 2.1) [[5]](#ref-5), and the group's [concurrent] EchoSpeech applied the same principle to glasses (4.5% WER) [[12]](#ref-12). What is new is the emitter: the driver worn for music. It is repeated across two headphone models and 18 participants, with remounting between sessions and music playing (Sec. 3.2), so the verdict is ahead by design. The paper's statement that silent speech on headphones "has not been explored" (Sec. 1) is true only for acoustic sensing: its own cited C-Face built cameras into headphones, although its silent-command test used the earphone form [[2]](#ref-2). The 93.0% to 94.2% across eight microphone positions comes from three researchers on one headphone (Sec. 2.2), so "any microphone" is not shown for naive users; one side alone gives about 83% (Sec. 3.3).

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

- The abstract says sensing could be "as simple as a firmware update for ANC headsets". The tested system used added microphones because the built-in Bose microphone was inaccessible (Sec. 2.3), a Teensy 4.1 sampling at 50 kHz, and noise cancellation off, which interfered strongly when tried (Sec. 4). The authors state these limits in Sec. 4; the abstract does not. A 20-24 kHz band also reaches the 24 kHz Nyquist limit of the 48 kHz microphones the authors name, so the band as used cannot be captured by such microphones unchanged<!--calc-->.
- "HPSpeech can easily adapt to different headphones" (Sec. 3.3) rests on F(1, 16) = 0.146, p = 0.71 between two separate participant groups (10 and 8, with different age profiles; Sec. 3). Headphone and group are confounded, and a non-significant difference with 18 people is not evidence of equivalence.
- Participants were told to exaggerate mouth movements (Sec. 3.2), which the authors call a fundamental limitation (Sec. 4); no natural condition was run, and the participant who barely moved her jaw reached 67.7% (Sec. 3.3).
- No earlier system is used as a reference, although the group's C-Face reported 84.7% on a similar command set [[2]](#ref-2); the 5.6-point gain over it mixes sensor, commands, participants and protocol<!--calc-->.

## What the field needs next

- M05: run on the built-in feedback microphones at their native sampling rate with noise cancellation on; this decides the deployment claim.
- M04: test natural, non-exaggerated silent articulation against the instructed condition.
- M12: have the same participants wear both headphones and test model transfer across them.
- M11: enlarge the vocabulary toward the 32 to 100 commands of earlier ear-worn systems [[7]](#ref-7), [[6]](#ref-6) so that the sensor can be placed against them.

## Questions for the authors

- Were the 21 sessions of a participant recorded on one day, and did the same song ever play in a training and a test session?
- How does accuracy change when the signal is captured at 44.1 or 48 kHz?
- What are the per-fold accuracies, and did any participant take part in both studies?

## Appendix: literature search

- M05, topic "ear-worn-sensor-speech-production-decoding". Inclusion rule: decoders of silently articulated or imagined words or commands whose sensors are worn at, in or around the ear, any signal, dated against 2023-10 (prior before 2023-04, concurrent 2023-04 to 2024-04); the design compared is the sensing principle and whether the transducers are those built into a consumer headphone; whispered and murmured speech, perception decoding, facial tracking without speech decoding, reviews and sensors on the neck, chin, glasses or inside the mouth excluded; versions once. Counts: slot-filled 7,329 unique studies; pattern match 123 unique studies plus 1,267 main-text keyword matches; each of the 1,400 candidates decided (7 included, none first public before 2023-04); each work the target cites decided (5 included). Filtered population: 6 prior [[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2), [[10]](#ref-10), [[7]](#ref-7), [[6]](#ref-6), 1 concurrent [[13]](#ref-13), 8 later, among them [[11]](#ref-11), [[14]](#ref-14), [[3]](#ref-3), [[4]](#ref-4). Prior designs: proximity sensors at the ear canal 2, cameras 1, ear-EEG 1, in-canal acoustics 1, jaw IMU 1; transducers built into a headphone 0 of 6 (confirmed). Read at the matching passage: [[2]](#ref-2); the other priors decided from their abstracts. Known-item recall 1.0 (3 known items).

## References

Numbered by first citation. BibTeX in the same order and keys: [hpspeech-silent-speech-interface-for-commodity-headphones.bib](hpspeech-silent-speech-interface-for-commodity-headphones.bib).

1. <a id="ref-1"></a>Zhang, R., Chen, H., Agarwal, D., Jin, R., Li, K., Guimbretière, F., et al. “HPSpeech: Silent Speech Interface for Commodity Headphones.” *Proceedings of the 2023 International Symposium on Wearable Computers*, 2023, 60-65. doi:[10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365). [wiki: doi-10.1145-3594738.3611365](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3594738.3611365/article.md)
2. <a id="ref-2"></a>Chen, T., Steeper, B., Alsheikh, K., Tao, S., Guimbretière, F., Zhang, C. “C-Face: Continuously Reconstructing Facial Expressions by Deep Learning Contours of the Face with Ear-mounted Miniature Cameras.” *Proceedings of the 33rd Annual ACM Symposium on User Interface Software and Technology (UIST '20)*, 2020, 112-125. doi:[10.1145/3379337.3415879](https://doi.org/10.1145/3379337.3415879).
3. <a id="ref-3"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *arXiv preprint*, 2025. arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md)
4. <a id="ref-4"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-with-wearable-magnetometers) [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
5. <a id="ref-5"></a>Li, K., Zhang, R., Liang, B., Guimbretière, F., Zhang, C. “EarIO: A Low-Power Acoustic Sensing Earable for Continuously Tracking Detailed Facial Movements.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(2), 62. doi:[10.1145/3534621](https://doi.org/10.1145/3534621).
6. <a id="ref-6"></a>Srivastava, T., Khanna, P., Pan, S., Nguyen, P., Jain, S. “MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(3), 1-26. doi:[10.1145/3550281](https://doi.org/10.1145/3550281).
7. <a id="ref-7"></a>Jin, Y., Gao, Y., Xu, X., Choi, S., Li, J., Liu, F., et al. “EarCommand: "Hearing" Your Silent Speech Commands In Ear.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(2), 57. doi:[10.1145/3534613](https://doi.org/10.1145/3534613). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/earcommand-hearing-your-silent-speech-commands-in-ear)
8. <a id="ref-8"></a>Sahni, H., Bedri, A., Reyes, G., Thukral, P., Guo, Z., Starner, T., et al. “The Tongue and Ear Interface: A Wearable System for Silent Speech Recognition.” *Proceedings of the 2014 ACM International Symposium on Wearable Computers (ISWC '14)*, 2014, 47-54. doi:[10.1145/2634317.2634322](https://doi.org/10.1145/2634317.2634322).
9. <a id="ref-9"></a>Bedri, A., Sahni, H., Thukral, P., Starner, T., Byrd, D., Presti, P., et al. “Toward Silent-Speech Control of Consumer Wearables.” *Computer*, 2015, 48(10), 54-62. doi:[10.1109/MC.2015.310](https://doi.org/10.1109/MC.2015.310).
10. <a id="ref-10"></a>Kaongoen, N., Choi, J., Jo, S. “Speech-imagery-based brain-computer interface system using ear-EEG.” *Journal of Neural Engineering*, 2021, 18(1), 016023. doi:[10.1088/1741-2552/abd10e](https://doi.org/10.1088/1741-2552/abd10e).
11. <a id="ref-11"></a>Dong, X., Chen, Y., Nishiyama, Y., Sezaki, K., Wang, Y., Christofferson, K., et al. “ReHEarSSE: Recognizing Hidden-in-the-Ear Silently Spelled Expressions.” *Proceedings of the CHI Conference on Human Factors in Computing Systems*, 2024. doi:[10.1145/3613904.3642095](https://doi.org/10.1145/3613904.3642095). [later]
12. <a id="ref-12"></a>Zhang, R., Li, K., Hao, Y., Wang, Y., Lai, Z., Guimbretière, F., et al. “EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*, 2023, 852. doi:[10.1145/3544548.3580801](https://doi.org/10.1145/3544548.3580801). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic)
13. <a id="ref-13"></a>Sun, X., Xiong, J., Feng, C., Li, H., Wu, Y., Fang, D., et al. “EarSSR: Silent Speech Recognition via Earphones.” *IEEE Transactions on Mobile Computing*, 2024, 23(8), 8493-8507. doi:[10.1109/TMC.2024.3356719](https://doi.org/10.1109/TMC.2024.3356719). [concurrent]
14. <a id="ref-14"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors.” *Sensors*, 2024, 24(22), 7368. doi:[10.3390/s24227368](https://doi.org/10.3390/s24227368). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi) [wiki: doi-10.3390-s24227368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24227368/article.md)
