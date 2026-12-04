# Evaluator: a language model separate from the writer

Review: VALLR: Visual ASR Language Model for Lip Reading (Thomas, Fish, Bowden; arXiv 2503.21408, first public 2025-03; ICCV 2025). Window used for dating: prior before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after.
Date: 2026-12-04. Inputs: the review .md, compact.md, claims.md, notes.json, slots.json, verdict.json, extra.json, refs.json, plan.json, the three audits. I checked them against the target's text (wiki arxiv-2503.21408), the cited papers' texts and the published topic tables. I also checked the DOIs on Crossref.

Severity counts: 4 major, 8 moderate, 10 minor (22 findings).

---

## Major

### 1. M06 state of the art leaves out Teng et al.'s best phoneme-plus-LLM row and its conditions
- Location: M06 "State of the art"; 13-components table M06 cell; slots.json M06 `sota`; extra.json `state_of_the_art_this_review`.
- Evidence: Teng et al. [6], arxiv-2507.18863, Table 1. "Ours(V-ASR)✓Video NLLB(1.3B) - 223 17.1 438 17.3" means the video-only phoneme front end with NLLB scores 17.1% on LRS2 and 17.3% on LRS3. "Ours(PV-ASR) ... 223 16.0 438 20.3" means the landmark-fusion variant scores 20.3% on LRS3. The review reports only the abstract's 20.3%. On LRS3 the 17.3% row is below VALLR's 18.7% and below USR 2.0 Huge's 17.6%. Teng's Stage 1 is "initialized from [2]", where [2] is Auto-AVSR, "pretrained on a 5000-English word vocabulary class from LRW, LRS2, and LRS3". The review does not state this condition.
- Fix: Give 17.3% on LRS3 (V-ASR, NLLB-1.3B) and 16.0% on LRS2 (PV-ASR) as the [concurrent] phoneme-plus-LLM state of the art. State the conditions: full LRS2/LRS3 training sets (223 h / 438 h) and Stage 1 initialized from Auto-AVSR. Revise "the gap" sentence to match.

### 2. "Best public-data LRS3 visual-only WER is 17.6%" is wrong, and the state-of-the-art lines omit the conditions that decide the result
- Location: M06 "State of the art"; M07 "State of the art" ("17.6% ... 1.1 points below VALLR"); table cells for M06 and M07.
- Evidence: SynthVSR (arxiv-2303.17200, 2023, prior) states "SynthVSR yields a new state-of-the-art VSR WER of 16.9% using publicly available data only". That entry is in this review's own M12 audit (`read_fulltext`, role sota), and `tally_vallr-...` for M12 records SynthVSR 16.9% as the state of the art. USR's Table 5 also lists "SynthVSR [53] 6,720 ... 16.9". Teng's 17.3% (finding 1) is also below 17.6%. The USR 2.0 Huge conditions appear in no state-of-the-art line. The paper says the model was "trained on LRS2 and LRS3 labelled data and unlabelled English-only VoxCeleb2 and AVSpeech, without the use of an external language model", with "∼2500 hours of unlabelled data". The "1.1 points below VALLR" comparison sets roughly 650 labelled plus about 2,500 unlabelled hours against 30 labelled hours, and does not say so.
- Fix: For a "best now" line, name SynthVSR 16.9% (public data, synthetic video and pseudo-labels, 6,720 h), or narrow the claim explicitly, for example to "without synthetic or automatically labelled data". Add the labelled hours, unlabelled hours and external-LM use to every state-of-the-art line. Drop "1.1 points below VALLR" or state both data budgets next to it.

