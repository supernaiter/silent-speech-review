# Evaluator: a language model separate from the writer

Review: "Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition" (Papandreou, Katsamanis, Pitsikalis, Maragos, IEEE TASLP 17(3), 2009, doi:10.1109/TASL.2008.2011515). Date of evaluation: 2026-12-06.

Findings: 2 major, 4 moderate, 8 minor. The body is at 6,974 of 7,000 characters, so each fix below names a cut of similar length.

## Findings

### 1. Major: the authors' 2006 and 2007 papers are earlier designs by the same group, not versions, so "0 prior" and "new to AVSR" mislead

- **Location:** Verdict, sentence 2; M06 closing paragraph ("the mechanism is new to AVSR (Appendix)"); Appendix dating line ("Same-group versions") and the M06 inclusion rule ("the authors' own preliminary versions are versions, not priors"); reference notes for [8] and [9]; the same boundary in this review's appended M06 entry and in the component-review JSON (same-group versions).
- **Evidence:**
  - The ICSLP 2006 paper [8] was first public in 2006-09, 29 months before the target. It is a separate 4-page paper, and it already presents:
    - uncertainty-compensated fusion and the effective stream-weight derivation;
    - a two-AAM visual front end;
    - AV-UC with multi-stream HMMs and P-AV-UC with Product HMMs;
    - tests on CUAVE digits with NOISEX babble at 0, 5 and 10 dB (its §3.3 and Table 1).
  - It differs from the journal paper in its parts: MFCC features with cepstral mean normalisation, no speaker-specific AAM means, no FBANK enhancement front end with enhancement uncertainty, and no speaker-fold protocol.
  - The MMSP 2007 paper [9] adds uncertainty-aware EM training. The target cites it for "a further small improvement" (§VI-C).
  - The target calls [8]–[10] "a preliminary version of our work" (§I). They are nonetheless distinct earlier publications with distinct designs. Under the review's own rule, only true versions of one paper are merged, and same-group earlier designs count as priors.
  - The 2008 book chapter with the target's title (doi:10.1007/978-0-387-76316-3_4, online 2008-09-19) is correctly labelled [concurrent].
- **Fix:**
  - Count ICSLP 2006, EUSIPCO 2006 (target ref. [8]) and MMSP 2007 as same-group priors. State the M06 count as "0 of 53 prior AVSR decoders from other groups; the design is the authors' own since 2006-09 [8]".
  - Replace "the mechanism is new to AVSR (Appendix), but" with "the mechanism dates from the authors' 2006 paper [8], and". This is about the same length, and the M06 standard verdict then rests on a firmer basis.
  - Change the notes for [8] and [9] to "Same-group prior: ..." and amend the boundary sentence in this review's appended entries only. The published keys stay unchanged.

### 2. Major: the weighted baseline is tuned per SNR with the test SNR known, and the gain is stated only in absolute points

- **Location:** Verdict, sentence 3 ("fails where it matters: over a tuned stream weight the gain is 2.3 ... 0.6"); M06 closing paragraph ("its benefit over one tuned weight is small"); verdict.short.
- **Evidence:**
  - §VI-C selects the audio weight "at each noise level ... between 0.0 and 1.0 (in steps of 0.1)" on a reserved fold. AV-W and AV-P-W therefore get one weight per SNR condition, with the condition known at test time. Uncertainty compensation needs no such oracle.
  - The 2.3-point gain is reported as "2.3% mean absolute WACC improvement or 19.4% relative WER reduction averaged over all noisy conditions" (§VI-C). The equal-weight gains are 4.8 points (20.9% relative) and 5.0 points with Product-HMMs. The review gives none of the relative figures, against its own rule to report relative as well as absolute change.
  - Calling a 19.4% relative WER reduction over an oracle-SNR weight "small", and saying the claim "fails where it matters", overstates the case. What fails is the regime below 5 dB, where the authors themselves concede that weights are needed (§VI-C).
- **Fix:**
  - Rewrite as "over weights tuned per SNR level with the test SNR known, the gain is 2.3 WACC points (19.4% relative WER reduction) with multi-stream HMMs and 0.6 with Product-HMMs".
  - Replace "fails where it matters" with "is not shown below 5 dB".
  - In the M06 closing paragraph, replace "one tuned weight" with "per-SNR tuned weights".
  - Offset the added length by cutting "AAM is named in 7 against DCT in 32 and PCA in 33" from the M03 Usual approach line; it stays in the Appendix.

### 3. Moderate: the CUAVE leak is real but described inaccurately

- **Location:** Verdict, last sentence; "Where the claims outrun the evidence", bullet 3 ("favouring every UC result"); M12 closing paragraph.
- **Evidence:**
  - §VI-B trains the 50-mixture clean-speech GMM "on all CUAVE database clean recordings". The noisy test audio is the clean test recording plus babble (§VI-A). The enhancement prior has therefore seen the clean version of each test utterance, not only the test speakers. This is a real, if label-free, exposure to test data.
  - However, "In all experiments the enhanced audio features are used" (§VI-C). AV, AV-W, AV-P and AV-P-W share the same enhanced features, so the leak inflates every enhanced-audio result, baselines included. The direction of its effect on the gain from uncertainty compensation is not established.
