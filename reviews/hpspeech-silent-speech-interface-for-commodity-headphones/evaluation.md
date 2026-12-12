Evaluator: a language model separate from the writer

# Evaluation: HPSpeech (doi:10.1145/3594738.3611365, ISWC '23)

Sources checked: the wiki text of the target (`papers/doi-10.1145-3594738.3611365/source/text.txt`, ISWC '23 version, pp. 60-65, sha256 954ad800...); the wiki texts of Tang 2025 (arXiv 2504.13921), Dash 2025 (bioRxiv 10.1101/2025.08.04.668236), M2Silent (10.1145/3706598.3714174) and HEar-ID (arXiv 2512.16518); the author-hosted PDF of EarSSR (TMC 2024); the ReHEarSSE abstract; Crossref records for the cited DOIs; arXiv API searches.

Version and identifiers: the wiki text is the ISWC '23 article itself. Crossref gives online publication 2023-10-08, pp. 60-65. The arXiv API returns no records for "HPSpeech" or EchoSpeech in titles, and a web search finds no preprint. So the first public date is 2023-10-08, and the empty `arxiv_id` in the JSON is correct. All DOIs I checked (target, C-Face pages 112-125 per the target's reference list, MuteIt, EchoSpeech, ReHEarSSE, Kaongoen 2021, Igarashi 2024, EarSSR) match their titles, venues and years.

Gates: check_review.py reports 0 FAIL and 1 WARN (read budget, 11 versus 8), with a body of 6,837 characters. No banned words appear before the Appendix or in the JSON.

Numbers I verified against the target: 90.3% (SD 8.8%, 10 participants), 91.6% (SD 4.1%, 8 participants), F(1,16) = 0.146, p = 0.71, ages 21.7 and 27.0, P09 at 67.7%, one side at about 83%, 93.0% to 94.2% across 8 positions from three researchers on the Razer Kraken, LOPO 46.9%, 80.0% after 4 sessions, 20-24 kHz FMCW, Teensy 4.1, 50 kHz, below 75 dB, ANC off, 21 sessions with 10-fold cross-validation over 20 sessions. The quotes "has not been explored", "can easily adapt to different headphones" and "as simple as a firmware update for ANC headsets" are exact. Against their sources: Tang 96% (10 words, 4 subjects, random 80/20 split, "headphone earmuffs") and Dash 85.95% (SD 6.56%, 9 participants, 12 commands, MSR) are correct. ReHEarSSE (89.3% on 100 unseen words) and EarSSR (published online 2024-01-22, so [concurrent] is right) are also correct. The C-Face figure of 84.7% (SD 7.8%) and its command list match the quoted passage in notes.json: six of eight commands are shared in function (play, stop, next, previous, volume up, volume down).

## Findings

1. **Major. The deciding prior for M05 `ahead` was judged from its abstract, and the identical concurrent design is missing from the body.**
   - **Text at fault:**
     - "none of six earlier ear-worn silent-speech decoders reuses the transducers already in a headphone (Appendix)"
     - "an earphone emitting into the ear canal [[7]]"
     - Appendix: "the other priors decided from their abstracts"
   - **Evidence:**
     - The question that decides `ahead` by design is whether any prior's emitter is a stock earphone or headphone driver. EarCommand [7] is the only prior acoustic-reflection ear-worn decoder, and its emitter is an earphone speaker. Whether that speaker is a stock earbud driver or a purpose-built unit is not stated in its abstract. I could not get the full text (the ACM DL returned 403, and Unpaywall has no open copy). HEar-ID (arXiv 2512.16518, Sec. 2.1) calls it "a custom earbud emitting an FMCW chirp", which is secondary but supports the verdict.
     - Under rules.txt, "ahead" needs "the deciding priors read". Only C-Face was read, and C-Face does not decide the transducer question.
     - EarSSR [13] (received 15 Dec 2022, online 22 Jan 2024, so concurrent) uses the same design as HPSpeech on earphones. Its abstract says "We utilize the built-in microphone and speaker of an earphone", and its implementation section (Sec. VI-A) describes "attaching a cheap low-end microphone chip ... to the front side of the earphone's speaker" because the in-ear microphones of the AirPods Pro and Bose QC were inaccessible. That is the same "own speaker plus added microphone" arrangement as HPSpeech. EarSSR also states: "EarCommand [27] is the first to implement acoustic sensing on earphones for silent speech recognition."
   - **Fix:**
     - Read EarCommand's implementation section, or at least state the basis for its hardware, before keeping `ahead`.
     - Narrow the claim to what holds: the first use of an over-ear headphone's own drivers, sensing the TMJ outside the ear canal.
     - Add one sentence to the M05 section: "[concurrent] EarSSR [13] used the same arrangement on earphones, the earphone's own speaker with an added microphone."

