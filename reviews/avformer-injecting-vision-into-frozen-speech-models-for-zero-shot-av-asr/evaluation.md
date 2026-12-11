Evaluator: a language model separate from the writer

# Evaluation: AVFormer (cvf-seo23-avformer)

Sources checked: the target text (wiki papers/cvf-seo23-avformer/source/sc_text.txt, CVF open-access version, the same as the arXiv v1 numbers used), AVATAR (isca-gabeur22-avatar), Peng et al. 2023 (arxiv-2305.11095), EVA (arxiv-2409.12370), BPO-AVASR (arxiv-2412.19005), SynesLM (arxiv-2408.00624), Miao and Metze 2016 (isca-miao16-opendomain), Oneata and Cucu 2022 (arXiv:2204.13206, publisher PDF v1), Crossref for all 12 DOIs, and arXiv abstract pages for all 10 arXiv ids.

## Findings

1. **major: the standing's "today" line breaks its own category, and lower VisSpeech figures exist.**
   Text at fault: Verdict sentence 1, "today the [later] BPO-AVASR [3] reaches 14.5% on VisSpeech and 56.5% on Ego4D without fine-tuning on either"; verdict.json `standing.today`; slots M03 `sota`; table M03 State-of-the-art cell; `short` "since passed (VisSpeech 16.6% vs 14.5% word error)".
   Evidence: the review says AVFormer was "first of its kind" because AVATAR's 11.28% on VisSpeech came "after How2 fine-tuning". So the category that makes AVFormer first is *no human-transcribed training data from any target corpus*, with only web pseudo-labels (AVFormer Sec. 3.2: "using only these automatically collected transcripts"). BPO-AVASR does not meet that category. Its supervised fine-tuning stage uses How2 ("we apply How2 as the fine-tuning dataset", Sec. 4.2), and its "without any fine-tuning" applies only to VisSpeech and Ego4D (Table 1 caption). That is the same condition as AVATAR's 11.28. AVATAR pretrained on HowTo100M with the VisSpeech and How2 evaluation videos removed, then fine-tuned "for 5K iterations on How2" (AVATAR Sec. 5.3, Table 3). Two consequences follow:
   (a) Under the condition the review uses for "today" (no fine-tuning on VisSpeech, How2 labels allowed), the lowest VisSpeech figure is the *prior* AVATAR at 11.28. That is below BPO's 14.5, so BPO did not set the best figure today. AVFormer's 16.60 was also behind that prior at publication.
   (b) Under the strict category that makes AVFormer first (no labelled training data at all), there is a [concurrent] result. Peng et al. [11] (arXiv 2305.11095, 18 May 2023, 1.6 months after the target) report **7.60% for audio-visual Whisper Medium.en with a CLIP-derived visual prompt** on VisSpeech. It is gradient-free, with hyperparameters tuned on a noisy How2 subset (Table 2; Sec. 3). Their audio-only Whisper LargeV2 gives 7.16. The review cites Peng only for the audio-only 8.35 ("Backbone level") and leaves out the 7.60 audio-visual zero-shot value, which is the lowest zero-shot AV-ASR VisSpeech WER found.
   Also, VisSpeech has 508 clips in AVATAR, Peng and BPO, but 503 in AVFormer (Sec. 4.2). Cross-paper VisSpeech comparisons are therefore not on an identical test set, and the standing should say so.
   Fix: define the category once and keep it the same across `at_publication` and `today`. Suggested wording for Verdict sentence 1:
   "AVFormer was the first to report AV-ASR on How2, VisSpeech and Ego4D trained only on web pseudo-labels (13.69, 16.60, 64.75% WER, Table 3), against 17.23, 35.59 and 71.97% for AVATAR run the same way. Once How2 labels are allowed, the earlier AVATAR already had 11.28% on VisSpeech. Without any training, the [concurrent] Whisper prompting of Peng et al. reaches 7.60% on VisSpeech (508 clips against 503). The [later] BPO-AVASR, How2-supervised, holds the lowest Ego4D validation value at 56.5%."
   Set `standing.today` to give 7.60 on VisSpeech (concurrent, training-free) and 56.5 on Ego4D (later, How2-supervised), each with its condition. Then rewrite `short` and the M03 State-of-the-art cell to match, e.g. "[11] 7.60% VisSpeech without training; [3] 56.5% Ego4D after How2 fine-tuning".

2. **major: the claim that the Ego4D visual gain is "inside its own spread of 0.79" is numerically false.**
   Text at fault: Verdict, "and the visual gain on Ego4D is inside its own spread of 0.79". Claims section: "on Ego4D that is inside the 0.79 spread". JSON `limitations`: "Visual gain within run spread on Ego4D".
   Evidence: Table 1 gives 65.45 ± 0.14 (adapters only) and 64.63 ± 0.79 (adapters + visual tokens). The gain is 0.82, which is larger than 0.79. It is about one standard deviation of the audio-visual runs, so it is weak, but it is not inside the spread.
   Fix: "on Ego4D the visual gain (0.82) is about one run standard deviation (0.79)<!--calc-->". Apply the same wording in `limitations` and `standing`/`position`.

3. **minor: "fails" overstates the VisSpeech comparison.**
   Text at fault: "The claim to outperform BEST-RQ "on all" benchmarks fails on VisSpeech (16.60 against 16.69, inside a spread of 0.17)".
   Evidence: 16.60 is lower than 16.69, so the claim holds numerically. It is not supported beyond run spread, and BEST-RQ has no spread (Table 3).
   Fix: "The claim to outperform BEST-RQ "on all" benchmarks rests on 0.09 points on VisSpeech, half AVFormer's own run spread of 0.17<!--calc-->."