- **Fix:**
  - Bullet 3: "The enhancement GMM saw the clean audio of the test utterances (§VI-B, §VI-A), inflating every enhanced-audio result, baselines included (§VI-C); its effect on the UC gain is unmeasured (inference)."
  - Verdict: replace "test speakers included" with "the clean test utterances included".

### 4. Moderate: the M03 count of 20 includes acoustic cepstral mean normalisation, against the stated boundary

- **Location:** Verdict ("20 of 78"); M03 Usual approach; 13-components table, M03 row; Appendix M03; this review's appended M03 entry.
- **Evidence:**
  - The inclusion rule excludes acoustic-only adaptation. The normalisation pattern, however, also accepts "cepstral mean".
  - Three of the 20 prior matches match only through that acoustic term:
    - Lucey et al., ICSLP 2002 (isca-lucey02_icslp);
    - Yoshinaga et al., AVSP 2003 (isca-yoshinaga03_avsp);
    - the JSALT 2000 report (oa-W3099202502).
  - Dean et al. 2007 [4] matches through per-utterance removal of the mean mouth region, not a per-speaker mean.
- **Fix:** Drop the cepstral alternative from this review's pattern and restate the visual count as at most 17 of 78 (pattern match). Alternatively, relabel it as "mean normalisation of any stream". Update the components table entry (field and count), the Verdict, the M03 line, the Appendix and the component-review JSON consistently. The count changes by two characters.

### 5. Moderate: the M12 state-of-the-art line is not like-for-like

- **Location:** M12 "State of the art" line; 13-components table, M12 row; note for [12].
- **Evidence:**
  - USR 2.0 reports "Mean and standard deviation over three random seeds ... for the 50-epoch runs" of its low-resource LRS3 setting only (App. Table 13). Its main results state "We fix seed to 42" (training resources paragraph).
  - Seed variance on one fixed test set is a different quantity from the speaker-fold variability the target reports across five disjoint test sets (Fig. 9). The line therefore shows no gap in either direction.
  - The same line also places a 2007 prior [13] under "State of the art".
  - Separately, the M12 text says "The paper exceeds this" but gives no reason why this is not "ahead". The reason is in the Appendix: speaker rotation is named in 9 of 53 priors and a held-out set in 7.
- **Fix:**
  - Rewrite as "USR 2.0 reports mean and SD over three seeds only for its 50-epoch low-resource runs (App. Table 13), seed rather than speaker variance [12] [later]".
  - Move the [13] clause into the evidence paragraph.
  - Add "(speaker rotation named in 9 of 53, Appendix)" after "exceeds this".

### 6. Moderate: the authors' own caveats on M03 and on significance are not credited

- **Location:** M03 closing paragraph; "Where the claims outrun the evidence", bullet 2.
- **Evidence:**
  - §V-A defers "a more thorough study of person-independent visual feature extraction ... as well as an extensive comparison with other methods" to "another paper under preparation". The review's point that "its normalisation gain is unmeasured" is the authors' own concession and should be credited first.
  - §VI-C cites significance-testing and bootstrap work ([50]–[52] of the target) to support the fold-level comparison, yet reports no test. Saying so states the gap more fairly than "untested for significance" alone.
- **Fix:**
  - M03: add "as the authors concede, deferring the comparison (§V-A)" after "unmeasured".
  - Bullet 2: "cites significance-testing work but runs no test (§VI-C, Fig. 9)".
  - Cut "crediting the idea for transform features (their ref. 44)" down to "(their ref. 44)".

### 7. Minor: "one global weight is typical" has no count behind it

- **Location:** M06 Usual approach, sentence 2.
- **Evidence:** No Appendix number supports "typical". The same paragraph reports that 15 of 53 priors name reliability- or SNR-driven weights. The authors' own statement covers the point: "Most authors set them discriminatively for a given set of environment conditions ... and then keep them constant throughout the recognition phase" (§III-A).
- **Fix:** Replace with "Weights are usually tuned per condition on held-out data and then fixed, as the authors note (§III-A); Dean et al. find about 80% audio best on XM2VTS digits [4]".

### 8. Minor: the second M06 state-of-the-art sentence is unclear and omits a deciding condition

- **Location:** M06 "State of the art" ("the best same-recipe pair, 2.9% against 6.1%").
- **Evidence:** It is unclear what "same-recipe pair" means, and nothing in the review supports "best". The deciding condition is missing: the system is trained on a large YouTube corpus, and LRS3 TED talks are a sentence task, not digits.
- **Fix:** "A large-scale [later] system trained on YouTube data reaches 2.9% AV against 6.1% audio-only WER on LRS3 at 0 dB babble with concatenation [6]." This is about the same length.

### 9. Minor: nearer mechanism priors are not named

