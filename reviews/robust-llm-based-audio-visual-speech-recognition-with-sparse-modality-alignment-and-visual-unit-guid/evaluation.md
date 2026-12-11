Evaluator: a language model separate from the writer

Date: 2026-12-11. Target: arxiv-2603.03811 (alias arxiv-2603-03811-sparseavsr), v1 of 4 Mar 2026. Both wiki folders hold the same v1 text (28,871 / 28,876 bytes), so the version is correct. Inputs checked: the review .md, verdict.json, slots.json, the review .json, notes.json, the three audits, claims.md and linkedin.txt. Sources re-opened: the target text; AVWhisper (isca-yang25e_interspeech sc_text.txt, Table 1 and Sec. 3.1); Whisper-Flamingo (arxiv-2406.10082, Tables 3, A2 and Sec. 8.2); MMS-LLaMA (arxiv-2503.11315, Table 1 and Sec. 4.2.1); AVGER (arxiv-2501.04038, Table 1 and the setup); Lim et al. (arxiv-2508.18734, Sec. III-D); M2S-AVSR (arxiv-2606.05763v2, Table III); DOIs checked on Crossref; first-public dates checked on the arXiv API.

## Findings

1. **Major: the standing comparator is not scored the same way.**
   Text at fault (Verdict, standing, `short`, M06 State of the art, table M06 cell): "below the best earlier result on the same split and metric, 0.56% from AVWhisper-LoRA with Whisper Large-V2 [2], and still is".
   Evidence: AVWhisper's own Table 1 gives zero-shot Whisper Large-V2 4.22% clean on LRS3 and fine-tuned audio-only Large-V2 0.54% at 433 h. Whisper-Flamingo, whose Fairseq-normalized scoring the target's Table 1 copies (its Whisper-Flamingo 1.1/0.86 rows), gives zero-shot Whisper-Large 2.3% (Table 3 and Table A2) and fine-tuned audio-only Large 1.0% at 433 h (Table 3). The same model therefore scores about 2 points worse zero-shot and about 0.5 points better fine-tuned under AVWhisper's protocol. That points to a different text normalization, decoding or test-set protocol. AVWhisper also says it "create[s] a 433h training set, 1h validation set, and 1h test set" (Sec. 3.1). AVWhisper's own audio-only Large-V2 (0.54%) beats its audio-visual 0.56%, and its TS-Whisper-Prompt Medium baseline reaches 0.66%. Neither number fits any other LRS3 table in the field. The 0.56% is not a like-for-like anchor on "the same split and metric", and the task asks for the same scorer.
   Fix: Name AVWhisper's 0.56% only as a figure under a different scoring protocol, with the zero-shot 4.22% vs 2.3% evidence. Anchor the standing on the systems that use the target's own scoring, LLM-decoded or not: 0.90% (MMS-LLaMA, Llama-MTSK) at 433 h, and 0.72% (MMS-LLaMA) / 0.76% (Whisper-Flamingo without noise, Table 3) at 1,759 h. Then restate `at_publication`; see finding 2. Rewrite `short` and the LinkedIn sentence to match.

2. **Major: the standing at 1,759 h, and probably at 433 h, is "new best", and the component verdicts do not follow from that.**
   Text at fault: "its 0.68% at 1,759 hours is level with the [concurrent] DoubleHelix [4]". Also `standing.at_publication: "below the best"`.
   Evidence: The best prior LRS3 audio-visual results at 1,759 h are MMS-LLaMA 0.72% (notes m2) and Whisper-Flamingo 0.76% without noise (0.86% with noise; Whisper-Flamingo Table 3). The target's 0.68% is lower than both. The review only compares it with [concurrent] work, which cannot decide standing. Once finding 1 removes AVWhisper, 0.75% at 433 h is also below every prior result under the same scoring (0.90%). SKILL step 4 says: "If the paper's headline result was the best of its time, at least one component is `ahead` under (b) or (c)". At present both changed slots are `standard` and the review gives no argument either way. A 0.04-point lead at 1,759 h with one run each may sit inside run spread. That is a legitimate argument against `ahead`, but the review has to make it.
   Fix: Set the standing to "new best" (or "level with the best", with the run-spread reason) against MMS-LLaMA 0.72% / 0.90%. Then either credit the component that carries the 0-dB gain (M07, 5.50% to 1.70%) as `ahead` under rule (b), or state in M07 why the lead does not clear run spread.

