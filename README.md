# YouTube Transcript Downloader

A simple guide and toolkit for downloading, cleaning, and processing YouTube video transcripts using open-source tools.

> **⚠️ Important Note**: This project is a **wrapper and convenience toolkit** built on top of [yt-dlp](https://github.com/yt-dlp/yt-dlp). **yt-dlp does all the heavy lifting** of actually downloading transcripts from YouTube. This repository provides Python scripts to make the process easier and add features like cleaning, formatting, and batch processing. All credit for the core functionality goes to the yt-dlp project and its contributors.

## Overview

This repository provides scripts and instructions for downloading transcripts from YouTube videos and converting them into clean, readable formats (markdown, plain text, etc.). Perfect for content analysis, summarization, or creating written versions of video content.

**What this project actually does:**
- Provides convenient Python wrapper scripts around yt-dlp
- Automates the transcript download process
- Cleans up duplicate text in auto-generated captions
- Converts VTT format to clean markdown
- Adds batch processing capabilities

**What yt-dlp does (the real work):**
- Downloads transcripts from YouTube
- Handles authentication and video access
- Supports multiple subtitle formats
- Gets video metadata
- All the actual downloading and YouTube API interaction

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Advanced Features](#advanced-features)
- [Credits & Acknowledgments](#credits--acknowledgments) ⭐ **Please read this!**
- [License](#license)

## Features

- ✅ Download transcripts from any YouTube video with captions
- ✅ Automatic format conversion (VTT → Markdown/Text)
- ✅ Remove timestamps and formatting artifacts
- ✅ Clean up duplicate text (common in auto-generated captions)
- ✅ Export to multiple formats (Markdown, Plain Text)
- ✅ Get video metadata (duration, title, etc.)

## Prerequisites

- macOS, Linux, or Windows
- Python 3.7 or higher
- Internet connection

## Installation

### Step 1: Install yt-dlp

**yt-dlp** is the primary tool for downloading YouTube content and transcripts.

#### macOS (using Homebrew)
```bash
brew install yt-dlp
```

#### Linux (using pip)
```bash
pip install yt-dlp
```

#### Windows (using pip)
```bash
pip install yt-dlp
```

Or download the binary from [yt-dlp releases](https://github.com/yt-dlp/yt-dlp/releases).

### Step 2: Clone this repository

```bash
git clone https://github.com/MattHero1234/youtube-transcript-downloader.git
cd youtube-transcript-downloader
```

### Step 3: Set up Python environment (optional but recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 4: Install Python dependencies

```bash
pip install -r requirements.txt
```

## Quick Start

### Download a transcript (basic)

```bash
yt-dlp --skip-download --write-auto-sub --sub-format vtt \
  --output "transcript" \
  "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Download and convert to clean markdown

```bash
python download_transcript.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

This will create:
- `transcript.vtt` - Raw transcript file
- `transcript-clean.md` - Cleaned markdown version

## Usage

### Basic Download

Download a transcript to the current directory:

```bash
python download_transcript.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

### Specify Output Directory

```bash
python download_transcript.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" \
  --output-dir "./transcripts"
```

### Get Video Duration

```bash
yt-dlp --get-duration "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Download Multiple Languages

```bash
yt-dlp --skip-download --write-auto-sub --sub-langs "en,es,fr" \
  --output "transcript" \
  "https://www.youtube.com/watch?v=VIDEO_ID"
```

## Advanced Features

### Clean Up Auto-Generated Caption Duplicates

YouTube auto-generated captions often repeat text 2-3 times. Use the cleaner script:

```bash
python clean_transcript.py transcript.vtt --output transcript-clean.md
```

### Convert to Plain Text

```bash
python convert_to_text.py transcript-clean.md --output transcript.txt
```

### Batch Process Multiple Videos

Create a file `video_urls.txt` with one URL per line:

```
https://www.youtube.com/watch?v=VIDEO_ID_1
https://www.youtube.com/watch?v=VIDEO_ID_2
https://www.youtube.com/watch?v=VIDEO_ID_3
```

Then run:

```bash
python batch_download.py video_urls.txt
```

## Scripts Included

### `download_transcript.py`
Main script for downloading and cleaning transcripts.

**Usage:**
```bash
python download_transcript.py <youtube_url> [--output-dir DIR]
```

### `clean_transcript.py`
Cleans VTT transcript files by removing timestamps, HTML tags, and duplicates.

**Usage:**
```bash
python clean_transcript.py <vtt_file> [--output OUTPUT_FILE]
```

### `batch_download.py`
Download transcripts from multiple videos at once.

**Usage:**
```bash
python batch_download.py <url_list_file>
```

### `get_video_info.py`
Get metadata about a YouTube video (duration, title, description).

**Usage:**
```bash
python get_video_info.py <youtube_url>
```

## Example Output

### Raw VTT (before cleaning)
```vtt
WEBVTT
Kind: captions
Language: en

00:00:00.000 --> 00:00:03.000
Hello, welcome to this video Hello, welcome to this video Hello, welcome to this video

00:00:03.000 --> 00:00:06.000
Today we're talking about YouTube Today we're talking about YouTube Today we're talking about YouTube
```

### Clean Markdown (after processing)
```markdown
# YouTube Video Transcript

**Video URL**: https://www.youtube.com/watch?v=dQw4w9WgXcQ
**Video ID**: dQw4w9WgXcQ
**Duration**: 12:34

## Transcript

Hello, welcome to this video. Today we're talking about YouTube transcripts and how to download them...
```

## Troubleshooting

### "Command not found: yt-dlp"

Make sure yt-dlp is installed and in your PATH:
```bash
which yt-dlp  # macOS/Linux
where yt-dlp  # Windows
```

### "No subtitles found"

The video may not have captions available. Try:
- Checking if the video has captions manually on YouTube
- Using `--list-subs` to see available subtitle languages
```bash
yt-dlp --list-subs "https://www.youtube.com/watch?v=VIDEO_ID"
```

### "WARNING: No subtitle format found matching 'txt'"

This is normal. yt-dlp will use VTT format. Our scripts convert VTT to your desired format.

## Credits & Acknowledgments

### Core Dependency

This project would not exist without **[yt-dlp](https://github.com/yt-dlp/yt-dlp)**.

**yt-dlp is THE tool that makes this work.** It does all the actual downloading, YouTube API interaction, subtitle extraction, and heavy lifting. This repository is simply a convenience wrapper that:
- Makes yt-dlp easier to use for transcripts specifically
- Adds cleaning/formatting on top of what yt-dlp provides
- Automates common workflows

**About yt-dlp:**
- **Repository**: https://github.com/yt-dlp/yt-dlp
- **License**: [Unlicense](https://github.com/yt-dlp/yt-dlp/blob/master/LICENSE) (Public Domain)
- **What it does**: Downloads videos and metadata from YouTube and 1000+ other sites
- **Maintained by**: [yt-dlp organization](https://github.com/yt-dlp) and contributors
- **Based on**: youtube-dl (the original project)

**Please support yt-dlp:**
- ⭐ Star their repository: https://github.com/yt-dlp/yt-dlp
- 📖 Read their documentation: https://github.com/yt-dlp/yt-dlp#readme
- 🐛 Report issues to them (not here) if you have problems with downloading
- 💰 Support the project: https://github.com/yt-dlp/yt-dlp#donate

### What This Repository Contributes

This repository **only** provides:
- Python wrapper scripts (written by me)
- Cleaning logic for duplicate text
- VTT to Markdown conversion
- Batch processing automation
- Documentation and examples

### Other Tools & Libraries Used

- **[Python 3](https://www.python.org/)** - Programming language
  - License: [PSF License](https://docs.python.org/3/license.html)
  - Used for text processing and automation scripts

- **Standard Python Libraries** (built into Python, no additional install needed):
  - `re` - Regular expressions for text cleaning
  - `os` - File system operations
  - `sys` - System-specific parameters and functions
  - `argparse` - Command-line argument parsing
  - `subprocess` - Running yt-dlp commands
  - `json` - JSON parsing for metadata

### Standing on the Shoulders of Giants

This project is an example of the beauty of open source - building on the incredible work of others:
- yt-dlp developers spent years building robust YouTube downloading
- Python community built the language and standard libraries
- This project adds a thin convenience layer on top

**Thank you to all open source contributors who make projects like this possible!** 🙏

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Use Cases

This tool is useful for:

- 📚 Creating written documentation from video tutorials
- 🔍 Content analysis and research
- 📝 Summarizing long-form video content
- ♿ Accessibility - converting video content to text
- 🌐 Translating video content
- 📊 Analyzing speaking patterns or topics
- 📖 Creating study materials from educational videos

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This tool is for personal and educational use. Please respect YouTube's Terms of Service and content creators' rights. Only download transcripts from videos you have permission to access, and give proper credit to content creators when using their transcripts.

## Author

Created by [Matthieu Classen](https://github.com/MattHero1234)

---

**Star ⭐ this repo if you find it useful!**
