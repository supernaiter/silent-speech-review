# Evaluator: a language model separate from the writer

Review: Decoding Imagined Speech From EEG Using Transfer Learning (IEEE Access 9:135371-135383, doi:10.1109/ACCESS.2021.3116196). Date: 2026-12-09.
Sources checked: the target text and PDF pages (Tables 3-7, Figs. 3-6), Nguyen et al. 2018, Saha and Fels 2019, Panachakel et al. arXiv:2003.09374 and arXiv:2003.10433, Singh and Gumaste (arXiv:1911.04255, arXiv:2010.03360), Chengaiyan et al., Dash et al. 2020 (JATS dates), Tates et al. 2026 (Essex 43678), Jhilal et al. 2026 (arXiv:2601.15909), the population and design files, the four audits, slots.json, verdict.json, extra.json and claims.md.

Totals: 4 major, 10 moderate, 10 minor (24 findings).

## Confirmed without change

- First public 2021-09 (published 29 September 2021). No arXiv or TechRxiv preprint turned up. arXiv:2003.09374 and arXiv:2003.10433 are separate, earlier papers by the same group. The window (prior before 2021-03; [concurrent] 2021-03 to 2022-03) is applied correctly.
- The DOIs of [1], [2], [4] and [6] match their registry records (title, volume, pages). Dash et al. [3] was published online on 2020-04-07 (received 2019-08-11), so it is a prior. It fine-tunes ImageNet-pretrained AlexNet, ResNet101 and Inception-ResNet-v2 on MEG scalograms of imagined and spoken phrases.
- Table 3 gives S2 as 70.8 ± 7.8. Nguyen Table 1(c) gives 70.0 ± 7.8, and Saha and Fels Table 1 repeats 70.0. The mistranscription is real.
- The [23] row of Table 4 (69, 85, 71, 68, 72, 77) equals the first six values of the [23] row of Table 5. Saha and Fels give vowels and short words only as bars (Fig. 2), from one 80/20 split.
- Table 6 cites the Wavelet + DNN row as [22] = arXiv:2003.09374. Its Table I covers S1, S5, S8 and S9 only.
- Singh and Gumaste report 0.586 on vowels. The target's means of 88.8% (long words) and 92.8% (short-long) are correct.
- The visual cue stays on screen during imagery. Nguyen Sec. 4.1 supports this ("continue at the same rhythm until the visual cue disappeared"; "only a visual cue is present"), and so does Tates Sec. IV. The target itself mentions only the audio beeps (Sec. II), and the review correctly cites [4], not the target.
- "17 times more updates per epoch" is marked (inference) and follows from 17 windows per training trial.
- Tates: 0.74 grouped against 0.89 stratified, and 0.55 in the post-imagery check (Sec. III-A). Short-long has a median of about 0.75 (Fig. 2). Edge weights above 40 Hz are read as EMG (Sec. II-G).
- Jhilal Table 4: 90.4 against 81.6 (SAP), "Removing pretraining caused the largest performance drop".
- None of the review files contain Japanese.

## Findings

