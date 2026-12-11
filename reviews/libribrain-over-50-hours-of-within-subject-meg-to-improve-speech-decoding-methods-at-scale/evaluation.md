Evaluator: a language model separate from the writer

# Evaluation: LibriBrain (arXiv:2506.02098)

Sources checked: target text and PDF in the wiki folder (arXiv v1, sha256 3271394c…, matches extra.json); Antonello 2024 (arxiv-2405.14055), Wang 2023 (arxiv-2309.07701), Sato 2024 (arxiv-2407.07595, v1 2024-07-10), Tang 2023 (pmc-11304553-fmri-semrec), LibriBrain100 (arxiv-2608-25204-libribrain100, v1 2026-08-25), Jayalath and Parker Jones 2026 (arxiv-2609.40359, v1), Unlocking (arxiv-2505.13446), Chisco (pmc-11582579-chisco); arXiv API for 2309.07701 and 2407.07595; Crossref for the Accou and Défossez DOIs; PMC records for the Yi and Dash DOIs. check_review.py: 0 FAIL, 1 WARN (read budget), body 6,852 characters.

## Standing check (requested)

- "New best at release" holds in the review's stated setting (perceived speech, any signal): 51.57 training hours (Table 2) against 20 h per participant for Antonello 2024 ("each subject listened to roughly 95 different stories, giving 20 hours of data across 20 scanning sessions", Sec. 3) and about 10 h per participant for Armeni-based MEG decoders (Wang 2023 Sec. 3.1; target Table 1, 10.0 h/subject). Ratios 2.6x and about 5x are correct. Sato 2024 (175 h, one participant reading aloud, first public 2024-07-10, about 11 months earlier) is correctly treated as prior and correctly used to refute the target's "deepest non-invasive speech brain recordings to date" (Sec. 1, Sec. 6); the narrower boundary (articulation enters the signal) is stated. No deeper prior perceived-speech decoder found. Labels prior / [concurrent] / [later] are right for all 12 references.
- Does the later brain-free control undo Table 5? Largely yes, but by inference across protocols, and the review omits the numbers that make the case strongest (finding 2).

## Findings

