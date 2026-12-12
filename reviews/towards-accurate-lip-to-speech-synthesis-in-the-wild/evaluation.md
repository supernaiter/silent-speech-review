Evaluator: a language model separate from the writer

# Evaluation: towards-accurate-lip-to-speech-synthesis-in-the-wild (arxiv-2403.01087)

Sources checked: target text (wiki papers/arxiv-2403.01087/source/sc_text.txt, Secs. 1-6, Tables 1-4); SVTS (arxiv-2205.02058, Table 2); Multi-task L2S (arxiv-2302.08841, Tables 2-3); ReVISE (arxiv-2212.11377, Table 1); Hegde et al. 2022 (arxiv-2209.00642, Sec. 4.2, Table 3, refs [24], [26]); Hueber 2008 (isca-hueber08_interspeech) and Hueber and Bailly 2016 (doi-10.1016-j.csl.2015.09.008, abstract, Secs. 1, 4.1); LipAdapter (isca-ghosh26b-lipadapt, Table 1); SLD-L2S (arxiv-2602.11477, Table 1); M06 audit Neural Dubber quote; Crossref for all DOIs. check_review.py: 0 FAIL, 1 WARN (read budget from reused topic tables), body 6,865 characters.

Confirmed correct: LRS3 0.58/0.37 and LRS2 0.65/0.47 (Table 1); SVTS LRS3 unseen 0.507/0.271; Multi-task L2S LRS2 0.526/0.341 and LRS3 STOI 0.497 (its Table 3) against 0.48 in the target's Table 1; LipAdapter Table 1 rows 23.1% (Accurate L2S), 21.2% (LipAdapter), 21.4% (LipVoicer), 28.5% (V2SFlow); SLD-L2S LipVoicer 20.62%; ReVISE 33.9% with 5.6% on real audio; Table 3 values and the AV-HuBERT 46.6 (Sec. 5) vs 46.1 (Table 3) mismatch; the Table 4 duplicate (the "Face crops" row 1.17 / 0.40 / 0.22 / 7.847 / 6.904 is identical in all five columns to the Deep Lip Reading row of Table 3); Hueber 2008 "currently at 60 %"; the Hegde 2022 "not ideal" quote; Neural Dubber "Hvid is used as the query, and Hpho is used as both the key and the value" (M06 standard by design holds); the paper reports no recognizer score on its synthesized speech (metrics are PESQ, STOI, ESTOI, LSE-C, LSE-D and MOS; the only WERs are the lip readers' own L2T-WER and the ALS lip-to-text ~37%). Chronology labels (LipVoicer [concurrent], LipAdapter and SLD-L2S [later], ReVISE, Multi-task L2S, Hegde 2022 prior against first public 26 Oct 2023) are right. All DOIs resolve to the stated titles.

## Findings

1. **Major. A paper the review calls "new best" has no `ahead` component.**
   Text at fault: Verdict "At publication in October 2023 this system [1] was the best video-to-speech system ..." together with "Both changed components are standard in design" and the table (M06 standard, M07 standard, M12 behind, all others standard / not applicable).
   Evidence: SKILL.md step 4: "`standard` is not a default. If the paper's headline result was the best of its time, at least one component is `ahead` under (b) or (c): find which one carries the gain", and "A component that existed elsewhere but is first made to work for this task at this scale is `ahead` under (b) or (c), not `standard`." The review's own standing (LRS3 ESTOI 0.37 vs 0.271, LRS2 0.47 vs 0.341) is a matched-condition margin of 0.06-0.13 ESTOI over every prior system reporting the measure, and the LipAdapter word-error re-run (23.1% vs 57.4% Multi-task L2S, 90.6% VCA-GAN) confirms it on content.
   Fix: mark M07 `ahead` under (b): recognized-text-driven synthesis made to work on in-the-wild multi-speaker sentences, LRS3 STOI/ESTOI 0.58/0.37 against the best prior 0.530/0.313 (SVTS-L, LRS3+VoxCeleb2) and LRS2 0.65/0.47 against 0.526/0.341 (Multi-task L2S); closest priors Hueber 2008/2016 (one and two speakers, ~60% phone accuracy) and the Hegde 2022 cascade baseline (finding 2). Keep the design-level point (route not new) in the prose, and keep the label-matching caveat (VTP trained with LRS2+LRS3 text) as a separate finding in the same section. Alternatively put the `ahead` on M06 under (b), but pick one and say why; update `short`, slots.json and verdict.json.

2. **Major. M07 misses the same group's prior in-the-wild lip-reader-text-to-speech route and misattributes the gain.**
   Text at fault: "106 of 109 earlier video-to-speech studies synthesize from the video alone (Appendix); the three exceptions, by Hueber et al. [5], [6] ..."; "repeats the recognize-then-synthesize route of Hueber et al. [5], [6] with a far stronger lip reader"; Verdict "The gain is carried by the pretrained lip reader".
   Evidence: Hegde et al. 2022 [11] (prior, same group) ran "Lip-to-text [26] + TTS [24]" on LRW and LRS2 (Table 3, Sec. 4.2.3), where [26] is Prajwal et al., "Sub-word level lip reading with visual attention", i.e. the same VTP lip reader, and [24] is Jia et al. 2018 multi-speaker TTS. So the in-the-wild VTP-text-to-speech route existed one year earlier; what the target adds is the video-conditioned aligner. The target's own Table 1 shows the same VTP text through a plain TTS gives ESTOI 0.01 (LRS3) and 0.02 (LRS2), so the lip reader alone carries nothing on the paper's headline measure; Table 3 shows the dependence on the lip reader, Table 1 the dependence on visual alignment. The audit excludes [11] only as "baseline only", which the inclusion rule ("text or phones recognized from the input are used at inference to drive synthesis") does not exempt.
   Fix: in M07 Usual approach write that the route had earlier designs by Hueber et al. [5], [6] (lab, one or two speakers) and, in the wild, as a baseline in Hegde et al. 2022 [11] with the same VTP lip reader, which scored LRS2 STOI 0.11; revise the count (107 of 110 or state the baseline separately with its decision). Replace "The gain is carried by the pretrained lip reader" with "The gain needs both parts: with Deep Lip Reading text the pipeline falls to LRS2 ESTOI 0.22, below Multi-task L2S (Table 3), and with VTP text but no video conditioning it falls to 0.02 (Table 1)."

