Evaluator: a language model separate from the writer

# Evaluation: semantic-reconstruction-of-continuous-language-from-meg-signals

Target checked against the wiki source papers/arxiv-2309.07701/source/sc_text.txt (arXiv v1, 14 Sep 2023). check_review.py: 0 FAIL, 1 WARN (read budget, 12 papers), body 6,868 characters. All six DOIs match their titles, volumes and pages in Crossref. The arXiv ids match the wiki manifests. Numbers checked against the target and are correct: 0.816/0.815/0.812 (Table 2), 20.8% and 100% (Table 2), 30.0/26.3/24.4/17.2 top-10 and 90.7/90.3 rank at 3 s (Table 1), 3,660 words, 4-Hz band, 0.25-s shift, 500 nulls. The quote "in the testing set" (Sec. 3.3) is correct. Tang et al. Table 1 gives null 0.7899 and listeners 0.8077/0.8104/0.8116, and "72–82%", so the 0.018–0.022 lead and "about a fifth" are right. Défossez et al. contain "five blocks of three convolutional layers" and "three random initializations". The Jayalath et al. 2025 values (0.81, noise 0.79, random 0.77, 250-word set, LibriBrain) match Table 3.

## Findings

1. **Major. Two setting boundaries in one review make the M07 `ahead` inconsistent.**
   - Text at fault: M07 says "Verdict: ahead, as a narrow first demonstration" while describing the design as "Tang et al.'s fMRI route". M12 says "as Tang et al. did … Verdict: standard". The M08 slot note reads "Output form of Tang et al.; new for listened MEG through the search (M07)" with verdict standard.
   - Evidence: M07 uses a scalp-EEG/MEG boundary, which makes Tang et al. only a "cross-signal prior", and that earns ahead. M12 and M08 use the any-signal boundary, so Tang et al. makes them standard, although the held-out text with a language-model-only null and the open-vocabulary output were also 0 of 2 among the EEG/MEG priors. rules.txt requires one setting definition across slots, or an explicit justification for a narrower one. Published reviews count precedents from any signal. The review gives no reason why the fMRI precedent does not count for M07 when it counts for M12 and M08. The language-model design itself is Tang et al.'s, initialised from their GPT weights (Sec. 3.2), so the only new element is the signal.
   - Fix, either option:
     - (a) Keep the any-signal boundary. Make M07 standard, as a port of Tang et al.'s route. Keep the "first open-vocabulary text from listened MEG/EEG" as the standing statement, a result-level first, not a component verdict.
     - (b) Keep the EEG/MEG boundary, give one sentence in M07 saying why (for example, MEG word-level timing against fMRI word-rate prediction), and apply it to M08 and M12. M12 can stay standard because the held-out session is the one used for stopping, but the text must say that this is the reason.

2. **Major. The test-session stopping that the M12 section uses against the subject-layer claim also bears on the M07 first demonstration, and the review does not address it.**
   - Text at fault: "every test trial of the 3 listeners beats the null (Table 2). Verdict: ahead". Elsewhere: "Training stops when loss stalls 'in the testing set' (Sec. 3.3), and no table gives repeated runs".
   - Evidence: the CWER model that produced the 0.816 was selected on test-session loss (Sec. 3.3). The language-model-only nulls do not use the model, so any selection gain falls entirely on the brain side of a 0.004 margin. Per-subject BERTScore is not reported (Table 2 averages across all subjects). The review cites this flaw only to undo the subject-layer claim and leaves the M07 first demonstration untouched.
   - Fix: add one sentence in M07 saying whether the first demonstration survives. For example: trial-level significance in all 24 test trials against 500 nulls is unlikely to come from an epoch choice alone, but the 0.004 margin was obtained with test-selected stopping and one run. Or narrow the ahead accordingly. Name the repetition that supports ahead (3 listeners, 8 trials each, all significant), as rules.txt requires.

3. **Major. The M06 state-of-the-art line is false: a later work retrieves language-model word embeddings from these same recordings.**
   - Text at fault: "No later work retrieves language-model embeddings from these recordings".
   - Evidence: d'Ascoli et al., "Towards decoding individual words from non-invasive brain recordings" (Nature Communications 2025, doi:10.1038/s41467-025-65499-0; arXiv 2412.17829, Dec 2024; wiki pmc-12658044-worddec), includes the Armeni dataset ("three participants who listened to ten one-hour-long segments of 'The Adventures of Sherlock Holmes'"). It decodes words contrastively against "t5-large" word embeddings, which are language-model embeddings. The review's own [11] (Jayalath and Parker Jones 2026) is a critique of exactly this design ("the influential work of d'Ascoli et al. (2025)"), cited only as "another design".
   - Fix: replace the M06 state-of-the-art line with d'Ascoli et al. ([later], word retrieval against T5 embeddings, Armeni among its datasets, 250-word retrieval). Note that [11] shows that design's gains are largely reproduced by word-timing cues alone. This also strengthens the review's own timing point, because it is the same recordings and a related target.

