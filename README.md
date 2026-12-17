# srt-to-transcript

Convert SRT subtitles into a plain-text transcript, optionally with timestamps.

## Features
- Strips cue numbers and HTML tags
- Optional [mm:ss] timestamp prefix per cue
- Joins wrapped lines into sentences
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 srt_to_transcript.py input.srt --timestamps
python3 srt_to_transcript.py --help
```

## Tests

```bash
python3 -m unittest test_srt_to_transcript -v
```

## License

MIT
