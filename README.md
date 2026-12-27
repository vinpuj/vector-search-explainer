# How vector search works

[Download the 85-second explainer](VectorSearch.mp4) · [English captions](VectorSearch.srt)

A bike repair search for “fix a flat” leads to “Repair a punctured tire.” Five animated scenes explain embedding, indexing, query vectors, cosine similarity and approximate retrieval. The coordinates and rankings are illustrative.

![Storyboard](production/proof.png)

## Rebuild

Use Python 3, Cairo, FFmpeg with libx264, and the Python dependencies below. The original render uses OpenAI Sans and DejaVu Sans Mono. Font substitution may change layout. Run from the project directory.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
./build.sh
```

The build regenerates the audio, storyboard, silent video and final 1080p MP4 at 24 fps. Use `./build.sh --reuse-video` to keep the original video track when changing captions or narration.

## Production files

- `production/film.py` draws all five scenes with Cairo.
- `production/0.wav` through `4.wav` and `new2.wav`, `new3.wav` are the original AI narration takes and alternate reads.
- `production/edit.py` assembles the takes into `voice.wav`.
- `production/video.mp4` is the silent master. The PNG and JPEG show sample frames.
