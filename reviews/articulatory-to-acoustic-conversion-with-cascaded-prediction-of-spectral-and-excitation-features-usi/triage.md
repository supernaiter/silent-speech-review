# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Index records show HMM decoding (Hueber 2010, 2011, 2012; Hueber and Bailly 2016), Viterbi gesture search (Steiner 2009), Kalman decoders (Guenther 2009, Brumberg 2009) and trajectory GMMs (Toda 2008, Tobing 2014). | M06 claim narrowed to learned recurrent networks; the 34 priors recounted as 0 recurrent, 11 sequence decoding, 22 frame-wise or windowed and 1 unclassified (audit, slots, Appendix). The repetition across outputs is now stated in M06. |
| 2 | accept, option (a) | Nakamura et al. 2011 predicted F0 and voicing from EMG (abstract), and Hueber et al. 2011 predicted voicing (read). The cascade gain is under 1% for the LSTM's F0 and is confounded. Whether Nakamura resynthesized waveforms could not be settled from a source we hold, so option (b) was not taken. | M08 changed to standard; Verdict, M08 section, slots, short and extra.json updated. |
| 3 | accept | Nakamura 2011 predates Janke 2017. | Chronology in the M08 state-of-the-art line reworded. |
| 4 | accept | Taguchi Sec. 2: WORLD vocoder; Sec. 2.1.1: non-causal BRNN; Sec. 3.1.1: 1208/63/65 split. | Verdict sentence 1, standing, M08 table cell; notes s6 and s7 added. |
| 5 | accept in part | Stone et al. 2020 (author PDF): 10.3 Hz with 50 ms look-ahead and 10.4 Hz without, on a random 80/20 frame split. Zhao 2017 and Cao 2018 are reported only through Stone and were not added. | M08 state-of-the-art line, standing, audit key, notes s8, reference added. |
| 6 | accept | Liu 2024: 6.67% Whisper-Large WER from EMA plus F0 and loudness; Wu 2022: 18.5% listener WER with F0 estimated from the recording (CREPE). | M06 state-of-the-art line names each scorer; table cell set to "–"; audit key, notes s9-s13, reference added. |
| 7 | accept | Kello and Plaut 2004 (doi:10.1121/1.1715112) and Janke et al. 2012 (doi:10.1109/ICASSP.2012.6287892) resolve. | Population raised from 32 to 34. Both counted as frame-wise; their excitation source is left unclassified because neither has source text. |
| 8 | accept | 10 of 34 is a plurality. | M08 usual approach now reads "no F0 predicted from the signal, 32 of 34", with copying F0 named as the most common choice (10). |
| 9 | accept | Sec. 4.3: "DNNs benefited more from the cascaded prediction than LSTM-RNNs". | Credited to the authors in the Verdict. The confound remains the review's own point in M08. |
| 10 | accept | Crossref gives pp. 2192-2196 and pp. 867-870. | Pages added to refs.json. |

Counts: 9 accepted (one of them in part, finding 5), 0 rejected.
