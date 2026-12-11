Evaluator: a language model separate from the writer

# Evaluation: neural-decoding-of-spontaneous-overt-and-intended-speech

Target: Dash, Ferrari, Wang, JSLHR 67(11):4216-4225, doi:10.1044/2024_JSLHR-24-00046 (Crossref: created 2024-08-06, issue 2024-11-07). Source text checked: wiki doi-10.1044-2024-jslhr-24-00046/source/text.txt (PMC12379578 author manuscript, sha256 dd173bfe..., the target itself). Gate rerun by the evaluator: check_review.py 0 FAIL, 0 WARN, body 6,927 characters. linkedin.txt: not present in the work dir, so there was nothing to check.

## What holds

- **M04 `ahead` by design: confirmed.** Brumberg et al. 2015 (Sec. 2.3) is as described. Participants said "any word that began with a /p/ sound of their choosing" and "at the participants own pace (i.e., no cues were given)". EEG was aligned to lip EMG onset (Sec. 2.4.1). The decoder predicted when a readiness potential occurred, as a pilot on one subject (Sec. 3.3), and never decoded which word. Hunting counterexamples:
  - I ran my own whole-collection search over source texts. The terms were self-paced, own pace, without cues, uncued, self-initiated and spontaneous speech/words/conversation. I kept EEG/MEG/fNIRS records that also mention decoding or classification, up to 2024. This gave 228 records. None is a noninvasive decoder of uncued, self-chosen spoken content before the target.
  - arXiv 2407.07595 (175 h EEG, 2024-07) is concurrent, and its speech is reading of displayed text, so it is cued.
  - Cooney et al. (TBME 2022) cite only Derix et al. 2014 for "spontaneous speech", and that is an ECoG analysis without a decoder.
  - The "19 of 20" count is a design count with a denominator. 19 of 20 cue every trial is the M04 audit's own classification, and I agree with it.
- **"First of its kind" vs Card: the critique is correct.** Card et al. medRxiv v1 was posted 2023-12-26. Its abstract already describes "self-paced conversations for over 248 hours" and decoding "in both prompted and unstructured conversational settings". That is prior work (more than 6 months before 2024-08-06). So the target's unqualified sentence in the Limitations, "to demonstrate, for the first time, the feasibility of decoding spontaneous speech", is too broad, as the review says. It holds only in the noninvasive reading. The standing (`first of its kind`, prior_best null, noninvasive task) is consistent with this.
- **M12 `behind`: the rule is formally met (3 of 20 earlier studies, the count of 3 is right), but see Finding 1.** The intended window does end at acoustic onset and has the word's length (Method, Data Preprocessing). The 300 ms articulation-artifact citation and the concession are in the Limitations and Discussion as quoted.
- **Numbers, quotes and DOIs.**
  - These numbers and quotes match the paper: 90.40%, 79.02%, 67.19%, the 7 of 8 participants, the 70/30 split, "on par with current literature", the 63–73% and 64–75% figures, "a combination of both neural and movement signals", "(for up to a few seconds)" and "in the absence of perceptual interference".
  - All 7 DOIs resolve to the stated titles. Crossref was used, plus the ISCA archive for Interspeech.2015-295, whose title "…decoder of speech-motor intention" is correct.
  - Venues, volumes and pages are right.

## Findings

1. **Major: M12 `behind` (and the M04 confound argument) omits the best comparable prior.**
   - **Text at fault:** "Verdict: behind against the best comparable work, met by three earlier studies, the closest being self-paced overt speech with EEG aligned to EMG onset [3]". Also the M12 state-of-the-art line, which names only Brumberg and Wilmskoetter.
   - **Evidence:**
     - The third study behind "3 of 20" is Voigtlaender et al., "Neural representations of the content and production of human vocalization" (PNAS 2023, 120:e2219310120; bioRxiv 2022-09-30; audit pids doi-10.1101-2022.09.30.510259-vocalmeg / pmc-10265962-meg-vocalize).
     - It is the closest match to the target: MEG, binary content (/u/ vs /ə/) decoded "several seconds before speech onset", in a delay period before the go cue, where "electromagnetic artifacts of the motor production itself are ruled out".
     - It also adds a visual-cue confound control: the cue-to-content assignment was reversed between sessions, and the authors decoded across sessions.
     - Brumberg, named as "the closest", is a one-subject pilot that decodes when a readiness potential occurs. It reports no accuracy and no content.
     - Voigtlaender was neither read (read lists: Brumberg, Wilmskoetter, Alba Diaz) nor named. The rules require the best comparable prior to be read and named for `behind`.
     - It also weakens the M04 sentence "Removing the cue answers the stimulus and task confound". An earlier MEG study had already separated content from the visual cue by another route, so removing the cue is not the only answer.
   - **Fix:**
     - Read Voigtlaender et al. and name it in M12 as the best comparable prior. The point to make: MEG content decoding with the window closing before vocalization, plus a cue-assignment swap.
     - Add it to the references as prior, with its bioRxiv first-public date.
     - In M04, add one clause: an earlier MEG study controlled the cue confound by swapping cue meanings across sessions, while this paper removes the cue altogether. M04 stays `ahead`, because Voigtlaender is cued.

