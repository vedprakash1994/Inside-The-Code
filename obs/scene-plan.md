# OBS scene plan

Create these scenes manually in OBS. Start with one display capture and one microphone input; add complexity only after a successful test recording.

1. `01 - Intro`: title card or static brand slide.
2. `02 - Architecture`: browser or diagram window capture.
3. `03 - Live Coding`: VS Code window capture.
4. `04 - Animation`: Manim video playback window capture.
5. `05 - Recap`: simple slide with key takeaways.

Suggested initial video settings:
- Canvas: 1920 × 1080 if the display supports it.
- FPS: 30.
- Recording format: MKV, then remux to MP4 in OBS.
- Audio: 48 kHz.
- Use hardware H.264 encoding if available; otherwise test software encoding at a suitable quality setting.
- Record a 60-second test and check text readability and audio before a full lesson.

Do not assume every PC can record 1080p smoothly. Choose settings after checking hardware.
