Evaluator: a language model separate from the writer

# Evaluation of the revised NasoVoce review (nasovoce.md, verdict.json, slots.json, nasovoce.bib)

Checked against: target arXiv 2603.10324v1 (wiki source text and PDF; Figs. 7, 8 and 9 rendered at 600 dpi and read point by point), Whisphone (arXiv 2501.01636), WhisperMask (arXiv 2408.12500, Fig. 14 rendered), Nakajima 2006 (Table 1), Jou 2004, Graciarena 2004 (Tables 1 and 3), Tajiri 2015 (Sec. 4.1), the V-Speech 2018 record (public abstract; the article is closed access), the M05/M12 audits, and registry/arXiv lookups for every DOI and arXiv ID.

## Check 1: numbers and plot readings

Fig. 7 readings at 600 dpi (WER, %):

| Panel | Channel | 20 dB | 10 dB | 0 dB | -10 dB |
|---|---|---|---|---|---|
| Whisper | Mic | 4.5 | 5.4 | 22.7 | 52.5 |
| Whisper | Vib | 22.3 | 22.3 | 22.3 | 22.3 |
| Whisper | Enhanced | 6.8 | 10.3 | 13.8 | 12.3 |
| Normal | Mic | 4.4 | 6.9 | 29.0 | 42.7 |
| Normal | Vib | 12.5 | 12.5 | 12.5 | 12.5 |
| Normal | Enhanced | 6.2 | 10.2 | 17.3 | 11.5 |

The review's readings hold: about 14% at 0 dB, about 12.5% at -10 dB, mic about 23 and 52, vibration about 22, normal 0 dB 29 to 17.5. The arithmetic holds too: Graciarena 95.6 to 52.6 is 45.0% relative, and 29 to 17.5 is 39.7% relative. The two quoted MUSHRA values (37.6 and 68.7 at 0 dB) match Fig. 9. Nakajima environment C gives word accuracy 89.2 (Table 1), which matches "around 90%". Jou reports 99.3 to 32.9 in a quiet room. WhisperMask whispered accuracy at w80 is about 49% (Fig. 14).

The new finding that fusion is worse than a single channel at 20 and 10 dB is supported: whispered 4.5 vs 6.8 and 5.4 vs 10.3, normal 4.4 vs 6.2 and 6.9 vs 10.2. Findings 4 and 5 add caveats on how the review states it.

## Findings