### 3. The absence claim ("none of 4,906 prior ... applies [an LLM] to phoneme strings"; "4 [concurrent] studies and no prior one") rests on an unjustified boundary, an unreported pattern result and a missing prior that the target itself cites
- Location: Verdict, sentence 2; M07 evidence paragraph; Appendix "Counterexample search".
- Evidence:
  (a) The topic's own `llm_phoneme` pattern over the sentence-level population returns 2 prior hits (acl-emnlp24-vspll and doi-10.3390-s21237890; `dated_pattern_counts_vallr-...` `prior_pids`). The Appendix does not report them and does not say why they are excluded. The whole-wiki search uses a different regex.
  (b) The boundary covers phoneme strings but not viseme strings, and the review gives no justification. Two prior papers by the same group apply a pre-trained GPT to decode phonetic-unit strings into words. One is Fenghour et al. [7] (Sec. III: "the pre-trained Generative Pre-Training (GPT) Transformer"). The other is arxiv-2012.07528 (2020-12, "Disentangling Homophemes in Lip Reading Using Perplexity Analysis": "using perplexity analysis with a pre-trained autoregressive language model"). The review describes [7] itself, so in the Verdict the claim reads broader than the evidence.
  (c) The target's references [14]/[15], El-Bialy, Chen, Fenghour et al., "Developing phoneme-based lip-reading sentences system for silent speech recognition" (CAAI Trans. Intell. Technol. 8(1):129–138, 2023), are a phoneme-based sentence prior that is absent from the ledger. The target cites them as "Early phoneme-based methods [15, 48]" (Related Work). The rules require that such a prior be named through the target's citation and labelled.
- Fix: Narrow the claim to what the counts support, for example: "no prior study in the Appendix fine-tunes a generative LLM to map phoneme strings to sentences; a pre-trained GPT already scored viseme-derived word sequences [7] (and arxiv-2012.07528)." Report the 2 `llm_phoneme` prior hits with the reason for excluding each (VSP-LLM feeds continuous features; the Sensors 2021 hit describes [7]). Name El-Bialy et al. 2023 through the target's citation and label it as missing from the ledger.

### 4. Process wording in fields that get published (banned list)
- Location: extra.json and <slug>.json `verification_status.open_items` ("the 13 prior phoneme- or viseme-to-word hits are classified by snippet", "the other three are counted by snippet"); M06 audit `dated_pattern_counts_vallr-...design_checks` ("unit_to_word_two_stage prior hits (13) read by snippet"), which is appended to the published table; extra.json `fixed_version` ("same numbers checked").
- Evidence: "by snippet" is on the banned list. These strings sit in JSON that is published (the reviews.jsonl row and components/M06).
- Fix: Rewrite as plain data. For example, "13 pattern-match hits; 7 decoders with the design, 6 mentions (survey, dataset paper, related work)"; "3 further [concurrent] pattern-match hits (brain-to-text 2, cued speech 1)"; fixed_version "... ICCV 2025 version, same table values". Then grep every JSON again, including the appended audit keys.

---

## Moderate

### 5. Decoder count and version merge disagree across files, and the population includes non-decoders
- Location: review M06 "Usual approach" and Appendix ("7 decoders"); extra.json / <slug>.json `usual_approach_this_review` for M06 ("with 4 decoders using it") and M07 ("in 4 decoders"); extra.json `design_checks`.
- Evidence: The audit lists 7 decoders: 1807.05162, Access 2020, 2012.07528, 2104.04784, s21237890, 2305.14203 and 2107.00692. extra.json says 4 and calls arxiv-2012.07528 the "arXiv version" of the IEEE Access paper. In fact 2012.07528 is a different paper ("Disentangling Homophemes in Lip Reading Using Perplexity Analysis"), so counting both is correct. arxiv-2107.00692 (Shillingford, Assael, Denil) is a same-group design of [2]. The 13 mentions and the 375-study denominator include a survey (ieee-9522117-alrsurvey), a dataset paper (2301.10180) and a keyword-spotting paper (2009-01225-wakewords). The rules say populations are decoders only.
- Fix: Use 7 everywhere and correct the version note in extra.json. Mark 2107.00692 as a same-group design of [2]. State that the 375 and 13 are mention counts that include surveys and dataset papers, or remove those from the denominator.

