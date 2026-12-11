Evaluator: a language model separate from the writer

Date: 2026-12-11. Sources checked: wiki arxiv-2603.03312 (v3 text, SHA-256 a9fe78c7...), arXiv v1 PDF (SHA-256 b2d9600d..., identical to the hash in extra.json), GLIM arXiv 2505.17099v1, the public SemKey repository (evaluation/evaluate.py, label_generation/generate_all_labels.py), arXiv API, Crossref and ACL Anthology. Files evaluated: the .md, verdict.json, .slots.json, .json/extra.json, the two audits, notes.json, linkedin.txt.

## Findings

1. **Major. Standing at publication describes the wrong v1 measure.**
   Text: Verdict sentence 1, "SemKey [1] led GLIM ... at 62.8% against 57.5% 4-way retrieval of the generated sentence"; verdict.json `standing.task` "4-way retrieval of the generated sentence against random distractors"; `basis` "the scorer changed between v1 and v3".
   Evidence: v1 Sec. 3.3 defines N-way accuracy on the encoder embedding, not on generated text: "This metric evaluates whether the predicted EEG embedding can successfully retrieve the correct text from a pool of distractors ... We then calculate the Cosine Similarity between the aligned EEG embeddings and these candidate text vectors." v3 Sec. 3.3 changes the definition: "encode the generated and ground-truth texts into dense vectors ... one generated text embedding v_gen against its corresponding ground-truth embedding". So 62.8% vs 57.5% (v1) and 50.4% vs 42.4% (v3) are two different stated measures: v1 is EEG-to-text embedding retrieval, v3 is generated-text retrieval. The writer read v1 only at Tables 1 and 3 and Sec. 4 (extra.json `verification_status.reading`), so the definition change was missed.
   Fix: Verdict sentence 1: "At first release (arXiv v1, February 2026) SemKey led GLIM ... at 62.8% against 57.5% 4-way retrieval from the aligned EEG embedding (v1 Sec. 3.3; chance 25%); v3 redefines the measure as retrieval of the generated sentence (v3 Sec. 3.3), where SemKey leads 50.4% against 42.4% over seven seeds". Change `standing.task` to name both measures and change `basis` to "v1 and v3 define N-way retrieval differently (EEG embedding vs generated text), so each version is compared only with itself."

2. **Major. The v1 "mode-collapse" inconsistency is framed as a scorer fault while v1 states a different metric.**
   Text: Verdict last sentence "Version 1 scored a mode-collapsed rerun at 43.6% 4-way and version 3 at 25.00% (Table 1 of each), so the two versions' numbers are not comparable."; claims bullet "v1 Table 1 gave the EEG-to-Text rerun 74.8% 2-way and 43.6% 4-way although v1 Sec. 4 calls its output a complete mode collapse"; Question "What changed in the retrieval scorer between v1 and v3?"; linkedin.txt "Version 1's scorer also gave a mode-collapsed baseline 43.6% 4-way; version 3 gives it 25%."
   Evidence: under v1's stated definition (finding 1) a collapsed text output does not set the retrieval score, so 43.6% is not by itself contradictory; the paper answers "what changed" (the input to the scorer moved from EEG embedding to generated text). The real open point is narrower: EEG-to-Text (BART, Wang and Ji) has no EEG embedding aligned to the sentence-transformer space, so v1 does not say how its row was scored.
   Fix: claims bullet: "Versions: v1 Sec. 3.3 scores retrieval from the aligned EEG embedding, v3 Sec. 3.3 from the generated sentence; the change moves SemKey from 62.8% to 50.4% and the EEG-to-Text rerun from 43.6% to chance (25.00%). v1 does not say how a BART decoder without an aligned embedding was scored." Question: "How was the v1 retrieval score computed for EEG-to-Text, which has no aligned EEG embedding?" Remove "scorer" from the Verdict sentence and linkedin.txt; say "Version 1 measured retrieval from the EEG embedding, version 3 from the generated sentence".

