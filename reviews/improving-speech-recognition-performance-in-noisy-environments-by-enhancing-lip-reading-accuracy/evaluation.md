Evaluator: a language model separate from the writer

# Evaluation: Li et al., Sensors 2023 (doi-10.3390-s23042053)

Sources checked: the target in the collection (sc_text.txt, jats.xml, paper.pdf; Table 5 header confirmed in both the JATS and the PDF), Pan et al. 2022 (arXiv 2203.07996, Tables 3 and 8, Sec. 4.3, Fig. 3 passage), Afouras et al. 2018 (arXiv 1809.02108, Table 2), Ma et al. 2021 (arXiv 2102.06657, Tables 2-3, Sec. 3 noise setup), Ma et al. 2022 (arXiv 2202.13084, Table 1, Sec. 3.5, Tables S8-S9), MVM (arXiv 2204.01725, Table 5), Yang et al. 2023 (Interspeech 2023, Tables 1, 4, 5), Whisper-Flamingo (arXiv 2406.10082, Table 5, Table A3), V-CAFE (arXiv 2207.06020). All 10 DOIs in the reference list were checked against Crossref; each one resolves to the stated title, and the pages match.

## Requested checks, in brief

1. **Prior best at 0 dB babble, LRS2, no LM.** Pan 2022 at 24.5% is the right matched prior. Afouras 2018 TM-CTC AV gets 33.5% without an LM and 23.6% with one (Table 2), so even its LM result is worse than 22.4%. Ma 2021 used NOISEX babble and reported it only in a figure, and Pan itself says it cannot compare with Ma 2021 (footnote, Sec. 4.3). Hong 2022 (V-CAFE) used NOISEX babble on LRS2. AV-HuBERT's noisy results are on LRS3 with a different noise source. None of these is matched. The anchor is right. The word "level" is not (Finding 1).
2. **Clean speech.** Pan reports 2.6% AV (Tables 3 and 8). The target's Sec. 2.2 quotes 2.6%, but Tables 4 and 5 list 2.8%. The review has this right.
3. **M02 and M06 at "standard".** Both are defensible. M02 reapplies MVM's memory as described in Sec. 3.2.2 ("we have adopted Kim's [16] multi-head K-V memory network model"). M06 is a fusion design taken from emotion recognition with no ablation. Under the rule that a novel component shown once is standard, the absence of joint cross-attention in 131 priors does not earn "ahead", because no isolated gain is shown. The M02 denominator is missing one same-group prior (Finding 5), and the M02 state-of-the-art cell crosses the LM condition (Finding 3).
4. **"15 dB" header and "today" numbers.** Table 5's first column is headed "15 dB" in both the JATS and the PDF, and the abstract says "−15 dB". The finding is right but should say which side is wrong (Finding 7). Yang 2023: 19.5% at 0 dB, 2.1% clean, audio-only 22.3% (Table 5), all confirmed, but the label is wrong (Finding 2). Whisper-Flamingo's 1.4% clean LRS2 AV is confirmed (Table 5), but the conditions that decide it are not stated (Finding 8).

## Findings

**1. (major) The standing is called "level" for a 2.1-point lead, and the stated reason is the weaker one.**
Text: verdict.json `standing.at_publication` "level with the best"; Verdict sentence 1 "was level with the best prior result when it appeared: 22.4% WER at 0 dB babble noise against 24.5%…"; `short` "Level with the best LRS2 audio-visual results of early 2023"; `basis` "…one run each, so neither difference establishes a lead."
Evidence: at 0 dB the paper is 2.1 points (9% relative) ahead of the best matched prior. On clean speech it is 0.2 points behind. These are not equal-sized differences. With one run each, 0.2 points on clean speech is within noise. A 2.1-point gap on the roughly 0.5 h LRS2 test set is several sampling standard errors, so "neither difference establishes a lead" overstates the run-spread argument. The real reason the 0 dB lead is not matched is that the 24.5% is copied from Pan's Table 8, not rerun on the authors' own noise draw. The paper says the babble was made "from our LRS2 dataset" (Sec. 4.3.2). Its audio-only row gives 7.2% at 5 dB where Pan gives 6.8%, so the mixtures differ. Calling a nominal lead "level" while the next clause cites the lead also reads as self-contradictory.
Fix: change `at_publication` to "nominally ahead in noise, behind on clean speech". Reword Verdict sentence 1 along these lines: "…nominally ahead of the best prior result at 0 dB babble (22.4% against 24.5%, a value copied from the baseline paper rather than rerun on the same noise draw), and 0.2 points behind it on clean speech (2.8% against 2.6%)…". Rewrite `basis` to rest on the unshared noise draw and the copied baseline, and keep "one run" only for the clean-speech gap. Update `short` to match.