### 1. Major: the cross-channel prior count of "5 of 43 (covariance 4, coherence 1)" is too low
- Location: Verdict sentence 2; M06 Usual approach; the 13-components table, M06 ("pattern match 38"); slots.json M06 note; Appendix M06; verdict.json position; extra.json.
- Evidence: the 43-prior population contains at least six decoders with covariance input, plus Chengaiyan:
  - Nguyen [4].
  - Saha and Fels arXiv:1904.04352 [6].
  - Saha et al. arXiv:1904.04358 (the target's [24]), which uses a channel covariance manifold.
  - Saha et al. arXiv:1904.05746: "cross-covariance (CCV) ... joint spatio-temporal encoding of the cross-covariance matrix".
  - Singh and Gumaste arXiv:1911.04255 [9]: "we propose a covariance matrix of Electroencephalogram channels as input features, covariance matrices projection to tangent space".
  - Singh and Gumaste arXiv:2010.03360, also tangent space. It is listed as a separate prior.

  That makes 7 of 43 (6 if the two Singh and Gumaste reports are one experiment). The review's own notes entry g1 records "tangent space + ANN" for [9]. No file identifies which four covariance priors were counted.
- Fix: recount, and give the count with its members in the Appendix. Change "5 of 43" to the recounted figure, and "38" to 43 minus that figure, everywhere listed above. This changes no characters of length.

### 2. Major: a known connectivity-input prior is missing, and the target's cited decoders are not accounted for
- Location: Appendix population; M06 Usual approach; M03 Usual approach.
- Evidence:
  - Qureshi et al., "Multiclass Classification of Word Imagination Speech With Hybrid Connectivity Features", IEEE Trans. Biomed. Eng. 65(10):2168-2177, 2018, doi:10.1109/TBME.2017.2786251. It is a scalp-EEG imagined-word decoder. Its inputs are covariance and maximum linear cross-correlation connectivity matrices, plus phase-only versions of both, fed to an ELM. The reused M06 table names this paper itself in its usual-approach note ("covariance-type connectivity input in two priors beyond the term list (Qureshi 2018, Saha and Fels 2019)"), but it is absent from the 43 and from the text. Its phase-only connectivity is also the closest prior to MPC input.
  - The target's own reference list cites earlier imagined-speech EEG decoders that appear neither in the 428 decisions nor in the Appendix: [4] Brigham 2010, [6] and [21] Sereshkeh 2017, [8] Cooney 2018, [9] García-Salinas 2019, [11] Balaji 2017, [12]-[14] Jahangiri 2017-2019, [17] Koizumi 2018, [20] Zhao and Rudzicz 2015, and [33] Cooney 2019. The rules require them to be named and counted as having no source text.
  - Two of them bear on M03. The authors credit [9] (intra-subject transfer) and [33] (inter-subject transfer, with a CNN pretrained on source subjects) in Sec. I. So "Training from scratch, 42 of 43" does not describe [33], and the review does not credit the authors' own account of earlier transfer learning.
- Fix:
  - Add Qureshi 2018 to the population and the M06 count.
  - Name the listed references in the Appendix as priors without source text, with their effect on each count.
  - In M03, add one clause: "the authors cite cross-subject pretraining [33] (Sec. I); image pretraining is the new part".
  - To offset the length, cut the sentence "The uncited Singh and Gumaste report 58.6% on vowels [9], so the ranking stands." (about 75 characters).

### 3. Major: known-item recall is misreported
- Location: Appendix, all four topic lines ("Known-item recall 1.0").
- Evidence: this review's computed values (the keys ending in this review's slug) are:
  - 0.0 for M03 imagenet-pretrained (0 of 9 seeds).
  - 0.0 for M03 augmentation (0 of 9).
  - 0.44 for M06 (4 of 9; missed arxiv-1904.04352, arxiv-1904.04358, arxiv-2003.09374, arxiv-2003.10433 and pmc-5655781-cnneeg).
  - 0.67 for M12 (6 of 9).

  The 1.0 values are the published tables' earlier seeds for other reviews. M06 missed two covariance priors that the review relies on.
- Fix: report this review's values, or give both with their seed sets. Better, restrict the seeds to on-topic cited priors and recompute. The Appendix is outside the body limit.

### 4. Major: the claim table is still an unfilled skeleton
- Location: claims.md.
- Evidence: 24 of 52 rows still show "?" candidate mappings, and many of them are wrong:
  - Row 21 (S2 70.8 against 70.0) maps to t3, t4 and t9 instead of t67 and c4.
  - Row 25 (chance) maps to t3, t4 and t17 instead of t31.
  - Row 16 (Fig. 5) maps to t12 and t13 instead of t72 and t73.
  - Row 23 maps to t34 and t71 instead of t70 and p2.

  Several sentences are split at "Sec." (rows 2-3, 11-12, 16-18). Step 8 was not carried out.
- Fix: run the claim-table check and give each row its correct entry and quote.

### 5. Moderate: the "first" claim on ImageNet weights is judged against the wrong section
- Location: M03 paragraph ("The 'first' claim (Sec. I) holds for scalp EEG, 0 of 32 priors, not for imagined speech").
- Evidence:
  - Sec. I, contribution 2, already limits the claim to EEG: "first work to make use of a deep network pre-trained for classifying images as the base classifier for classifying imagined speech EEG". It holds as worded.
  - The overreach is in Sec. VII: "This is the first work to use a network trained for classifying real-world images for classifying imagined prompts". Dash et al. [3] precede that on MEG.
