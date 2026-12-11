Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arxiv-2603-07263-cavsr (arXiv:2603.07263v1, 7 Mar 2026). Checked: the review .md, verdict.json, slots.json, the review .json, both audits, notes.json, plan.json, linkedin.txt; the target source text in full; Chinese-LiPS (arxiv-2504.15066) Sec. IV and Tables II-III; arXiv records for all ten cited arXiv ids; arXiv:2510.08618 (abstract and HTML v1, Table 6 and Appendix C).

## Findings

1. **Major: the standing misses a lower Chinese-LiPS result from a [concurrent] system with the same backbone and the same kind of trace.**
   Text at fault: "no later clean Chinese-LiPS result is lower" (Verdict, verdict.json `position` and `standing.today`); "State of the art: VASR itself (2026), 1.80% CER on Chinese-LiPS" (M06); `short`: "Best reported Chinese-LiPS result (1.80% CER vs 2.58% before)"; linkedin.txt: "No later result is lower."
   Evidence: VAPO (Hu, Qiu, Wang, Liu, Sang, "VAPO: End-to-end Slide-Enhanced Speech Recognition with Omni-modal Large Language Models", arXiv:2510.08618, v1 8 Oct 2025) reports ChineseLips CER 1.298 for VAPO-7B and 1.548 for VAPO-3B (Table 6, Appendix C). Both are fine-tuned from Qwen2.5-Omni on the synthetic SlideASR-S set with GRPO and write a `<think>` block of visual priors before the `<answer>` transcript. The split is not stated in what I could see. The paper appeared five months before the target, so it is [concurrent] and does not change "new best against prior work". It does make "best reported", "no later result is lower" and the "today" value false: the best value today is 1.30% (split unstated), not 1.80%. The paper is not in the collection, so the audit's two [concurrent] entries do not include it.
   Fix: add VAPO as [concurrent]. Rewrite the first Verdict sentence as "new best against prior work (2.58%); a [concurrent] Qwen2.5-Omni-7B system trained with a think-then-transcribe policy reports 1.30% on ChineseLips [n] (split not stated)". Set `standing.today` to that value and fix the M06 and M07 State of the art lines and table cells. Change `short` to "Best Chinese-LiPS result against prior work (1.80% vs 2.58%)…" and fix the LinkedIn sentence the same way.

2. **Major: an independent measurement of the same untuned backbone contradicts the target's baselines, and the review builds positions on those baselines.**
   Text at fault: "the visual share of the drop from the untuned backbone's 22.45% is unmeasured" (Verdict); "VASR still beats them, by 0.78 points rather than 1.67 over the best Table 2 baseline" (claims); "for which video helps on the authors' set (19.25% to 12.21%) and hurts only on Chinese-LiPS (11.71% to 22.45%)" (claims).
   Evidence: the target's Table 2 gives untuned Qwen2.5-Omni-7B 11.71% (audio) and 22.45% (A/V) on Chinese-LiPS. VAPO Table 6 gives the same untuned model, without context, 2.243% on ChineseLips, Qwen2.5-Omni-3B 1.937%, and 14.340% for Qwen2.5-Omni-7B fed slide images end to end. If the scoring is comparable, the target's audio-only baseline is about five times too high. Most of VASR's gain on Chinese-LiPS would then come from fine-tuning or from text normalisation, not from the trace or the video, and VASR (1.80%) would lead a correctly scored untuned 3B audio-only model by only about 0.14 points<!--calc-->. This is the strongest confound to the paper's central claim, and the review omits it. It also weakens the review's 1.67-point lead and its "rich context degrades" argument, both of which take the 11.71% figure as given.
   Fix: in "Where the claims outrun the evidence", add a bullet that sets 11.71% (target, Table 2) against 2.24% (VAPO, Table 6, [concurrent]) for the same untuned model. Ask the authors about text normalisation and prompts. Mark the 22.45% "drop" in the Verdict as resting on the paper's own baseline scoring.

3. **Major: the M06 section omits the [concurrent] design that matches its novelty claim.**
   Text at fault: "none of the 12 classified earlier recognisers … trains one model to write a visual description, Pinyin and a disambiguation step before the transcript (Appendix)"; Appendix M06: "none trains a trace before the transcript."
   Evidence: VAPO (arXiv:2510.08618, Oct 2025) trains Qwen2.5-Omni to emit slide-derived visual priors in a think block before the transcript. It is [concurrent], so `ahead` against prior work survives under rule (a). The design is the same family, however (trained visual-context trace inside one omni model), on the same backbone and the same benchmark. A reader who is told nobody does this, with no [concurrent] note, gets a wrong picture of the field.
   Fix: keep `ahead`. Add one sentence to M06: "[concurrent] VAPO [n] trains the same backbone to write visual priors before the transcript, with reinforcement learning rather than supervised traces and without a phonetic stage." Add it to the Appendix population as [concurrent].

4. **Minor: "by a matched ablation" is not a ground for `ahead`.**
   Text at fault: "Verdict: ahead, by design and by a matched ablation on two test sets." (M06)
   Evidence: SKILL.md step 4 judges `ahead` against prior work only. An internal ablation shows that the component contributes. It is not a result beyond a prior system. The ablation has one run per row, and Table 3 gives no spread.
   Fix: "Verdict: ahead by design (Appendix); the ablation (Table 3, one run each) shows the trace contributes."