**2. (minor) Yang et al. 2023 is labelled [concurrent] but falls outside the six-month window.**
Text: "19.5% [[3]](#ref-3) [concurrent]" in the Verdict and in M06; reference 3 "[concurrent]"; JSON verification_status "dated 2023-08 and labelled [concurrent] under the six-month window".
Evidence: the target was first public on 11 February 2023. Yang et al. appeared at Interspeech 2023, 20-24 August 2023 (Crossref date 2023-08-20; the PDF header says "INTERSPEECH 2023 20-24 August 2023"). No preprint is listed. That is six months and nine days later. Month rounding ("[concurrent] to 2023-08") hides this.
Fix: relabel it [later] everywhere and change the Appendix window to day precision, "[concurrent] to 2023-08-11". It still belongs in the "today" line.

**3. (minor) The M02 state-of-the-art line and table cell cross the language-model condition and use the best of ten runs.**
Text: "reach 28.7% WER (best of ten runs; 29.5 ± 0.4 mean) with an external language model [[8]], 11.4 points ahead of the paper<!--calc-->"; table cell "LRS2, LRW + LRS2 data: 28.7% with an LM".
Evidence: the paper decodes without an LM (Table 4 note). Ma 2022 decodes with a Transformer LM (Sec. 3.5, Eq. 2). Its Table S9 shows the LM alone is worth about 0.9 points even for its baseline. A cell is allowed only for the same task and condition. A best-of-ten value set against a single run also flatters the gap.
Fix: in the table cell, either write "–" or keep the value and state that the condition differs: "29.5% mean (28.7% best) with an external LM; not LM-matched". In the prose, use the mean and drop "11.4 points ahead". Then name the best LM-free matched prior as Pan's 43.2% and MVM's 44.5%. That comparison is the one the 3.1-point gain is measured against.

**4. (minor) The review misses that the "latest model" in Table 4 is an ablation row of Ma 2021, not its reported result.**
Text: "The claimed '2.3% lower than the latest model' (Sec. 4.3.2) is against a 42.4% row with a language model (Table 4) and omits the 32.9% result…".
Evidence: Ma 2021 reports 37.9% for visual-only LRS2 (Table 3). The 42.4% is the intermediate "+ Conformer encoder" row of its ablation (Table 2), decoded with the older RNN LM before the Transformer LM was added. The same pattern holds for the AV and AO rows. The target lists E2E Conformer at 4.2% and 4.3%. Ma 2021's best LRS2 rows, with LRW pre-training, are 3.7% and 3.9%. So the "1.4% improved … with respect to the best E2E conformer" (Sec. 4.3.1) is 0.9 points against Ma's reported 3.7%<!--calc-->.
Fix: add one clause, for example: "…against 42.4%, an ablation row of that paper whose reported result is 37.9% (Table 3 of [Ma 2021]), and the AV comparison uses 4.2% where 3.7% was reported." Cite Ma 2021 (doi:10.1109/ICASSP39728.2021.9414567, arXiv 2102.06657).

**5. (minor) The M02 population is missing a same-group audio-memory prior.**
Text: "two recall audio from a learned memory, both from one group [[7]], [[5]]"; Appendix "designs among the 10: … audio memory 2 (same group)".
Evidence: CroMM-VSR (Kim, Hong, Park, Ro, "CroMM-VSR: Cross-Modal Memory Augmented Visual Speech Recognition", IEEE Transactions on Multimedia 2022, doi:10.1109/TMM.2021.3115626, online 2021) is an earlier audio-memory lip reader from the same group. It is not in the collection, but three collection papers cite it, for example arxiv-2208.04498. The rule requires counting the same group's earlier designs.
Fix: add it as a prior. The counts become 11 included, memory 3 (same group), and distillation 5 of 11. The verdict does not change.

