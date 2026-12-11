Evaluator: a language model separate from the writer

Evaluation of decoding-silent-reading-from-non-invasive-eeg (wiki pid arxiv-2608-20186-silentread), 2026-12-11.
Sources checked: the target's text (arXiv v1, 20 Aug 2026) in the wiki; d'Ascoli et al. (pmc-12658044-worddec); ChineseEEG; Chisco; Csaky et al.; Sato et al. 2024 and 2026; LibriBrain (arXiv 2506.02098); Jayalath & Parker Jones (arXiv 2609.40359); HDND (arXiv 2609.24095); the published d'Ascoli review on origin/main of silent-speech-review; linkedin.txt.

Checks that passed: every target number in the body matches its source: 7.5, 6.2, 5.5 and 7.8 within-run (Table 1); 19.8 overall and 5.9 context-tracking (Table 1); 2.7 position-only (Table 2); 3.2 rare bin (Table 3); -32% (Table 5); +4.8, 5.0 to 10.1, +7.2 and +1.5 per decade (Table 4); 788 fits (Secs. 2.10, 4.1); "unseen text (but not unseen words)" (Sec. 2.1); the "most direct comparison" to Csaky et al. (Sec. 4.2). 2.7/7.8 = 35% and 48.7/13 = 3.7 are correctly marked as calculations. The target does not cite d'Ascoli et al., ZuCo or ChineseEEG (confirmed by text search). Prior, concurrent and later labels are right: Sato 2026 v1 is 31 May 2026, so it is concurrent. DOIs, arXiv ids, venues and years of all 10 references match. The body is about 6,800 characters with no pipeline words before the Appendix, and `short` has no slot codes.

Standing: "no shared measure" is right. d'Ascoli et al. score single-trial balanced top-10 over each dataset's 250 most frequent words (Methods, Accuracy). The target scores word-grouped top-10 in 512-trial pools minus a permutation baseline. The target reports neither metric in the other's form, so no number is matched. Finding 3 concerns only the value the review names as "nearest", not this category.

M01 counterexample hunt: I found no earlier silent-reading EEG, MEG or OPM corpus above 13 h per reader, so "ahead by design" for silent reading holds.
- Chisco (2024) records over 900 min per participant, but each trial has only a 5 s reading phase. Over 6,681 trials that is about 9.3 h of reading per participant (my calculation), and the decoder targets imagined speech.
- Csaky et al. collected ten one-hour EEG sessions per participant, mixed across tasks.
- d'Ascoli's reading datasets hold at most about 1.3 h per reader (Table 1: Nieuwland 171 h over 295 readers; Schoffelen reading 106 h over 99; LittlePrinceRead 59 h over 46).
- Sato 2024 (175 h) is reading aloud only.
The claim's wider framing does fail, though (finding 1).

## Findings

1. **Major.** Text: "Deeper per-person corpora exist only for speech production: Sato et al.'s 175 hours ..." (M01, State of the art).
   Evidence: this is false. LibriBrain (Özdogan et al., arXiv 2506.02098, June 2025, prior) is "the largest single-subject MEG dataset to date for speech decoding, with over 50 hours of recordings". It has one participant listening to the Sherlock Holmes canon, which is the same text source as the target. It includes word classification and shows that decoding improves with more within-subject training data. Armeni et al. (2022) also provide 10 h of listening MEG per participant.
   Fix: write "Deeper per-person non-invasive corpora exist only for other tasks: reading aloud (175 h [5]) and listening (LibriBrain, over 50 h of single-participant MEG on the Sherlock Holmes canon, with word classification and within-subject data scaling, 2025)". Add LibriBrain to the references as prior and as excluded-and-named in the Appendix. Say that the M01 lead is specific to silent reading, and that within-subject data scaling for word decoding was already shown for listening.

2. **Major.** Text: "this probe is the test that gain now needs" (M06); "M06: run the position-only probe on sentence-level transformer decoders [2]" (What the field needs next); and in linkedin.txt, "Other transformer word decoders need the same probe."
   Evidence: Jayalath & Parker Jones, "Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text" (arXiv 2609.40359 v1, 30 Sep 2026, [concurrent]), ran this test on the d'Ascoli decoder. A synthetic signal with no brain data, keeping only the window overlap, reaches 22.0% balanced accuracy against 22.3% on real MEG, and independent windows give 9.5%. The published d'Ascoli review already cites this result.
   Fix: say that a [concurrent] synthetic-signal control finds the sentence-transformer gain in [2] almost entirely reproducible without brain data (22.0% vs 22.3%, LibriBrain MEG). Keep the target's position probe as an independent, concurrent test of the same kind of shortcut. Replace the next-step item with one that is still open, for example the same no-brain or position control on reading EEG under d'Ascoli's metric. Correct the LinkedIn line to match.

