#!/usr/bin/env python3
"""
Clean VTT Transcript Files
Removes timestamps, HTML tags, and duplicate text from VTT subtitle files

Usage:
    python clean_transcript.py input.vtt
    python clean_transcript.py input.vtt --output output.md
"""

import argparse
import re
import sys


def clean_vtt(input_file, output_file=None):
    """Clean VTT transcript file"""

    print(f"Reading: {input_file}")

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: File not found: {input_file}")
        sys.exit(1)

    # Remove VTT header and timestamps
    lines = content.split('\n')
    text_lines = []

    for line in lines:
        # Skip VTT headers, timestamps, and empty lines
        if (line.startswith('WEBVTT') or
            line.startswith('Kind:') or
            line.startswith('Language:') or
            '-->' in line or
            line.strip() == '' or
            re.match(r'^\d+$', line.strip())):
            continue

        # Remove timestamp tags like <00:00:00.000>
        line = re.sub(r'<[\d:.]+>', '', line)

        # Remove HTML tags
        line = re.sub(r'<[^>]+>', '', line)

        # Decode HTML entities
        line = line.replace('&gt;', '>').replace('&lt;', '<').replace('&amp;', '&')

        if line.strip():
            text_lines.append(line.strip())

    # Join lines
    full_text = ' '.join(text_lines)

    # Remove consecutive duplicate sentences (common in auto-captions)
    sentences = re.split(r'(?<=[.!?])\s+', full_text)
    cleaned = []
    prev = None

    for sentence in sentences:
        sentence = sentence.strip()
        if sentence and sentence != prev:
            cleaned.append(sentence)
            prev = sentence

    cleaned_text = ' '.join(cleaned)

    # Determine output file
    if output_file is None:
        output_file = input_file.replace('.vtt', '-clean.txt')

    # Write output
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(cleaned_text)

    print(f"✓ Cleaned transcript saved to: {output_file}")
    print(f"  Original lines: {len(text_lines)}")
    print(f"  Original words: {len(' '.join(text_lines).split())}")
    print(f"  Cleaned words: {len(cleaned_text.split())}")
    print(f"  Reduction: {len(' '.join(text_lines).split()) - len(cleaned_text.split())} words removed")


def main():
    parser = argparse.ArgumentParser(
        description='Clean VTT transcript files by removing timestamps and duplicates'
    )
    parser.add_argument(
        'input_file',
        help='Input VTT file to clean'
    )
    parser.add_argument(
        '--output',
        help='Output file (default: input file with -clean.txt suffix)'
    )

    args = parser.parse_args()
    clean_vtt(args.input_file, args.output)


if __name__ == '__main__':
    main()
