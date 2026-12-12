Evaluator: a language model separate from the writer

# Evaluation: can-dnns-learn-to-lipread-full-sentences (arxiv-1805.11685)

Sources checked: target text (arXiv v1, 29 May 2018) in the wiki; Thangthai, Bear and Harvey 2017 (arxiv-1805.02924); Sterpu and Harte AVSP 2017 (isca-sterpu17_avsp); Thangthai and Harvey Interspeech 2017 (isca-thangthai17-dnnsdt); Chung et al. WLAS (arxiv-1611.05358); Sterpu et al. 2020 (arxiv-2004.08250); Chang et al. (arxiv-2302.10915); Bear thesis (arxiv-1710.01288); the M06 topic audit; Crossref for 8 DOIs. All arithmetic in the body (19.66, 42%, 0.74, 15.65, 20.40, 34.68, 10.87, 5.55) checks out against Table 1. Dates: LCANet (arXiv 2018-03) and Petridis et al. hybrid CTC/attention (arXiv 2018-09/10) both fall inside the ±6-month window, so [concurrent] is right and neither predates the target; WLAS (2016-11) and LipNet (2016-11) are correctly prior.

## Findings

1. **Major. The standing basis claims a matched viseme set and matched lists that the two papers do not support.**
   Text at fault: verdict.json `standing.basis` "Same corpus, speaker-dependent lists, viseme set and metric, no language model on either side"; slots.json M06 note "66.27% vs 46.61% on the same lists"; slots.json M02 note "Same labels as earlier TCD-TIMIT decoders"; extra.json `verdict_basis` "on the same lists".
   Evidence: (a) Viseme set. Thangthai et al. model "either 13 viseme or 38 phoneme units" (arxiv-1805.02924 Abstract) and print the Neti map (Table 1): 8 consonant classes, 4 vowel classes and silence, with e.g. /w/ grouped with /ng g k/ and /r/ with /l el y/. The target's Table 2 prints a different 12-class map (silence included): all short vowels plus /y/ fall in one "Lips relaxed narrow opening" class, /r/ and /w/ in "Lips puckered", /l/ in "Tongue up or down". The target's map has fewer classes, and one of them covers a large share of tokens (the target says "Lips relaxed narrow opening" and "Tongue up or down" together make up 52.56% of occurrences, Sec. 4). With fewer and larger classes, chance-level accuracy is higher. Thangthai et al. say they use the same Neti visemes as the corpus baseline (Sec. 4.1), but the two papers print different tables, so the claim of an identical label set rests on that statement alone. (b) Lists. The comparator's speaker-dependent test set is 1,736 utterances from 56 speakers (arxiv-1805.02924 Sec. 4.1; 56 × 31 = 1,736 <!--calc-->, so it is the full 31-sentence test list). The target removed the SA sentences (Sec. 3.1). Its own same-group baseline A (31.59%) also used "the subset of 56 speakers" (isca-sterpu17_avsp Sec. 3.1), while the target says 59 subjects. The review raises only the missing utterance count.
   Fix: change the basis to "Same corpus and speaker-dependent protocol, no external language model on either side; the comparator scores 13 Neti units on the full 1,736-utterance list, while the paper scores its own 12-class map with SA sentences removed, so the label sets and test lists are not shown to be identical." Drop "on the same lists" and "Same labels" from the slots notes and extra.json. Add a question for the authors: "Is the 12-class map in Table 2 the same as the Neti units behind the 46.61%?"