4. **Minor. Later MEG text decoders with higher BERTScore are omitted from the "today" standing without saying why.**
   - Text at fault: "today a [later] MEG decoder reports 0.81 against 0.77 for random words, on another corpus".
   - Evidence: Jayalath et al. Table 3 quotes NeuSpeech 0.84, MAD 0.83 and NeuGPT 0.84 BERTScore (Gwilliams MEG, listened). The same paper says these "lack noise baselines and have not yet surpassed random word selection" (random 0.84 in that setup). Choosing Jayalath et al. is right, but the reason is not stated. Also, the Verdict compares against random selection (0.77), while the brain-free baseline closest to the target's language-model-only null is the noise-input run (0.79, a 0.02 lead). LibriBrain is also Sherlock Holmes audiobooks, so it is another dataset rather than another corpus.
   - Fix: "today a [later] MEG decoder reports 0.81 against 0.79 for noise inputs (0.77 for random words) on another dataset, also with word onsets given [5]; higher BERTScores from earlier MEG preprints do not beat random selection [5]."

5. **Minor. Bound the "first" claim: an earlier EEG open-vocabulary text decoder exists for reading.**
   - Text at fault: "the first open-vocabulary text for held-out speech from listened MEG or EEG".
   - Evidence: Wang and Ji 2022 (AAAI, arXiv 2112.02690, Dec 2021; in the wiki) generate open-vocabulary text from EEG during reading (ZuCo). The claim is literally correct because it is restricted to listening, and the inclusion rule excludes reading. But neither the body nor the Appendix names this nearest EEG prior. With the any-signal convention, a reader cannot see how narrow the "first" is. No earlier listened MEG/EEG open-vocabulary decoder was found: Défossez et al. 2022 is segment retrieval, and NeuSpeech, March 2024, is [concurrent].
   - Fix: add to the M07 Appendix entry: "EEG reading, open-vocabulary text (Wang and Ji, 2021-12) excluded as reading".

6. **Minor. Willett et al. [10] is mislabelled [concurrent].**
   - Text at fault: "intracortical work an n-gram model over phonemes [10] ([concurrent])", and ref 10 "[concurrent]".
   - Evidence: first public as a bioRxiv preprint on 21 Jan 2023 (10.1101/2023.01.21.524489). That is about 7.8 months before 14 Sep 2023, so it is prior. The window line "prior = first public before 2023-03" should also read "before 2023-03-14".
   - Fix: label it prior and drop "[concurrent]" from ref 10. Correct the window dates.

7. **Minor. The later citations [8] and [9] are used only as context. That is acceptable, but the count around them is stale and the audit labels them wrongly.**
   - Text at fault: "Of 12 such decoders by November 2025, one other scores language-model candidates against brain features [5]; [later] ones use CTC beam search [8] or reference-prefix phoneme prediction [9]".
   - Evidence: the ahead verdict rests on priors that the text genuinely uses and that were read: [2], [3] (9 sentences seen in training; quotes in the audit check out) and [4]. Chen 2025 and Lee 2025 describe later designs accurately ("CTC beam search decoder"; "previous phoneme inputs"). They neither support nor need to support ahead, and a later paper could not support it anyway (review-format rule 7). However:
     - the count stops at November 2025 while the review cites a 2026 paper and is dated December 2026;
     - in the M07 audit read_fulltext_<slug>, both later papers carry role "prior".
   - Fix: say "Of 12 such decoders in the topic table (to November 2025)" or update the count. Set the audit roles for arxiv-2501.04359 and arxiv-2501.04844 to "later".

8. **Minor. The M12 section is legitimate (it undoes the abstract's named subject-layer claim, rule 10), but one comparison overreaches.**
   - Text at fault: "top-10 gains of 3.7 and 5.6 points at 3 s, while rank accuracy at 3 s favours the subject-specific network, 90.7 against 90.3".
   - Evidence: correct per Table 1, but at 5 s and 10 s CWER is level with or ahead of the subject-specific network (94.7 against 94.5, 98.3 against 98.3). As worded, the sentence implies a general reversal.
   - Fix: add "(level at 5 and 10 s)".

The LinkedIn text (linkedin.txt) links to https://nao-ki-mura.com/r/linkedin/reviews/semantic-reconstruction-of-continuous-language-from-meg-signals, which matches the slug. Its claims match the review: 9 seen sentences, ahead for the search, standard for the embedding decoder, 0.816 against 0.812, "about five times" (0.018–0.022 against 0.004), test-session stopping, and the needs list. If findings 1–3 change the M07 verdict or the M06 line, the LinkedIn paragraph about the search being "ahead" must change with them.

Count: 8 findings (3 major, 5 minor).