3. **Minor. The `ahead` call for M06 stands formally but rests on v3, and most of its margin goes with the topic label.**
   Text: "The lead comes from the processing change (M06) ... ahead on that matched result"; "The prompt carries it: without prompt guidance 4-way retrieval falls to 38.9% (Table 5)".
   Evidence: rule (b) is met on v3 (8.0 points against a 0.54 standard deviation, seven seeds, prior GLIM rerun on the same split, Table a); v1 gives no run spread, so the margin at first release (5.3 points, on a different measure) cannot be judged against spread. Counterexample hunt found no prior free-running ZuCo decoder scored on this protocol, and the latest EEG-to-text arXiv listings (to 2026-11) show no later matched result; Brain-CLIPLM's label as [concurrent] (arXiv v1 2026-03-23) is correct. But v3 Table 5 gives "w/o Topic 43.7%", 1.3 points above GLIM's 42.4%, so about 84% of the lead<!--calc--> depends on the topic attribute, which the review itself calls a corpus label. Removing Q-K-V injection (39.8%) or MTV augmentation (37.8%, "Data Augmentation" block of the v3 configuration ablation) also drops below GLIM, so "the prompt carries it" overstates one part.
   Fix: in M06, after the ablation sentence: "Removing the topic attribute alone leaves 43.7% (Table 5), 1.3 points above GLIM<!--calc-->, so most of the lead rides on the label that tracks the source corpus." Replace "The prompt carries it" with "The prompt and the key-value route carry it together (w/o prompt 38.9%, w/o Q-K-V 39.8%, Table 5)". State that the `ahead` margin is judged on the v3 seven-seed result.

4. **Minor. The ~78% constant-answer arithmetic is right on its base but the base is not stated, and the labels are not the corpora by construction.**
   Text: "Movie reviews are one ZuCo 1.0 group, 400 of 1,846 group sentences [2]; if the labels follow the corpora, answering 'biography' throughout scores near 78%"; Verdict "the two topic classes are the two source corpora"; linkedin.txt same.
   Evidence: GLIM Table 4 gives 400/300/407/349/390 sentences (sum 1,846), so 1,446/1,846 = 78.3% by unique sentence. Scoring is on EEG-sentence pairs (v3 Appendix C.3: 2,227 test pairs), and ZuCo 1.0 groups have 12 readers and ZuCo 2.0 groups 18 (GLIM Table 4), giving 21,786/26,586 = 81.9% non-movie pairs<!--calc-->, so a constant answer is closer to 82%, within 2 points of the reported 83.51%. The repository assigns topic with a zero-shot BART-MNLI classifier over the two corpus names (label_generation/generate_all_labels.py, also notes c1), so "are the two source corpora" is stronger than the code; v3 Sec. 3.1 says "following the official ZuCo corpus categorization", which supports "follow" but not "are".
   Fix: "if the labels follow the corpora, answering 'biography' throughout scores about 78% by sentence and about 82% by EEG-sentence pair<!--calc-->, against 83.51% reported with chance set at 50% (Table 4)." In the Verdict and linkedin.txt write "the two topic classes are the two source corpora's names, assigned to each sentence by a text classifier".

5. **Minor. "one run each" for v1 misstates what v1 says.**
   Text: "(chance 25%, one run each)"; verdict.json `paper` "62.8% (arXiv v1, one run)".
   Evidence: v1 Sec. 3.3: "we conducted multiple experimental runs and reported the average accuracy" (over distractor draws). One trained model per system is the defensible reading (GLIM from its public checkpoint, v1 Table 1 caption), not one run.
   Fix: "(chance 25%, one trained model each, no spread reported)".

6. **Minor. v1 GLIM row uses the public checkpoint, whose training split is not the target's split.**
   Text: standing `prior_best` "GLIM 57.5% from its public checkpoint (v1)"; standing `task` "sentence-disjoint split".
   Evidence: v1 Table 1 caption: GLIM "obtained using their official public checkpoint"; the target's sentence-disjoint split is its own (v3 Appendix C.3). The v1 comparison is therefore not on a matched split. This likely favours GLIM (possible test-sentence exposure), so it does not reverse the lead, but `task` should not claim the split for both rows.
   Fix: add to `basis`: "In v1 GLIM is its public checkpoint, trained on GLIM's own split; only v3 reruns it on the target's split." Optionally add a question.