2. **Minor (qualification of point 1). "New best … so it still stands" needs the qualifier in the first sentence itself.**
   Text at fault: Verdict sentence 1, "the paper's 66.27% was a new best, 19.66 points above the best earlier system … so it still stands".
   Evidence: "New best" holds as the highest reported number. No earlier TCD-TIMIT viseme result is higher: the corpus baseline is 34.54% SD (quoted in arxiv-1805.02924 Sec. 4.1); Sterpu and Harte 2017 report 31.59% (35% with a bigram); Thangthai and Harvey Interspeech 2017 report only word accuracy with phoneme units (isca-thangthai17-dnnsdt Sec. 2, "here we use word accuracy"). Bear's thesis lists "> 55% Acc" for TCD-TIMIT (arxiv-1710.01288 Table 3.1), but gives no unit or condition, so it is not a matched result. However, the zero-input decoder (45.87%) comes within 0.74 points of the comparator, and finding 1 adds a label-set and list mismatch. Together these mean the 19.66-point margin cannot be credited to lip reading. The review says so only in sentence 3.
   Fix: in sentence 1, write "a new best on the corpus's speaker-dependent protocol, though on its own viseme map and with SA sentences removed". Keep `at_publication: "new best"` only together with the corrected basis from finding 1. Credit the corpus baseline (Harte and Gillen 2015, 34.54%) as prior in M12's usual approach. The target cites it as [1], and it is the source of the split and the labels, yet the review never cites it.

3. **Minor. The absence statement on monotonic attention is false as worded.**
   Text at fault: "Monotonic attention appears in none of 804 earlier lip-reading texts" (M06), and the Appendix "0 name monotonic attention".
   Evidence: WLAS, a prior paper in the 804, proposes it in its conclusion: "This monotonicity could be incorporated as a soft or hard constraint … a more on-line architecture could be used" (arxiv-1611.05358 Sec. 8). The target itself notes this: "Cited as a possible extension in [16]" (Sec. 4). The regex (`monotonic(ally)? attention|hard monotonic|online (and )?monotonic`) cannot match "monotonicity". No earlier lip reader implemented monotonic attention, so the design claim survives, but the mention claim does not.
   Fix: "No earlier lip reader used monotonic attention; WLAS [7] proposed a monotonic constraint and online decoding as future work, and the target credits it (Sec. 4)." Bound the Appendix line to what the regex can match.

