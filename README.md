# Multi-Modal Slide Generator (Text to Slide Outline Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This agent converts long-form text (like an essay, research paper, or meeting transcript) into a structured presentation outline. It breaks down the content into distinct slides, generating concise bullet points for the screen and detailed speaker notes for the presenter.

## Features
- **Text Summarization:** Digests large blocks of text and extracts the core narrative.
- **Slide Structuring:** Outputs clearly delineated slides (Slide 1, Slide 2...).
- **Speaker Notes:** Separates what the audience sees from what the presenter says.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the script and point it to a text file:
```bash
python src/slide_generator.py --input essay.txt
```