- Fix (same length): "The 'first' claim holds for EEG (Sec. I; 0 of 32 priors, Appendix), not as worded in Sec. VII ('imagined prompts'), which Dash et al. precede on MEG [3]."

### 6. Moderate: Tates is used selectively, and its conditions are not like-for-like
- Location: Verdict sentence 4; M06 State of the art; Where the claims outrun the evidence, bullet 3.
- Evidence:
  - Tates compares pairwise conditions only: "long versus short words ('in', 'cooperate'), short words ('in', 'out'), vowels (/i/ vs /u/) and long words" (Sec. II-A). It uses tangent space with L1 logistic regression, 1.4-s segments, accuracy pooled over participants, and a binomial p < 0.01 threshold. The target's short-word and vowel tasks are 3-class.
  - Tates also concludes that on these data grouped CV shows "true decoding capabilities still remained above chance". It also concludes that the post-imagery check "appropriately collapsed to chance levels ..., confirming that its high accuracies are driven by task-related SI" (Sec. IV).
  - Tates attributes Participant 10's signal to "a task-correlated confound of plausibly cortical origin", visual or attentional, and only Participant 14's to muscle.

  The Verdict's "finds only short versus long" omits all of this.
- Fix: in M06, write "pairwise subsets (vowels /i/ vs /u/; short words in vs out), covariance tangent space + logistic regression". In the Verdict, change "separable by duration-linked muscle and visual signals" to "separable by duration-linked muscle (one participant) and cue-linked posterior alpha (another)". Offset the length by removing "(Appendix)" from Verdict sentence 2; the Appendix is already cited in the M06 and M03 sections.

### 7. Moderate: the Fig. 6 inference uses a caption that Table 7 contradicts
- Location: Where the claims outrun the evidence, bullet 2.
- Evidence: TP + FN per prompt in Table 7 gives:
  - out: 1005 + 195 = 1,200 short words.
  - /a/: 1378 + 222 = 1,600 vowels.
  - Long words: 600.
  - Short-long: 560.

  So the Fig. 6 caption ("... vowels and short words are ... 1200, and 1600") swaps vowels and short words. The 560 matches 4 × 100 + 2 × 80: arXiv:2003.09374 Sec. III-A states that S10 and S14 have "data of only 80 trials". Both 3-class tasks therefore show 200 trials per prompt per participant (1,200 / 6; 1,600 / 8), against 100 per session in [4].
- Fix (same length): "Table 7 counts 1,200 trials per short-word and 1,600 per vowel prompt (Fig. 6 swaps them): 200 per participant, against 100 per prompt per session [4] (inference)."

### 8. Moderate: the Jhilal state-of-the-art line omits deciding conditions
- Location: M03 State of the art; the 13-components table, M03.
- Evidence:
  - Jhilal's SAP protocol is "Subject-Agnostic Pooled ... stratified 10-fold cross-validation grouped by trial", pooled over 21 participants, with partial fine-tuning (the target's backbone is frozen) and "Chance level was 50% for binary tasks" (Sec. 2).
  - The same table has a closer task, 3-class vowel decoding (/a/, /e/, /i/; chance 33%): pretrained 60.6 against random initialisation 53.3 (SAP).
- Fix: "MEG, 21 participants pooled, trial-grouped 10-fold, partial fine-tuning: pretrained ResNet-18 against random initialisation, 3-class vowels 60.6% against 53.3% (chance 33%; balanced accuracy) [7]". This is about +40 characters; remove "the paper has no such arm" (already said in the next paragraph) to offset.

