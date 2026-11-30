# Evaluator: a language model separate from the writer

Target: SottoVoce (Kimura, Kono, Rekimoto; CHI 2019; DOI 10.1145/3290605.3300376; arXiv 2303.01758). Reviewed files: sottovoce.md, sottovoce.slots.json, sottovoce.row.json, extra.json, verdict.json, sottovoce.audit/*.json, notes.json. The review was not edited.

## What I checked and found correct
- Gates rerun: check_review.py 0 FAIL, 1 WARN (read budget 31 papers, caused by the reused M04 published table; acceptable under the rules); verify_quotes.py 131 found, 0 missing; body 6,988 characters (limit 7,000). No Japanese, no model names in md, row JSON, extra.json, verdict.json, refs or bib.
- Target facts against the rendered PDF (page 6) and text.txt: Table 1 = Network 1 60.0/25.0/42.5%, Network 1+2 65.0/65.0/65.0%, GT 90.0/90.0/90.0%; WER 20.61/41.03/33.56% over 40 commands from two users; "the participants spoke the following four commands, five times each" (Sec. 4); silent use only qualitative (Sec. 5); Network 2 "test sets" = number of trained video files (Sec. 3.5); 37.14 dB(A) "lower than that of soft whispering" with no whisper level measured or cited (Sec. 5); 2.61 s processing. The voiced status of the Table 1 test is also implied by the GT row, which needs "the original voice data" of the test utterances.
- Hueber and Bailly 2016 (wiki doi-10.1016-j.csl.2015.09.008, sc_text.txt): 388 modal training sentences; phone accuracy 59.3% modal vs 44.3% silent ("degradation of the performance by 15%"); listener word accuracy 29.5% / 31% silent vs ~60% modal. Review figures correct.
- Zheng 2023: 43.114% silent, 59.960% TaLNet baseline trained on vocalized data, 17.309% vocalized, speaker-independent, iFLYTEK ASR: correct. Tongue2Speech 15.93% / 31.64%: correct.
- Crossref: all 15 DOIs resolve to the cited titles, including 10.1016/j.csl.2015.03.005 (Computer Speech & Language 36, 274-293, 2016) and 10.1145/3290605.3300376 (CHI 2019, issued 2019-05-02). 10.1016/j.csl.2015.09.008 (the wiki folder id) does not resolve, so the review's DOI correction is right.
- Chronology: target first public 2019-05 (no earlier preprint), prior cutoff 2018-11. Csapó 2019 (arXiv 2019-06, Interspeech 2019-09) and Gosztolya 2019 (arXiv 2019-04) are correctly [concurrent]. CNN in Csapó 2019 confirmed; no CNN in Csapó 2017, Grósz 2018, Tóth 2018 or Jaumard-Hakoun 2016 (checked in source text).
- Ultrasound mapping population (M05/M06/M12): the same 10 studies in all three slots (Hueber 2007 Eigentongue, Ouisper 2007, Hueber 2008, Hueber 2011, Hueber 2012, Hueber and Bailly 2016, Jaumard-Hakoun 2016, Csapó 2017, Grósz 2018, Tóth 2018). 7 with lip video / 3 ultrasound only and 5 MLP-DNN / 3 GMM-HMM / 2 recognition-then-synthesis add up; spot checks of Eigentongue 2007 (tongue + lip profile, neural network to LSF) and Hueber 2008 (segmental vocoder) agree.
- M04 six priors (Florescu 2010, Janke 2010 spectral mapping, Wand 2011 cross-modal testing, Martin 2014 ECoG, Hueber and Bailly 2016, Petridis 2018) agree with the audit decisions; Janke 2017 is correctly left out (the wiki holds only the thesis).
- M09 counterexample hunt: whole-wiki full text before 2019 searched for Alexa, smart speaker, voice assistant, Siri, Cortana, Google Home/Assistant, Google speech/Cloud Speech, speech API, commercial or off-the-shelf ASR, voice-controlled, voice command, together with silent-speech, lip-reading, ultrasound, EMG, EMA, articulatory, video-to-speech and electrolarynx terms (84 hits). No decoder plays synthesized speech into an unmodified device. Near misses that do not match: Janke and Diener EMG-to-Speech (thesis version) decode synthesized speech with an ASR trained on the synthesized training set, not an off-the-shelf recognizer; Afouras 2018 (The Conversation) runs Google ASR on audio-visual enhancement of acoustic input; Lip Reading Sentences in the Wild uses Google ASR on the original audio as a baseline; Wang 2014 plays synthesized speech to listeners; AlterEgo, Jorgensen 2005 and SilentVoice as the review describes. Hits for "Alexa" in Csapó 2017, Tóth 2018 and Le Cornu 2015 are the author name Alexandra or a reference. Later: Lip-Siri (2026) is Wi-Fi lip recognition to text, not the route. The "ahead" rule is met: no matching design in the population, the deciding prior (Wang 2014) read, and repetition across 2 speakers (13 of 20 for each). The verdict is justified; findings 2 and 3 concern its wording and table count, not the verdict.

## Findings

### 1. Test-set overlap stated as fact (moderate)
- Location: Verdict, sentence 5 ("test commands come from the training set"); M12 Usual approach ("also used for training"); M06 State of the art ("commands inside the training set"); table M12 "no split"; row evaluation_limits and en.limitations.
- Evidence: Sec. 4 says only "The speech commands used for training and testing were typical Amazon Alexa commands", followed by a separate test in which participants spoke four commands five times. The new recordings may not have been in training. Overlap at the command level is likely but not stated: the "Alexa" remark ("the most pronounced word in the training set") supports it. The review's own question to the authors ("Were the Table 1 utterances in the training set?") shows the point is open.
- Fix: write "the four test commands come from the command set used for training (Sec. 4); no held-out commands or sessions are reported". Write "no held-out split reported" in the table. Mark the command-level overlap "(inference)" wherever it carries the M12 verdict.

### 2. M09 "the route costs 10 points" misattributes the loss (moderate)
- Location: M09, paragraph 2 ("The route costs 10 points (inference) before any decoding error").
- Evidence: GT is "Mel-scale encoded/decoded from the original voice data" (Table 1 caption): 64-band mel from 300 Hz to 8 kHz, then Griffin-Lim, then loudspeaker playback. No condition plays the raw recording, so the 10-point gap cannot be assigned to the acoustic route.
- Fix: "Mel encoding, Griffin-Lim inversion and playback together lose 10 points (inference): the mel round trip of the original voice reaches 90.0% ..."

### 3. M09 table count names a usual design that was not counted (moderate)
- Location: 13-components table, M09 row "Command to app or speech to listener (pattern match 0)"; slots.json M09 matched=0; M09 Usual approach line.
- Evidence: 0 is the count of the target's design, not of the named usual design. The writer brief requires the table count to be a design count for the named usual design. The 44-study population is mostly offline phone or word recognition that routes output nowhere, and no tally of "app" vs "listener" vs "none" exists in the audit.
- Fix: count how many of the population deliver output to an application, to a listener, or nowhere, and show that count with its denominator; or name the field cell after what was counted (e.g. "No acoustic route into a device", 44 of 44). Keep "0" only in the novelty sentence.

### 4. Ephrat's post-processing network described inaccurately; a same-signal CNN prior is missing (moderate)
- Location: Verdict sentence 3; M06 paragraph ("refined them with a post-processing network"); Appendix M06 "Cross-signal prior".
- Evidence: Ephrat et al. 2017 (arXiv 1708.01204, Sec. 4.2): "a post-processing network which outputs linear-scale spectrogram". It is a jointly trained CBHG that maps the predicted mel sequence to a linear spectrogram. SottoVoce's Network 2 (Sec. 3.3) is a separately trained mel-to-mel Conv1D bank plus U-Net, trained on Network 1's own predictions. The "standard" verdict still holds for a sequence-level second network after a CNN, but "refined them" overstates the match. Also, Tatulli and Hueber 2017 (wiki icassp2017-tatulli-multimodal-cnn-vsr) already applied a CNN to ultrasound tongue images (with lips) for recognition, and Ji 2018 (cited by the target as [31]) surveys CNN use on ultrasound. These are same-signal CNN precedents that the review does not name.
- Fix: "Ephrat et al. predicted mel spectrograms from image frames with a CNN and passed the predicted sequence through a second network (to a linear spectrogram)". Add Tatulli and Hueber 2017 as a same-signal CNN prior (recognition, outside the mapping population), labelled as such.

### 5. Row JSON is more favourable and more critical than the evidence (moderate)
- Location: sottovoce.row.json, expert_true_value and evidence[].
- Evidence: (a) "so any voice assistant can serve as the back end of a silent speech interface": the test used Amazon Echo / Echo Show only, voiced input, 4 commands. (b) evidence item "The system is not real-time ... unsuitable for real-time interaction" (attributed to Sec. 3): the paper gives 2.61 s of processing per 3.68 s clip and makes no such statement. (c) "uses bulky 3.5 MHz probe hardware": "bulky" is not in the paper. (d) "end-to-end testing used four Alexa commands" / "limited to four end-to-end commands" (attributed to Sec. 5): the four-command test is Sec. 4 (voiced); the paper's "end-to-end" evaluation is the silent, qualitative Sec. 5. The same mislabel appears in vocabulary_size.
- Fix: (a) "shows that an unmodified Amazon Echo accepts the synthesized audio for 13 of 20 voiced commands per speaker". (b) Delete the real-time claim or mark it as the reviewer's inference about 2.61 s latency. (c) Drop "bulky". (d) Say "smart-speaker test (Sec. 4, voiced)".

### 6. M04 "behind": how the rule is met is not stated (minor)
- Location: M04 last sentence ("Behind 6 comparable priors; the best, Hueber and Bailly, was read"); Appendix M04.
- Evidence: the rule asks for at least 3 earlier comparable ledger papers, the best read and named, and the yardstick stated. The count of 6 holds only under the any-signal setting of the published table: within ultrasound, the setting the review uses for M05, M06 and M12, there are 2 (fewer than 3). The yardstick ("best comparable work" or "typical of the field") is not given, and the denominator equals the numerator (6 of 6) without saying so.
- Fix: "Behind against the best comparable work: 6 prior studies (any signal, published table; 2 on ultrasound) quantify the overt-to-silent drop; the closest, Hueber and Bailly (ultrasound, synthesis), was read." Add one clause explaining why M04 uses the any-signal boundary while the ultrasound slots use the 10-study population.

### 7. M12 "usual approach" is a minority design; best prior not named (minor)
- Location: M12 Usual approach ("4 of 10 prior mapping studies state held-out test sentences"); table M12 "Held-out test utterances (pattern match 4)".
- Evidence: 4 of 10 is not the usual design. The audit says "verified in 4 of 10", which leaves open whether the other 6 have no split or were not checked. The "behind" rule (at least 3) is met by 4, but the yardstick and the best prior are not stated in the section.
- Fix: present M12 as "behind the best comparable work", name the best (e.g. Hueber 2011: 900/82/150 sentences, or Tóth 2018: 70/10/20), and say whether the other 6 report no split or were not checked.

### 8. M09 population recount (minor)
- Location: Appendix M09 ("44 prior unique decoder or interface studies"); M09 audit file.
- Evidence: the audit's include decisions give 47 unique keys besides the target. Two pairs are versions of one paper (isca-hueber09_interspeech = isca-hueber09-visuophon; isca-hofe10 = isca-hofe10-magsense). pmc-3689691-avcortex (an fMRI perception study) is marked include, against the inclusion rule. isca-holzrichter09_radar is marked include although its other version is excluded as "signal characterization". The strict decoder count is 43; 44 holds only if the radar paper is kept. The audit's tally block still says population 72.
- Fix: set the perception study and the radar characterization to exclude, merge the versions, and state 43 (or justify keeping the radar paper). Refresh the tally block. The verdict does not change.

### 9. "No validation set exists" (minor)
- Location: "Where the claims outrun the evidence", bullet 2.
- Evidence: Sec. 3.5 is silent about validation. Absence is not stated.
- Fix: "no validation set is reported".

### 10. Process notes in References (minor)
- Location: Reference 4 (md, bib, refs.json, sottovoce.json): "(the wiki folder id carries a different DOI). Read as the author manuscript."
- Evidence: the rules ban process narration in published outputs.
- Fix: keep "Prior; not cited by the target." and the DOI. Delete the wiki-id and reading-copy remarks, or move them to extra.json verification_status.

### 11. Same-group prior search not reported (minor)
- Location: Appendix (all topics).
- Evidence: the rules require searching for the authors' own earlier papers. The wiki holds no Kimura or Rekimoto silent-speech paper before 2019. The group's later papers (Kimura 2020 SSC end-to-end, SSR7000 2022, LipLearner 2023, and others) are all [later]. The Appendix says nothing on this.
- Fix: add "Same-group priors: 0 (authors' earlier papers searched; later ones are [later])" to the M06 or M09 Appendix entry.

### 12. Target reference-list priors not labelled (minor)
- Location: Appendix M09 ("AlterEgo (2018) and EMG browser control (2005) send recognized words to an application; SilentVoice (2018) uses a microphone").
- Evidence: these works were not read. The rules require them to be "described through the target's citation, labelled". The acoustic-input boundary (SilentVoice, NAM, whisper) is stated but not justified.
- Fix: "(described through the target's citation)". Add one clause: acoustic-input systems are excluded because they do not decode a non-acoustic signal.

### 13. Device count understated (minor)
- Location: "What the field needs next", M09 bullet ("playback tested across rooms and devices").
- Evidence: Sec. 4 used Amazon Echo and Amazon Echo Show, but Table 1 does not split results by device.
- Fix: "success per device (Echo and Echo Show were used but not reported separately), across rooms and playback levels".

### 14. Version statement stronger than shown (low)
- Location: extra.json verification_status.target_version ("matches the version of record"); Reference 1 ("the same paper with the CHI 2019 header").
- Evidence: the arXiv text has typesetting artefacts ("Table ??", a stray "comment" in Sec. 3.6), so it is a re-typeset author version. No comparison with the ACM PDF is recorded.
- Fix: "arXiv v1 is the authors' re-typeset CHI 2019 paper (same title, authors, sections and Table 1)". Do not claim an identical match unless it was checked.

## Balance (author-owned repository)
Apart from findings 1, 4 and 5, the review is neither favourable nor harsh beyond the evidence. "Ahead" on M09 is properly qualified ("2 speakers with 20 utterances each, voiced input only"). The authors' own concession (Sec. 5) and their Sec. 2.1 absence claim are credited. The two "behind" verdicts rest on read priors. Finding 1 tilts the review harsh, finding 5(a) tilts it favourable, and finding 5(b) tilts it harsh.