2. **Major. "Today" misses the most comparable later headphone-form result.**
   - **Text at fault:**
     - Standing `today`: "headphone-shaped EMG earmuffs 96% ...; magnetometer headphones 85.95% on 12 commands"
     - The Verdict's first sentence, and the State of the art line for M05
   - **Evidence:**
     - Dash 2025, which the writer read, opens by comparing against QuietSync (Srivastava et al., 2024, "Whispering Wearables", ACM ICMI 2024). QuietSync has a headphone form factor with ExG and IMUs around the ears. It is user-dependent, evaluated on 9 users and 12 commands, and Dash calls it "state-of-the-art wearable headphones".
     - The Microsoft Research abstract reports 94.2% on 12 commands for 9 participants. Dash quotes "about 80%" for ExG alone, rising by more than 10 points with IMUs.
     - QuietSync is per-user, like HPSpeech. That makes it closer in protocol than Tang's random split of four pooled subjects, and it is higher than the 85.95% the review names.
   - **Fix:** Add QuietSync (ICMI 2024, [later]) to `today`, the Verdict sentence and the M05 State of the art line. Give its own conditions: headphone with ExG and IMU, 12 commands, 9 users, user-dependent. Check its DOI and figure against the paper.

3. **Minor. The prior population omits ear-worn unvoiced decoders from the MuteIt group, so the denominator is too small.**
   - **Text at fault:** "All six earlier ear-worn decoders", "0 of 6"
   - **Evidence:** JawSense (Srivastava et al., HotMobile 2021, "Recognizing Unvoiced Sound Using a Low-Cost Ear-Worn System") appears in the reference list of WhisperMask (arXiv 2408.12500, in the wiki). The Unvoiced poster (SenSys 2022 poster track; the full paper is SenSys 2024) is listed on the Stony Brook and SUNY research pages. Both are ear-worn jaw-motion sensors, so neither reuses headphone transducers and the verdict stands. But the population is not exhaustive, and the writer lessons require counting the same group's earlier designs.
   - **Fix:** Decide both, and update the count to "0 of N" with the jaw-IMU or accelerometer count raised to match.

4. **Minor. Prior reuse of commodity speakers on other devices, and the authors' own priority claim, are not acknowledged.**
   - **Text at fault:** "What is new is the emitter: the driver worn for music."
   - **Evidence:**
     - EchoWhisper (IMWUT 2020) and SoundLip (IMWUT 2021) used a smartphone's built-in speaker and microphone for acoustic silent speech. EarSSR (Sec. II-A) and M2Silent (Sec. 2.1.1) both cite them. So the idea of reusing a commodity device's own transducers predates HPSpeech; what is new is the headphone form factor and the TMJ target.
     - The authors make the priority claim themselves in Sec. 1: "To the best of our knowledge, HPSpeech is the first work to implement SSI by utilizing the acoustic sensors that are already embedded into many off-the-shelf headphones". Their first contribution is "We are the first to demonstrate the feasibility to recognize silent speech by detecting the TMJ movement using active acoustic sensing."
   - **Fix:** Quote and credit the authors' claim with its section, then state that the review confirms it for headphones only. Add one clause noting that smartphone systems already reused built-in speakers for this purpose.

