Evaluator: a language model separate from the writer

# Evaluation: Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition (arxiv-2302.08102)

Sources checked: target text (wiki arxiv-2302.08102, v2) Tables 5, 6, 8, 9, 10, Sec. 1, 2.2, 4.1, 4.3, 5.2, 5.3; user-dependent padding (arxiv-2208.04498) Sec. 4.3, Tables 2, 5, 6, Fig. 3 text; LSHUC (bmvc23-separable-vsr) values as recorded in notes; arXiv API first-submission dates; Crossref for all six DOIs; He et al., ICASSP 2024 (PDF from the authors' lab page, sha256 78ac66aef934ec31fff0c3b83b16d5ba2e9ab7d3c4305fdeb5cde40845225eab). Body length (Verdict to before Appendix, without the table) 5,713 characters: within range. All DOIs and arXiv ids match their titles, venues and years.

## Findings

1. **Major: "today" misses a stronger later result on the same task.**
   Text at fault: "today [later] LSHUC [[3]] reports 3.59% and 90.45%, and the paper's own 2024 revision 90.86%" (Verdict; same in `standing.today`, the M03 State-of-the-art line and the M03 table cell; `short` "since passed").
   Evidence: He, Yang, Wang, Zhu, Wang, "Speaker-Adaptive Lipreading via Spatio-Temporal Information Learning", ICASSP 2024, doi:10.1109/ICASSP48485.2024.10447378. Same GRID test speakers (1, 2, 20, 22), same LRW-ID 20 speakers, same 1/3/5-minute adaptation, frozen baseline, five random draws averaged (Sec. 3.1, 3.3). Table 2 (GRID WER, 5 min): proposed 2.73%, MLP-based LoRA 2.90%, full fine-tune 2.51%, prompt tuning [5] 3.80% (unadapted 9.73%). Table 1 (LRW-ID ACC, 5 min): proposed 91.17%, full fine-tune 91.13%, padding 90.72% (unadapted 88.48%). Both beat LSHUC (3.59%, 90.45%) and the revision's 90.86%. The work's own verification_status lists He et al. 2024 as known and unused. A source is reachable at the lab page.
   Fix: set today to He et al. 2024: 2.73% WER on GRID and 91.17% on LRW-ID at 5 minutes, from a stronger unadapted model (9.73%, 88.48%). Keep LSHUC as an intermediate later result. Update `standing.today`, the first Verdict sentence, the M03 State-of-the-art line and the table cell. Add the reference, labelled [later]. The relative-error argument ("the paper removes more of its own error") should then be recomputed: He et al. 72% on GRID <!--calc--> against the paper's 68%.

2. **Major: user-dependent padding is labelled [concurrent] but used as the prior best, and the absence count depends on that label.**
   Text at fault: "against 5.67% for the same group's [concurrent] user-dependent padding, posted six months earlier"; "none of the 331 earlier lip-reading decoders learns padding or input prompts (Appendix)"; "the padding prompt is user-dependent padding [[2]], the one learned-input design among earlier and [concurrent] lip readers"; `standing.prior_best` = UDP.
   Evidence: arXiv 2208.04498v1 was submitted on 2022-08-09 and the target's v1 on 2023-02-16 (arXiv API), 6 months and 7 days apart, so it falls outside the ±6-month window. It appeared at ECCV in October 2022. It is the same group's earlier paper, and the target cites it as previous speaker-adaptive VSR work ([18], Sec. 2.2). The rules count same-group earlier designs as priors. The review is also inconsistent with itself: under rule 92, a [concurrent] work cannot be the "prior best" in the standing, yet the review uses it that way and calls it "earlier".
   Fix: label [[2]] prior (same group). Change the absence claim to "1 of 332 earlier lip readers learns padding ([[2]]); none learns addition or concatenation prompts". Rest M03 `ahead` on (b): GRID 3.80% against 5.67% at 5 minutes on the same speakers and minutes, a margin far larger than any fold spread. Also rest it on design for the addition and concatenation forms only. Update the Appendix rows (prior learned padding 1, [concurrent] 1). Note that the published review of [[2]] labels this target [concurrent] at month granularity. Either align the two or state the day-level dates in the Appendix.

3. **Major: wrong prior-best value on LRW-ID.**
   Text at fault: "and 89.99% on LRW-ID against 87.91%"; "so most of the 2.08-point advantage there is the stronger unadapted model"; `standing.prior_best` "87.91%".
   Evidence: in UDP Table 5, "Proposed Method + SI" scores 87.59 / 88.14 / 88.48 on LRW-ID at 1/3/5 minutes. The best prior at 5 minutes is therefore 88.48%, not 87.91%. On GRID, 5.67% stays the best, since +SI gives 5.80%.
   Fix: prior best on LRW-ID is 88.48% [[2]]. The margin becomes 1.51 points <!--calc-->. The unadapted gap (87.54% against 85.85%, 1.69 points) now exceeds the margin. So the LRW-ID advantage is entirely the stronger starting model, and the gain from adaptation itself is smaller than UDP+SI's (2.45 against 2.63 points) <!--calc-->. The "new best" standing holds on both corpora, but the LRW-ID part should be stated as carried by the backbone.

4. **Major: the M12 criticism overstates and uses the wrong yardstick.**
   Text at fault: "The claim that prompts 'even outperform the finetuning methods' on LRW-ID (Sec. 5.2) is unsupported: the lead is 0.08 points at 5 minutes"; "The 0.08-point lead is about 24 of 29,923 test videos, below the binomial standard error of about 0.17 points for one system at 90% accuracy"; `short` "rests on a 0.08-point, test-selected lead".
   Evidence:
   - The authors' sentence is about "using under 5 minutes of adaptation data". In Table 9 the prompts lead fine-tuning (88.41 / 89.15 / 89.91) at all three sizes: P+C by 0.12 / 0.30 / 0.08, and A+P+C by 0.14 / 0.24 / −0.16. The direction is consistent at 1 and 3 minutes for both reported combinations. The 5-minute cell is the weakest point, not the claim's only support.
   - The Mean column averages 20 per-speaker accuracies (Table 1 test sizes range from 468 to 7,239 videos). A 0.08-point gap in that mean does not convert to 24 pooled videos.
   - An unpaired one-system binomial error is not the spread of a paired difference on identical test clips.
   - Prior UDP already reported padding above full fine-tuning on LRW-ID below 30% of adaptation data (Fig. 3, Sec. 4.3). Later He et al. 2024 reproduce the pattern: padding above fine-tuning at 1 and 3 minutes, below at 5 (89.41/90.34/90.72 against 89.14/90.10/91.13). The small-data direction is therefore repeated across papers.
   - The test-set selection of combination, prompt length and padding depth, the single fine-tuning learning rate, and the missing folds remain valid.

   Fix: replace "unsupported" with "not established beyond run spread at 5 minutes, and the margins are set by choices made on the test speakers". Drop the 24-video and binomial-error sentence, or replace it with a statement that no per-speaker paired test or fold spread is given. Credit the repeated direction at 1 and 3 minutes, and its prior appearance in [[2]]. Shorten `short` accordingly. The M12 section can stay, since it targets a named conclusion, but the conclusion should be narrowed rather than declared undone.

5. **Minor: wrong value for the best prompt at 1 minute.**
   Text at fault: "attention adapters beat the best prompts at 1 minute (88.93% against 88.53%)".
   Evidence: Table 9 gives A+P+C 88.55% at 1 minute, above P+C's 88.53%.
   Fix: "88.93% against 88.55%". The conclusion is unchanged.

6. **Minor: a later work is used where prior evidence exists.**
   Text at fault: "The 56% relative gain at 1 minute (Sec. 5.1) is measured from a 12.04% baseline, weaker than LSHUC's 9.59% on the same split [[3]]."
   Evidence: two prior unadapted baselines on the same held-out GRID speakers are available. UDP reports 11.12% [[2]] (same halves). Kandala et al. 2019 report 8.6% [[4]] (same speakers, whole speaker data, i-vector system 7.3%). Later LSHUC (9.59%) and He et al. (9.73%) only confirm the point.
   Fix: cite the prior 11.12% [[2]] and 8.6% [[4]] (different test set) as the yardstick, with [later] values as confirmation.

7. **Minor: the closest deep-learning-era supervised lip-reading adaptation prior is not named.**
   Text at fault: "the closest priors use visual i-vectors [[4]] or adversarial retraining [[5]]".
   Evidence: the target's own ref. 78 is Almajai, Cox, Harvey, Lan, ICASSP 2016, doi:10.1109/ICASSP.2016.7472172. It covers speaker-adaptive training with fMLLR feeding a DNN lip reader. The M03 audit records it as a read prior (Sec. 3, 4), but the review text and references omit it.
   Fix: add it to the closest priors and to the "MLLR or MAP" examples.

8. **Minor: the table's state-of-the-art cell is not the best value the review itself reports.**
   Text at fault: M03 cell "[[3]] (2023): LRW-ID 90.45%, GRID 3.59% WER, 5 min", while the Verdict cites 90.86% from the revision.
   Fix: after finding 1, use He et al. 2024 (2.73% WER, 91.17%, 5 min).

9. **Minor: process notes and banned wording in the JSON.**
   Text at fault: `verification_status.target_read` "full text of v2 including Tables 1-12 ..."; `open_items` "are the reviewer's calculation from Table 1 test counts" and "has no source text in the collection; it is not used as state of the art".
   Evidence: "full text" is banned in JSON values, and the open items are process notes.
   Fix: write "v2 including Tables 1-12; v1 tables compared for the standing values". Drop the calculation note, which becomes obsolete after finding 4. Drop the He et al. item, which becomes obsolete after finding 1.

## Specific points requested

- **Standing at first posting:** "new best" holds on both corpora. GRID 3.80% beats 5.67%. LRW-ID 89.99% beats 88.48%, not 87.91% (finding 3). This holds only once UDP is correctly treated as a prior (finding 2). Kandala 2019 (8.6% to 7.3% on the same speakers) does not provide labelled minute-based adaptation, and no stronger prior exists in the collection.
- **"Today" (LSHUC 3.59% / 90.45%):** outdated. He et al. ICASSP 2024 reach 2.73% / 91.17% under the same protocol (finding 1).
- **M03 "ahead by design, 0 of 331":** not valid as written. UDP is a same-group prior outside the ±6-month window that already learns padding. `ahead` survives under (b) on GRID and by design for the addition and concatenation forms (finding 2).
- **M12, "0.08-point lead picked on test":** the selection-on-test criticism is valid. "Unsupported" is too strong, and the 24-video / binomial-error arithmetic is misapplied (finding 4).

Count: 9 findings (4 major, 5 minor).
