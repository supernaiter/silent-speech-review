Evaluator: a language model separate from the writer

# Evaluation: Makishima et al., Interspeech 2026 (isca-makishima26b_interspeech)

Scope: review .md, verdict.json, slots.json, .json, M08 audit (slug-suffixed keys), the target's ISCA PDF text (sc_text.txt, sha256 in manifest), the published review of the authors' 2025 paper (origin/main e85589c), and two comparators retrieved from arXiv (2401.12039v1, 2410.11068v1). Gate rerun here: check_review.py 0 FAIL, 0 WARN, body 6,883 characters. All 9 DOIs match their titles, pages and years; the 4 arXiv ids match their titles and first-version dates.

Checks that passed: every Table 1 number quoted in the review matches the paper. All `<!--calc-->` arithmetic is correct (4.4 and 2.3 VWER points = 12.6% and 5.1% relative; 2.9 and 1.3 VTER points = 45% and 16%; gap 2.5 to 4.6; losses 0.9, 0.6 and 0.4). The quotes "for reference", "naive approach", "trained only with videos of visible speaking and non-speaking participants" and the 2025 future-work sentence are exact. The prior and [concurrent] labels are consistent with a first public date of 2026-09 (Crossref issued 2026-09-27). The text is English only, and nothing before the Appendix uses pipeline vocabulary. `short` has no slot codes.

## Findings

1. **Major. The standing and the `ahead` claim miss earlier systems that already attribute transcribed words to on- and off-screen talkers.**
   Text at fault: `short` "First face-attributed recognizer that labels off-screen talkers"; Verdict "Its one change, a [None] face tag for a talker with no visible face, is ahead by design"; standing basis "No earlier or later multi-talker audio-visual recognizer outputs a label for a talker without a visible face".
   Evidence: two earlier audio-visual subtitling pipelines produce transcripts with timestamps and speaker identities for talkers whether or not they are visible:
   - Korbar, Huh and Zisserman, "Look, Listen and Recognise: Character-Aware Audio-Visual Subtitling", ICASSP 2024, arXiv 2401.12039 (v1 2024-01-22). Stage 2 assigns "a character name to each of the detected audio segments ... regardless of whether a speaker is visible or not".
   - Huh and Zisserman, "Character-aware audio-visual subtitling in context", ACCV 2024, arXiv 2410.11068 (v1 2024-10-14). It states: "we use audio-visual cues to assign identities to speaking segments with visible faces, and audio-only embeddings to assign identities when the face is not visible". It also detects overlapped speech and assigns two speakers to an overlapped segment.

   Both appeared more than 18 months before the target. They differ from the target: they are cascades on TV episodes, attribute words to named characters from a cast gallery rather than to face-track indices, do not transcribe overlapped talkers separately, and are scored by DER and character accuracy, not by word-level attributed error. The Appendix inclusion rule ("two or more simultaneously transcribed talkers") excludes them, but the review never names them or defends that boundary. Its unqualified `short` ("First face-attributed recognizer that labels off-screen talkers") is therefore false as written.

   Fix:
   - Narrow the novelty to a single joint model for overlapped speech that emits an off-screen face label. The M08 `ahead` (rule a) can stay inside that population.
   - Add both papers as prior references in the M08 section, for example: "Character-aware subtitling pipelines already attributed transcribed segments to visible and non-visible speakers by audio-only identity [n], [n]; what is new is the label inside one overlapped-speech recognizer."
   - Amend `short`, for example: "First single-model recognizer of overlapped speech that marks off-screen talkers: ...".
   - Amend the standing basis to say "multi-talker overlapped-speech recognizer".
   - Record both papers in the Appendix as excluded with the reason (no separate transcription of overlapped talkers).

2. **Major. The Verdict judges the paper's claim on a 0.1 to 0.2-point gap that the review elsewhere calls unresolvable, and it reads the one-utterance gap as an attribution failure.**
   Text at fault: Verdict "The claim to beat both baselines with off-screen talkers fails at one utterance, where the cascade leads (18.2% against 18.4% VWER, 1.1% against 1.2% VTER, Table 1)"; Verdict "with every face on screen the method is level with the model it extends"; versus the claims section "covers losses of 0.9 VWER and 0.6 VTER points ... one run each and no test-set size (Table 1), so neither parity nor loss is resolved."
   Evidence: in Table 1 at one utterance with off-screen talkers, VWER equals WER for both systems (18.2/18.2 and 18.4/18.4). Both systems attribute every word correctly, so the 0.2-point gap is a recognition difference, not an attribution one. The review declares a 0.2-point gap decisive ("fails") and calls 0.4 to 0.9-point on-screen gaps both "level" (Verdict) and "unresolved" (claims section). These are three different standards with no run spread available.
   Fix:
   - Verdict: "At one utterance the claim does not hold: both systems attribute every word correctly (VWER equals WER), and the cascade is 0.2 points lower on WER<!--calc-->."
   - Replace "level with the model it extends" with "within 1 point of the model it extends (27.9% against 28.8% VWER, 3.6% against 3.2% VTER)", so that the Verdict agrees with the claims section.

