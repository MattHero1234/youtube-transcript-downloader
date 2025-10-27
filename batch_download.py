#!/usr/bin/env python3
"""
Batch Download YouTube Transcripts
Download transcripts from multiple YouTube videos listed in a text file

Usage:
    python batch_download.py video_urls.txt
    python batch_download.py video_urls.txt --output-dir ./transcripts
"""

import argparse
import sys
import os
from download_transcript import download_transcript, extract_video_id, clean_vtt_transcript


def batch_download(url_file, output_dir="."):
    """Download transcripts from multiple videos"""

    # Read URLs from file
    try:
        with open(url_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File not found: {url_file}")
        sys.exit(1)

    print(f"Found {len(urls)} videos to process")
    print(f"Output directory: {output_dir}\n")

    # Create output directory
    os.makedirs(output_dir, exist_ok=True)

    # Track results
    successful = []
    failed = []

    # Process each URL
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Processing: {url}")
        print("-" * 60)

        video_id = extract_video_id(url)
        if not video_id:
            print(f"✗ Invalid URL or video ID: {url}")
            failed.append(url)
            continue

        # Download transcript
        vtt_file = download_transcript(url, output_dir)

        if vtt_file:
            # Clean and convert
            output_file = os.path.join(output_dir, f"transcript-{video_id}-clean.md")
            try:
                clean_vtt_transcript(vtt_file, output_file)
                successful.append(url)
                print(f"✓ Success: {video_id}")
            except Exception as e:
                print(f"✗ Error cleaning transcript: {e}")
                failed.append(url)
        else:
            failed.append(url)
            print(f"✗ Failed: {video_id}")

    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total videos: {len(urls)}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(failed)}")

    if failed:
        print("\nFailed URLs:")
        for url in failed:
            print(f"  - {url}")


def main():
    parser = argparse.ArgumentParser(
        description='Batch download YouTube transcripts from a list of URLs'
    )
    parser.add_argument(
        'url_file',
        help='Text file containing YouTube URLs (one per line)'
    )
    parser.add_argument(
        '--output-dir',
        default='./transcripts',
        help='Output directory for transcript files (default: ./transcripts)'
    )

    args = parser.parse_args()
    batch_download(args.url_file, args.output_dir)


if __name__ == '__main__':
    main()