2. **Minor: Card's 97.5% is attributed to conversation.**
   - **Text at fault:** "self-paced conversation at 97.5% accuracy, one participant with ALS, 125,000-word vocabulary (2023 preprint)".
   - **Evidence:**
     - In the published body (pmc-11328962-rapidcal), 2.5% word error rate is the Copy Task (prompted): "Average Copy Task decoding performance in the final 5 evaluation sessions had a word error rate of 2.5%".
     - Conversation Mode: "The word error rate during selected Conversation Mode sessions was 3.7% (95% CI, 3.3% to 4.3%)".
     - The preprint v1 abstract says "sustained 97.5% accuracy beyond eight months" without tying it to conversation.
     - The verification_status line already notes that the figure comes from the published version, yet the text labels it "(2023 preprint)".
   - **Fix:** "self-paced conversation with 3.7% word error rate in evaluated sessions (125,000-word vocabulary; first public as a preprint in 2023-12, published 2024)".

3. **Minor: the time gap is overstated.**
   - **Text at fault:** "in a preprint about eight months earlier".
   - **Evidence:** 2023-12-26 to 2024-08-06 is 7 months 11 days.
   - **Fix:** write "about seven months earlier<!--calc-->".

4. **Minor: the later all-sensor range is truncated.**
   - **Text at fault:** "62.1–68.3% with all sensors" in the Verdict and in verdict.json standing.today ("overt 64.4-68.3%"). The M04 SOTA line has the same problem.
   - **Evidence:** In Alba Diaz et al. (Results, Fig. 3), the all-203-gradiometer baseline is:
     - SVM: 61.9% intended, 65.7% overt.
     - RF: 64.9% intended, 71.0% overt.

     The 62.1/62.5/64.4/68.3 values are the comparison figures in the sensor-selection subsection. Alba Diaz also uses DWT features with SVM/RF, not the target's CNN. "Lower" therefore compares different decoders on the same data; it does not show that the task got harder.
   - **Fix:** write "61.9–71.0% with all sensors (SVM/RF on wavelet features)" and add "different decoders" to the standing basis.

5. **Minor: the M12 "State of the art" line gives no current best.**
   - **Text at fault:** the M12 **State of the art:** line, which lists only 2015 and 2022/2023 priors.
   - **Evidence:**
     - The format requires the best work now, including later work.
     - The topic table's own state_of_the_art is the later study doi:10.1088/1741-2552/ae54d0 (2026): mouthed words from around-ear EEG after orthogonalization against facial EMG, with an EMG-alone comparison.
     - The audit also records an earlier EMG-only bias check, outside the setting (Bhadra et al. 2023).
   - **Fix:** name the best current muscle-control design, with year and condition. Move the 3-of-20 prior designs into the evidence paragraph.

6. **Minor: the postspeech window does not contain the voice.**
   - **Text at fault:** "the overt and postspeech windows contain the participant's own voice, auditory feedback by the authors' account".
   - **Evidence:** In Method (Data Preprocessing), postspeech is the segment "after the acoustic offset". Only the overt window contains voicing. Postspeech can carry ongoing auditory processing of the participant's own voice.
   - **Fix:** "the overt window contains the participant's own voice (auditory feedback, Discussion), and the postspeech window follows it directly".

7. **Minor: the M12 consequence is worded more strongly than the evidence.**
   - **Text at fault:** "It undoes the conclusion that 'spontaneous intended speech can be decoded from neural signals'".
   - **Evidence:** No test in the paper or the cited priors shows that movement drove the 67.19%. The finding is that the window cannot separate the two, and the authors concede this themselves (Discussion).
   - **Fix:** "It leaves unsupported the conclusion that …", which is consistent with the Verdict's last sentence.

8. **Minor: same-group priors with movement tracking are missing from the M12 population.**
   - **Evidence:**
     - The target's reference list includes the laboratory's own "Decoding speech evoked jaw motion from non-invasive neuromagnetic oscillations". The Discussion refers to it: "in a previous study that incorporated movement tracking".
     - It also lists "Overt speech retrieval from neuromagnetic signals using wavelets and artificial neural networks", "Imagined, intended, and spoken speech envelope synthesis from neuromagnetic signals" and "Magnetometers vs gradiometers for neural speech decoding".
     - None of these is among the 20 prior studies or is decided in the audit.
     - The rules require same-group earlier designs and the target's own cited decoders to be decided.
     - The jaw-tracking study is an articulator-tracking control by the same laboratory. It strengthens M12: the authors had the tracking design available and did not use it here.
   - **Fix:** decide these studies (through the target's citation), and update the denominators. In M12, add that the laboratory's own earlier study tracked jaw motion and found movement contributing to overt decoding, while this paper did not record it.

9. **Minor: wrong location.**
   - **Text at fault:** "The CNN-over-LDA gain mixes features (LDA uses RMS features) and classifier (Results)".
   - **Evidence:** The RMS features are stated in Method ("LDA for 'Yes' or 'No' Classification"). Results gives only the comparison of the two decoders (t = 3.87).
   - **Fix:** cite (Method; Results).

10. **Minor: one question can be answered from the paper, and one table cell is unsupported.**
    - **Text at fault:** "How many test trials per word does each participant have after the 70/30 split?"
    - **Evidence:**
      - Protocol requires at least 80 repetitions per word, so there are at least 24 test trials per word<!--calc-->. Fig. 1A gives the counts.
      - The M01 cell "one session" is not stated in the paper.
    - **Fix:**
      - Replace the question with one the paper leaves open, for example whether test-trial accuracy was checked for drift over the session, given the chronological split.
      - Change "one session" to "one recording" or drop it.

Count: 10 findings (1 major, 9 minor).
