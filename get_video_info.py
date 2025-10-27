#!/usr/bin/env python3
"""
Get YouTube Video Information
Retrieve metadata about a YouTube video (duration, title, description, etc.)

IMPORTANT: This script is a wrapper around yt-dlp (https://github.com/yt-dlp/yt-dlp)
yt-dlp does all the actual metadata fetching from YouTube.

Credit: All video information functionality is provided by yt-dlp
License: This wrapper is MIT, yt-dlp is Unlicense (Public Domain)

Usage:
    python get_video_info.py "https://www.youtube.com/watch?v=VIDEO_ID"

Requirements:
    - yt-dlp must be installed (brew install yt-dlp or pip install yt-dlp)
"""

import subprocess
import argparse
import sys
import json


def get_video_info(video_url):
    """Get video information using yt-dlp"""

    print(f"Fetching info for: {video_url}\n")

    # Get duration
    try:
        duration_cmd = ["yt-dlp", "--get-duration", video_url]
        duration = subprocess.run(
            duration_cmd,
            capture_output=True,
            text=True,
            check=True
        ).stdout.strip()
    except subprocess.CalledProcessError:
        duration = "Unknown"

    # Get title
    try:
        title_cmd = ["yt-dlp", "--get-title", video_url]
        title = subprocess.run(
            title_cmd,
            capture_output=True,
            text=True,
            check=True
        ).stdout.strip()
    except subprocess.CalledProcessError:
        title = "Unknown"

    # Get description
    try:
        desc_cmd = ["yt-dlp", "--get-description", video_url]
        description = subprocess.run(
            desc_cmd,
            capture_output=True,
            text=True,
            check=True
        ).stdout.strip()
    except subprocess.CalledProcessError:
        description = "Unknown"

    # Get ID
    try:
        id_cmd = ["yt-dlp", "--get-id", video_url]
        video_id = subprocess.run(
            id_cmd,
            capture_output=True,
            text=True,
            check=True
        ).stdout.strip()
    except subprocess.CalledProcessError:
        video_id = "Unknown"

    # Print results
    print("=" * 60)
    print("VIDEO INFORMATION")
    print("=" * 60)
    print(f"Title:       {title}")
    print(f"Video ID:    {video_id}")
    print(f"Duration:    {duration}")
    print(f"URL:         https://www.youtube.com/watch?v={video_id}")
    print("\nDescription:")
    print("-" * 60)
    print(description[:500] + "..." if len(description) > 500 else description)
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description='Get YouTube video information'
    )
    parser.add_argument(
        'video_url',
        help='YouTube video URL or video ID'
    )

    args = parser.parse_args()
    get_video_info(args.video_url)


if __name__ == '__main__':
    main()
