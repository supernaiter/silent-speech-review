Evaluator: a language model separate from the writer

# Evaluation: impact-of-different-feedback-mechanisms-in-emg-based-speech-recognition

Target: Herff, Janke, Wand, Schultz, Interspeech 2011, doi 10.21437/Interspeech.2011-579 (wiki pid isca-herff11_interspeech). The source text in the wiki folder is the target article (title, ISCA page numbers 2213-2216 and DOI are printed in it).

## Checked and confirmed

- Table 3 means, recomputed from the nine per-speaker values: Sil 93.922, Sil-Sent. 88.444, Sil-Vis. 91.400, Sil-Lomb. 89.144 (Aud 39.77, Aud-Lomb. 40.19). The Verdict's 93.92% / 88.44% / 91.40% / 89.14% are correct and carry `<!--calc-->`.
- Sil-Lomb. is better than Sil for 7 of 9 speakers, ties for speaker 8 (92.9) and is worse for speaker 4 (93.3 vs 89.9). Correct.
- Relative differences of the means: 5.83% (Sil-Sent.), 2.69% (Sil-Vis.), 5.09% (Sil-Lomb.). Correct as computed (see finding 3 for the label).
- "First of its kind": the audit holds 14 included prior studies (25 records merged by title), 13 classified as design A (no added aid) and Jorgensen 2003 unclassified. I grepped the main text of the 60 prior and concurrent records for mirror, biofeedback, visual/auditory/acoustic feedback, headphone, playback and real-time feedback. No earlier or concurrent articulatory recognizer gives the speaker an aid. Deng 2009 proposes biofeedback only as future work. Hofe 2010 kept audible speech, so auditory feedback was present, and defers no-feedback trials. Florescu 2010 only has a supervisor check for silence. Wand 2009 suggests articulation feedback for diagnosis. Hofe 2011 (MVOCA, [concurrent]) names real-time auditory feedback only as a goal. M04 `ahead` by design, against prior work, repeated over nine speakers, holds within the stated scope (see finding 8 for the scope wording).
- M12 section: Sec. 5 is a named conclusion ("The improvements in WER are a clear indicator that the feedback we provided helps novice users ..."). The paper never discusses the Sil-Lomb. WER, so the review's point is its own and not a caveat the authors made. The section is legitimately raised because it undoes that conclusion.
- Quotes checked against the source: Sec. 5 "a clear indicator"; Sec. 4.5 "our feedback modes do yield an improvement in recognition results and are thus useful for inexperienced SSI users"; Sec. 4.4 hypothesis and "the other channels show similar characteristics"; Deng 2009 "with biofeedback of their movements (e.g. reflection of their face"; Table 2 91.47% / 112.96%; Sec. 4.5 1.1%-6.5% relative for the mirror. Janke 2010 Table 1 54.52%. Wand 2014 Table 4 48.29%. Wand 2009 30.10% and "exceed 80%".
- DOIs: 2011-579, 2010-712, 2014-379, 2009-228, 2009-227, 2010-195 and 2010-102 each match the DOI printed in the corresponding source text. Venues and years are right. Prior / [later] labels are right (window 2011-02 to 2012-02).
- Body (from "## Verdict" to "## Appendix") is 6,948 characters, within 2,500-7,000. No banned or pipeline wording before the Appendix or in verdict.json, slots.json, <slug>.json or row.json. `short` has no slot codes. SOTA cells are "–" because no later matched comparison exists. `matched` is an integer (13) or null.
- No linkedin.txt exists in the work dir, the aux dir or origin/main of the review repository. This is correct: the run book asks for a LinkedIn text only after publishing a review of a new arXiv paper. This target is a 2011 Interspeech paper and is not yet published.

## Findings

1. **Major. Unsupported causal clause and "matched control" label.**
   - Text at fault: Verdict: "so the gain follows the 30-sentence modes rather than the feedback". M12: "The silent loud-music mode is the matched control: same 30 sentences, silent, no added aid."
   - Evidence: The 10 test sentences are shared by all six modes (Sec. 4.5), so they lie inside the 30-sentence subset. The 30-sentence modes therefore train on at most 20 sentences, against at most 40 for plain silent speech (50 sentences, Sec. 3). If training size drove the result, plain silent speech should be the best mode, not the worst. The "30-sentence modes" explanation runs against the direction training size predicts, and the paper gives no other mechanism for it.
   - Evidence: The loud-music mode is not a neutral condition either. The paper reports that silent Lombard speech "results in a higher mean amplitude than the normal silent speech mode in all channels" (Sec. 4.3). Masking music is itself an intervention on articulation.
   - What the data support: a non-feedback change of condition gives the same WER gain as the aids, so the gain cannot be attributed to feedback. They do not show what the gain follows.
   - Fix: Replace the clause with "so a condition without any aid gains as much, and the data cannot attribute the gain to feedback". In M12, call the music mode "a no-aid comparison on the same 30 sentences". Add that the music mode itself raised EMG amplitude in every channel (Sec. 4.3). Add that plain silent speech had the larger training set, so training size does not explain its worse score <!--calc-->. Keep the conclusion that Sec. 5 is unsupported.

