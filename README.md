# YouTube Transcript Downloader

A simple guide and toolkit for downloading, cleaning, and processing YouTube video transcripts using open-source tools.

## Overview

This repository provides scripts and instructions for downloading transcripts from YouTube videos and converting them into clean, readable formats (markdown, plain text, etc.). Perfect for content analysis, summarization, or creating written versions of video content.

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Advanced Features](#advanced-features)
- [Credits](#credits)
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

## Credits

This project uses the following open-source tools:

- **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** - A youtube-dl fork with additional features and fixes
  - License: Unlicense
  - Used for downloading video transcripts and metadata

- **[Python 3](https://www.python.org/)** - Programming language
  - License: PSF License
  - Used for text processing and automation scripts

- **Standard Python Libraries:**
  - `re` - Regular expressions for text cleaning
  - `os` - File system operations
  - `sys` - System-specific parameters and functions
  - `argparse` - Command-line argument parsing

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