4. **Minor. "Ahead by design" rests on components that, by the paper's own results, carry none of the gain.**
   Text at fault: "Verdict: ahead, by matched result and by design" (M06); Verdict "it is ahead both by that result and by design, since none of the 48 used monotonic attention or a joint CTC term".
   Evidence: The attention encoder-decoder that carries the result was already used in a prior paper (WLAS [7], 1 of 48). Monotonic attention scores 61.58% against 61.52%, and the joint CTC term scores 61.18%, below the 61.52% without it (Table 1). Online use is not measured. The writer rules treat a novel component shown once, with no gain, as "standard". Joint CTC/attention training also came from audio ASR (Kim, Hori and Watanabe, the target's [9]). It is new to lip reading only, and two [concurrent] lip-reading papers have it.
   Fix: rest `ahead` on the result route alone, qualified as in findings 1–2. Describe monotonic attention and the joint CTC term as "first used in lip reading here, with no accuracy gain" rather than as a second ground for `ahead`.

5. **Minor. The Appendix pads the reference list with 21 papers this review does not use, and overstates what was read.**
   Text at fault: "Further papers read in full for this topic: prior [6], [12], [13], [4], [14], [15]; [concurrent] [16]–[19]; [later] [20]–[30]", and "Papers read in full for this review: [1], [3], [7], [5] … [9], [10]".
   Evidence: References [12]–[30] are cited only in this Appendix sentence. Their read entries in the shared topic table were made for other reviews, several with role "sota" for other targets. [12] LRW and [13] Wand et al. are isolated-word classifiers, which this topic's own inclusion rule excludes. The writer lessons accept a read-budget warning caused by reused tables, so citing these papers is not needed to pass the gate. For this review, extra.json records the read locations of [7], [5], [9] and [10] as "Fig. 1", "Sec. 1", "Abstract" and "Sec. 1", which is not "read in full".
   Fix: delete the "Further papers" sentence and references [12]–[30], except any the body uses. If the count matters, write "the topic table records 21 further reads from other reviews" without citations. Change "read in full" for [5], [7], [9] and [10] to "read at the matching passage".

6. **Minor. The state-of-the-art line overstates the LRS3 result.**
   Text at fault: "the best visual-only result is 17.6% WER on LRS3 [8] ([later], 2026)".
   Evidence: Chang et al. (arxiv-2302.10915, the review's own [20]) report "a new state-of-the-art of 12.8% WER for visual speech recognition" on LRS3, trained with large non-public data. Reference [8]'s own entry says "lowest LRS3 visual-only WER with public labelled data".
   Fix: "the best visual-only result trained on public labelled data is 17.6% WER on LRS3 [8]; 12.8% is reported with large non-public training data [20]".

7. **Minor. The bigram figure is understated.**
   Text at fault: "or with a bigram worth up to 3 points [3]".
   Evidence: The bigram raises the HMM from 31.59% "up to 35%" (target Sec. 4), a gain of 3.41 points <!--calc-->.
   Fix: "a bigram worth about 3.4 points <!--calc-->".

8. **Minor. The speaker count is wrong.**
   Text at fault: M03 "Speaker-dependent training on all 59 volunteers"; M01 "59 volunteers".
   Evidence: The target's "59 subjects" describes the corpus (Sec. 3.1). The protocol it follows uses 56 speakers in both the comparator (arxiv-1805.02924 Sec. 4.1) and the group's own baseline (isca-sterpu17_avsp Sec. 3.1).
   Fix: "Speaker-dependent lists of the corpus (56 speakers in the comparator; the paper states 59 subjects)". Add this to the first question for the authors.

9. **Minor. The 2020 citation is placed in the wrong partition.**
   Text at fault: "… and calls the pooled error rate misleading [2] ([later], 2020)" (M12, state of the art).
   Evidence: The "global error rate is hence a misleading performance figure" statement is made for the speaker-independent scenario (arxiv-2004.08250 Sec. IV-D). For the speaker-dependent partition, the same paper says gains "extend not only to the already seen sx sentences". The sx-repetition point itself (450 sx sentences spoken by about seven speakers each) is quoted correctly.
   Fix: "… and calls the pooled error rate misleading in its speaker-independent tests [2]".

10. **Minor. verdict.json and the review .json do not match the review's Verdict.**
    Text at fault: verdict.json `position` and .json `expert_take_long`: "so most of the margin over HMM systems is a learnt sentence prior" and "holds only in the weak form". The .md has "much of the margin" and "holds in the form".
    Fix: regenerate both from the final Verdict text after findings 1–4.

11. **Minor. The body may exceed the length cap.**
    Evidence: From "## Verdict" to "## Appendix", including the rendered 13-components table, the body measures 7,125 characters without the calc markers (7,224 with them). The cap is 7,000.
    Fix: if the gate counts the table, trim. Removing "by design" (finding 4) and shortening the M06 usual-approach sentence is enough.

12. **Minor. linkedin.txt matches the review but carries the same unqualified claims.**
    Evidence: Its numbers (66.27, 46.61, 19.66, 61.58, 61.52, 61.18, 45.87, 15.65, 20.40) and its "44 of 48" claim match the review. It repeats "the decoder is ahead … none used monotonic attention or a joint CTC term" and the unqualified standing.
    Fix: after findings 1–4, add "on its own viseme map, with SA sentences removed" to the standing sentence, and change "the decoder is ahead" to rest on the result alone.

Citations: the 8 DOIs checked against Crossref resolve to the stated titles, venues and pages (ICIP 2018 16-20; AVSP 2017-14; Interspeech 2017-106; TASLP 2020 1052-1064; ICASSP 2024 10136-10140; Eurospeech 2001-294; Interspeech 2016-166; MVIP 2022). No citation error was found. English only; no banned wording before the Appendix; `short` has no slot codes.

Count: 12 findings (1 major, 11 minor).