2. **Minor. The effect size of the replayed-audio gains is understated.**
   - Text at fault: "rests on per-speaker differences of one to a few words on 10 test sentences".
   - Evidence: The Sil-Sent. gains are 16.1, 13.1 and 8.0 points for speakers 9, 2 and 6 (about 16, 13 and 8 words). Eight of nine speakers improve. A sign test on 8 of 9 gives a two-sided p of about 0.04 (reviewer arithmetic). The "single word" description fits the mirror gains (1-6 points), not the replayed audio.
   - Fix: "rests on per-speaker differences of 1-6 points for the mirror and 2-16 points for the replayed audio on 10 test sentences, with no test statistic, and the no-aid music mode shows gains of the same size". Mark the arithmetic `<!--calc-->`.

3. **Minor. The label "mean relative gain" does not describe the arithmetic used.**
   - Text at fault: "a mean relative gain of 5.09%, against 5.83% for the replayed audio and 2.69% for the mirror".
   - Evidence: These figures are the relative differences of the mode means. The means of the per-speaker relative gains are 5.06%, 5.88% and 2.70%. The ranking is the same either way.
   - Fix: write "a relative reduction of the mean WER of 5.09%, against 5.83% ... and 2.69%".

4. **Minor. The absolute-level comparisons leave out the conditions that decide them.**
   - Text at fault: "the level stays far above the 54.52% of the same group a year earlier [2] and 48.29% per session in 2014 [3] [later], with other speakers and training sizes", and in M04 "speakers and training size differ".
   - Evidence on [2]: 54.52% is the vowel spectral-mapping result. The unmapped baseline is 61.67% (Janke 2010 Table 1). It comes from 8 speakers and 22 sessions, including multi-session speakers.
   - Evidence on [3]: 48.29% is a per-session average over 32 multi-mode sessions. Speaker 2 has 15 of these sessions and speaker 8 has 7, and their silent WERs are 32.80% and 37.23%. Per-speaker silent WERs range from 32.80% to 99.00%. The single-session speakers 3, 5 and 6 score 99.00%, 80.80% and 61.60% (Wand 2014 Table 1 and Table 4).
   - Evidence on training size: The silent data in [3] are small sessions only, with 40 training utterances. The target's plain silent mode has 50 sentences and 10 test sentences, so it probably also has 40. "Training size differs" is therefore probably wrong for the plain mode. The difference that does matter is speaker experience.
   - Fix: State that 54.52% is with spectral mapping (61.67% without). State that 48.29% is weighted toward two speakers with many sessions, and that single-session speakers in [3] score 61.6%-99.0%. Replace "training sizes" with "speaker experience". The review's own point from Wand 2009 (above 80% for most inexperienced speakers) then supports the comparison.

5. **Minor. The "today" figure for plain silent EMG is out of date.**
   - Text at fault: verdict.json `standing.today` "plain silent EMG on the later corpus, 48.29% ..." and M04 State of the art.
   - Evidence: The matched comparison (aid vs no aid) has no later study, and that part is right. But the review also gives an absolute level as "today", and that level is now far lower: 12.2% WER on silent EMG on the Gaddy (2020) benchmark (Benster et al. 2024, arXiv 2403.05583, wiki pid arxiv-2403.05583). That result uses open vocabulary, a different corpus and LLM rescoring, so it is not like-for-like.
   - Fix: Either drop the absolute "today" level or present 48.29% as the best result on the same corpus and recognizer family. Add one sentence giving the current best silent EMG result with its conditions, labelled [later].

6. **Minor. A question and a next step ask for what the paper already states.**
   - Text at fault: Question "Were the six modes recorded in one session in a fixed position relative to each other for each speaker?" and next step "... in counterbalanced order".
   - Evidence: Sec. 3 says "the order of session modes, as well as the order of utterances were randomized. The audible mode session was recorded first".
   - Fix: Ask instead how the randomized orders were distributed across the nine speakers, and whether WER depends on a mode's position. For the next step, write "counterbalanced rather than randomized order".

7. **Minor. Inconsistent denominator in the Appendix.**
   - Text at fault: "A, 13 of 13 classifiable included studies; B, C, D and E 0 of 14".
   - Evidence: The unclassified study (Jorgensen 2003) cannot count toward 0 of B-E.
   - Fix: write "B, C, D and E 0 of 13 classifiable".

8. **Minor. The scope of "first" should be stated in the Verdict.**
   - Text at fault: "As the first silent-speech recognizer study to add a feedback aid during silent articulation".
   - Evidence: Neural decoders are part of the collection's main scope. A neural speech BCI already gave the user real-time auditory feedback during attempted speech: Guenther et al. 2009, "A wireless brain-machine interface for real-time speech synthesis", wiki pid pmc-2784218-wireless. The Appendix inclusion rule excludes neural recordings, so the claim stands within the stated scope. As worded, though, the Verdict can be read more broadly.
   - Fix: "As the first study to add a feedback aid while speakers articulate silently for an articulatory-sensor recognizer". Optionally add a clause noting that a 2009 neural speech-synthesis BCI fed its output back, which is a different setting.

9. **Minor. "As good as" overstates the match with the replayed audio.**
   - Text at fault: "reached 89.14%, as good as the replayed audio and better than the mirror".
   - Evidence: 89.14% vs 88.44% is 0.70 points worse, which is under one word at this test size. That makes the claim defensible, but the sentence should say so.
   - Fix: "within 0.7 points of the replayed audio (less than one test word) and better than the mirror <!--calc-->".

9 findings: 1 major, 8 minor.