- **Location:** M06 evidence paragraph or Appendix M06.
- **Evidence:**
  - Barker et al. 2007, audio-visual speech fragment decoding (isca-barker07-avsfd, prior and inside the 53), already uses HMMs trained on clean speech with "an adapted likelihood computation" (missing-data marginalisation) inside an AV decoder. This is the binary-reliability limit of uncertainty compensation.
  - On the audio side, Yoma's stochastic weighted Viterbi (target refs. [13], [15], [17]) already turned feature uncertainty into per-frame weights.
- **Fix:** Name them in Appendix M06 as related prior designs: Barker 2007 is read and in the population; Yoma's works are identified through the target's reference list. Do not lengthen the body.

### 10. Minor: what the 2.3-point average contains is unclear

- **Location:** Questions for the authors.
- **Evidence:** At 0 and −5 dB, AV-W and AV-W-UC coincide with visual-only, so their gain there is zero in Fig. 8. Fig. 9(b), however, uses audio weight 0.1 at those levels (§VI-C). The text does not say which setting the "2.3% ... averaged over all noisy conditions" uses.
- **Fix:** Replace the third question with "Does the 2.3-point AV-W-UC gain average the 0.0 or the 0.1 audio weight at 0 and −5 dB?" This is a similar length.

### 11. Minor: a banned phrase appears in the Appendix and in the appended table entries

- **Location:**
  - Appendix dating line (the phrase pairing "ledger" with "text", which the house style bans);
  - the population field of this review's dated-count entry in all three appended tables (M06, M03, M12), where the same phrase appears twice.
- **Fix:** Use "named in the title or the ledger slots" in all four places.

### 12. Minor: the fixed version is mislabelled

- **Location:** Component-review JSON, fixed version ("author postprint of the journal version").
- **Evidence:** The stored PDF carries the publisher's pagination (pp. 423–435) and the publisher's download stamp, so it is the version of record.
- **Fix:** "publisher version of record (IEEE TASLP 17(3):423-435)".

### 13. Minor: the source quote for the M03 state of the art points to the wrong cell

- **Location:** This review's M03 state-of-the-art record.
- **Evidence:**
  - In Luo et al. Table 4, the row for 5 minutes reads 87.91 (User-padding column), 89.99, –, 89.96 (Baseline) and 90.45 (Proposed).
  - The unadapted 87.91 of the proposed method is the 0-minute row, last LRW-ID column. The number in the review is right, but the quoted row supports it only by coincidence.
- **Fix:** Add the 0-minute row as the supporting quote. Optionally note that the adapted baseline reaches 89.96 at 5 minutes.

### 14. Minor: the book chapter is mentioned without a locator

- **Location:** Appendix dating line ("a 2008 book chapter with the same title is [concurrent]").
- **Fix:** Append doi:10.1007/978-0-387-76316-3_4 (online 2008-09).

## Checked without finding

- **Dating:** First public 2009-02 holds. The paper states "Current version published February 11, 2009". The DOI was registered on 2009-02-13 and the print issue is March 2009. No earlier online release is recorded.
- **Window:** The ±6-month window (2008-08 to 2009-08) is correct. Lee and Park [10] (2008-11) and the book chapter (2008-09) are correctly [concurrent].
- **Quotes:** All quotes in the body are exact, apart from ligatures: "will typically not hold in practice", "a further small improvement", "trained on all CUAVE database clean recordings", "an overestimation of the confidence", "Highly adaptive" and "Consistent improvement".
- **M06 numbers:**
  - 2.3 WACC points for AV-W-UC over AV-W and 0.6 for AV-P-W-UC over AV-P-W are correct (§VI-C).
  - The audio weight of 0.0 at 0 and −5 dB is correct, with −5 dB read from the Fig. 8 axis. Only the test audio is corrupted (§VI-A).
  - The M06 pattern counts (53 prior: 23, 21, 12, 15, 0) match this review's appended entry.
  - Potamianos and Neti 2000 do estimate local, time-dependent exponents from stream confidence on held-out data.
  - Deng et al. 2005 is the audio-only variance compensation the target adopts (its ref. [14]).
- **M03 numbers:** 83% against 71% WACC (Fig. 7) is correct, and both front ends use per-speaker means (§VI-B). The per-speaker mean uses ten frames at 1-s spacing (§V-A).
- **M12 numbers:**
  - 41 of 53 prior decoders name stated SNRs, 34 of them without a variability match, as in the appended entry.
  - The protocol has six speaker-disjoint folds, with the first reserved for weight selection and five reported for AV (§VI-A).
  - Seymour et al. 2007 [13] does test noise in both modalities.
- **DOIs and locators:** All are correct for [1], [2], [3], [6], [7], [8], [9], [10] and [13], and the arXiv ids for [5], [6], [11] and [12] resolve to the cited works.
- **Published tables:** The three reused tables (M06 fusion, M03 speaker adaptation, M12 noise protocol) are append-only on top of the current main branch. All published keys are unchanged, and only this review's entries, read records and used-by tags are added.
- **Consistency with published reviews:** Earlier published AVSR reviews cite the target's reserved-fold weight search as a comparable M12 protocol. The M12 position here is consistent with that.
