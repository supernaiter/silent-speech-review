# Relevance rubric (title + abstract only)

Target field: reading out speech / language information from brain or body signals other than ordinary microphone audio — silent speech interfaces, lip reading / VSR / AVSR, brain-to-text / brain-to-speech, imagined/inner speech decoding, neural decoding of heard or read language.

Record three facts per paper. Judge from what the paper actually does (input, goal, output), not from keywords.

**X — what is read out**
- 3: Speech/language content is decoded, recognized, classified, reconstructed or synthesized (phonemes, syllables, words, sentences, meaning, text, speech audio, prosody of speech) from a target signal. Also reviews, datasets, benchmarks or evaluation methods for exactly that.
- 2: A specific component built for such decoding, without decoding content itself (e.g. tongue-contour extraction for an SSI, lip ROI/landmark tracking for VSR, speech-activity detection from EMG, electrode/sensor design for silent speech, articulatory feature estimation as an intermediate for SSI).
- 1: Speech/language production or perception mechanisms studied with a target signal, with no decoding pipeline (e.g. EEG correlates of speech perception, articulatory phonetics with ultrasound, audiovisual speech perception in listeners).
- 0: None of the above.

**S — input signal**
- 2: Brain activity (EEG, MEG, ECoG, intracortical, fMRI, fNIRS), muscle activity (EMG), articulator movement (ultrasound, EMA, EPG, MRI, radar/RF/Wi-Fi/acoustic sensing of articulators, accelerometers/strain on face or throat), face/lip video, NAM/whisper/very low-volume speech, used together with speech/language.
- 1: The same kinds of signal, but not linked to speech/language (e.g. motor-imagery EEG, gesture EMG, face video for emotion).
- 0: Ordinary microphone audio only, text only, or other signals.

**C — centrality in the paper**
- 2: The X activity is the paper's main purpose.
- 1: One of several concrete purposes or applications.
- 0: Mentioned only as background or future use, or not at all.

If title+abstract do not let you decide an axis, write null for it (do not guess, do not use 0).

**Score (deterministic):** relevance = 1 + {0:0, 1:2, 2:4, 3:5}[X] + S + C, range 1–10. Null in any axis → no score.
Anchors: imagined-word EEG classifier (3,2,2)=10 · SSI tongue-contour method (2,2,2)=9 · EEG study of speech perception, no decoding (1,2,2)=7 · motor-imagery EEG (0,1,0)=2 · audio-only ASR (0,0,0)=1.