3. **Major: the arithmetic for "nearly all of the gain" is wrong.**
   Text at fault (Verdict): "The rescoring stage carries nearly all of the gain (0.97% to 0.75% clean, 5.50% to 1.70% at 0 dB, Table 3)". Also LinkedIn: "What carries the gain: a second pass ...".
   Evidence: Table 3's staged ablation runs from SMA only (1.30 / 6.70) to +AMF (0.97 / 5.50) to +VUR (0.75 / 1.70). Rescoring accounts for 0.22 of the 0.55-point clean gain (40%) and for 3.8 of 5.0 points at 0 dB (76%)<!--calc-->. On clean speech the fusion stage contributes more than rescoring does.
   Fix: "The rescoring stage carries most of the 0-dB gain (5.50% to 1.70%, about three quarters of the staged reduction) but less than half of the clean gain (0.97% to 0.75%, Table 3)<!--calc-->". Mirror the change in LinkedIn.

4. **Major: keyword counts are presented as design counts, and the M06 table count is inverted.**
   Text at fault: "44 of 244 earlier audio-visual studies name stream weights or a reliability measure; the rest fuse with fixed gates or plain attention (Appendix)". Also "32 of 244 earlier audio-visual studies name such a model and 3 correct N-best hypotheses with an LLM", "93 of 244 earlier audio-visual studies test with babble; 29 name MUSAN and 34 NOISEX". Table cells: "No reliability signal; of 244 prior (44 name one) (44)" and "External or n-gram LM; of 244 prior (32); LLM N-best correction in 3 (32)".
   Evidence: The Appendix and the audits (design_regex, "related-work mentions included (upper bounds)") show that 44, 32, 93, 29 and 34 are main-text keyword matches, not designs. Only the "3" for LLM N-best correction was confirmed by reading. Nothing in the counts shows that "the rest fuse with fixed gates or plain attention": the 200 non-matches include HMM stream fusion, concatenation and studies that use other words. In the M06 row the count 44 stands beside "No reliability signal", which is the design of the other 200. In M07, "such a model" has no antecedent, so a reader takes 32 to be LLM rescorers. 32 of 244 is also not a usual approach.
   Fix: Say "mention" in the body (for example, "44 of 244 earlier audio-visual studies mention stream weights or a reliability measure, an upper bound"). Drop "the rest fuse with fixed gates or plain attention". In M07, write "32 mention an external or n-gram language model". Set the table to a design count, or set `matched` to null (writer-brief rule, 2026-11-25). At minimum, the M06 usual-approach cell must not show 44 beside "No reliability signal". Remove the duplicated "(32)" / "(44)".

5. **Major: the State of the art for M12 (and its cell) is not a state-of-the-art result.**
   Text at fault: "**State of the art:** Whisper-Flamingo (2024) reports one model under each babble source, 6.3% with LRS3 babble and 5.8% with MUSAN babble at 0 dB (Table A2)". Cell: "[8] per-source babble, 5.8% MUSAN at 0 dB".
   Evidence: For 0-dB MUSAN babble on LRS3, AVGER (prior) reports 3.7% (AVGER Table 1). The target itself reports 1.7%. 5.8% is a comparator value, not the best on the condition. The format rule allows state-of-the-art cells only for the same task and condition, otherwise "–".
   Fix: Set the M12 cell to "–", or name the best 0-dB MUSAN-babble result with its training condition. In the text, move the Whisper-Flamingo per-source numbers into the evidence paragraph and state the state of the art (or "no shared noise file, so no state of the art") in the bold line.

6. **Minor: the AVGER comparisons leave out AVGER's training data, and the review misses the target's mislabel of it.**
   Text at fault: "AVGER (2025) ... lowers 1.45% to 1.10% clean ... on LRS3 (Table 1) [7]; the target's 0.75% is lower" and "nearly three times AVGER's 24.5% with the same noise corpus and LLM size". Cell M07: "[7] 1.10% clean after LLM correction".
   Evidence: AVGER "divided the dataset into a new 270h training set" (notes g2 records the condition) and uses a different first-pass system. The target's Table 2 caption says "433 h setting" and still lists AVGER at 1.1 / 3.7. That is an internal inconsistency in the paper that the review does not raise.
   Fix: Add "(270 h re-split training, AV-HuBERT first pass)" to both sentences and to the cell, and add the Table 2 mislabel to "Where the claims outrun the evidence".

7. **Minor: the review contradicts itself on who first used entropy as a reliability measure.**
   Text at fault: "entropy as a fusion reliability measure dates to Lee and Park [9]".
   Evidence: The review's own Appendix says the other entropy-reliability matches "cite Gravier 2002", which predates Lee and Park (2008, Crossref 2008-11).
   Fix: "entropy has served as a fusion reliability measure since at least Lee and Park [9]". Alternatively, cite the earliest design read.

