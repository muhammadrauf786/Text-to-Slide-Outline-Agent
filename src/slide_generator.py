import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def generate_slides(text: str) -> str:
    if not openai:
        return "Mock Slides\n\nSlide 1: Intro\n- Point 1\nSpeaker Notes: Hello world."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Mock Slides\n\nSlide 1: Intro\n- Point 1\nSpeaker Notes: Hello world. [Requires OPENAI_API_KEY]"

    openai.api_key = api_key
    
    sys_prompt = """You are an expert Presentation Designer.
Read the provided text and convert it into a structured Slide Outline.
For each slide, provide:
1. Slide Title
2. Visual Bullet Points (max 3, concise, what the audience sees)
3. Speaker Notes (detailed script for the presenter to say)

Format:
---
## Slide 1: [Title]
**Visuals:**
- [Bullet 1]
- [Bullet 2]

**Speaker Notes:**
[Script goes here]
---
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": f"Source Text:\n{text[:10000]}"} # truncate to avoid huge token bills
            ],
            max_tokens=1000
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Multi-Modal Slide Generator")
    parser.add_argument("--input", type=str, required=True, help="Path to text file containing the source material")
    parser.add_argument("--output", type=str, required=False, help="Path to save the markdown outline (optional)")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: File '{args.input}' not found.")
        sys.exit(1)

    with open(args.input, 'r', encoding='utf-8') as f:
        source_text = f.read()

    print(f"[*] Loaded source text from '{args.input}'")
    print("[*] Generating slide outline...\n")
    
    slides = generate_slides(source_text)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(slides)
        print(f"[+] Slide outline saved to '{args.output}'")
    else:
        print("==================================================")
        print("               SLIDE OUTLINE")
        print("==================================================")
        print(slides)
        print("==================================================")

if __name__ == "__main__":
    main()