3. **Major.** Text: "the nearest priors use fixed vocabularies: up to 37% top-10 over 250 words [2]" (Verdict, `standing.prior_best`, M06 State of the art: "37% ... on their best dataset").
   Evidence: 37% is d'Ascoli's best dataset, and their abstract says "MEG and reading are easier to decode than EEG and listening". A matched reimplementation puts the top value on Armeni listening MEG (BrainAI 38.07%, HDND 47.19%; arXiv 2609.24095). d'Ascoli's only reading-EEG set (Nieuwland, RSVP) scores far lower: 15.31% vs 21.31% in the reimplementation cited by the published d'Ascoli review, chance 4%. Presenting a MEG value as the "nearest" prior for a dry-EEG reading paper breaks the like-for-like rule.
   Fix: name the condition, as in "up to 37% on MEG; on RSVP reading EEG (Nieuwland) the same pipeline gives about 15-21% balanced top-10 over 250 words, chance 4% [concurrent reimplementation]". Alternatively, keep 37% and label it MEG, best dataset. Apply the same change in `standing.prior_best` and the M06 State-of-the-art line.

4. **Major.** Text: "7.5-point top-10 gain ... (one reader; 10.1 points with all training data, Tables 1, 4)" (Verdict sentence 1, `standing.paper`); linkedin.txt: "(10.1 with all data)".
   Evidence: Sweep 1, which gives 7.5, already trains on the full training split. The 10.1 is the 100% point of Sweep 2: "A single configuration ... One fit per ratio" (Sec. 2.10; Table 4 caption). The difference therefore comes from comparing a mean over a 144-fit grid that includes weaker optimisation settings with one fit of one chosen configuration. It is not extra data.
   Fix: write "7.5 points (mean of 144 fits over an optimisation grid, Table 1); 10.1 points for one fit of one configuration (Table 4)". Make the same change in `standing.paper` and LinkedIn.

5. **Minor.** Text: "What it adds is control: position alone supplies 2.7 of the 7.8 ..." (Verdict); "The probes are the contribution." (M06).
   Evidence: there is a prior non-neural input control for reading-EEG decoders. Jo et al. (arXiv 2405.06459, 2024) is in the review's own prior population and shows that ZuCo EEG-to-text models score about as well on noise input. The target's probe is a finer, positional version of that idea.
   Fix: credit Jo et al. as the earlier noise-input control in silent-reading decoding, and state what the position probe adds: it isolates the positional embedding in a causal transformer and separates preceding-EEG from current-trial contributions.

6. **Minor.** Text: "... contrastive alignment to language-model embeddings is the uncited design of [2]" (Verdict); "The paper takes that design (Secs. 2.5, 2.6)" (M06); LinkedIn: "is the design of d'Ascoli et al."
   Evidence: there are substantive differences. The target uses a 4-layer causal transformer over a whole run (up to 1,400 positions) with learned positional embeddings, and contextual Llama-3.1 layer-20 targets. d'Ascoli uses a 16-layer sentence-level transformer with rotary embeddings and word embeddings (notes c4). The contextual target is exactly what creates the context-tracking risk that the target measures.
   Fix: write "closely follows the uncited design of [2], differing in a causal run-level transformer and contextual LLM targets". The `standard` verdict stays.

7. **Minor.** Text: "Ahead by design: none of the twenty earlier silent-reading decoders trains on more than about 13 hours per reader (Appendix)."
   Evidence: the lead is depth per reader, not total volume. d'Ascoli trained on 171 h of RSVP reading EEG pooled over 295 readers (Table 1), more than the target's 48.7 h. The rules also ask a single-participant `ahead` to say what repetition supports it. This one rests on design, not on a repeated result.
   Fix: add one clause saying the lead is per reader (pooled reading EEG reached 171 h in [2]) and that the verdict is by design. Optionally note Chisco's roughly 9.3 h reading phase per participant as the nearest dataset boundary case, marked as a calculation.

8. **Minor.** Population completeness (Appendix): the screened candidates do not include McGuire et al., "Towards Brain Passage Retrieval: An Investigation of EEG Query Representations" (arXiv 2412.06695). It is in the collection and retrieves passages from reading EEG. It may fall outside the rule (passage relevance, not word or sentence identity), but it should appear with an explicit include or exclude decision. Fix: add it to the screen with a reason.

LinkedIn check: the text agrees with the review except for the points carried over from findings 2, 4 and 6. "Other transformer word decoders need the same probe" is out of date, given the concurrent Jayalath & Parker Jones control. "(10.1 with all data)" misattributes the gain to data. "is the design of d'Ascoli et al." overstates the overlap. "None of 20 earlier silent-reading decoders had more than about 13 hours per reader" is supported.

Count: 8 findings (4 major, 4 minor).
