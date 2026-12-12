# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 3: tri-modal without the loss 39.005 WER against bi-modal 39.239; with the loss 41.326 against 33.434. | Claims section, third bullet; linkedin.txt |
| 2 | accept in part | Otani 2023 Sec. 5 reports 0.7% WER (Azure) for one ATR 503 speaker; Otani 2026 figure is read-speech dWER against recognizer transcripts. MRI2Speech is not added: it outputs text through a recognizer and is not in the collection. | M03 State of the art line; Verdict ("read-speech"); verdict.json standing; new reference Otani 2023 |
| 3 | accept | The unimodal pipeline differs from the vocoder baseline in decoding path, decoder training corpus and preprocessing (Sec. 4.1.2, 4.2). | Verdict; first claims bullet; M06 note; short; linkedin.txt |
| 4 | accept | Tri-modal rows: the loss worsens WER and CER but improves MCD, SpeechBERTScore and MOS (Table 3). | Claims section, third bullet ("on WER and CER") |
| 5 | accept | Standard error of a 100-rating mean with SD about 1 is about 0.1; largest gap 0.18. | Claims section, second bullet |
| 6 | accept | Wu 2023 Table 4: CBL baselines 84.7% and 84.2% CER, HiFi-CAR 69.2%. | verdict.json basis; Verdict ("best of three systems") |
| 7 | accept | Re-run CER on the 12 utterances is 48.2% (Table 3). | Verdict first sentence |
| 8 | accept | Sec. 4.1.1: 85%-5%-10% split, 10,935 training utterances; tri-modal adds the 3.9-hour EMG set. | M03 section |
| 9 | accept | Gain appears on MRI (Table 3) and voiced EMG (Table 4), different speakers and datasets; no repeated runs. | M03 section; M03 slot note |
| 10 | accept | Follows from 1 and 3. | linkedin.txt |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Standing unchanged (new best at publication).