### 9. Moderate: "within-subject k-fold or random split, 28 of 43" does not measure within-subject designs
- Location: M12 Usual approach; table M12; Appendix M12.
- Evidence: the pattern also matches any "cross-validation" or "leave-one-out" term. 8 of the 28 are also in the held-out-subject list: arxiv-1904.04358, arxiv-1904.05746, isca-clayton20_interspeech, oa-W3088488915, pmc-4853397-covertvowel, pmc-7154084-megphrases, pmc-7472624-hyperopt and pmc-7668411-megsel.
- Fix: "a cross-validation or random-split term, 28 of 43 (keyword matches, upper bound; 8 also name a held-out-subject test)". Alternatively, report 20 of 43 that match only the split term.

### 10. Moderate: the M03 and M06 table counts carry the wrong tier
- Location: slots.json M03 (matched 42) and M06 (matched 38), rendered as "pattern match".
- Evidence: 42 = 43 − 1 confirmed and 38 = 43 − 5 confirmed. They are complements of confirmed counts, not keyword-match counts: the ImageNet term matches 3 of 43 and the connectivity term 19 of 43 (designs.json). The table therefore labels a confirmed-based figure as an upper-bound keyword count.
- Fix: give the confirmed tier label, or put the keyword count of the usual design in the table and the confirmed count in the note. After finding 1, M06 becomes 36 (or 37).

### 11. Moderate: banned or process wording in published text and JSON
- Location:
  - Appendix: "(published table, reused)" four times; "Body-text search of all papers ... reference lists removed".
  - extra.json and the slug .json: "pattern match over body text (unique studies); confirmed items read"; "3 pattern hits among 43 priors"; "in related work or the reference list".
  - extra.json papers_read_in_full block.
- Evidence: rules.txt and writer_lessons list "published table", "body-text", "pattern hits" and "reference list" as process wording, and they must not appear in JSON values either.
- Fix:
  - Delete the four parentheticals.
  - Change "Body-text search of all papers up to 2022 or undated (... reference lists removed)" to "Search of all papers up to 2022 or undated (stage and electrophysiology terms each at least 3 times)".
  - In the JSON, use "keyword matches (unique studies); confirmed items", "3 keyword matches" and "only in related work or citations".

### 12. Moderate: the authors' own caveat on prompt length is not credited
- Location: Where the claims outrun the evidence, bullet 3; Verdict sentence 4.
- Evidence: Sec. VI states, "As we have shown in Sec. V, length of the prompts do have good discriminatory powers." The bullet credits only the complexity explanation (Sec. V) and presents duration as the reviewer's finding.
- Fix (about +20 characters): "Short versus long is explained by word complexity (Sec. V), and the authors grant that prompt length discriminates (Sec. VI); duration and the on-screen cue explain it without inner speech [5]."

### 13. Moderate: the MSC half of contribution 1 fails, but the review only implies it
- Location: M06 paragraph 1.
- Evidence: Chengaiyan et al. define EEG coherence as the cross-spectrum magnitude squared over the auto-spectra, values 0 to 1. That is MSC, used as decoder input to RNN and DBN classifiers (Sec. "EEG coherence"; Sec. "Classification of vowels ..."). Contribution 1 (Sec. I) claims "the first work to extract mean phase coherence and magnitude-squared coherence as features from EEG".
- Fix (same length): "...so their first-use claim narrows to MPC and MSC, and MSC fails: Chengaiyan et al. fed band-wise coherence, |S_AB|²/(S_AA S_BB), to RNN and DBN decoders in 2019 [2], uncited."

### 14. Moderate: verdict.json is out of step with the rendered Verdict
- Location: verdict.json position.
- Evidence: verdict.json says "some mistranscribed (Tables 3-5)"; the review says "(Tables 3-6)". The Table 6 point (S10 and S14) belongs in it.
- Fix: regenerate the position from the final Verdict and keep the slug copy identical.

### 15. Minor: Chengaiyan's year is inconsistent
- Location: M06 text ("in 2019"); References and bib ("2020"); key chengaiyan2020identification.
- Evidence: published online 2019-10-04, issue 2020-02 (registry).
- Fix: keep 2020 as the issue year and write "online 2019" in the text, or use 2020 in both places.

### 16. Minor: the chance statement is too narrow
- Location: M12 ("Chance enters only through kappa (Eq. 3), untested").
- Evidence: chance is also drawn as dashed lines in Figs. 4, 5 and 11 (notes t31).
- Fix (same length): "Chance appears only in kappa (Eq. 3) and as dashed lines; no test against it."

