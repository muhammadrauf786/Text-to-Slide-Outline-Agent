# Text to Slide Outline Agent: Essay Text to Speaker Notes

A small Python experiment that reads a UTF-8 text file and asks a language model for a Markdown presentation outline: slide titles, concise visual bullets, and separate speaker notes.

Full write-up: https://muhammadrauf.com/text-to-slide-outline-python-speaker-notes/

## Scope, read first

This does not create PowerPoint, Google Slides, themes, images, or charts. It returns Markdown text. Without the package or API key it returns a fixed mock outline, even for an empty file, and exits with success. Only the first 10000 characters are sent, with no warning. Treat the result as a rehearsal draft and check every claim against the source.

## Features

- Reads essay, transcript, or report text from one file
- Prompt asks for slide title, max three visual bullets, and speaker notes per slide
- Prints the Markdown outline or saves it with --output
- Bundled sample essay about AI in software development
- Placeholder mock outline when the package or API key is missing

## Installation

```bash
git clone https://github.com/muhammadrauf786/Text-to-Slide-Outline-Agent.git
cd Text-to-Slide-Outline-Agent
pip install -r requirements.txt
python src/slide_generator.py --input essay.txt --output outline.md
```

Set OPENAI_API_KEY in your environment for a live outline. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found the fixed mock for the bundled essay and an empty file, silent truncation after 10000 characters, AI error text returned as the result, and unhandled tracebacks for directory input, invalid UTF-8, and a missing output folder. Live outline quality was not verified because the package was unavailable in the check environment.

## Limitations

- Markdown only: no deck export, layout, theme, images, or charts
- Fixed mock outline without package or key, even with empty input, success exit code
- Silent truncation to 10000 characters: no chunking, coverage report, or warning
- No slide count, duration, audience, tone, or language controls
- Output format unvalidated: slide count, bullet limit, and speaker notes are not enforced
- No faithfulness check: numbers, names, and claims are not anchored to the source
- Source sent without redaction or prompt injection isolation
- Model errors returned as result text, response shape trusted
- Unpinned openai dependency, hardcoded older model, mixed old and new client setup, no timeout or retry

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Honest placeholder errors, presentation controls, long source coverage, and faithfulness checks are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