5. **Minor: the description of the Chinese-LiPS comparators overstates fine-tuning.**
   Text at fault: "2.58% from the dataset's own fine-tuned Whisper large-v2 with lips and slide text (2.99% without lips)" (Verdict); "the dataset's fine-tuned baselines, 2.99% and 2.58%" (claims); "Whisper large-v2 trained on 85.37 hours" (M06 State of the art).
   Evidence: Chinese-LiPS Sec. IV-B: in the lip setting "we fine-tune the gated cross-attention layer of the Whisper-Flamingo model". In the speech-only setting they "use the original Whisper model and also fine-tune the entire Whisper model", and Sec. IV-D says "Using the original Whisper model with only speech achieves a CER of 3.99%". The paper does not say that row 4 (2.99%, OCR plus InternVL2 prompts, no lips) comes from a fine-tuned model. For 2.58%, only the gated cross-attention layers were trained. The notes.json quote for c1 does not contain "fine-tuned".
   Fix: "2.58% from Whisper-Flamingo (Whisper large-v2 with gated cross-attention trained on the 85.37 h training set) with lips and slide text; 2.99% with slide prompts and no lips". Drop "fine-tuned" for 2.99.

6. **Minor: the rebuttal of "homophone-rich languages" leaves out the citation scope of that claim.**
   Text at fault: "Chinese-LiPS had already reached 2.99% CER on Mandarin with slides alone [2] (Table III), against the authors' claim that earlier context work fails on 'homophone-rich languages' (Sec. 1)."
   Evidence: the target's sentence is about works [17-21] (How2, AVATAR, SlideAVSR, AVNS, AVFormer). Chinese-LiPS is [16], which the authors treat separately as "confined to highly constrained scenarios". The point still stands, because the authors do not credit [16] with handling Mandarin homophones, but the review presents the claim as covering Chinese-LiPS.
   Fix: "…against the claim that earlier context work [17-21 in the paper] fails on homophone-rich languages; the authors set Chinese-LiPS aside as 'highly constrained' (Sec. 1) although it is Mandarin and slide-based."

7. **Minor: the M06 and M07 table cells give a count that does not match the usual design they name.**
   Text at fault: "Direct transcript (12 of 12); external text step in 5 (0)" (M06); "Whole-frame fusion (7 of 12); text prompts (5 of 12) (7)" (M07).
   Evidence: writer-brief says the table count is the number of studies using the named usual design. For M06 the named usual design is the direct transcript (12), but `matched` is 0, which is the count of the target's own design. The rendered "(0)" therefore reads as zero studies using the usual approach.
   Fix: set M06 `matched` to 12 and `n` to 12. Alternatively, drop the inline "12 of 12" and let the renderer print it.

8. **Minor: the State of the art cells for M06 and M07 give an earlier result, not the best now.**
   Text at fault: "[2] 2.58% CER on Chinese-LiPS" in both cells.
   Evidence: review-format.md says the State of the art cell is the best work now. On the same task and condition that is VASR's 1.80% or the [concurrent] VAPO's 1.30% (finding 1), not 2.58%.
   Fix: "[concurrent] VAPO 1.30% CER on ChineseLips (split not stated); VASR 1.80%".

9. **Minor: four references list only "arXiv preprint" although the works appeared at venues.**
   Text at fault: refs [4], [5], [10] and [11] give "*arXiv preprint*".
   Evidence: all arXiv ids and titles match arXiv (checked all ten). The venues I recall are: SynesLM, Interspeech 2024; Wu et al. Mixture-of-Experts AVSR, IEEE SLT 2024; SlideAVSR, ACL 2024 ALVR workshop; LCB-net, ICME 2024. These are from memory and should be confirmed against the publisher records.
   Fix: confirm each venue and update refs.json and the .bib.

10. **Minor: linkedin.txt carries the standing error and one loose phrase.**
    Text at fault: "No later result is lower."; "none of the 12 earlier visual-context recognisers we classified trains one model…"; "earlier systems fed OCR text in from outside".
    Evidence: finding 1 covers the first sentence. On the second, "we classified" is process wording, and the count should name its population as in the review. On the third, 7 of the 12 earlier systems fuse whole-frame features, so OCR prompting is not the general case (review M07). The other numbers check out against the paper: 1.80, 2.58, 2.99, 0.85/1.64, 5.29 above Doubao's 3.47, 230 h.
    Fix: "Best Chinese-LiPS result against earlier work; a [concurrent] system (VAPO) reports 1.30%." "None of 12 earlier recognisers that use visual context beyond the lips…" "Earlier systems either fused frame features or fed OCR text in from outside."

## Checked and correct

- All target numbers match the paper: Table 2 (4.59/11.81, 4.41/11.97, 7.56/12.39, 22.45/12.21, 3.47/17.17, 11.71/19.25, 1.80/11.02) and Table 3 (2.65/12.66, 4.19/16.25, 5.29/18.94).
- The own-arithmetic figures are correct and marked: 30% below 2.58, 0.85/1.64 points, 32%/13% relative, 0.78 and 1.67 points.
- The quotes are exact.
- The Chinese-LiPS facts hold: 21 test speakers, 3,908 segments, 85.37 h training data, no speaker overlap.
- The window is right (v1 7 Mar 2026; prior before 2025-09).
- Donut-Whisper (2601.18393, Jan 2026) is correctly [concurrent].
- Lend a Hand (2503.21785, Mar 2025) is correctly prior.
- All arXiv ids match their titles.
- The body is 6,648 characters.
- There is no pipeline vocabulary before the Appendix and none in the JSON.
- `short` has no slot codes.
- M12 is not raised as a section.

Count: 10 findings (3 major, 7 minor).
