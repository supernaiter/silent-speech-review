# M05 Sensing

Topics searched for this component across the whole field, and the confirmed papers. Each table lists every candidate found in the ledgers and full texts, read and marked include or exclude.

## active-acoustic-sensor-placement-and-audio-stream

- Table: [`active-acoustic-sensor-placement-and-audio-stream.csv`](active-acoustic-sensor-placement-and-audio-stream.csv) (7329 slot-filled, 22 pattern match, usual design in 12, 3 read in full)
- Inclusion rule: Same population as active-acoustic-speech-sensing (emitted near-ultrasonic or ultrasonic signal, reflection decoded for speech or mouth state); the design compared is where the transducers sit (in-ear, earphone or headphone; glasses or headset; smartphone or loudspeaker) and whether a voiced or whispered audio stream is fused with the echo. Boundary: a study counts under every design its full text names (upper bound); surveys and datasets count as pattern matches only.
- Used in: [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/)

## active-acoustic-speech-sensing

- Table: [`active-acoustic-speech-sensing.csv`](active-acoustic-speech-sensing.csv) (7329 slot-filled, 22 pattern match, usual design in 16, 3 read in full)
- Inclusion rule: Studies that emit an acoustic signal (near-ultrasonic or ultrasonic, from a loudspeaker, earphone or transducer) and decode speech, silent speech or mouth state from its reflection or Doppler shift off the lips, face, jaw or vocal tract, captured by a microphone. Boundary: B-mode ultrasound tongue imaging, RF radar, Wi-Fi and laser sensing are excluded when read; reviews and datasets without a decoding result count as pattern matches only; versions of one study count once.
- Used in: [End-to-End Silent Speech Recognition with Acoustic Sensing](../../reviews/end-to-end-silent-speech-recognition-with-acoustic-sensing/), [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../../reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/), [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../../reviews/sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/)

| Paper | Year | Evidence |
| --- | --- | --- |
| End-to-end Silent Speech Recognition with Acoustic Sensing |  | Sec. 4.2 |
| M2SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces |  | Sec. 5 |
| SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces | 2026 | Abstract, Table 3 |
| Multimodal Speech Recognition with Ultrasonic Sensors |  | Sec. 5.1, Table 1 |

## articulography-recognizer-sensing