4. **minor: the M03 `ahead` claim leaves out a partial precedent and the authors' own framing.**
   Text at fault: "none of 114 earlier AVSR studies keeps a pretrained audio-only recogniser frozen while training modules inside it", and "Miao and Metze [5] ... an audio DNN re-updated after visual adaptive training".
   Evidence: in VAT (Miao and Metze 2016, Sec. 3), "Based on the well-trained speaker-independent (SI) DNN, a separate adaptation neural network is learned" on visual features, and only then are the DNN's parameters "re-updated". Its first stage is a trained visual module feeding a fixed, audio-trained recogniser. AVFormer's own Sec. 2 also describes this idea as transferred from frozen-LLM vision-language work (MAGMA and Frozen-BiLM bottleneck adapters, ClipCap, Flamingo).
   The `ahead` verdict survives, because no prior keeps the recogniser frozen through to the final model, and the matched result beats full fine-tuning on How2 and Ego4D beyond spread. The review should still state the boundary: "the final model keeps the recogniser frozen; VAT [5] trained its visual adaptation network against a fixed DNN but then re-trained the DNN". It should also credit the authors for naming the vision-language source of the design.

5. **minor: synonym gap in the M03 population; a closer scene-video prior is missing from the "trained further" group.**
   Text at fault: Appendix, "349 unique studies naming audio-visual speech recognition"; "trained further 2 (Pan et al. [4], Miao and Metze [5])".
   Evidence: the population is keyed on "audio-visual speech recognition". The scene-video sub-field the target belongs to often says "multimodal speech recognition", "visual context-aware" or "AV-ASR"; the target itself falls outside the population for that reason. Oneata and Cucu, "Improving Multimodal Speech Recognition by Data Augmentation and Speech Representations" (arXiv:2204.13206, 27 Apr 2022, CVPR Workshops 2022), is prior. It evaluates on How2 and transfers "a pretrained ASR system on ... LibriSpeech ... and then adapt[s it] on the target multimodal dataset via finetuning" (Sec. 3). It is a third prior in the "trained further" group and the closest scene-video one. It does not overturn `ahead`, because it fine-tunes the recogniser.
   Fix: add Oneata and Cucu 2022 as a prior that trains a LibriSpeech-pretrained recogniser further. Change the counts to 3 trained further and 110 not named (or the recomputed values), and state the synonym boundary of the population in the Appendix.

6. **minor: the M12 description is inaccurate.**
   Text at fault: M12 row and slots `choice`, "five runs for ablations only".
   Evidence: "We run 5 independent experiments and report the mean scores for ablation studies" (Sec. 4.2). The headline 5% values in Table 3 (13.69 / 16.60 / 64.75) are the Table 2 means with spreads ± 0.17 / 0.17 / 1.05, so the headline is repeated too. What lacks spread is the baselines.
   Fix: "five runs for AVFormer, including the headline; none for baselines".

7. **minor: the last Verdict sentence is ambiguous.**
   Text at fault: "The margin over AVATAR comes from a protocol without How2 fine-tuning."
   Evidence: the AVATAR rows in Table 3 are also run without How2 fine-tuning, so the protocol is the same. The point the review means is that AVFormer's lead holds only when How2 labels are excluded, since AVATAR with How2 fine-tuning reaches 11.28 on VisSpeech and 9.11 on How2.
   Fix: "AVFormer leads AVATAR only when both are kept from How2 labels; with How2 fine-tuning AVATAR is ahead on VisSpeech (11.28) and How2 (9.11 against 10.22, Table 4)." This can merge with finding 1 to save space.

8. **minor: the Miao and Metze reference has no pages.**
   Text at fault: reference 5, "*Interspeech 2016*, 2016. doi:10.21437/Interspeech.2016-412."
   Evidence: Crossref gives pp. 3414-3418.
   Fix: add the pages to the reference and the .bib entry.

## Verified without issue

- All Table 1, 2, 3 and 4 values quoted: 21.90, 14.66, 13.63, 31.61 against 28.62, 15.32, 16.69, 68.34, 5.60, 4.36, 9.11, 10.22, the spreads, and the best AVATAR per column (17.23, 35.59, 71.97).
- Arithmetic: 1.63 and 3.59 points, i.e. 11% and 5% relative; 2.1 and 8.25 points; 1.03 and 0.79 points.
- The quotes "on all", "not too much worse", "the entire audiovisual model end-to-end" and footnote 4.
- BPO-AVASR (14.5 / 56.5, OWSM about 180K hours, How2 fine-tuned) and EVA (14.8 / 57.2).
- Timing labels: Peng is concurrent at +1.6 months; Simic is later at 2023-12-21; the other later and prior labels are correct.
- All 12 DOIs and 10 arXiv ids match their titles; venues and years are correct.
- English only. No banned pipeline vocabulary before the Appendix. Body from Verdict to Appendix is 6,782 characters. `short` has no slot codes. There is no M12 section. State-of-the-art cells are "–" outside M03.
- The M03 matched result against fully fine-tuned BEST-RQ (same LibriSpeech start, Table 3 caption) holds on How2 and Ego4D beyond AVFormer's run spreads.

Count: 8 findings (2 major, 6 minor).