3. **Minor. Prior best on LRS3 STOI/ESTOI understated.**
   Text at fault: "LRS3 STOI 0.58 and ESTOI 0.37 against 0.507 and 0.271 for SVTS [2]" and verdict.json `prior_best`.
   Evidence: SVTS Table 2 also reports SVTS-L trained on LRS3+VoxCeleb2, LRS3 unseen: PESQ 1.26, STOI 0.530, ESTOI 0.313. It uses extra training data, but the target's VTP features and text also come from a model trained with text on LRS2+LRS3, so neither side is data-matched. The "new best" standing still holds (0.58/0.37).
   Fix: "against 0.507 and 0.271 for SVTS trained on LRS3 alone (0.530 and 0.313 with VoxCeleb2 added) [2]"; same in `prior_best`.

4. **Minor. M12 uses Table 2 selectively.**
   Text at fault: "the cascade scores LRS3 ESTOI 0.01, yet listeners rate it more intelligible (3.61 against 3.49, Table 2)".
   Evidence: In the same Table 2 the target scores higher on (B) Content clarity, 3.52 against 2.87 for the cascade. The behind verdict stands (3 of 4 prior LRS2/LRS3 systems report a recognizer-based measure, ReVISE read; the target reports none on its own speech). But the conclusion that M12 undoes is narrower than the text implies. The LipAdapter re-run confirms the advance over prior speech-only systems, so the missing word error only leaves the "most accurate" wording unsupported against the cascade and ReVISE. Note too that counting Hegde 2022's DeepSpeech distances (FDSD/KDSD) as a recognizer content measure is the weakest of the three. If it is dropped, the count is 2 of 4 and `behind` fails the ≥3 rule.
   Fix: add "(listeners rate its content clarity lower, 2.87 against 3.52)" and say the undone conclusion is "most accurate" against the cascade and ReVISE, not the advance over Multi-task L2S. In the Appendix, state that FDSD/KDSD (distances in DeepSpeech feature space) count as recognizer-based, so the 3-of-4 basis is explicit.

5. **Minor. Hueber and Bailly 2016 had two speakers.**
   Text at fault: "decode phones from tongue ultrasound and lip video of one speaker" (M07) and Appendix "(tongue ultrasound and lip video, one speaker each)".
   Evidence: Hueber and Bailly 2016 abstract: "compared on continuous speech, for two French speakers (one male, one female)".
   Fix: "of one or two speakers".

6. **Minor. Third Hueber study named but not cited.**
   Text at fault: "the three exceptions, by Hueber et al. [5], [6]" and Appendix "Included: Hueber et al. 2008, 2012 and 2016".
   Evidence: only two references are given; the 2012 study has no reference entry.
   Fix: add the 2012 paper to the references or write "three Hueber et al. studies, e.g. [5], [6]".

7. **Minor. Citation details.**
   Text at fault: ref 8 title "ReVISE: ... Universal and Generalized Speech Enhancement" with the CVPR DOI; ref 4 "2026, 3548".
   Evidence: Crossref for 10.1109/CVPR52729.2023.01802 gives "... Universal and Generalized Speech Regeneration" (the arXiv v1 title says "Enhancement"); Crossref for 10.21437/Interspeech.2026-518 gives pages 3548-3552.
   Fix: use the CVPR title with the CVPR DOI; pages 3548-3552.

8. **Minor. M12 state of the art is not the state of the art today.**
   Text at fault: "**State of the art:** ReVISE (2022) reported 33.9% LRS3 word error ..." and table cell "[8]: LRS3 WER 33.9% (2022)".
   Evidence: review-format requires "the best work now (today, including later work)". LipAdapter (2026, [later]) reports LRS3 word error with Whisper-Large plus STOI-Net, DNSMOS and LSE for eight systems including this one (21.2%), and SLD-L2S (2026) reports WER with AUTO-AVSR plus SpeechBERTScore.
   Fix: name today's practice (one public recognizer applied to all systems in one table, e.g. [4], 21.2%) and keep ReVISE as the earliest prior that did so.

9. **Minor. Process notes and pipeline words in JSON.**
   Text at fault: <slug>.json verification_status.open_items: "Topic counts are keyword matches over the main text with an include or exclude decision per match (upper bound for the usual design). The wiki id doi-10.1016-j.csl.2015.09.008 carries ...".
   Evidence: writer_lessons ban process notes in JSON fields and the word "wiki" in published JSON values.
   Fix: remove those two sentences; keep the two open questions about the paper (visual TTS training text, source of the reference audio) and the same-group note.

Count: 9 findings (2 major, 7 minor).