7. **Minor. Thought2Text is outside the stated population yet counted in it.**
   Text: Appendix "decoders ... whose output is open-vocabulary multi-word text for sentences read, heard, typed or imagined"; "decoded labels as a text prompt beside the embeddings 1 (Thought2Text)"; M12 BLEU count includes thought2text.
   Evidence: Thought2Text decodes EEG recorded while viewing images (notes h1, ref [3] annotation "image viewing"). Using it as a cross-task precedent is allowed, but it cannot be one of the 19 under the stated rule.
   Fix: either widen the rule ("... or descriptions of viewed images") or count Thought2Text as an out-of-population precedent and give the in-population counts as 18 (M06 C = 0 of 18; M12 BLEU/ROUGE 13 of 18).

8. **Minor. Jo et al.'s random-input number is described as a test-time input.**
   Text: "reran the Wang and Ji model free-running at 11.6% BLEU-1 and got 11.8% from random input [4]".
   Evidence: notes xj2: "trained and tested on random numbers" (Table 2, "Random Random 11.8 ± 0.7").
   Fix: "... and 11.8% from a model trained and tested on random input [4]".

9. **Minor. Reference details.**
   - [3] Thought2Text lacks its DOI 10.18653/v1/2025.findings-naacl.207 (ACL Anthology, Crossref); venue, pages 3747-3759 and year are right.
   - [4] arXiv 2405.06459 is titled "Are EEG-to-Text Models Working?" (same authors), not the Scientific Reports title shown; Crossref gives online publication 2025-12-01, vol. 16, article 350. Add "(preprint title: Are EEG-to-Text Models Working?)".
   - [7] carries both "Concurrent;" and "[concurrent]"; keep one.
   All other DOIs and arXiv ids match their titles (2505.17099, 2410.07507, 2406.01512, 2112.02690, 2604.16370, 2309.14030; 10.1609/aaai.v36i5.20472, 10.3389/fnins.2026.1899770, 10.1038/s41598-025-29587-x).

10. **Minor. Typo in verdict.json `position`.**
    Text: "the best earlier free-running ZuCo decoderat 62.8%".
    Fix: "decoder, at 62.8%".

## Checked and correct

- v1 first public 2026-02-09 and v3 2026-05-29 (arXiv submission history), although the id carries 2603; GLIM (2025-05-21) is prior; Brain-CLIPLM (2026-03-23) is [concurrent]; window ±6 months correct.
- v1 Table 1 values (86.1/62.8/36.7/19.5; GLIM 83.3/57.5; EEG-to-Text 74.8/43.6), v3 Table a (50.4±0.27 vs 42.4±0.54; content recall 2.71 vs 1.24), Table 2 (11.90 vs 8.98 plain BLEU-1), Table 3 (2.71/0.04; GLIM 1.24/0.56), Table 4 (83.51%, chance 50%; length MAE 5.01 vs 6.23), Table 5 (w/o Prompt 38.9%), Table h (Reversed 35.33%), 10 s zero padding (Appendix C.3), Appendix I concession, GLIM 24-sentence matched groups and reading times 4.2-7.2 s (GLIM Table 4), "about 15 times the larger run spread" (8.0/0.54 = 14.8).
- Code claims verified in the public repository: num_trials=10000 (evaluate.py:450), NLTK stopword filter (l. 263), Self-BLEU commented out (l. 461).
- Design counts (11, 4, 1, 2, 1 of 19; 14 and 3 of 19) agree between text, slots.json and audits; M12 `standard` and the M12 State of the art cell "–" are consistent. No `behind` verdicts.
- Format: English only; no pipeline words before the Appendix; body about 6,900 characters with [n] citations (within 2,500-7,000); `short` free of slot codes; no M12 section raised on seeds alone.

Count: 10 findings (2 major, 8 minor).
