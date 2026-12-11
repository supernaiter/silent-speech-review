Evaluator: a language model separate from the writer

# Evaluation: TVTA (arXiv:2607.08236, wiki pid arxiv-2607-08236-tvta)

Sources checked: target text `papers/arxiv-2607-08236-tvta/source/text.txt` (v1, 9 Jul 2026; sha256 matches the review's metadata); EventLip abstract (Semantic Scholar record for doi:10.1145/3746027.3755404, MM '25, published 27 Oct 2025, pp. 8263–8272); the triplane network's Crossref record (doi:10.1145/3787856, TOMM, online 23 Feb 2026) and its abstract; Crossref for the DOIs below; the arXiv API for the arXiv ids. The review is not yet on origin/main of silent-speech-review.

Arithmetic checked and correct: 0.43 (77.49−77.06), 0.67 (77.49−76.82), 0.24 (77.06−76.82), 0.6% relative, 0.63 (75.59−74.96), 0.76 (76.54−75.78), 1.62 (76.58−74.96), 0.95 (77.49−76.54), 0.82 (75.78−74.96), 0.65 and 1.11 (Table 4), 0.21 (77.27−77.06), and the lead disappearing at CTC ratio 0.5 (76.34). Quotes from Sec. 2.2, 4.3 and 5 match the text. GPU (RTX 3090, Sec. 4) and Fig. 6 (12 segments) match.

## Findings

1. **Major: standing is wrong. A stronger matched prior result exists.**
   Text at fault (Verdict, sentence 1; also `standing`, `short`, `expert_take_long`, `en.summary`): "At publication the paper's 77.49% word accuracy … was level with the best prior result, 77.06% for HFR-Lip … and 77.49% is still the highest DVS-Lip accuracy reported today."
   Evidence: EventLip [5] (ACM MM 2025, published 27 Oct 2025, so 8.5 months before TVTA v1 and therefore prior) says in its abstract: "FAST-HG achieves 79.85% and 84.03% accuracy on the DVS-Lip and DVS-LRW100 datasets, respectively, significantly outperforming prior methods". DVS-Lip has one official speaker-disjoint split, and word accuracy is the metric on it. TVTA cites EventLip [46] in Sec. 1 and borrows its viseme table (Sec. 3.3), yet leaves it out of Table 1. At publication TVTA was therefore 2.36 points <!--calc--> below the best prior result, not level with it. As far as can be found, 79.85% is still the best DVS-Lip accuracy today. The writer had this as an open item in `verification_status` ("whether either exceeds 77.49% is open"), but the prose states the opposite as fact.
   Fix: change `at_publication` to "below the best prior" and `prior_best` to "79.85% EventLip [@zhang2025eventlip] (abstract; ACM MM 2025)". Set `today` to 79.85% EventLip. Rewrite Verdict sentence 1, for example: "At publication the paper's 77.49% DVS-Lip word accuracy [1] was 2.36 points below the best prior result, 79.85% for EventLip [5], which the paper cites but leaves out of Table 1. It is 0.43 points above the best entry in its own table, HFR-Lip at 77.06% [2]." Rewrite `short` the same way ("Below the best prior DVS-Lip event lip reader (77.49% vs EventLip's 79.85%) …"). The "surpassing previous state-of-the-art" overreach becomes stronger, not weaker. Lead with it: the claim is false against a paper the authors themselves cite.

2. **Major: state-of-the-art lines and cells name the target itself.**
   Text at fault: M06 "**State of the art:** this paper, 77.49% DVS-Lip accuracy (2026); best prior 77.06% [2]"; M12 "**State of the art:** this paper, 77.49% (2026); prior 77.06% [2]"; table cells "77.49% (this paper); prior 77.06% [2]" for M06 and M12; and `component_review.topics.M06….state_of_the_art` (pid = target, 77.49).
   Evidence: as in finding 1.
   Fix: "EventLip [5], 79.85% DVS-Lip word accuracy (2025, as reported in its abstract); this paper 77.49%, 2.36 points below." Put the same in both cells and in the JSON `state_of_the_art`. The M12 paragraph "This undoes 'surpassing previous state-of-the-art methods'" should open with the 2.36-point deficit. The 0.43-point margin over HFR-Lip then becomes the secondary point.

3. **Major: an unresolved item leaks into published prose.**
   Text at fault (Appendix M06): "… EventLip, HFR-Lip; the triplane network is date unresolved)". The JSON `verification_status.open_items` carries process notes: "their own papers are not in the collection", "which are outside the collection; whether either exceeds 77.49% is open", "first-public month is unresolved", "was not classified for pooling order".
   Evidence: Crossref gives the triplane network (TF-Net, doi:10.1145/3787856) as online on 23 Feb 2026. That is about 4.5 months before 9 Jul 2026, so it is [concurrent] under the ±6-month rule. Its abstract claims only "+1.6% … over other competitive methods" on DVS-Lip. A secondary summary gives 73.7%, below TVTA, so it does not change the standing. Rules forbid process notes in JSON and in Appendix parentheticals.
   Fix: in the Appendix, write "the triplane network [6] [concurrent] (Feb 2026)". Label ref 6 [concurrent] in References too. Remove the open_items, or rewrite them as resolved facts: "EventLip reports 79.85% on DVS-Lip (abstract); TF-Net reports a 1.6-point gain over its baselines on DVS-Lip". Drop the "collection", "not classified" and "open" wording.