**6. (minor) A cross-modal attention prior cited by the target is not named.**
Text: Appendix "Cited by the target outside the collection: Song et al. 2022 (IEEE TNNLS), attention-based fusion."
Evidence: the target's ref. 18 is Sterpu, Saam and Harte, "Attention-based audio-visual fusion for robust automatic speech recognition" (ICMI 2018, AV Align). It is a cross-modal attention AVSR prior that is not in the collection and not named. Its journal follow-up (ref. 17, arxiv-2004.08250) is in the count of 6.
Fix: add "Sterpu et al. 2018 (ICMI, target ref. 18), cross-modal attention (AV Align)" to the outside-collection list.

**7. (minor) The "15 dB" finding does not say which side is wrong, and it misses the point that matters.**
Text: "The abstract's 4.0-point gain 'in a −15 dB SNR environment' is Table 5's first column, headed '15 dB', at 84.9% against 88.9%".
Evidence: the column order (15, −10, −5, 0, 5, clean) and the 97% audio-only WER show the header has lost its minus sign. The abstract's −15 dB is right. As written, a reader may think the abstract mislocates the result. The substantive point is that the headline gain is reported where both systems are above 84% WER, and the baseline value there is not from the baseline paper.
Fix: "…is Table 5's first column, headed '15 dB' with the minus sign lost (column order and the 97% audio-only value show −15 dB): a gain between two systems that both fail (88.9% to 84.9%), against an unattributed baseline value."

**8. (minor) The "today" clean figure omits the conditions that decide it, and a stronger LRS2 noisy result is unmentioned.**
Text: "clean LRS2 at 1.4% [[4]] [later]"; table cells use "–" for these.
Evidence: Whisper-Flamingo's 1.4% depends on Whisper's 680k-hour audio pre-training and an AV-HuBERT encoder pre-trained on 1,759 h (Table 5 of [4]). Its Table A3 also reports LRS2 AV WER at 0 dB babble of 11.9-16.4%, depending on the babble source (AV-HuBERT protocol, not the 20-utterance LRS2 recipe). That is far below 19.5%, though not the same recipe.
Fix: "clean LRS2 at 1.4% with Whisper's 680k-hour audio pre-training [4] [later], which also reaches 12-16% at 0 dB under other babble sources".

**9. (minor) An inference is stated as fact.**
Text: "their audio-only model alone scores 22.3%, level with this paper's 22.4%, so the audio front end, not fusion, set that margin."
Evidence: Yang's audio-only result does match the target's AV result. Attributing the margin to the front end is still a cross-paper inference with different training recipes, and Yang's own Table 4 shows fusion choice moves 0 dB WER from 19.5% to 25.9%.
Fix: "…suggesting that the audio front end, more than the fusion, accounts for most of that margin."

**10. (minor) The Table 6 baseline row is called unattributed although the baseline paper reports human noise in a figure.**
Text: "88.9%, 88.2%, 77.1% and the Table 6 row are unattributed."
Evidence: Pan 2022 reports human-noise results across SNR levels in Fig. 3 (Sec. 4.3, "As shown in Fig. 3, we conduct experiments varying different levels of human noise"), not in a table. The Table 6 row may have been read from that figure. The below-0 dB babble values have no source in Pan.
Fix: "88.9%, 88.2% and 77.1% have no source in the baseline paper; the Table 6 row can only come from its Fig. 3, which gives no values."

**11. (minor) The JSON contains process notes.**
Text: verification_status "Fig. 4 values … were not used for any number in the review"; "no earlier public version found".
Evidence: writer_lessons ban process notes in JSON fields.
Fix: delete the Fig. 4 entry. Restate the first entry as "Version of record, Sensors 23(4) 2053, published 11 February 2023 (PMC9963439)".

Checks that passed: every target number checked (Tables 4-6; 40.1, 43.2, 44.5, 42.4, 32.9, 22.4, 24.5, 32.5, 7.2, 84.9, 88.9; the 2.1- and 1.7-point gains; "B denotes the size of the batchsize" with W ∈ R^{B×B} in Eqs. 4-8); the quotes from Sec. 4.3.2; MVM 49.8 to 44.5 with LRS2+LRS3 pre-training; Ma 2022 32.9 (LRS2 only) and 28.7/29.5 ± 0.4 (LRW+LRS2) with an LM; the <!--calc--> arithmetic (11.4, 2.9, 7%, 4.5%, 10.1, 9%). Body length is 6,933 characters. There are no banned words before the Appendix. `short` has no slot codes. M12 is raised only in connection with a named claim. Auto-AVSR is correctly [concurrent] (arXiv March 2023).

Count: 11 findings (1 major, 10 minor).