### 6. Conditions for USR and USR 2.0 at 30 hours are incomplete
- Location: M12 "State of the art" ("both adding 1,326 unlabelled VoxCeleb2 hours"); Verdict ("at equal labelled hours").
- Evidence: USR Sec. 4.2 says "the 30-hour 'trainval' partition of LRS3 serves as our labelled dataset, while the remaining portion of LRS3 (without labels) provides our unlabelled samples". The Large LRS3+Vox2 setting adds the 1,326 h VoxCeleb2 subset on top of that, and notes c8 records 1,759 h of pre-training video. The rest of LRS3, about 400 h, is exactly the pre-train partition that VALLR says it excludes (Sec. 4.1: "we do not utilise the pre-training set"). USR's 21.5% (LRS3) and 15.4% (LRS2), cited in M12 and the Verdict, are rows with an external language model (USR Tables 5/6, "Language model" column ✓). Its no-LM LRS2 row is 16.0%.
- Fix: Write "30 labelled plus about 1,730 unlabelled hours (rest of LRS3 plus 1,326 h VoxCeleb2)". Note that USR's 21.5% and 15.4% use an external LM, which bears on the M07 comparison and on the LRS2/LRS3 ordering argument.

### 7. Internal contradiction about what explains the lead
- Location: M12 evidence ("No ablation in Secs. 5-5.1 explains this lead"); Verdict ("the gain sits in the language stage").
- Evidence: M06 uses Table 6 (Sec. 5.1) as "VALLR's control": 18.7% two-stage against 25.6% for ViT+LLM end-to-end with the same LLM. That attributes 6.9 points to the phoneme intermediate, not to the language stage. Table 5 (Sec. 5.1) isolates LLM size. The "negligible effect after 30 hours" quote concerns only extra video for the visual stage.
- Fix: Say that Secs. 5–5.1 isolate the intermediate representation (Table 6) and LLM size (Table 5), but that nothing separates the LLM's pre-training text from the test domain. Mark "the gain sits in the language stage" as (inference), or rephrase it as "the remaining lever is the language stage (Fig. 6)".

### 8. The M12 "usual approach" is a minority design
- Location: M12 "Usual approach"; 13-components table M12 cell ("30-hour setting; of 128 prior (pattern match 37)"); slots.json M12 `matched` 37.
- Evidence: 37 of 128 (29%) is not the field's default. The design the verdict rests on ("standard as a protocol": one WER, no spread) is the majority: at most 37 of 128 name any spread term (upper bound). "35 tabulate labelled and unlabelled hours" describes a mention pattern ("labelled hours / unlabelled hours") as tabulation.
- Fix: Make the usual approach "one WER per system without spread (at least 91 of 128 name no spread term, pattern match)". Treat the 30-hour setting as context. Replace "tabulate" with "mention".

### 9. Authors' own LRS2 caveat is not credited
- Location: Verdict, last sentence; "Where the claims outrun the evidence", bullet 1.
- Evidence: The Table 3 caption says: "Our method achieves competitive performance with other methods, without the requirement of extensive pre-training, additional labelled data, or additional audio modality as in the best performing approaches. We are the only method to train on only the LRS2 train dataset." The abstract and Sec. 5 prose ("achieving the lowest WER at 20.8%") overstate the result, but the caption is candid.
- Fix: Report the caption first, then the criticism: the caption calls the LRS2 result competitive and names others as best performing, while the abstract and Sec. 5 claim state of the art and the lowest WER among public-data models.

### 10. The verdict reasoning for M06 and M07 does not follow the rule branch it uses
- Location: M06 "Verdict: standard; the decomposition has read priors and the LLM swap is shown once"; M07 "Verdict: standard; the text-trained second stage has a read prior".
- Evidence: Table 6 isolates the phoneme intermediate, not an "LLM swap"; the LLM comparison is Table 5. For M07 the Verdict itself calls the LLM role new, so "standard" cannot rest on matching the usual approach (neural LM, 64 of 375). It rests on the second branch of the rule: the difference is not supported well enough to call. Tables 5 and 6 are LRS3 only, there are no seeds, and there is no non-LLM second stage on the same posteriors. M06 standard is correct, because the decomposition has read priors [2], [3], [7].
- Fix: M06: "the decomposition has read priors [2], [3], [7]; Table 6 isolates the intermediate on LRS3 only". M07: "standard: the generative-LLM stage has no prior in the Appendix, but its effect is shown on one dataset without seeds and without a WFST or seq2seq second stage on the same phonemes, so `ahead` is not met."