3. **Minor. The text attributes an acknowledgement to the authors that the paper does not make, and AVR-Net is cited only at second hand.**
   Text at fault: "The idea comes from diarization, as the authors acknowledge (Sec. 1): AVR-Net and AFL-Net carry a face-visibility embedding ... [[2]]".
   Evidence: Sec. 1 says only that "some studies on ASD and audio-visual speaker diarization [18–20] have explored the off-screen speakers by utilizing audio-visual synchronization [21], speaker identity information [22], and i-vectors [23]". It does not say the token derives from diarization, and it cites neither AVR-Net nor AFL-Net. AVR-Net comes from the AVA-AVD paper (Xu et al., ACM MM 2022), which the target cites as [16] only for off-screen conversation. The review's AVR-Net statement rests on AFL-Net's description ("AVR-Net ... using a modality embedding that reflects face visibility").
   Fix: "Audio-visual diarization had already handled off-screen speech, which the authors note (Sec. 1); AVR-Net, from the AVA-AVD paper the authors cite [n], and AFL-Net [2] carry a face-visibility embedding." Add AVA-AVD (Xu, Song, Tsutsui, Feng, Ye, Shou, ACM MM 2022, doi 10.1145/3503161.3548027) as a prior reference and check that DOI before adding it.

4. **Minor. The M12 verdict code is inconsistent with the cell, the rules and the published 2025 review.**
   Text at fault: slots M12 `"verdict": "not_reported"` with the cell "WER, VWER, VTER on an own resplit, one run each".
   Evidence:
   - The checklist forbids `not_reported` beside a filled cell.
   - The published review of the 2025 paper gave the identical practice (own LRS3 resplit, one run each, no test-set size) `standard`.
   - The 2025 text gives no test-set size either (checked, Sec. 4.1), so the missing size is not new here.
   - The test-set-size point itself is legitimate where the review uses it, against the "almost the same performance" conclusion (rule 10 satisfied).
   Fix: set M12 to `standard`, as in the 2025 review, and keep "test-set size not stated" in the note. Keep the claims-section bullet, which names the conclusion it undoes. Apply the same no-spread standard to the Verdict (Finding 2).

5. **Minor. The explanation of the 2025 model's drift cites a condition that does not apply to that model and omits the one that does.**
   Text at fault: "the expanded data (Sec. 1) and three faces per training sample (Sec. 4.3) are the likely cause, unstated in the paper."
   Evidence:
   - Sec. 4.3 sets I = 3 for "both multi-talker AVSR and the proposed method", not for the conventional AVSASR re-run. That model "was trained only with videos of visible speaking and non-speaking participants", so the on-screen condition now contains non-speaking visible faces.
   - The 2025 paper had every face speaking, with starts at least 0.5 s apart (2025, Sec. 4.1). The 2026 Sec. 4.1 cites only the constraints of [26] and no longer states the 0.5 s rule.
   - The published 2025 review already asks why the follow-up reports 28.8%. This review should answer consistently.
   Fix: "the added non-speaking visible faces (Sec. 4.3) and the expanded data (Sec. 1) are the likely cause; the 0.5 s start separation of the 2025 setup is no longer stated (Sec. 4.1)."

6. **Minor. The M08 state-of-the-art cell reports one metric and one condition selectively.**
   Text at fault: M08 sota "All on screen, two utterances: 3.2% VTER, the 2025 model re-run".
   Evidence: on the same all-on-screen condition the best VWER is the target's 27.9%. The component under review is the off-screen label, whose only result is the target's own (30.4% VWER / 3.5% VTER). The published 2025 review's M08 cell gives both metrics ("27.9% VWER ... best VTER there is this method re-run, 3.2%").
   Fix: "Off-screen, two utterances: this paper, 30.4% VWER and 3.5% VTER (no other result); all on screen: 27.9% VWER (this paper), 3.2% VTER (2025 model re-run) [[3]]".

7. **Minor. The WER-to-VWER gap sentence omits its condition.**
   Text at fault: "The WER-to-VWER gap grows from 2.5 points on screen to 4.6 with off-screen talkers<!--calc-->".
   Evidence: the values hold for the proposed method at two utterances only (25.4 to 27.9 and 25.8 to 30.4). At three utterances the gap is 4.5 and 8.9.
   Fix: add "for two utterances", or cite both talker counts (2.5 to 4.6 at two, 4.5 to 8.9 at three<!--calc-->).

8. **Minor. The [concurrent] label for HumanOmni-Speaker sits on the window edge.**
   Text at fault: "A [concurrent] omni-modal model ... [[10]]", and the Appendix window "[concurrent] 2026-03 to 2027-03".
   Evidence: arXiv v1 is dated 2026-03-23 and the target was issued 2026-09-27, 6 months and 4 days apart. Month granularity puts it inside the window and day granularity puts it outside. No verdict depends on the label, because the work lacks the off-screen label either way.
   Fix: keep [concurrent], but state the day-level dates in the Appendix, or relabel it prior. In either case, "0 of 11 prior" becomes "0 of 12" if it is relabelled.

Count: 8 findings (2 major, 6 minor).