5. **Minor. The abstract does acknowledge modified hardware.**
   - **Text at fault:** "The authors state these limits in Sec. 4; the abstract does not."
   - **Evidence:** The abstract reads: "While our tests use modified commodity hardware (both with and without active noise cancellation), our results show that sensing the movement of the TMJ could be as simple as a firmware update ...". What the abstract leaves out is the added microphones, the 50 kHz external board, and that ANC was switched off. The parenthesis refers to the headphone types (the Bose has ANC, the Xtream G1 does not) and could be misread as ANC having been on during tests (Sec. 3.2: "Active noise cancellation was not turned on").
   - **Fix:** "The abstract concedes 'modified commodity hardware' but not the added microphones, the 50 kHz board or that noise cancellation was off; its 'both with and without active noise cancellation' refers to the headphone models, not to the test condition (Sec. 3.2, Sec. 4)."

6. **Minor. The Nyquist sentence is stated as fact and does not credit the authors.**
   - **Text at fault:** "so the band as used cannot be captured by such microphones unchanged<!--calc-->"
   - **Evidence:** At 48 kHz, 20-24 kHz lies just below Nyquist, and part of it is lost to anti-alias roll-off. At 44.1 kHz most of the band is lost. In Sec. 4 the authors themselves attribute the ANC interference to the sampling-rate mismatch: "HPSpeech uses 50kHz while common microphones usually use 44.1kHz or 48kHz".
   - **Fix:** "The 20-24 kHz band lies at or above the Nyquist limit of the 44.1 or 48 kHz microphones the authors name, so the band would need to be lowered or the microphones resampled; the authors themselves link the ANC interference to this mismatch (Sec. 4)<!--calc-->."

7. **Minor. `short` claims a lead that the standing basis says is not matched.**
   - **Text at fault:** `short`: "about 90% on 8 music commands, above an earlier ear-camera system (84.7%)"
   - **Evidence:** `basis` says "the 5.6-point lead is not a matched comparison". Earlier ear-worn systems also reported higher accuracy on harder tasks: MuteIt has 94.8% on 100 words.
   - **Fix:** "First silent-command interface using a headphone's own speakers: about 90% on 8 music commands with per-user models, but with exaggerated mouthing, added microphones and noise cancellation off."

8. **Minor. The EchoSpeech figure lacks its condition.**
   - **Text at fault:** "the group's [concurrent] EchoSpeech applied the same principle to glasses (4.5% WER)"
   - **Evidence:** In the EchoSpeech abstract, 4.5% is the WER on 31 isolated commands; 6.1% is for connected digits.
   - **Fix:** "(4.5% WER on 31 commands)".

9. **Minor. The JSON `en` fields contradict the paper.**
   - **Text at fault:** `"speaker": "Not stated"`, `"session": "Not stated"`, `"mode": "Not stated"`, and empty `task`, `vocabulary`, `key_result`
   - **Evidence:** Sec. 3.3 trains user-dependent models and tests on held-out session pairs, with remounting between sessions. Sec. 2.1 says evaluation was offline. Sec. 3.1 gives the 8 commands.
   - **Fix:** Fill these fields: speaker-dependent; held-out sessions with remount, same day not stated; offline; 8 music-player commands; 90.3% and 91.6%.

Not findings:
- The C-Face 84.7% figure and its earphone form, and the Tang 96% and Dash 85.95% figures with their conditions and years, are correct.
- The Concurrent and Later labels for EchoSpeech (2023-04-19, within the window), EarSSR, ReHEarSSE, Igarashi, Tang and Dash are correct.
- There is no arXiv version of the target.
- The M12 section is absent, as required.

Count: 9 findings (2 major, 7 minor).