### 11. "What the field needs next" (M07) proposes work that [concurrent] and [later] studies already do
- Location: "What the field needs next", bullet 3.
- Evidence: Teng [6] [concurrent], Stage 2: "To mitigate phoneme errors propagated from Stage 1, we apply phoneme-level data augmentation during Stage 2 training using random insertions, deletions, and substitutions." arxiv-2609.20839 (PECT, Teng et al., [later]) adapts NLLB reconstruction to "increasingly realistic phoneme prediction errors". It lowers WER from 30.3% to 29.7% on LRS3 with HP-VSR-ResFiLM.
- Fix: Reframe the bullet as the missing comparison on VALLR's own set-up: text-derived against noise-augmented against predicted phonemes. Cite [6] and the later work.

### 12. Tally keys appended to the published tables carry values that contradict the review
- Location: M12 audit `tally_vallr-...`: usual_approach "supervision_kind=text_prompt" (slot-filled, 18 of 141), state_of_the_art SynthVSR 16.9%. M06/M07 `tally_vallr-...`: usual approach 291/633 and 143/633 ("today").
- Evidence: "supervision_kind=text_prompt" is the known key=value prep defect (writer brief: rebuild such topics). These tally keys sit beside the review's own `usual_approach_vallr-...` (167/375, 64/375, 37/128) and `state_of_the_art_vallr-...` (23.7%). The published tables would then show two different usual approaches and two different states of the art for this review.
- Fix: Rerun audit_tally after setting the review's usual approach and state of the art, or remove the key=value design from the appended tally, so that the appended keys agree with the review.

---

## Minor

### 13. `not_reported` with filled cells
- Location: slots.json and table rows for M03 ("28 h / 30 h; LLM LoRA on WikiText", not reported) and M11 ("LRS2/LRS3 test", not reported).
- Evidence: Frequent-errors checklist: "no `not_reported` with a filled cell".
- Fix: Either put only the missing item in the cell ("ViT initialization not stated"; "no overlap check against LLM text") or use `standard` and record the gap in the note.

### 14. Year and timing inconsistencies for Teng et al.
- Location: M06 "Teng et al. [6] [concurrent] (2025)" against Reference 6, ICASSP 2026 (Crossref: issued 2026-05-03). notes.json c12 has role "prior". M06 `tally_vallr-...read_prior` lists arxiv-2507.18863 and arxiv-2402.15151 together.
- Fix: Write "(2025 preprint; ICASSP 2026)" or use one year consistently. Set the c12 role to sota/concurrent.

### 15. Concurrent label missing in the Verdict
- Location: Verdict, "15.4% for USR [[5]]"; M12 evidence, "VALLR trails USR on BBC-sourced LRS2" (no citation).
- Fix: Add [concurrent] at the Verdict mention, and add [5] in M12.

### 16. Shillingford et al. reference lacks the published version
- Location: Reference 2 (arXiv preprint 2018 only).
- Evidence: Crossref has 10.21437/Interspeech.2019-1669, "Large-Scale Visual Speech Recognition", Interspeech 2019. Both wiki versions (isca-shillingford19-*) are already linked.
- Fix: Add the Interspeech 2019 venue and DOI. Keep first public as 2018-07.

### 17. M06 usual-approach wording goes beyond the pattern
- Location: M06 "Usual approach": "167 name CTC and 151 an attention sequence-to-sequence decoder from video to text".
- Evidence: The CTC regex is a bare mention. Related work and surveys are included (see finding 5).
- Fix: Write "167 mention CTC and 151 attention sequence-to-sequence (pattern match, mentions incl. related work)".

### 18. Capitalisation inside a quotation
- Location: "Where the claims outrun the evidence", bullet 4: "No self-supervised pre-training" (Fig. 1).
- Evidence: Source: "no self-supervised pre-training".
- Fix: Use lower case, or write [N]o.