8. **Minor: the noise-source reasoning goes beyond its evidence.**
   Text at fault: "The 37% noise claim does not hold: ... the target tests on MUSAN babble, the easiest of three babble sources in Whisper-Flamingo's measurements [8]".
   Evidence: The ranking in Whisper-Flamingo Sec. 8.2 covers MuAViC, LRS3 and MUSAN, not NOISEX. It therefore says nothing about MMS-LLaMA's NOISEX setup. At -10 dB, Whisper-Flamingo's MUSAN babble is harder than its LRS3 babble (44.2% vs 42.6%, Table A2). The 1.7% vs 2.7% arithmetic is correct. What fails is comparability.
   Fix: "The 37% noise claim is not shown: ... the two systems were tested on different babble files (MUSAN vs NOISEX)". Keep "easiest" only for the 0-dB LRS3-vs-MUSAN comparison.

9. **Minor: the data-efficiency rebuttal uses the same cross-protocol anchor as finding 1.**
   Text at fault: "while fine-tuned audio-only Whisper Medium reaches 1.02% at 30 hours [2]".
   Evidence: This value comes from AVWhisper's Table 1, under the protocol questioned in finding 1. Whisper-Flamingo cites 1.5% (Whisper-Flamingo, 30 h, AV) in the same AVWhisper table.
   Fix: Keep the point that the 30-hour result is audio-only (true, Table 1). Drop the 1.02% anchor, or label it as scored differently.

10. **Minor: the target's venue is out of date.**
    Text at fault: header line "arXiv preprint, 2026" and Reference 1.
    Evidence: Crossref lists 10.21437/interspeech.2026-1277, "Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement", Interspeech 2026, pp. 7506–7510.
    Fix: Give Interspeech 2026 with the DOI, keeping arXiv:2603.03811 as the version read. All other DOIs and arXiv ids match their titles: AVWhisper -606 (the second wiki manifest's -1431 is wrong; the review's -606 is right), MMS-LLaMA findings-acl.1065, LipGER, Whisper-Flamingo, AVGER, Lee and Park, Sari, and arXiv 2402.05457, 2508.18734 (2025-08-26, prior by about 6.2 months), 2607.29112 (2026-07-31, concurrent).

11. **Minor: a concurrent comparator is missing from the standing.**
    Text at fault: "its 0.68% at 1,759 hours is level with the [concurrent] DoubleHelix [4]". Also `standing.today`.
    Evidence: M2S-AVSR (arXiv 2606.05763, first public 2026-06-04, [concurrent]) Table III gives 0.82% / 0.68% at 433 / 1,759 h. With synthesized multi-view training data it gives 0.65%.
    Fix: Name both concurrent systems, and give the 0.65% with its extra-data condition in `today`.

12. **Minor: process notes and loose fields in the JSON.**
    Text at fault: verification_status entries "AVWhisper DOI taken from the ISCA archive entry (...)" and "Bibliographic data from the paper first page and the arXiv listing (v1 only, ...)". Also en.speaker "Not stated" and en.mode "Not stated".
    Evidence: These entries describe where data was taken from, not open items. The LRS3 test speakers are disjoint from the training speakers, and the mode is voiced speech (M04).
    Fix: Drop the two process entries, or replace them with real open items such as the AVWhisper scoring question. Set speaker to "speaker-independent (LRS3 test)" and mode to "voiced".

13. **Minor: the LinkedIn text misquotes the paper and repeats findings 1 and 3.**
    Text at fault: 'The headline "37% better at 0 dB"', "already reported 0.56% on the same split", "What carries the gain: a second pass".
    Evidence: The paper's words are "37% relative improvement over the baseline system" (Abstract). For the other two phrases, see findings 1 and 3. The remaining statements (0.90%, the tie at 1,759 h, 5.5% to 1.7%, about three times AVGER's relative gain, the 2025 router-gated design, about 29%) match the review and the sources.
    Fix: Quote the abstract exactly or drop the quotation marks, and update the standing and gain sentences after the fixes for findings 1–3.

Checked and correct: body length 6,889 characters before the Appendix; English only; no banned words before the Appendix ("prep" hits are "preprint"); `short` has no slot codes; the M12 section names the conclusion it undoes (the 37% claim); the Whisper-Flamingo row is its LRS3-babble column (Table A2: 42.6/28.0/6.3/2.0/1.4); the MMS-LLaMA row is Table 5's query-frequency-4 row (2.72 at 0 dB), and its headline is 2.4% with NOISEX babble; the AVGER 1.45/1.31/1.10 and 4.9/3.7 (24.5%) values; the 69% and 29% calculations; Lim et al.'s tanh global gate × token-wise local gate and the tanh FFN gate (Sec. III-D), not cited by the target; the AVWhisper Medium 0.94% value; prior/[concurrent] labels.

Count: 13 findings (5 major, 8 minor).