### 17. Minor: the Fig. 5 range is slightly off
- Location: M03 ("about 49-57%").
- Evidence: the S14 bar without augmentation sits below the 50% line (about 48%). S8 is about 50% and S9 about 57%.
- Fix: "about 48-57%". This also closes the open item in verification_status.

### 18. Minor: the wavelet-DNN point can cite the source's own reason
- Location: M12 ("Table 6 gives S10 and S14 ... reports S1, S5, S8 and S9 only [8]").
- Evidence: arXiv:2003.09374 Sec. III-A: "For subjects 'S10' and 'S14', data of only 80 trials are available. These two subjects are not included in our analysis".
- Fix (optional, about +30 characters): "... reports S1, S5, S8 and S9 only and excludes S10 and S14 [8]".

### 19. Minor: notes entry c5 records a mismatch that does not exist
- Location: notes.json c5 ("the target lists 79.3 ± 7.7").
- Evidence: Nguyen Table 3 (Tangent + RVM, Method 2) gives S10 as 79.3 ± 7.7, the value the target copies. Only Table 1(e) gives 7.9. The review text correctly makes no S10 claim. The entry would mislead triage.
- Fix: correct c5 to record that the two Nguyen tables disagree (7.9 in Table 1(e), 7.7 in Table 3) and that the target copies Table 3.

### 20. Minor: the M06 state-of-the-art sentence is ambiguous
- Location: M06 State of the art ("against the paper's means of 88.8% and 92.8% on those two-class tasks with another decoder (inference)").
- Evidence: the sentence lists "long words and vowels ... short versus long", then "those two-class tasks". 88.8% is long words and 92.8% is short-long; the target's vowel task is 3-class.
- Fix (same length): "against the paper's long-word and short-long means, 88.8% and 92.8%, with a different decoder and folds (inference)".

### 21. Minor: the same-group wavelet decoder is misdated
- Location: Appendix ("a 2020 wavelet decoder on KARA ONE").
- Evidence: arXiv:2003.10433 is the INDICON December 2019 paper, cited by the target as [26]. The arXiv copy is dated 2020-03.
- Fix: "the INDICON 2019 wavelet decoder on KARA ONE (the target's [26])".

### 22. Minor: Tates' release month can be fixed, and the manifest DOI is wrong
- Location: verification_status open item ("month of first public release not fixed"); reference 5.
- Evidence: the Essex record 43678 gives acceptance on 2026-07-03 and deposit on 2026-08-03. The DOI 10.5526/ERR-00043322 in the source manifest resolves to eprint 43322, a different record.
- Fix: set first public to 2026-08 and keep the URL locator. Do not add that DOI.

### 23. Minor: the Jhilal author name is incomplete
- Location: reference 7 and bib.
- Evidence: the third author is Anne-Lise Giraud.
- Fix: "Giraud, A.-L.".

### 24. Minor: the reason given for the M03 verdict reads as a precedent rule
- Location: Verdict sentence 2 ("Both are standard: ... ImageNet weights precede it on MEG [3]").
- Evidence: the target does depart from the usual approach (from scratch). The verdict is standard because a precedent exists in any signal (Dash [3]), which rules out ahead, and because no arm isolates pretraining, which leaves the difference unsupported. The sentence lists precedents as if they made the paper typical.
- Fix (same length): "Neither is ahead: cross-channel input ... and ImageNet weights ... precede it (Appendix), and no run isolates either; both stay standard."

## Length

The body is 6,901 of 7,000 characters. The net additions in findings 2, 6, 8, 12 and 18 are about +150 characters. They are offset by:
- cutting the Singh and Gumaste sentence (about −75);
- dropping "(Appendix)" from Verdict sentence 2 (−11);
- dropping "the paper has no such arm" in M03 (−27);
- shortening "Without augmentation, accuracy sits at about" to "Without augmentation, accuracy is about" (−5);
- removing "with another decoder (inference)" once finding 20 names the different decoder and folds (−10 net).

Appendix changes (findings 1-3, 9, 11, 21) do not count toward the limit.