### 19. Dangling references to dropped code entries in notes.json
- Location: notes.json t96 ("see t100"), t97 ("present in the repository (see t106)"), and the questions' entry_ids t78–t83 and t98–t107. The question "What does the code add..." also remains.
- Evidence: Those entries are no longer in notes.json. Dropping them is consistent with the code's first commit (2025-07-23) postdating first public. The review text has no code-based claims, which is correct.
- Fix: Remove the code references and that question, or move them to a non-published file.

### 20. verdict.json position overstates the match
- Location: verdict.json `position`: "leads matched work by 5 points".
- Evidence: The match is on labelled hours only. USR 2.0 Large also uses about 1,730 unlabelled hours.
- Fix: Write "leads work with equal labelled hours (plus about 1,730 unlabelled hours) by 5.0 points".

### 21. Same-group priors not reported
- Location: Appendix.
- Evidence: extra.json `same_group_priors` lists isca-lan09_avsp and isca-lan10_avsp (Bowden; no phoneme-to-LLM design). The rules ask for the authors' earlier designs to be counted and reported.
- Fix: Add one Appendix line: "Same-group priors: 2 (isca-lan09_avsp, isca-lan10_avsp), visual-feature comparisons, no phoneme-to-sentence stage."

### 22. Claim-table mapping
- Location: claims.md row 4 ("New is a LoRA-tuned Llama 3.2 in that role ...").
- Evidence: Mapped to t25, the GPT-2 23.9% quote, which does not support the Llama/LoRA wording. t119 or t5 would.
- Fix: Remap to t119 / t5 plus the audit count.

---

## Checked, no finding
- Dating: USR (arxiv-2411.02256, 2024-11) is correctly [concurrent]. Teng (2025-07) is [concurrent]. USR 2.0 (2026-02) is [later]. Shillingford (2018-07), Fenghour (2020), Peymanfard (2021-04) and VSP-LLM (2024-02) are prior.
- Quotes found verbatim in the sources: "a negligible effect after 30 hours" (Sec. 5.1); "independently" (Sec. 3.6); "phoneme prediction and word decoding" (Shillingford, Sec. 1); "the CMU dictionary" on OpenSubtitles (Peymanfard, Sec. III-B); "phoneme-level representations" (VSP-LLM, Sec. 1); "robust speaker invariance" (Abstract).
- Numbers confirmed: VSP-LLM 29.8% at 1,759/30 h (Table 1); USR 26.9% (Large, LRS3+Vox2, 30 h); USR 2.0 Large 23.7%; VoxCeleb2 subset 1,326 h; Table 6 18.7/25.6/30.7; Table 5 33.9/22.8/18.7 against "23.9%" in Sec. 5.1; Table 2 caption "22.1%"; 38 classes (Sec. 1) against 39 plus blank (Sec. 3.4).
- Arithmetic: 26.9−18.7=8.2; 23.7−18.7=5.0; (25.6−18.7)/25.6=27.0%; 1−30/433=93.1%; 1−30/(2,676+2,676)=99.4%; 25.5−18.7=6.8; no LRS2 row lies 3.5 from 20.8.
- The TED-transcript point is framed as a missing overlap check and marked (inference). It is fair.
- No code-based claims, consistent with the code postdating first public.
- DOIs (Crossref): 10.1109/ICCV51701.2025.00273 (pp. 2846–2856), 10.1109/MVIP53647.2022.9738749, 10.1109/ICASSP55912.2026.11462334 and 10.1109/ACCESS.2020.3040906 all resolve to the stated papers.
- CJK in the M12 table: the keys appended by this review and the rewritten `read_fulltext` and `used_by` contain no CJK. The Japanese text already in the published M12 table is in `candidates[131]` (arxiv-2412.18839) and `candidates[246]` (arxiv-2609.20839) snippets. Those entries are unchanged here, so an append does not republish them in a changed line.
- Gate: check_review.py gives 0 FAIL and 1 WARN (29 papers read, from the reused tables); body 6,973 characters.