- Table: [`articulography-recognizer-sensing.csv`](articulography-recognizer-sensing.csv) (7329 slot-filled, 88 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Recognizers that output phones or words as text from measured articulator point tracking (EMA coils, or magnets sensed by magnetometers as in PMA); acoustic input at test, acoustic-to-articulatory inversion, synthesis, talking heads, displays, corpora, tools and reviews excluded; versions merged by title. Prior = first public before 2010-03 (target first public 2010-09, Interspeech 2010); [concurrent] 2010-03 to 2011-03; [later] after 2011-03. Classified by how articulator movement is sensed: EMA coil tracking with reconstructed positions, or magnets on the articulators sensed by external magnetometers without position recovery (PMA).
- Used in: [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../../reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/), [Silent-Speech Command Word Recognition using Electro-Optical Stomatography](../../reviews/silent-speech-command-word-recognition-using-electro-optical-stomatography/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network | 2017 |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| Data Augmentation for End-to-End Silent Speech Recognition for Laryngectomees |  |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces | 2000 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Automatic Speech Recognition Experiments with Articulatory Data | 2006 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training | 2015 |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing | 2016 |  |
| doi-10.1145-3491102.3502015 |  |  |
| Advances in combined electro-optical palatography |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |

## attention-weight-eeg-channel-subset

- Table: [`attention-weight-eeg-channel-subset.csv`](attention-weight-eeg-channel-subset.csv) (7329 slot-filled, 34 pattern match, usual design in 6, 2 read in full)
- Inclusion rule: Neural signal speech or tone decoding studies that shrink the recording set for the main experiment by ranking channels with trained-model attention weights (or similar attribution) and keeping a top subset, and that report a full-versus-reduced accuracy comparison. Boundary: hardware-only channel counts, exhaustive or greedy selection without attention, EMG-only electrode subsets and papers with no full-versus-reduced comparison are excluded; selecting channels with data spanning test folds or subjects is included but flagged; versions of one study count once.
- Used in: [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../../reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/), [Decoding Chinese speech across multiple neural conditions via EEG: dataset construction and interpretability driven spatial optimization](../../reviews/decoding-chinese-speech-across-multiple-neural-conditions-via-eeg/)

## body-conducted-sensor-speech-recognition

- Table: [`body-conducted-sensor-speech-recognition.csv`](body-conducted-sensor-speech-recognition.csv) (7329 slot-filled, 82 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Speech recognizers (text output) whose test input is a skin-, bone- or tissue-conducted acoustic sensor on the talker (throat or contact microphone, bone-conduction microphone, NAM or stethoscopic microphone, accelerometer), in any speaking mode; design compared is the body site of the sensor. Boundary: enhancement or conversion without a recognizer, speaker recognition and reviews are excluded; air-microphone whisper recognizers belong to the M04 topic; multiple reports of one experiment count once; the 2004 Japanese and 2006 English versions of the target are merged.
- Used in: [Non-Audible Murmur (NAM) Recognition](../../reviews/non-audible-murmur-nam-recognition/), [Non-Audible Murmur Recognition Input Interface Using Stethoscopic Microphone Attached to the Skin](../../reviews/non-audible-murmur-recognition-input-interface-using-stethoscopic-microphone-attached-to-the-skin/)

## body-conducted-sensor-with-air-microphone

- Table: [`body-conducted-sensor-with-air-microphone.csv`](body-conducted-sensor-with-air-microphone.csv) (7329 slot-filled, 123 pattern match, usual design in 71, 2 read in full)
- Inclusion rule: Speech studies that record a skin-, bone- or tissue-conducted sensor (throat or contact microphone, accelerometer, vibration sensor, NAM microphone) from the talker together with an air microphone; design compared is the body site of the conducted sensor and whether whispered or murmured input is used. Boundary: sensors only listed in related work still match the full-text pattern (upper bound); hearing devices that do not pick up the talker are excluded by reading; versions count once.
- Used in: [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../../reviews/nasovoce/)

## conformal-facial-emg-electrodes-for-silent-speech

- Table: [`conformal-facial-emg-electrodes-for-silent-speech.csv`](conformal-facial-emg-electrodes-for-silent-speech.csv) (7329 slot-filled, 5 pattern match, usual design in 15, 4 read in full)
- Inclusion rule: Surface-EMG closed-set speech classifiers (isolated words, phrases, syllables or commands; silent or voiced), classified by electrode construction: thin conformal skin patch (tattoo-like, epidermal, ultrathin film or flexible microneedle patch) against conventional gel, bar, disc or grid electrodes. Boundary: continuous recognizers, EMG-to-speech synthesis, non-EMG wearables (strain, triboelectric), non-decoders and reviews are excluded; versions count once.
- Used in: [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../../reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/), [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../../reviews/an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/)

## contactless-radar-word-recognition-sensor

- Table: [`contactless-radar-word-recognition-sensor.csv`](contactless-radar-word-recognition-sensor.csv) (7329 slot-filled, 35 pattern match, usual design in 2, 6 read in full)
- Inclusion rule: Recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), first public at any date, versions merged by title. Excluded: acoustic sonar and ultrasonic sensing, throat microphones, neural telemetry, articulator characterization or movement detection without speech items, voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and works the target cites that use other signals. Chronology from the first-public month: prior before 2021-02, concurrent 2021-02 to 2022-02, later after.
- Used in: [RaSSpeR: Radar-based Silent Speech Recognition](../../reviews/rassper-radar-based-silent-speech-recognition/)

| Paper | Year | Evidence |
| --- | --- | --- |
| IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases |  |  |
| arxiv-2509.26409 |  |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter | 2026 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar |  |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| doi-10.1109-access.2023.3344177 | 2023 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar |  |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interface | 2025 |  |
| Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces |  |  |
| Evaluation of different antenna types and positions in a stepped frequency continuous-wave radar for silent speech recognition | 2022 |  |
| Evaluation of Different Antenna Types and Positions in a Stepped Frequency Continuous-Wave Radar-Based Silent Speech Interface |  |  |
| Microwave Speech Recognizer Empowered by a Programmable Metasurface | 2024 |  |
| Artificial intelligence enabled smart mask for speech recognition for future hearing devices | 2024 |  |
| A large-scale Wi-Fi channel state information dataset for contactless human speech recognition | 2026 |  |
| Towards contactless silent speech recognition based on detection of active and visible articulators using IR-UWB radar | 2016 |  |
| Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar | 2022 |  |
| Silent speech command word recognition using stepped frequency continuous wave radar | 2022 |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask | 2022 |  |
| Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar |  |  |
| Pushing the limits of remote RF sensing by reading lips under the face mask |  |  |
| Ultrawideband Speech Sensing | 2009 |  |
| Non-Invasive Silent Phoneme Recognition Using Microwave Signals | 2018 |  |
| We Can Hear You with Wi-Fi! | 2016 |  |

## ear-worn-sensor-speech-production-decoding

- Table: [`ear-worn-sensor-speech-production-decoding.csv`](ear-worn-sensor-speech-production-decoding.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Decoders of produced speech (silently articulated, attempted, imagined, whispered or murmured words or sentences) whose sensors are worn at, in or around the ear (ear-EEG, around-ear arrays, earphone, earbud or headphone electrodes or acoustic sensors), any signal. Boundary: perception and auditory-attention decoding, speech enhancement, non-speech BCIs, reviews, datasets without a decoder and studies that only mention ear-EEG are excluded; versions count once; first public within six months of 2026-04 is concurrent.
- Used in: [Large-scale training data enhances silent speech decoding with around-ear EEG](../../reviews/large-scale-training-data-enhances-silent-speech-decoding-with-around-ear-eeg/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones |  |  |
| Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning | 2025 |  |
| AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration | 2026 |  |
| Large-scale training data enhances silent speech decoding with around-ear EEG |  |  |
| Silent Speech Recognition with Wearable Magnetometers | 2025 |  |
| HPSpeech: Silent Speech Interface for Commodity Headphones |  |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors | 2024 |  |

## ecog-speech-decoding

- Table: [`ecog-speech-decoding.csv`](ecog-speech-decoding.csv) (7329 slot-filled, 253 pattern match, usual design in 233, 3 read in full)
- Inclusion rule: Papers that decode speech units, words, sentences or acoustics from electrocorticography in humans, recorded during produced, attempted, mimed or imagined speech. Included: clinical and high-density grids, micro-ECoG, online or offline. Excluded: intracortical microelectrodes and sEEG-only studies; ECoG studies of listening only.
- Used in: [A high-performance neuroprosthesis for speech decoding and avatar control](../../reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/), [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../../reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/)

## eeg-emg-fusion-speech-decoding

- Table: [`eeg-emg-fusion-speech-decoding.csv`](eeg-emg-fusion-speech-decoding.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Include speech-decoding studies (recognition, classification or synthesis of overt, whispered, silent or imagined speech) that record scalp or around-ear EEG together with surface EMG of the speech muscles and report decoding from EEG, EMG or their combination. Boundary: studies that record EMG only to remove or measure artifacts in EEG count as pattern matches but are recorded as artifact-control designs, not fusion; non-speech EEG-EMG fusion (limb movement), reviews and datasets without decoding are excluded; versions of one study count once.
- Used in: [Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication](../../reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun/)

## emg-lip-video-fusion

- Table: [`emg-lip-video-fusion.csv`](emg-lip-video-fusion.csv) (7329 slot-filled, 20 pattern match, usual design in 2, 3 read in full)
- Inclusion rule: Include studies whose decoder (recognition, classification or speech synthesis) takes surface EMG of the speech muscles together with lip or face video as joint inputs and reports a fused result. Boundary: studies that record both but decode each separately, use a face image only for voice identity, use video only as a prediction target, or only acquire data are excluded; reviews are excluded; full-text-only matches are read in context and count only if the snippet shows a fused decoder; versions count once.
- Used in: [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../../reviews/cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/)

| Paper | Year | Evidence |
| --- | --- | --- |
| AVE Speech: A Comprehensive Multi-Modal Dataset for Speech Recognition Integrating Audio, Visual, and Electromyographic Signals | 2025 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading | 2026 |  |
| Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading |  |  |
| Enhancing Multimodal Silent Speech Interfaces with Feature Selection |  |  |

## emg-speech-electrode-subset

- Table: [`emg-speech-electrode-subset.csv`](emg-speech-electrode-subset.csv) (7329 slot-filled, 42 pattern match, usual design in 10, 4 read in full)
- Inclusion rule: Surface-EMG speech studies (recognition or synthesis) that evaluate a reduced subset of their electrodes or rank electrodes, classified by how the subset is chosen: exhaustive or greedy search over trained models, single-channel ranking, random subsets, or model attribution / association analysis. Boundary: studies that only report a fixed array, sensor-hardware papers without a subset comparison, non-speech EMG and EEG-only studies are excluded when read; versions count once.
- Used in: [Articulatory Feature Prediction from Surface EMG during Speech Production](../../reviews/articulatory-feature-prediction-from-surface-emg-during-speech-production/), [Development of sEMG sensors and algorithms for silent speech recognition](../../reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/), [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../../reviews/electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/), [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../../reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/), [Towards a Practical Silent Speech Recognition System](../../reviews/towards-a-practical-silent-speech-recognition-system/), [Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography](../../reviews/towards-optimizing-electrode-configurations-for-silent-speech-recognition-based-on-high-density-surf/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Articulatory Feature Prediction from Surface EMG during Speech Production | 2025 | Sec. 4.4; Table 3 |
| EMG-to-Speech with Fewer Channels |  | Sec. 5.2; Table 1 |
| Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography | 2021 | Abstract |
| Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition | 2010 | Abstract |

## emg-with-mechanical-sensor-fusion-for-silent-speech

- Table: [`emg-with-mechanical-sensor-fusion-for-silent-speech.csv`](emg-with-mechanical-sensor-fusion-for-silent-speech.csv) (7329 slot-filled, 22 pattern match, usual design in 2, 2 read in full)
- Inclusion rule: Silent-speech recognizers (words, letters, phrases or sentences) whose hardware records surface EMG together with a mechanical channel (strain, pressure, piezoelectric, accelerometer or IMU), classified by whether the mechanical channel enters the recognizer as an input. Boundary: strain-only, accelerometer-only, radar and RF wearables without EMG are excluded; reviews, datasets without a decoder, EEG studies and EMG-only decoders are excluded; versions count once; works the target cites are included when they meet the rule even without source text in the collection; first public within six months of 2025-11 is concurrent.
- Used in: [A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors](../../reviews/a-silent-speech-interface-with-machine-learning-recognition-model-using-microneedle-array-electrodes/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors |  |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| A Fusion of EMG and IMU for an Augmentative Speech Detection and Recognition System | 2024 |  |

## emotion-related-vocal-tract-shape-deviation

- Table: [`emotion-related-vocal-tract-shape-deviation.csv`](emotion-related-vocal-tract-shape-deviation.csv) (7329 slot-filled, 88 pattern match, usual design in 14, 1 read in full)
- Inclusion rule: Same vocal-tract MRI population (88 unique ledger studies whose ledger text names rtMRI, real-time or dynamic MRI, MRI-TIMIT, USC-TIMIT or the Vocal Tract Morphology MRI database), counting studies whose full text names emotional speech and studies that compare vocal-tract boundary distances, apertures or constrictions against a neutral reference. Boundary: emotion classifiers without vocal-tract geometry and geometry analyses without an emotion condition fall outside the design; related-work mentions match the pattern (upper bound).
- Used in: [Silent Speech and Emotion Recognition from Vocal Tract Shape Dynamics in Real-Time MRI](../../reviews/silent-speech-and-emotion-recognition-from-vocal-tract-shape-dynamics-in-real-time-mri/)

## event-camera-lip-reading

- Table: [`event-camera-lip-reading.csv`](event-camera-lip-reading.csv) (7329 slot-filled, 11 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Lip reading or visual/audio-visual speech recognition whose visual input is an event stream, recorded by an event camera (DVS/DAVIS/Prophesee) or converted from RGB video. Boundary: event cameras used for non-speech face tasks (action units, gait) are excluded; event datasets without a recognition result count only if they report one; versions of one study count once.
- Used in: [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../../reviews/lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/)

## facial-emg-channel-layout

- Table: [`facial-emg-channel-layout.csv`](facial-emg-channel-layout.csv) (7329 slot-filled, 17 pattern match, usual design in 2, 2 read in full)
- Inclusion rule: Include silent-speech recognition studies using facial surface EMG that specify or compare electrode, channel, or muscle placement and relate the configuration to word-recognition performance. Boundary: exclude EMG studies without placement or muscle details and studies that change only the decoder or signal-processing method.
- Used in: [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../../reviews/knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/), [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../../reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/), [Speech Recognition Using EMG; Mime Speech Recognition](../../reviews/speech-recognition-using-emg-mime-speech-recognition/)

## head-worn-silent-command-sensing-principle

- Table: [`head-worn-silent-command-sensing-principle.csv`](head-worn-silent-command-sensing-principle.csv) (7329 slot-filled, 76 pattern match, usual design in 22, 3 read in full)
- Inclusion rule: Word, phrase or command classifiers from worn non-camera sensors on the head, face or neck (glasses, earables, headphones, headsets, masks, skin-attached electrodes and patches), silent or voiced articulation, first public before the target's concurrent window (before 2024-05, prior) or within six months of it (concurrent); the design compared is the sensing principle. Boundary: camera and depth-camera lip reading, ultrasound and MRI imaging, intraoral, articulograph and implanted-magnet sensing, EEG, MEG and intracranial decoding, speech-audio microphone input (whisper, murmur), sensors placed in front of the speaker, continuous speech recognizers and reviews are excluded; versions count once; the earlier face- and neck-sensor word classifiers of the E-MASK review population, the studies the target cites and known head-worn command recognizers are included even when known only from their abstracts.
- Used in: [Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors](../../reviews/silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency |  |  |
| Robust Dual-Modal Speech Keyword Spotting for XR Headsets | 2024 |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria |  |  |
| Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm |  |  |
| Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones |  |  |
| doi-10.1038-s41467-022-33457-9 |  |  |
| doi-10.1038-s41467-025-68228-9 |  |  |
| All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics |  |  |
| doi-10.1038-s41528-024-00315-1 |  |  |
| doi-10.1044-2021_jslhr-20-00257 | 2021 |  |
| doi-10.1109-tim.2025.3583386 |  |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| HPSpeech: Silent Speech Interface for Commodity Headphones |  |  |
| Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities | 2020 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor |  |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| A user-friendly headset for radar-based silent speech recognition | 2022 |  |
| A User-Friendly Headset for Radar-Based Silent Speech Recognition |  |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on wearable | 2024 |  |
| A data-efficient and easy-to-use lip language interface based on weara | 2024 |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments | 2024 |  |
| A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors | 2025 |  |
| Wearable intelligent throat enables natural speech in stroke patients with dysarthria | 2026 |  |
| Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities | 2020 |  |
| Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor | 2021 |  |
| A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces | 2022 |  |
| Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor | 2023 |  |
| EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing | 2023 |  |
| EarCommand: "Hearing" Your Silent Speech Commands In Ear | 2022 |  |
| MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable | 2022 |  |
| Derma: Silent Speech Interaction Using Transcutaneous Motion Sensing | 2021 |  |
| Silent Speech Eyewear Interface: Silent Speech Recognition Method using Eyewear with Infrared Distance Sensors | 2022 |  |
| E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors | 2022 |  |
| Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables | 2024 |  |
| dtic-ada410037 | 2001 |  |
| isca-manabe03_eurospeech | 2003 |  |
| doi-10.1109-asru.2005.1566521 | 2005 |  |
| isca-walliczek06_interspeech | 2006 |  |
| isca-meltzner08-subvocal | 2008 |  |
| isca-deng09-semgdisord | 2009 |  |
| isca-sridhar10_interspeech | 2010 |  |
| isca-raugas10 | 2010 |  |
| doi-10.5220-0003786100910100 | 2012 |  |
| isca-freitas14_interspeech | 2014 |  |
| doi-10.5772-60467 | 2016 |  |
| doi-10.1126-sciadv.1601185 | 2016 |  |
| doi-10.15439-2017f153 | 2017 |  |
| doi-10.1145-3172944.3172977 | 2018 |  |
| doi-10.1088-1742-6596-1438.1.012032 | 2020 |  |
| doi-10.1038-s41378-019-0127-5 | 2020 |  |
| doi-10.1109-jbhi.2020.3034158 | 2020 |  |
| doi-10.1088-1741-2552-abca14 | 2021 |  |
| doi-10.1088-1757-899x-1062-1-012055 | 2021 |  |
| SilentMask: Mask-type Silent Speech Interface with Measurement of Mouth Movement | 2021 |  |
| Feasibility Study on Vocal Command Recognition using a Face-Mask with Printed Strain Gauge toward Silent Speech Interaction | 2021 |  |

## imagined-speech-eeg-a-priori-electrode-subset

- Table: [`imagined-speech-eeg-a-priori-electrode-subset.csv`](imagined-speech-eeg-a-priori-electrode-subset.csv) (7329 slot-filled, 167 pattern match, usual design in 31, 3 read in full)
- Inclusion rule: Same population as the M06 topic (imagined-speech scalp-EEG closed-set decoders, first public by 2023); design compared is the electrode set fed to the decoder: the full recorded montage, a data-driven channel selection, or an a-priori anatomical subset (for example frontal or language-area electrodes only). Boundary: headsets whose montage is fixed by the device count as full montage of that device; channel subsets used only for plotting do not count; versions once.
- Used in: [Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features](../../reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach/), [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../../reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/), [Imagined Speech Classification Using EEG and Deep Learning](../../reviews/imagined-speech-classification-using-eeg-and-deep-learning/), [Multiclass covert speech classification using extreme learning machine](../../reviews/multiclass-covert-speech-classification-using-extreme-learning-machine/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG |  |  |
| EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech |  |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |
| The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system | 2022 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |

## imagined-speech-eeg-consumer-headset

- Table: [`imagined-speech-eeg-consumer-headset.csv`](imagined-speech-eeg-consumer-headset.csv) (7329 slot-filled, 167 pattern match, usual design in 61, 2 read in full)
- Inclusion rule: Studies that classify imagined, covert or inner speech from scalp EEG (same population as the M06 imagined-speech EEG table); the design compared is the acquisition hardware: a consumer-grade, low-channel or wireless headset (Emotiv, OpenBCI, Muse, Unicorn, NeuroSky) against a research-grade wired amplifier named in the text. Boundary: reviews are counted as pattern matches but are not deciding priors; intracranial recordings are excluded; versions count once.
- Used in: [Toward Practical BCI: A Real-time Wireless Imagined Speech EEG Decoding System](../../reviews/toward-practical-bci-a-real-time-wireless-imagined-speech-eeg-decoding-system/)

## imagined-speech-eeg-emg-derivation

- Table: [`imagined-speech-eeg-emg-derivation.csv`](imagined-speech-eeg-emg-derivation.csv) (7329 slot-filled, 167 pattern match, usual design in 71, 4 read in full)
- Inclusion rule: Scalp-EEG imagined, covert or inner-speech classifiers and corpora with a decoder (same population as the M04 topic), first public before 2026-06. Design compared: a dedicated EMG derivation (perioral, jaw or laryngeal surface electrodes) recorded with the EEG during the speech conditions, versus EEG alone. Boundary: the full-text EMG term is an upper bound (EMG named only as an artifact source or in related work counts); design-confirmed only for the priors read; reviews and intracranial studies excluded; versions once.
- Used in: [DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark](../../reviews/darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben/)

## imagined-speech-hybrid-eeg-fnirs-decoder

- Table: [`imagined-speech-hybrid-eeg-fnirs-decoder.csv`](imagined-speech-hybrid-eeg-fnirs-decoder.csv) (7329 slot-filled, 41 pattern match, usual design in 2, 2 read in full)
- Inclusion rule: Decoders that classify speech items (imagined, covert, overt or perceived phonemes, syllables, words or phrases) from simultaneously recorded scalp EEG and fNIRS, first public before 2025-08 (prior); 2025-08 to 2026-08 is [concurrent]. Versions of one study count once (a thesis chapter that reproduces an article counts with the article). Boundary: task-versus-rest or mental-workload classification (word generation versus baseline, mental arithmetic, motor imagery), datasets without a decoder, single-modality decoders, reviews and analyses without a decoder are excluded; hybrid speech decoders cited by the target are included even without source text in the collection. Design compared: the speech classes, the fusion level, the trial length and the class order.
- Used in: [Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech](../../reviews/hybrid-eeg-fnirs-phoneme-classification-based-on-imagined-and-perceived-speech/)

| Paper | Year | Evidence |
| --- | --- | --- |
| doi-10.1109-tbme.2021.3132861 |  |  |
| Development of a Hybrid BCI Based on Imagined Speech Using EEG and fNIRS (PhD thesis) | 2018 |  |

## intracortical-speech-decoding

- Table: [`intracortical-speech-decoding.csv`](intracortical-speech-decoding.csv) (7329 slot-filled, 75 pattern match, usual design in 67, 5 read in full)
- Inclusion rule: Papers that decode speech units (phonemes, words, sentences, sound) from intracortical microelectrode recordings in humans. Included: attempted, imagined or overt speech; any array count. Excluded: intracortical decoding of hand/arm movement or handwriting only; ECoG/sEEG.
- Used in: [A high-performance speech neuroprosthesis](../../reviews/a-high-performance-speech-neuroprosthesis/), [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../../reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/)

## intracranial-imagined-speech-sensor-and-site

- Table: [`intracranial-imagined-speech-sensor-and-site.csv`](intracranial-imagined-speech-sensor-and-site.csv) (7329 slot-filled, 89 pattern match, usual design in 6, 6 read in full)
- Inclusion rule: Setting (same for M04, M05, M12): human intracranial (surface ECoG, sEEG or depth, intracortical) decoders of imagined, covert, inner or internal speech. Term search of the study records: an intracranial signal term and an imagined-speech term (127 folders, 89 unique studies, all years). Every candidate has a decision: reviews, ethics papers, theses, scalp EEG, MEG and fNIRS, listening-only reconstruction, overt-only studies and analyses without a decoder excluded; attempted speech by paralysed users is not imagined speech; versions merged by title. Target first public 2022-11 (medRxiv preprint, participant 1); prior = first public before 2022-05; [concurrent] = 2022-05 to 2023-05; later after 2023-05; date-unresolved records none. Design compared: sensor type and site read by the decoder (surface ECoG grid, sEEG or depth electrodes, penetrating microelectrodes with single units; site of the penetrating array). Boundary: ECoG grids over perisylvian cortex that include SMG contacts are counted as surface ECoG, not as an SMG array.
- Used in: [Representation of internal speech by single neurons in human supramarginal gyrus](../../reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| doi-10.1088-1741-2560-8-4-046028 |  |  |
| Imagined speech can be decoded from low- and cross-frequency features in perceptual space | 2021 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| doi-10.3389-fnhum.2014.00125 |  |  |
| Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic | 2013 |  |
| Neural decoding of single vowels during covert articulation using | 2014 |  |
| Neural decoding of single vowels during covert articulation using elec | 2014 |  |
| Decoding spectrotemporal features of overt and covert speech from the human cortex | 2014 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity | 2021 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG features | 2022 |  |
| Imagined speech can be decoded from low- and cross-frequency intracranial EEG | 2022 |  |
| Word pair classification during imagined speech using direct brain recordings | 2016 |  |
| Slow Firing Single Units Are Essential for Optimal Decoding of Silent Speech | 2022 |  |

## intracranial-speech-electrode-scale

- Table: [`intracranial-speech-electrode-scale.csv`](intracranial-speech-electrode-scale.csv) (7329 slot-filled, 618 pattern match, usual design in 2, 4 read in full)
- Inclusion rule: Design of interest: electrode type and scale used to record speech-related activity: penetrating intracortical microelectrodes, clinical subdural grids (about 1 cm spacing), high-density ECoG (about 4 mm) or micro-ECoG (under about 3 mm, microwire or thin film). Boundary: design counts are full-text pattern matches (mentions included, upper bounds). Setting: human studies that decode produced, attempted or imagined speech from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical arrays); ledger pattern = the published intracranial-speech-test-partition pattern (intracranial signal and speech unit named in the ledger text). Off-population at the target's time: reviews, listening/perception studies and studies with no decoder. Target first public 2010-09; prior = first public before 2010-03; [concurrent] = 2010-03 to 2011-03; versions of one study count once; two ledger-misdated 2012 papers (pmc-3321121-revspeech, pmc-3342676-gammaev) are later; 18 undated hits are all arXiv 2023 or later. Sensor-slot boundary (differs from M06/M12 on purpose): for electrode type the decoder requirement is dropped, so every intracranial recording during speech or word production before 2010-03 counts; listening-only studies and reviews stay excluded.
- Used in: [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../../reviews/decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/), [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../../reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/), [Decoding spoken words using local field potentials recorded from the cortical surface](../../reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/), [High-resolution neural recordings improve the accuracy of speech decoding](../../reviews/high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding/), [Using the electrocorticographic speech network to control a brain-computer interface in humans](../../reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans/)

## intracranial-speech-recording-site

- Table: [`intracranial-speech-recording-site.csv`](intracranial-speech-recording-site.csv) (7329 slot-filled, 618 pattern match, usual design in 16, 9 read in full)
- Inclusion rule: Setting above, first public before 2018-06 for the usual approach; design of interest: the cortical site and electrode type that the speech decoder reads: penetrating microelectrodes in dorsal (arm/hand, hand-knob) motor cortex versus ventral sensorimotor or premotor cortex, temporal or medial-frontal sites, or surface grids. Boundary: full-text site patterns count mentions (reference list removed); a dorsal grid electrode excluded from analysis does not count as a dorsal recording; surface microwire grids are not penetrating.
- Used in: [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../../reviews/decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/), [Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses](../../reviews/moving-beyond-the-motor-cortex-a-brain-wide-evaluation-of-target-locations-for-intracranial-speech-n/), [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../../reviews/neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/), [Structured neuronal encoding and decoding of human speech features](../../reviews/structured-neuronal-encoding-and-decoding-of-human-speech-features/)

## intracranial-synthesis-electrode-type

- Table: [`intracranial-synthesis-electrode-type.csv`](intracranial-synthesis-electrode-type.csv) (7329 slot-filled, 180 pattern match, usual design in 10, 6 read in full)
- Inclusion rule: Human studies that synthesize or reconstruct speech acoustics from intracranial recordings during produced speech, classified by the electrode type feeding one decoder: surface ECoG grid or strip, depth sEEG, intracortical array, or surface and depth together. Boundary: listening-only reconstruction, reviews and non-neural synthesis are excluded (the ledger pattern admits them, so pattern counts are upper bounds); versions of one study count once; prior = first public before 2023-09-14.
- Used in: [Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning](../../reviews/neural-decoding-of-overt-speech-from-ecog-using-vision-transformers-and-contrastive-representation-l/), [Speech Envelope Reconstruction From Stereo EEG in a Speech Production Task](../../reviews/speech-envelope-reconstruction-from-stereo-eeg-in-a-speech-production-task/), [Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach](../../reviews/speech-synthesis-from-stereotactic-eeg-using-an-electrode-shaft-dependent-multi-input-convolutional/), [Transformer-based neural speech decoding from surface and depth electrode signals](../../reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals/)

## magnetometer-speech-sensing

- Table: [`magnetometer-speech-sensing.csv`](magnetometer-speech-sensing.csv) (7329 slot-filled, 352 pattern match, usual design in 32, 4 read in full)
- Inclusion rule: Speech decoders (word, command, phone or sentence recognition, or speech synthesis) whose input at test time is measured with magnetic sensors on or near the face, jaw, tongue or neck: coils of an electromagnetic articulograph (EMA) attached to the articulators, permanent magnets attached to the articulators and sensed by magnetometers (PMA and similar), or magnetometers that sense the muscles' own fields or movement without any attached marker. Boundary: magnetoencephalography and other brain recordings, acoustic-to-articulatory inversion, talking heads, corpora, tools, reviews and studies that use magnetic sensors only for head tracking or hand gestures are excluded; versions of one study count once; prior = first public before 2025-02, [concurrent] 2025-02 to 2026-02, [later] after 2026-02.
- Used in: [Silent Speech Recognition with Wearable Magnetometers](../../reviews/silent-speech-recognition-with-wearable-magnetometers/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis | 2020 |  |
| EMA2S: An End-to-End Multimodal Articulatory-to-Speech System |  |  |
| Deep Speech Synthesis from Articulatory Representations |  |  |
| Style Modeling for Multi-Speaker Articulation-to-Speech |  |  |
| Fast, High-Quality and Parameter-Efficient Articulatory Synthesis using Differentiable DSP |  |  |
| Deep Speech Synthesis from Multimodal Articulatory Representations | 2024 |  |
| Towards an Intraoral-based Silent Speech Restoration System for Post-Laryngectomy Voice Replacement | 2017 |  |
| Data driven articulatory synthesis with deep neural networks | 2016 |  |
| A silent speech system based on permanent magnet articulography and direct synthesis |  |  |
| A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy | 2018 |  |
| An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification | 2016 |  |
| MagTrack: A Wearable Tongue Motion Tracking System for Silent Speech Interfaces |  |  |
| Silent Speech Recognition with Wearable Magnetometers | 2025 |  |
| doi-10.1109-taslp-2017-2757263 | 2017 |  |
| Speaker-Independent Silent Speech Recognition from Flesh-Point Articulatory Movements Using an LSTM Neural Network | 2017 |  |
| Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics | 2017 |  |
| Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces | 2016 |  |
| Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition |  |  |
| Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface |  |  |
| Silent Speech: Restoring the Power of Speech to People whose Larynx has been Removed | 2018 |  |
| Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study | 2024 |  |
| Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications | 2014 |  |
| Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph |  |  |
| doi-10.3390-app12031167 | 2022 |  |
| doi-10.3390-s22166056 | 2022 |  |
| Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography | 2016 |  |
| Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing | 2016 |  |
| Direct Speech Synthesis from Non-audible Speech Biosignals: A Comparative Study | 2024 |  |
| Articulatory-based conversion of foreign accents with deep neural networks | 2015 |  |
| Robust articulatory speech synthesis using deep neural networks for BCI applications | 2014 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a Pilot Study | 2015 |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study |  |  |
| isca-cao21_interspeech |  |  |
| Data Augmentation for End-to-End Silent Speech Recognition for Laryngectomees |  |  |
| Continuous episodic memory based speech recognition using articulatory dynamics | 2011 |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces | 2000 |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography | 2014 |  |
| Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Corpus | 2017 |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary |  |  |
| Evaluation of a Silent Speech Interface based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary | 2017 |  |
| isca-hofe10 |  |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Evaluation of a Silent Speech Interface Based on Magnetic Sensing | 2010 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA | 2011 |  |
| Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA |  |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers | 2013 |  |
| Performance of the MVOCA Silent Speech Interface Across Multiple Speakers |  |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition |  |  |
| Multiview Representation Learning via Deep CCA for Silent Speech Recognition | 2017 |  |
| Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks |  |  |
| A study of the effectiveness of articulatory strokes for phonemic recognition | 2011 |  |
| isca-taguchi18_interspeech |  |  |
| Articulatory VCV Synthesis from EMA Data | 2012 |  |
| Articulatory Synthesis of French Connected Speech from EMA Data | 2013 |  |
| Automatic Speech Recognition Experiments with Articulatory Data | 2006 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces |  |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition | 2014 |  |
| Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition |  |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training | 2015 |  |
| Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training |  |  |
| Continuous Speech Recognition Using Articulatory Data | 2000 |  |

## measured-articulation-added-to-acoustic-recognition

- Table: [`measured-articulation-added-to-acoustic-recognition.csv`](measured-articulation-added-to-acoustic-recognition.csv) (7329 slot-filled, 210 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Recognizers of phones or words that take directly measured internal-articulator signals at test (EMA, EPG, laryngograph or other flesh-point tracking; lip images excluded), alone or appended to acoustic features, and report a score against an acoustic-only baseline on the same recordings; versions merged by real title; every work the target cites decided. Boundary: articulatory features estimated from acoustics (inversion, pseudo-articulatory features), articulation used only in training, silent-speech recognizers without an acoustic baseline, synthesis, phonetics, corpora and surveys excluded. Prior = first public before 2000-04 (target first public 2000-10, ICSLP 2000); [concurrent] 2000-04 to 2001-04; [later] after 2001-04.
- Used in: [Continuous Speech Recognition Using Articulatory Data](../../reviews/continuous-speech-recognition-using-articulatory-data/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Relevance-weighted acoustic-to-articulatory mapping for DNN-HMM phone recognition |  |  |
| A new Italian dataset of parallel acoustic and articulatory data |  |  |
| A study of the effectiveness of articulatory strokes for phonemic recognition |  |  |
| Automatic Speech Recognition Experiments with Articulatory Data |  |  |
| An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces |  |  |
| Adding articulatory features to acoustic features for automatic speech recognition (Zlokarnik, ASA abstract) |  |  |
| Complementary cues for speech recognition (Soquet, Saerens, Lecuit, ICPhS 1999) |  |  |
| A multichannel articulatory speech database and its application for automatic speech recognition (Wrench and Hardcastle, 2000) |  |  |
| Experiments with an articulatory speech recognizer (Zlokarnik, Eurospeech 1993) |  |  |

## meg-speech-activity-detector-sensor-set

- Table: [`meg-speech-activity-detector-sensor-set.csv`](meg-speech-activity-detector-sensor-set.csv) (7329 slot-filled, 12 pattern match, usual design in 3, 6 read in full)
- Inclusion rule: Detectors of speech activity (speech versus silence or non-speech, per time point or per segment) from non-invasive MEG, during listening or speaking. Boundary: word, phoneme, sentence and semantic decoders, segment retrieval, yes/no decoding of trials already segmented by an acoustic detector, EEG-only and intracranial recordings, reviews and neurophysiology studies without a detector are excluded; versions of one study are merged by title; every work the target cites is screened by the same rule. One population for M05 and M06.
- Used in: [MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection](../../reviews/mebm-speech-multi-scale-enhanced-brainmagic-for-robust-meg-speech-detection/)

| Paper | Year | Evidence |
| --- | --- | --- |
| LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale | 2025 |  |
| The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset | 2025 |  |
| MEG-to-MEG Transfer Learning and Cross-Task Speech/Silence Detection with Limited Data | 2026 |  |
| MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| LibriBrain100: One Hundred Hours of Broad and Deep MEG Data for Neural Speech Decoding at Scale | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification | 2026 |  |
| NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals | 2020 |  |
| The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning | 2024 |  |
| Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition | 2026 |  |

## microneedle-emg-electrodes-for-speech-decoding

- Table: [`microneedle-emg-electrodes-for-speech-decoding.csv`](microneedle-emg-electrodes-for-speech-decoding.csv) (7329 slot-filled, 3 pattern match, usual design in 11, 3 read in full)
- Inclusion rule: Speech decoders (silent, attempted, imagined or voiced; any vocabulary; words or sentences) whose source text mentions microneedles, classified by whether the decoder records surface EMG through skin-penetrating microneedle electrodes. Boundary: intracortical microneedle arrays are a different sensor (brain, not skin) and do not count as skin-penetrating EMG; works that cite microneedles only in the introduction or reference list, reviews, non-speech devices and neural probes are excluded; versions count once; first public within six months of 2025-11 is concurrent.
- Used in: [A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors](../../reviews/a-silent-speech-interface-with-machine-learning-recognition-model-using-microneedle-array-electrodes/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Soft Active EMG Interface for Machine Learning-Enabled Silent Speech Recognition |  |  |
| Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition | 2026 |  |
| A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors |  |  |
| Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography | 2021 |  |
| Soft Active EMG Interface for Machine Learning-Enabled Silent Speech Recognition | 2025 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex |  |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human | 2018 |  |
| Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex | 2018 |  |
| An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice | 2020 |  |
| An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice | 2020 |  |
| Meltzner 2018, sEMG sensors on face and neck | 2018 |  |
| Wang 2021, tattoo-like electrodes | 2021 |  |
| Tang 2025, textile EMG in headphones | 2025 |  |
| Gaddy and Klein 2020, EMG electrodes | 2020 |  |
| Gaddy and Klein 2021, same data | 2021 |  |
| Kapur 2018, AlterEgo | 2018 |  |
| Wang 2020, high-density sEMG | 2020 |  |
| Shafiq 2024, EMG plus IMU | 2024 |  |

## multi-view-camera-input

- Table: [`multi-view-camera-input.csv`](multi-view-camera-input.csv) (7329 slot-filled, 787 pattern match, usual design in 693, 4 read in full)
- Inclusion rule: Include studies that decode speech (text or a speech waveform) from video of the talking face or lips, with the ledger recording an optical camera and a lip-reading, visual speech recognition or video-to-speech task, and count from the full text (reference list removed) whether the study feeds more than one simultaneous camera view (multi-view input), addresses non-frontal or profile poses, or uses the multi-view OuluVS2 corpus. Boundary: audio-visual speech recognition counts when the visual stream is decoded; talking-head generation, face recognition and biometric-only studies are excluded; a study counts under every design its text names (upper bound, related-work mentions included); versions counted once.
- Used in: [Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed](../../reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed/), [Lipper: Synthesizing Thy Speech using Multi-View Lipreading](../../reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading/)

## murmur-dictation-body-conducted-sensor-type

- Table: [`murmur-dictation-body-conducted-sensor-type.csv`](murmur-dictation-body-conducted-sensor-type.csv) (0 confirmed, 0 candidates read, 0 unread)
- Inclusion rule: Speech recognizers with text output whose test input is a skin-, bone- or tissue-conducted acoustic sensor (NAM, throat, earplug or bone-conduction microphone) in any speaking mode, or an acoustic recording of unvoiced speech (whisper, murmur); merged by real title, plus every recognizer the target cites. Candidates: records whose title or component text names murmur, NAM, whisper, throat, bone-, body- or tissue-conducted speech, and the target reference list. Boundary: enhancement, conversion, speaker recognition, mode classification without a recognizer, one-page abstracts, theses that compile counted papers, and non-acoustic silent-speech recognizers (EMG, ultrasound, video) are excluded; works with no record in the collection are decided on the citing paper's description. Classified by the body-conducted sensor at test (air-microphone whisper recognizers are in the population but not in this count): stethoscopic NAM microphone, soft-silicone NAM microphone, throat microphone, in-ear earplug.
- Used in: [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../../reviews/unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Acoustic analysis and recognition of whispered speech (Itoh, Takeda, Itakura, ASRU 2001) |  |  |
| Experiments on recognition of lavalier microphone speech and whispered speech in real world environments |  |  |
| Combining standard and throat microphones for robust speech recognition (IEEE SPL 2003) |  |  |
| Non-audible murmur recognition input interface using stethoscopic microphone attached to the skin / Non-audible murmur recognition |  |  |
| Accurate hidden Markov models for non-audible murmur (NAM) recognition based on iterative supervised adaptation |  |  |
| On the feasibility of ASR in extreme noise using the PARAT earplug communication terminal (ASRU 2003) |  |  |
| Non-audible murmur recognition (IEICE D-II 2004; English version 2006) |  |  |
| Audible (normal) speech and inaudible murmur recognition using NAM microphone |  |  |
| Non-audible murmur (NAM) speech recognition using a stethoscopic NAM microphone |  |  |
| Adaptation for soft whisper recognition using a throat microphone |  |  |
| Combination of standard and throat microphones for robust speech recognition in highly noisy environments |  |  |
| Non-audible murmur (NAM) recognition in noisy environments (master thesis) |  |  |
| Whispery speech recognition using adapted articulatory features |  |  |
| Remodeling of the sensor for non-audible murmur (NAM) |  |  |
| Investigating the role of the Lombard reflex in non-audible murmur (NAM) recognition |  |  |
| Applications of NAM microphones in speech recognition for privacy in human-machine communication (Interspeech 2005); same experiments reported in sOc-EUSAI 2005 (A tissue-conductive acoustic sensor applied in speech recognition for privacy) and SPECOM 2005 (Tissue-conductive unvoiced speech recognition in clean and noisy environments) |  |  |
| Development of soft silicone conduction type NAM microphones (IEICE D J89-D(8)) |  |  |
| Development of an optimized feature extraction algorithm for throat signal analysis |  |  |
| Exploiting visual information for NAM recognition |  |  |
| Accuracy improvement of acoustic models for non-audible murmur recognition (master thesis) |  |  |
| Non-audible murmur recognition based on fusion of audio and visual streams |  |  |
| An analytic modeling approach to enhancing throat microphone speech commands for keyword spotting |  |  |
| Acoustic model training for non-audible murmur recognition using transformed normal speech data |  |  |
| Enhancing the efficiency of voice controlled wheelchairs using NAM for recognizing partial speech in Tamil |  |  |
| Knowledge distillation for throat microphone speech recognition |  |  |
| Effects of microphone mounting location and gender on accuracy in speech recognition using a throat microphone |  |  |
| WhisperMask: a noise suppressive mask-type microphone for whisper speech |  |  |
| Whisphone: whispering input earbuds |  |  |
| NasoVoce: a nose-mounted low-audibility speech interface |  |  |

## nam-whisper-corpus-paired-channels

- Table: [`nam-whisper-corpus-paired-channels.csv`](nam-whisper-corpus-paired-channels.csv) (7329 slot-filled, 215 pattern match, usual design in 21, 4 read in full)
- Inclusion rule: Within the same population (NAM or whisper to speech conversion systems and corpora released for that task), classify which channels are recorded in parallel with the murmur or whisper: an air microphone (voiced speech or whisper) and face or lip video; record speakers and duration. Boundary: recognition-only NAM studies with video are noted outside the count; corpora cited by included studies but not in the ledger are named through the citing paper and labelled; versions count once.
- Used in: [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../../reviews/advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/)

## neural-speech-channel-subset-selection

- Table: [`neural-speech-channel-subset-selection.csv`](neural-speech-channel-subset-selection.csv) (7329 slot-filled, 37 pattern match, usual design in 7, 8 read in full)
- Inclusion rule: Decoders of produced, attempted, imagined or covert speech (including speech articulator movements) from EEG, MEG, ECoG or intracortical recordings that decode from a channel subset smaller than the recorded array or rank channels by decoding accuracy. Boundary: perception-only decoding, reviews, analyses with no decoder run on the subset, channel removal for artifacts only, and non-neural sensors (surface EMG, EMA) are excluded; a montage fixed by the hardware is not a subset; versions count once.
- Used in: [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../../reviews/classification-of-articulator-movements-and-movement-direction-from-se/), [MEG Sensor Selection for Neural Speech Decoding](../../reviews/meg-sensor-selection-for-neural-speech-decoding/), [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../../reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG |  |  |
| Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production | 2019 |  |
| doi-10.1088-1741-2560-8-3-036004 |  |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| doi-10.5075-epfl-thesis-7740 | 2017 |  |
| Using the Electrocorticographic Speech Network to Control a Brain-Computer Interface | 2014 |  |
| Human Sensorimotor Cortex Control of Directly Measured Vocal Tract Movements during Vowel Production | 2018 |  |
| The influence of prior pronunciations on sensorimotor cortex activity patterns during vowel production | 2018 |  |
| The influence of prior pronunciations on sensorimotor cortex activity | 2018 |  |
| Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production. | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human | 2019 |  |
| Real-time decoding of question-and-answer speech dialogue using human cortical activity | 2019 |  |
| Deep learning as a tool for neural data analysis: Speech classification | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Se | 2019 |  |
| Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity | 2019 |  |
| Using Coherence-based spectro-spatial filters for stimulus features prediction | 2020 |  |
| Multiclass covert speech classification using extreme learning machine | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| MEG Sensor Selection for Neural Speech Decoding | 2020 |  |
| Correlation based Multi-phasal models for improved imagined speech EEG recognition |  |  |
| Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG | 2018 |  |
| Decoding Imagined Speech using Wavelet Features and Deep Neural Networks |  |  |
| Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals | 2014 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding spoken words using local field potentials recorded from the cortical | 2011 |  |
| Decoding of Covert Vowel Articulation Using Electroencephalography Cor | 2016 |  |
| doi-10.5220-0003769603700373 | 2012 |  |
| Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals | 2020 |  |

## perceived-speech-noninvasive-decoding-sensor

- Table: [`perceived-speech-noninvasive-decoding-sensor.csv`](perceived-speech-noninvasive-decoding-sensor.csv) (7329 slot-filled, 581 pattern match, usual design in 9, 3 read in full)
- Inclusion rule: Decoders that classify or identify heard speech (spoken words, syllables, sentences, stories, speech categories, time segments of a heard narrative, or the attended talker or stream) from non-invasive recordings (scalp EEG, MEG, fMRI, fNIRS), scored on single trials, segments or trial averages. Boundary: production, imagery, reading and lip-reading tasks; activation, ERP, encoding or connectivity studies without a decoder; envelope tracking used only to predict intelligibility; non-speech sounds only; and reviews are excluded. Versions of one study count once. The same population is used for M03, M05, M08 and M12.
- Used in: [Speech Recognition via fNIRS Based Brain Signals](../../reviews/speech-recognition-via-fnirs-based-brain-signals/)

| Paper | Year | Evidence |
| --- | --- | --- |
| What Was I Thinking? Using Multi-Voxel Pattern Analysis to Identify Shared Neural Representations Between External and Internal Speech | 2017 |  |
| Invariance between subjects of brain wave representations of language | 1999 |  |
| Brain wave recognition of words | 1997 |  |
| Decoding Speech Perception by Native and Non-Native Speakers Using | 2013 |  |
| EEG decoding of spoken words in bilingual listeners | 2015 |  |
| Robust decoding of selective auditory attention from MEG in a competin | 2015 |  |
| Target speaker detection with concealed EEG around the ear | 2016 |  |
| Functional and spatial segregation within the inferior frontal and superior temporal cortices during listening, articulation imagery, and production of vowels | 2017 |  |
| Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy | 2016 |  |
| Attentional selection in a cocktail party environment can be decoded from single-trial EEG | 2015 |  |
| Decoding spatial attention with EEG and virtual acoustic space | 2017 |  |
| A Graphical Model for Online Auditory Scene Modulation Using EEG Evidence for Attention. | 2017 |  |
| A Reduced-Dimension fMRI Shared Response Model | 2015 |  |
| Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach | 2017 |  |
| Sensorimotor Representation of Speech Perception. Cross-Decoding of Place | 2018 |  |

## rf-articulator-sensing-placement

- Table: [`rf-articulator-sensing-placement.csv`](rf-articulator-sensing-placement.csv) (7329 slot-filled, 33 pattern match, usual design in 21, 1 read in full)
- Inclusion rule: Speech or silent-speech recognition studies that sense the articulators with radar or other RF signals (IR-UWB, FMCW/SFCW, mmWave, RFID, backscatter, Wi-Fi channel sensing); the design compared is the RF front end and where it sits (active radar at a distance, Wi-Fi channel sensing, or a tag or antenna worn on the face, in a headset or in a mask). Boundary: papers that mention Wi-Fi only as a data link are left out by the pattern; datasets and surveys count; full-text and ledger hits include related-work mentions, so counts are upper bounds.
- Used in: [Lip-Siri: Contactless Open-Sentence Silent Speech with Wi-Fi Backscatter](../../reviews/lip-siri-contactless-open-sentence-silent-speech-with-wi-fi-backscatter/), [Movement Detection of Tongue and Related Body Parts Using IR-UWB Radar](../../reviews/movement-detection-of-tongue-and-related-body-parts-using-ir-uwb-radar/)

## skin-strain-sensor-channel-count

- Table: [`skin-strain-sensor-channel-count.csv`](skin-strain-sensor-channel-count.csv) (7329 slot-filled, 27 pattern match, usual design in 18, 3 read in full)
- Inclusion rule: Speech or silent-speech decoding studies whose ledger names a skin-mounted mechanical sensor (strain sensor or gauge, piezoresistive, piezoelectric or triboelectric film, textile or crack-based sensor, artificial throat); the design compared is the number of sensing channels (one versus several) and the placement (throat or neck versus face). Boundary: contactless radar and palatal pressure plates are excluded when read; reviews counted but not used as state of the art.
- Used in: [Decoding lip language using triboelectric sensors with deep learning](../../reviews/decoding-lip-language-using-triboelectric-sensors-with-deep-learning/), [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../../reviews/force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/), [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../../reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/), [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../../reviews/ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/)

## t12-area-44-decoder-input

- Table: [`t12-area-44-decoder-input.csv`](t12-area-44-decoder-input.csv) (7329 slot-filled, 38 pattern match, usual design in 4, 6 read in full)
- Inclusion rule: Text decoders trained and scored on the T12 attempted-speech recordings (Willett 2023 / Brain-to-Text '24), first public before 2025-10; design compared: whether the area-44 arrays feed the decoder. Boundary: decoders on other participants (T15, T16) or handwriting are excluded; analysis-only papers that classify from area 44 without a sentence decoder are excluded; ECoG grids that cover inferior frontal cortex are a different recording and excluded.
- Used in: [MoDAl: Self-supervised neural modality discovery via decorrelation for speech neuroprosthesis](../../reviews/modal-self-supervised-neural-modality-discovery-via-decorrelation-for-speech-neuroprosthesis/)

| Paper | Year | Evidence |
| --- | --- | --- |
| A high-performance speech neuroprosthesis | 2023 |  |
| A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition | 2024 |  |
| Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models | 2024 |  |
| Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models | 2024 |  |
| Brain-to-Text Benchmark '24: Lessons Learned | 2024 |  |
| Teaching Wav2Vec2 the language of the brain | 2025 |  |
| On Creating A Brain-To-Text Decoder | 2025 |  |
| Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding | 2025 |  |
| A cross-species neural foundation model for end-to-end speech decoding | 2025 |  |
| Cross-brain transfer of high-performance intracortical speech and handwriting BCIs | 2026 |  |
| Cross-subject decoding of human neural data for speech brain computer interfaces | 2026 |  |
| LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses | 2026 |  |
| ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis | 2026 |  |
| Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding | 2026 |  |
| MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis | 2026 |  |
| End-to-End Intracortical Speech Decoding from Neural Activity | 2026 |  |
| Neural decoding of speech using deep neural ensembles | 2026 |  |
| Diffusion Latent Representations for Neural Decoding | 2026 |  |
| Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text | 2026 |  |
| A generalizable speech neuroprosthesis | 2026 |  |
| Jev Matches 7B Language Models for Speech-Neuroprosthesis Rescoring | 2026 |  |
| MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding | 2026 |  |

## ultrasound-probe-head-stabilization

- Table: [`ultrasound-probe-head-stabilization.csv`](ultrasound-probe-head-stabilization.csv) (7329 slot-filled, 94 pattern match, usual design in 7, 6 read in full)
- Inclusion rule: Ultrasound tongue-imaging speech decoders (recognition, classification of speech units, or synthesis from tongue images, with or without lip video), classified by how probe and head are held: head-and-transducer support fixing the head, probe stabilization helmet or headset leaving the head free, hand-held or unfixed probe, or head-motion tracking. Excluded: phonetics, tongue modelling, contour tracking, biofeedback, clinical classification, corpora without a decoder, reviews; versions merged by title.
- Used in: [Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface](../../reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Updating the silent speech challenge benchmark with deep learning |  |  |
| Denoising convolutional autoencoder based B-mode ultrasound tongue image feature extraction |  |  |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Speaker-independent classification of phonetic segments from raw ultrasound in child speech |  |  |
| Ultra2Speech -- A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Exploiting Cross-domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech Recognition |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Automated Classification of Phonetic Segments in Child Speech Using Raw Ultrasound Imaging |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface | 2011 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips |  |  |
| Updating the Silent Speech Challenge benchmark with deep learning | 2018 |  |
| doi-10.1109-ojemb.2024.3374966 | 2024 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model | 2025 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.14232-phd.11818 | 2023 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition | 2017 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video | 2023 |  |
| Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video |  |  |
| Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a Pilot Study | 2015 |  |
| Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface | 2011 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| isca-csapo20b_interspeech |  |  |
| isca-florescu10 |  |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface | 2010 |  |
| Exploiting Cross-Domain And Cross-Lingual Ultrasound Tongue Imaging Features For Elderly And Dysarthric Speech | 2023 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| Continuous-Speech Phone Recognition   from Ultrasound and Optical Images of the Tongue and Lips | 2007 |  |
| isca-hueber08_interspeech |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| isca-hueber08b_interspeech |  |  |
| Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface | 2008 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| isca-hueber09_interspeech |  |  |
| Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface | 2009 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge |  |  |
| Silent versus modal multi-speaker speech recognition from ultrasound and video | 2021 |  |
| isca-ribeiro21_interspeech |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces | 2021 |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks | 2023 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces | 2012 |  |
| Towards Robust Ultrasound-based Silent Speech Recognition: Learning Physics-Aware and Context-Rich Representations | 2026 |  |
| Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging | 2011 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |

## ultrasound-to-speech-input-streams

- Table: [`ultrasound-to-speech-input-streams.csv`](ultrasound-to-speech-input-streams.csv) (7329 slot-filled, 51 pattern match, usual design in 7, 4 read in full)
- Inclusion rule: Ultrasound-to-acoustic mapping studies (a trained model from ultrasound tongue images, with or without lip video, to acoustic features or a waveform); design compared: ultrasound only versus ultrasound plus lip video at the input. Boundary: recognition-only, contour tracking, inverse mapping and reviews are excluded; versions count once.
- Used in: [SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks](../../reviews/sottovoce/)

| Paper | Year | Evidence |
| --- | --- | --- |
| Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis |  |  |
| TaL: a synchronised multi-speaker corpus of ultrasound tongue imaging, audio, and lip videos |  |  |
| 3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces |  |  |
| Improving Neural Silent Speech Interface Models by Adversarial Training |  |  |
| Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input |  |  |
| Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging |  |  |
| Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks |  |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks |  |  |
| Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training |  |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces | 2018 |  |
| Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM | 2016 |  |
| End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning | 2025 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |
| Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound-Based Silent Speech Interfaces | 2020 |  |
| doi-10.1587-transinf.2021edp7090 | 2021 |  |
| doi-10.1609-aaai.v35i16.17693 | 2021 |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces |  |  |
| doi-10.21437-ssw-2023-36 | 2023 |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface | 2007 |  |
| Ouisper: Corpus Based Synthesis Driven by Articulatory Data | 2007 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface |  |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| DNN-based Ultrasound-to-Speech Conversion for a Silent Speech Interface | 2017 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder | 2019 |  |
| Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder |  |  |
| Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis | 2020 |  |
| isca-csapo20b_interspeech |  |  |
| isca-hueber08_interspeech |  |  |
| Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface | 2011 |  |
| Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface | 2012 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| Conformer-based Ultrasound-to-Speech Conversion | 2025 |  |
| An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging |  |  |
| Neural Speaker Embeddings for Ultrasound-Based Silent Speech Interfaces |  |  |
| Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers | 2026 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces |  |  |
| Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces | 2018 |  |
| Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks |  |  |
| Optimizing the Ultrasound Tongue Image Representation for Residual Network-Based Articulatory-to-Acoustic Mapping | 2022 |  |
| SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks | 2019 |  |

## video-to-speech-visual-input-stream

- Table: [`video-to-speech-visual-input-stream.csv`](video-to-speech-visual-input-stream.csv) (7329 slot-filled, 165 pattern match, usual design in 76, 4 read in full)
- Inclusion rule: Include the video-to-speech population of components/M06/video-to-speech-synthesis (speech waveform synthesized from talking-face or lip video, audio muted at test) and count, from the full text with the reference list removed, the visual input named: a mouth or lip crop, the full face, an optical-flow stream. Boundary: a study counts under every input its text names (upper bound; related-work mentions included); audio-visual enhancement with noisy audio at test, talking-head generation and video-to-text-to-speech pipelines excluded; versions counted once.
- Used in: [From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech](../../reviews/from-faces-to-voices-learning-hierarchical-representations-for-high-quality-video-to-speech/), [Improved Speech Reconstruction from Silent Video](../../reviews/improved-speech-reconstruction-from-silent-video/), [Vid2speech: Speech Reconstruction from Silent Video](../../reviews/vid2speech-speech-reconstruction-from-silent-video/)

## visual-speech-roi-selection

- Table: [`visual-speech-roi-selection.csv`](visual-speech-roi-selection.csv) (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)
- Inclusion rule: Visual or audio-visual speech recognition decoders in the filtered population, classified by the facial region their own method feeds the visual front end: mouth or lip RoI (with or without margin), lower-face RoI including jaw and cheeks, whole face, or isolated extraoral regions (upper face, cheeks without the mouth); and whether they compare regions. Boundary: full-face tracking or recording followed by a mouth crop counts as a mouth RoI; region mentions in related work or citations of the target are not designs (pattern counts are mention counts, checked for prior and concurrent hits); video-to-speech synthesis is outside the population but its region comparisons are named as cross-task priors.
- Used in: [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../../reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/), [Exploring ROI size in deep learning based lipreading](../../reviews/exploring-roi-size-in-deep-learning-based-lipreading/), [Learn an Effective Lip Reading Model without Pains](../../reviews/learn-an-effective-lip-reading-model-without-pains/), [Resolution limits on visual speech recognition](../../reviews/resolution-limits-on-visual-speech-recognition/), [The challenge of multispeaker lip-reading](../../reviews/the-challenge-of-multispeaker-lip-reading/)

## wearable-inertial-silent-speech-sensing

- Table: [`wearable-inertial-silent-speech-sensing.csv`](wearable-inertial-silent-speech-sensing.csv) (7329 slot-filled, 13 pattern match, usual design in 14, 3 read in full)
- Inclusion rule: Silent-speech studies (any task) whose ledger or full text names wearable accelerometers, gyroscopes or IMUs on the face, jaw or neck; the design compared is the inertial quantity used (acceleration only, gyroscope or attitude angles) and whether sensor count, subsets or axes are compared. Boundary: body-conduction microphones and accelerometers used only as vibration pickups for voiced speech, EMA/magnetic tracking without inertial sensors, and hand or body gesture IMUs are outside when read; versions count once.
- Used in: [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../../reviews/silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/)

## wearable-integrated-dry-emg-speech-sensing

- Table: [`wearable-integrated-dry-emg-speech-sensing.csv`](wearable-integrated-dry-emg-speech-sensing.csv) (7329 slot-filled, 21 pattern match, usual design in 16, 2 read in full)
- Inclusion rule: Surface-EMG speech or silent-speech decoding studies whose electrodes are dry, textile or printed and mounted on a worn object or garment (headphones, earphones, around-ear frame, glasses, mask, collar or choker, headband, patch-free garment) rather than adhesive gel electrodes placed one by one. Boundary: tattoo-like or adhesive dry patches count as dry electrodes but not as integrated into a worn object; wet adhesive arrays, non-speech EMG and non-EMG wearables (strain, acoustic) are excluded when read; versions count once.
- Used in: [SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition](../../reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition/), [Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition](../../reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition/), [Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones](../../reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho/)