1. **major** — M03 state-of-the-art line contradicts the review's own M12 argument.
   Text: "LibriBrain100 [[4]] (2026, [later]) extends the same listener to 78.6 training hours and reports 0.739 balanced top-10 accuracy over 50 words (chance 0.2)."
   Evidence: 0.739 is from LibriBrain100 Appendix E.1, Fig. 14, "the supervised word decoding model proposed by d'Ascoli et al. (2025)" on Subject 0, i.e. the joint-window decoder that [7] shows reaches 22.0% on synthetic input against 22.3% on MEG for this same subject. The review's M12 section says this decoder's scores "say nothing yet about the recordings", yet presents one as the state of the art. (LibriBrain100's own main-text result with MEG-XL is 0.585 on the audiobook test, Fig. 2.)
   Fix: drop 0.739 from the M03 line (the slot is training hours; 78.6 h alone is the like-for-like value), or keep it only with the label "joint-window decoder; matched without brain signal by [7]" and add the brain-dependent figure from [7]: isolated decoding 9.5% balanced top-1 over 50 words (chance 2%).

2. **minor** — The Table 5 conclusion is stated as fact, transfers a different protocol, and leaves out the decisive numbers.
   Text: "comes from a joint-window decoder that a [later] study matched with no brain signal on this listener and on Armeni [[7]], so the ranking says nothing yet about the recordings" (Verdict); "the parity holds on Armeni too" (M12).
   Evidence: [7] Sec. 2.3 uses balanced top-1 over the 50 most frequent words, LibriBrain100 subject 0 (about 80 h incl. podcasts and sentence corpora) and the d'Ascoli 2025 decoder; Table 5 is top-10 over each dataset's 250 most frequent words with 51.57 h. [7] Appendix A.4, Fig. 7a (Armeni, all subjects pooled, sessions 1–8 train): joint MEG 16.3%, joint synthetic 17.6% (synthetic is higher, not merely at parity), isolated MEG 9.4%, isolated synthetic 5.5%. Against Sec. 2.3 (LibriBrain100 subject 0: joint MEG 22.3%, joint synthetic 22.0%, isolated MEG 9.5%), the synthetic signal alone reproduces most of the joint-condition gap between datasets (22.0 against 17.6 versus 22.3 against 16.3), while the brain-dependent isolated condition shows no gap (9.5% against 9.4%). That supports the review's position more strongly than what it cites, but it is still an inference from a different vocabulary size, metric and training amount.
   Fix: word it as an inference ("on the later control's 50-word protocol, a synthetic signal reproduces most of the gap between the two datasets (22.0% against 17.6%) and isolated decoding shows none (9.5% against 9.4%), so Table 5 does not show that the recordings are better"), replace "parity holds on Armeni" with "synthetic input scores higher than MEG on Armeni (17.6% against 16.3%)", and name the protocol differences once.

3. **minor** — Tang 2023 scaling result quoted selectively.
   Text: "fMRI decoding plateaued after 7.5 hours and stayed flat to 16 hours [[6]]".
   Evidence: the plateau is in Extended Data Fig. 7 (fraction of significantly decoded time-points; identification percentile rank). The main text says "Decoding scores appeared to increase by an equal amount each time the size of the training dataset was doubled" (Fig. 3b). The priority point stands either way.
   Fix: "fMRI decoding scores rose by an equal amount per doubling of training data up to 16 hours, while identification measures plateaued after 7.5 hours [[6]]".

4. **minor** — Pipeline wording before the Appendix.
   Text: "no earlier perception decoder in the recall sample exceeds the 20 fMRI hours per participant of [[2]] (Appendix)".
   Evidence: review-format rule 8 and writer_lessons ban process vocabulary before the Appendix; "recall sample" is search-process language.
   Fix: "no earlier perception decoder exceeds the 20 fMRI hours per participant of [[2]] (Appendix)."

5. **minor** — The 10-hours-or-more search is bounded to hour terms and misses minute-denominated corpora.
   Text (Appendix): "Recall sample: 12 keyword matches for 10 or more hours per participant in items up to 2024 across all signals".
   Evidence: Chisco (Zhang et al., Scientific Data, 2024-11-21, prior) reports "Each subject's EEG data exceeds 900 minutes, representing the largest dataset per individual currently available for decoding neural language to date" (about 15 h; 5 s silent-reading phase plus 3.3 s imagined phase per trial, decoder on imagined speech). It does not change M03 (15 h < 51.57 h; imagined-speech decoder falls outside the perception population), but it is a prior per-individual depth claim the absence statement should cover.
   Fix: add minutes to the search terms and list Chisco among the named exclusions ("imagined-speech decoder; about 15 h EEG per participant, of which about 9 h silent reading <!--calc-->").

6. **minor** — M12 state-of-the-art cell gives a control result without its conditions.
   Text: "Overlap-preserving brain-free control, 22.0% against 22.3% on MEG [[7]] [later]".
   Evidence: the number is balanced top-1 over 50 words on LibriBrain100 subject 0, not the target's 250-word top-10 condition; the format allows a state-of-the-art cell only with the deciding conditions or "–".
   Fix: "Overlap-preserving brain-free control [[7]] [later] (50 words, top-1: 22.0% synthetic against 22.3% MEG)", or keep the design name only.

Other checks passed: all quoted target numbers (51.57 h; 0.3621 and 0.3261; 0.1168, 0.0399, 0.0259; Table 1 hours; "balanced accuracy exceeding 60% with 100 repetitions" against a Fig. 7 y-axis labelled "Micro F1"); Sato 48% / 2.5% top-1; Unlocking's noise control ("random noise of the same mean and standard deviation as true samples"); LibriBrain100 78.6 h and 32 subjects at about 44 minutes each; design counts 24/25 and 19+5+1=25 with denominators; all DOIs and arXiv ids match their titles; English only; `short` has no slot codes; M12 section is tied to a named conclusion (the Sec. 4.3 / Table 5 dataset ranking).

Count: 6 findings (1 major, 5 minor).