4. **Major: the Acc1 criticism has the wrong target.**
   Text at fault (Where the claims outrun): "Sec. 4.3 calls the 67.23% Acc1 'close to the best previously reported result', yet it is the highest Acc1 in Table 1". The same framing appears in Question 3.
   Evidence: the authors' phrase most plausibly points to a result outside Table 1, likely EventLip's at 79.85% overall. So the sentence is not internally inconsistent. The real fault is that the stronger prior was left out of the table.
   Fix: "Sec. 4.3 calls the 67.23% Acc1 'close to the best previously reported result', a result absent from Table 1. EventLip [5], cited in Sec. 1, reports 79.85% overall on DVS-Lip and has no row, so Table 1 and the 'surpassing' claim (Sec. 5) leave out the strongest prior system." Keep the question, but ask why EventLip's 79.85% is omitted.

5. **Minor: inference stated as fact.**
   Text at fault: Verdict "every loss weight and module choice was picked on the test split (Tables 3–7)". The LinkedIn post has "were all chosen by test accuracy".
   Evidence: the paper reports the ablations on the test split and names no validation data (Sec. 4.1). It does not say how the selection was made.
   Fix: "every loss weight and module choice is reported on the test split, with no validation data named (Sec. 4.1; Tables 3–7), so the headline is the best of the tested cells."

6. **Minor: body length is over the cap.**
   Evidence: from "## Verdict" to before "## Appendix" is 7,156 characters (7,374 with the title block). The limit is 2,500–7,000.
   Fix: the rewrites for findings 1–2 and 4 can replace text rather than add to it. Trim the M12 paragraph, which repeats the Verdict figures (0.43, 0.67, the teacher below HFR-Lip).

7. **Minor: the usual-approach population omits cited decoders without source text, and the denominators hide them.**
   Text at fault: M06 "5 of the 7 earlier event-camera lip-reading decoders"; M12 "4 of 4" in the table.
   Evidence: TVTA's Table 1 and Sec. 1 list at least six further earlier DVS-Lip decoders: MSTP++, SSE-Net, E-Mamba, STCNet, HFR-Lip and EventLip. All of them are prior, and their designs are uncounted. The lessons require them to be counted as having no source text, not dropped. The Appendix lists them, but the body denominators read as complete.
   Fix: in the body, say "5 of the 7 earlier decoders with available text (6 further cited decoders unclassified)". Do the same for the M12 cell ("4 of 4 with text; 6 cited DVS-Lip studies unclassified").

8. **Minor: an inconsistent date for HFR-Lip.**
   Text at fault: "best prior 77.06% [2] (2025, Table 1)" versus the ref-2 citation "*Information Sciences*, 2026, 123026".
   Evidence: Crossref gives volume 742, June 2026 issue (the DOI suffix is 2025). The online-first date is in 2025, so it is prior either way.
   Fix: cite "Information Sciences 742 (2026) 123026" and use one year consistently, the online year 2025 with "online", or 2026.

9. **Minor: MSTP page numbers.**
   Text at fault: ref 3 "2022, 20094–20103".
   Evidence: Crossref for doi:10.1109/CVPR52688.2022.01946 gives pp. 20062–20071. The CVF open-access numbering differs, and the target copied that numbering.
   Fix: use 20062–20071 with the IEEE DOI.

10. **Minor: the "underexplored" rebuttal is worded more strongly than the review's own evidence.**
    Text at fault: Verdict "earlier event lip readers already process time at each location [3], [4]" and the bullet "already model time per location before pooling [3], [8]".
    Evidence: the review itself says "None of the 6 runs a full-length sequence model per location … which is the real departure". 3D kernels mix only a few neighbouring frames. Sec. 2.2's claim is about "fine-grained temporal evolution of localized spatial responses".
    Fix: "short-range local temporal processing before pooling (3D kernels, spiking state) is already standard [3], [4], [8]; what is new is a full-length sequence model at each location."

11. **Major: the LinkedIn text carries the wrong standing.**
    Text at fault (linkedin.txt): "The best earlier result it lists is 77.06% for HFR-Lip. Our review: level with the best, not ahead." and "EventLip and a triplane fusion network are cited but missing from the comparison table."
    Evidence: as in finding 1. The answer to the post's own headline question ("Is TVTA a new best …?") is no: EventLip reported 79.85% eight months earlier.
    Fix: "The best earlier result in its own table is 77.06% (HFR-Lip), but EventLip, which the paper cites and leaves out of the table, reported 79.85% on DVS-Lip in Oct 2025. Our review: 2.4 points below the best prior result, not a new best." Change the last bullet to "EventLip (79.85%) and a concurrent triplane fusion network are cited but missing from the comparison table." Reword "chosen by test accuracy" as in finding 5. The other LinkedIn numbers (0.43, 0.67, 76.82, 0.63–0.76, 0.95–1.62) are correct.

Checked and fine: DOIs and arXiv ids for refs 1, 3, 4, 7–12 match their titles. OT-CFM (arXiv v1 30 Jun 2026) is correctly [concurrent]. HFR-Lip, MTGA, SGRU, Bulzomi and Kanamaru are correctly prior. M12 qualifies for its own section because it undoes the named "surpassing" conclusion. `short` has no slot codes. No banned pipeline words appear before the Appendix. The text is English only.

Count: 11 findings (5 major: 1, 2, 3, 4, 11; 6 minor).