1. **Major. The §2 claim is misquoted and then "refuted".**
   Text at fault (Verdict sentence 2, and `position`): "the dual-input enhancer before a frozen recognizer (M06) follows fusion for recognition [5], refuting the §2 claim that no prior work fused the two for recognition."
   Evidence: the sentence in the paper sits in the nasal-sensing subsection and is scoped to it: "In summary, while nasal sensing appears promising for speech acquisition, no prior work has attempted recognition by fusing bone/skin-conducted signals with conventional airborne speech." (§2, Voice Sensing with Bone/Skin Conduction; this is the writer's own quote t5). The same §2 then gives a whole subsection to earlier air plus bone-conduction fusion (Zhou 2020, Yu 2020, Wang 2022, MMINet, VibVoice, AccCall, Kuang 2024). So the authors do not claim that fusion in general is new. A throat-microphone study [5] does not refute a claim about nasal sensing.
   Fix: drop "refuting the §2 claim ...". If a counterexample to the scoped claim is wanted, use V-Speech's switching between the regular microphone and the nose-pad vibration signal (finding 3), and describe it as switching, not fusion. Otherwise say that the claim holds only for the nasal site.

2. **Major. The PESQ/STOI statement contradicts Fig. 8.**
   Text at fault (M06 section): "under the strongest noise the raw vibration channel beats the fused output on PESQ and STOI (§5.2)."
   Evidence: in Fig. 8 at -10 dB SNR, PESQ is Enhanced about 1.6 vs Vib about 1.25, so the fused output is clearly better. STOI is Enhanced about 0.575 vs Vib about 0.58, a tie. The review repeats the text of §5.2 ("Under very strong noise (10 dB), the Vib condition is better than the Enhanced model"), but the paper's own figure does not support that text. Where Vib really beats the fused output:
   - MUSHRA at -10 dB: 41.5 vs 35.1 (Fig. 9).
   - Normal-speech WER at 0 dB: about 12.5 vs 17.3 (Fig. 7).
   - Normal-speech WER at -10 dB: about 12.5 vs 11.5, which is a near tie (Fig. 7).
   Fix: "under the strongest noise the raw vibration channel is rated above the fused output on MUSHRA (41.5 vs 35.1, Fig. 9) and recognizes normal speech better at 0 dB SNR (about 12.5% vs 17.5% WER, Fig. 7); the §5.2 statement that Vib beats Enhanced on the objective metrics is not borne out by Fig. 8." The last clause can go under "Where the claims outrun the evidence" as an internal inconsistency.

3. **Major. V-Speech is the closest prior for M05, M06 and M12 and is used only as the target describes it.**
   Text at fault:
   - M05: "follows a 2018 nose-pad sensor [4]".
   - M12: "Verdict: behind the best comparable work ... [2], [8], [3]", with the M12 state-of-the-art cell set to Whisphone.
   - Ref 4 note: "characterised as the target describes it".
   Evidence: V-Speech is absent from the collection, but its public abstract (DOI 10.1145/3287058) states the following:
   - a vibration sensor in the nasal pads of smart glasses;
   - "a smart switching technique between a regular microphone signal and V-Speech", that is, both channels used and selected by condition;
   - 30 volunteer speakers and 145 phrases, with off-the-shelf ASR;
   - "a mean improvement of 50% for Word Error Rate (WER)" in extreme noise;
   - real-life recordings at up to 93 dBA, PESQ, and listening tests.

   This bears on the review in four ways:
   - (a) For M05, V-Speech is a precedent for a microphone plus a nose-pad vibration sensor on glasses, not only for the nose-pad sensor. That makes the `standard` verdict stronger, but the verdict must rest on what V-Speech actually reports.
   - (b) The "SNR-adaptive gating mechanism" that §6 proposes as future work was already built into V-Speech in 2018. This belongs under "claims outrun the evidence" or M06.
   - (c) For M12, V-Speech is the comparable work with the strongest protocol: the same site and device class, 30 speakers, and real noise at 93 dBA. Whisphone is one speaker, 15 Japanese phrases spoken three times, with no dispersion. Naming Whisphone as "the best comparable work" and as the M12 state of the art understates the gap.
   - (d) V-Speech is normal speech only, so the whispered standing ("no shared measure") still stands.

   Fix: obtain V-Speech through a legal source (the ACM article is closed access; at minimum use the abstract) and add it to the M05/M12 deciding priors with its conditions. Name it as the M12 yardstick, or justify keeping Whisphone. Change the ref-4 note to "prior; nose-pad vibration sensor with microphone switching". Credit V-Speech in the M06 or claims section for the switching that §6 presents as new.

4. **Minor. The fusion-cost finding is supported but uses the weaker example.**
   Text at fault (Verdict sentence 5): "In mild noise fusion costs accuracy: whispered WER rises from about 4.5% to 7% at 20 dB SNR (Fig. 7)."
   Evidence: 20 dB lies outside the training noise range (-10 to 10 dB, §4.1), so the loss there could come from the mismatch in training range. At 10 dB, which is inside the training range, the loss is larger: whispered 5.4 to 10.3, close to double. The pattern also holds for normal speech (6.9 to 10.2 at 10 dB).
   Fix: "In mild noise fusion costs accuracy: at 10 dB SNR, inside the training range, whispered WER nearly doubles, from about 5.5% to 10.5%, and normal-speech WER rises from about 7% to 10% (Fig. 7)." Mark any ratio with `<!--calc-->`.

5. **Minor. The authors' own partial concessions are not credited.**
   Text at fault: "The §5.4 summary of higher accuracy than the microphone 'under diverse noise conditions' contradicts Fig. 7 at 20 and 10 dB SNR for whisper."
   Evidence: the authors already limit the claim in §5.1 ("when the noise level is 0 dB or higher, Enhanced outperforms Mic") and say in §6 that "under low-noise conditions, the accuracy of Enhanced speech and Mic speech is comparable". §5.4 also states that "The evaluations described above were conducted with artificially superimposed noise." The review's M12 argument presents the digital-noise limitation as its own finding.
   Fix: say that §5.4 and §7 contradict the authors' own §5.1 bound, and that "comparable" in §6 understates a near doubling at 10 dB. Credit the §5.4 sentence on artificial noise to the authors, then add what the review contributes: the noise never reaches the vibration channel. Add "and for normal speech" to the claims line. Also note the normal-speech 0 dB point, where fusion is worse than Vib (17.3 vs 12.5). It contradicts §5.4's "remains superior to vibration alone until the noise level reaches 0 dB".

6. **Minor. The M06 state-of-the-art comparison hides a loss to the vibration channel.**
   Text at fault: "the paper's normal-speech WER at 0 dB falls from about 29% to 17.5% (Fig. 7), about 40% relative: a similar gain, the lower level owed to the recognizer."
   Evidence: at that same point the vibration channel alone scores about 12.5% (Fig. 7), so the fused output is worse than one of its own inputs. Graciarena compares against a noise-compensated single-microphone system ((A) 87.7% to (B) 52.6%, 40% relative), which is the control NasoVoce lacks. The 2004 result is also offered as "state of the art" although the target cites later deep fusion work (Wang 2022 TASLP, MMINet 2022, Yu 2020), and the task differs (military read speech, 6,153 words, matched-SNR feature mapping).
   Fix: add "though the vibration channel alone already reaches about 12.5% there". Label the 2004 row as the closest recognition result under the same noise condition rather than as the state of the art, or justify why no later fusion paper reports WER under that condition.

7. **Minor. The state-of-the-art lines omit conditions that decide the result.**
   Text at fault:
   - Verdict sentence 1 and the M12 cell: "Whispered WER mostly below 10%, noise played up to 80 dB(A) [2]".
   - Verdict sentence 1: "around 90% word accuracy for a non-audible murmur (NAM) microphone ...".
   Evidence: Whisphone is Japanese: 15 phrases each whispered three times, one male speaker, Google Voice Search and Whisper large-v3 (Sec. 2.3). Nakajima is a Japanese 20K-word dictation task with a speaker-adapted model, tested on 24 sentences. Neither language is stated. WhisperMask, the only comparator in English with off-the-shelf Whisper large and several speakers (nine), appears in `standing.prior_best` but not in the Verdict sentence.
   Fix: add "Japanese, 15 phrases" and "Japanese dictation" to those lines. Name WhisperMask in the first Verdict sentence as the closest English comparator (about 49% character accuracy at 80 dB white noise, Fig. 14). Under the same-task rule, the M12 cell should carry only a result on the same task and condition; otherwise show "–" and keep the comparison in prose.

8. **Minor. Test noise is drawn from the training noise corpus.**
   Text at fault: none; this is a missing confound.
   Evidence: training mixes DEMAND noise at -10 to 10 dB (§4.1), and testing uses DEMAND "As in the training phase" (§5.1). Whether the test noise clips are disjoint from the training clips is not stated. Together with the clean vibration channel, this makes the "reliable under noise" conclusion a matched-distribution result.
   Fix: add it to the M12 paragraph or to "claims outrun the evidence", and add a question for the authors: "Were the DEMAND recordings or environments used at test disjoint from those used in training?"

9. **Minor. The matched noise protocol already existed and is not cited in M12.**
   Text at fault (M12 section and "What the field needs next"): neither mentions that the noise could have been passed through both channels.
   Evidence: Tajiri 2015 (§4.1) played crowd noise from a loudspeaker, recorded it through both the close-talk and the NAM microphones, and superimposed it on both channels. Tajiri is already read and cited [7].
   Fix: in M12, add: "a 2015 murmur study recorded the noise through both sensors and superimposed it on each channel [7]; the same step here would have tested the vibration channel." The M12 "next" item can reference this.

10. **Minor. Process wording appears before the Appendix.**
    Text at fault (M05): "None of the whispered studies read shares the paper's protocol (Appendix)."
    Evidence: "studies read" describes the review's process.
    Fix: "None of the earlier whispered-recognition studies shares the paper's protocol (Appendix)."

11. **Minor. The counts are not given at the target's time, and the empty years are unresolved.**
    Text at fault (Appendix and the M05/M12 usual-approach lines): "Of 123 studies ...", "Of the same 123 studies, 44 ...".
    Evidence: in the M12 audit candidates, 34 of the 123 unique studies have an empty index year, and the population includes 2025-2026 items. The counts are all-years totals, not the prior-only denominator. Both WhisperMask entries (arXiv and DOI) appear in the pids of the 44 "noise physically present" studies, so it is unclear whether the design counts are deduplicated.
    Fix: state the prior-only denominator, resolve or report the years of the 34 undated studies, and state that the design counts are unique studies.

12. **Minor. `short` overstates the gap.**
    Text at fault: "so robustness in real noise is untested."
    Evidence: §5.4 recorded speech in four real environments, though without any measured values.
    Fix: "so robustness in real noise is unmeasured."

## Checks with no finding

- Slot verdicts.
  - M05 and M06 are `standard`, which is correct (finding 3 strengthens M05).
  - M12 is `behind`, which meets the rule: three earlier read works measured recognition with noise present ([2], [8], [3]), the yardstick is named, and the rule is stated in the text. Finding 3 changes which work should be named as the best comparable one.
  - No `ahead` verdict is claimed, and none is warranted: the nose site with mic+vib was preceded by V-Speech, and the 0-of-123 nose-pad count was checked against the collection with no counterexample found.
  - The other slots are plausible.
- Standing: "no shared measure" is honest for whispered recognition. No earlier work shares the language, recognizer, speakers and noise protocol. WhisperMask comes closest (English, Whisper large, character accuracy), but it uses white noise at an 80 dB sound level against digital SNR. V-Speech is normal speech only.
- Format.
  - English only.
  - No pipeline words before the Appendix.
  - The Verdict has 5 sentences.
  - Body about 6,850 characters, inside 2,500-7,000.
  - `<!--calc-->` is present on both ratios.
  - `short` is 178 characters with no slot codes.
  - The M12 section names the conclusion it undoes (§5.1).
  - verdict.json and nasovoce.verdict.json are identical.
- Citations. Every DOI and arXiv ID resolves to the stated title and authors:
  - 10.1145/3772318.3791397, 10.1093/ietisy/e89-d.1.1, 10.21437/Interspeech.2004-302 (resolves to graciarena04_interspeech), 10.21437/Interspeech.2004-565, 10.21437/Interspeech.2015-583 (pp. 2769-2773), 10.1145/3652920.3652925, 10.1145/3287058;
  - arXiv 2501.01636 (v1 2025-01-03), 2408.12500 (v1 2024-08-22), 2603.10324 (v1 2026-03-11).
  - Optional: add pages 1493-1496 to Jou 2004.

Summary: 12 findings (3 major, 9 minor).
