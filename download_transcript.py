#!/usr/bin/env python3
"""
YouTube Transcript Downloader
Downloads and cleans YouTube video transcripts

IMPORTANT: This script is a wrapper around yt-dlp (https://github.com/yt-dlp/yt-dlp)
yt-dlp does all the actual downloading from YouTube. This script just:
- Calls yt-dlp via subprocess
- Cleans the downloaded VTT files
- Converts to markdown format

Credit: All downloading functionality is provided by yt-dlp
License: This wrapper is MIT, yt-dlp is Unlicense (Public Domain)

Usage:
    python download_transcript.py "https://www.youtube.com/watch?v=VIDEO_ID"
    python download_transcript.py "VIDEO_ID" --output-dir ./transcripts

Requirements:
    - yt-dlp must be installed (brew install yt-dlp or pip install yt-dlp)
"""

import subprocess
import sys
import os
import argparse
import re


def download_transcript(video_url, output_dir="."):
    """Download transcript from YouTube video using yt-dlp"""

    # Extract video ID if full URL is provided
    video_id = extract_video_id(video_url)

    if not video_id:
        print(f"Error: Could not extract video ID from {video_url}")
        return None

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Output file path (without extension, yt-dlp adds it)
    output_path = os.path.join(output_dir, f"transcript-{video_id}")

    # yt-dlp command
    cmd = [
        "yt-dlp",
        "--skip-download",
        "--write-auto-sub",
        "--sub-format", "vtt",
        "--output", output_path,
        f"https://www.youtube.com/watch?v={video_id}"
    ]

    print(f"Downloading transcript for video: {video_id}")
    print(f"Output directory: {output_dir}")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print("✓ Transcript downloaded successfully")

        # Find the downloaded VTT file
        vtt_file = f"{output_path}.en.vtt"
        if os.path.exists(vtt_file):
            return vtt_file
        else:
            print(f"Warning: Expected file not found: {vtt_file}")
            return None

    except subprocess.CalledProcessError as e:
        print(f"Error downloading transcript: {e}")
        print(f"stderr: {e.stderr}")
        return None


def extract_video_id(url):
    """Extract video ID from YouTube URL or return as-is if already an ID"""

    # If it's already just an ID (11 characters, alphanumeric)
    if re.match(r'^[a-zA-Z0-9_-]{11}$', url):
        return url

    # Extract from various YouTube URL formats
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([a-zA-Z0-9_-]{11})',
        r'youtube\.com\/embed\/([a-zA-Z0-9_-]{11})',
        r'youtube\.com\/v\/([a-zA-Z0-9_-]{11})',
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    return None


def clean_vtt_transcript(vtt_file, output_file):
    """Clean VTT transcript and convert to markdown"""

    print(f"Cleaning transcript: {vtt_file}")

    with open(vtt_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove VTT header and timestamps
    lines = content.split('\n')
    text_lines = []

    for line in lines:
        # Skip VTT headers, timestamps, and empty lines
        if (line.startswith('WEBVTT') or
            '-->' in line or
            line.strip() == '' or
            re.match(r'^\d+$', line.strip())):
            continue

        # Remove timestamp tags like <00:00:00.000>
        line = re.sub(r'<[\d:.]+>', '', line)

        # Remove HTML tags
        line = re.sub(r'<[^>]+>', '', line)

        if line.strip():
            text_lines.append(line.strip())

    # Join lines and remove consecutive duplicates
    full_text = ' '.join(text_lines)

    # Split into sentences and remove consecutive duplicates
    sentences = re.split(r'(?<=[.!?])\s+', full_text)
    cleaned = []
    prev = None

    for sentence in sentences:
        sentence = sentence.strip()
        if sentence and sentence != prev:
            cleaned.append(sentence)
            prev = sentence

    cleaned_text = ' '.join(cleaned)

    # Extract video ID from filename
    video_id = os.path.basename(vtt_file).replace('transcript-', '').replace('.en.vtt', '')

    # Create markdown output
    markdown = f"""# YouTube Video Transcript

**Video URL**: https://www.youtube.com/watch?v={video_id}
**Video ID**: {video_id}

## Transcript

{cleaned_text}
"""

    # Write to output file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(markdown)

    print(f"✓ Cleaned transcript saved to: {output_file}")
    print(f"  Word count: {len(cleaned_text.split())}")


def main():
    parser = argparse.ArgumentParser(
        description='Download and clean YouTube video transcripts'
    )
    parser.add_argument(
        'video_url',
        help='YouTube video URL or video ID'
    )
    parser.add_argument(
        '--output-dir',
        default='.',
        help='Output directory for transcript files (default: current directory)'
    )

    args = parser.parse_args()

    # Download transcript
    vtt_file = download_transcript(args.video_url, args.output_dir)

    if vtt_file:
        # Clean and convert to markdown
        video_id = extract_video_id(args.video_url)
        output_file = os.path.join(args.output_dir, f"transcript-{video_id}-clean.md")
        clean_vtt_transcript(vtt_file, output_file)
        print("\n✓ Done!")
    else:
        print("\n✗ Failed to download transcript")
        sys.exit(1)


if __name__ == '__main__':
    main()
