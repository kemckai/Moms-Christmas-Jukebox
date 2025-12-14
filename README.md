# Mom's Christmas Jukebox

A Python script that automatically creates an MP3 compilation of Christmas songs, with each song playing for 5 seconds followed by 2 seconds of silence. Perfect for creating holiday music compilations that can be imported into Ableton Live 12 or used anywhere else.

## Features

- 🎵 Extract 5-second snippets from multiple Christmas songs
- 🔇 Automatically insert 2-second silence between songs
- 🎚️ Audio normalization for consistent volume levels
- 🎨 Optional fade in/out effects
- 📁 Supports multiple audio formats (MP3, WAV, FLAC, M4A, AAC, OGG)
- ⚙️ Fully configurable via JSON config file
- ✅ Comprehensive error handling and validation

## Requirements

- Python 3.7 or higher
- ffmpeg (required by pydub)
  - **macOS**: `brew install ffmpeg`
  - **Linux**: `sudo apt-get install ffmpeg` (Debian/Ubuntu) or use your package manager
  - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

## Installation

1. **Clone or download this project**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify ffmpeg is installed**:
   ```bash
   ffmpeg -version
   ```

## Quick Start

1. **Add your Christmas songs** to the `songs/` directory
   - Supported formats: MP3, WAV, FLAC, M4A, AAC, OGG
   - The script will process all audio files in this directory

2. **Run the script**:
   ```bash
   python create_christmas_mp3.py
   ```

3. **Find your compilation**:
   - Output file: `moms_christmas_jukebox.mp3` (or as configured)

## Configuration

Edit `config.json` to customize the behavior:

```json
{
  "song_duration": 5,           // Seconds per song snippet
  "silence_duration": 2,        // Seconds of silence between songs
  "input_directory": "./songs", // Directory containing input audio files
  "output_file": "moms_christmas_jukebox.mp3", // Output filename
  "fade_in": 0.1,               // Fade in duration in seconds
  "fade_out": 0.1,              // Fade out duration in seconds
  "sample_rate": 44100,         // Audio sample rate (Hz)
  "bitrate": "192k"             // MP3 bitrate (128k, 192k, 320k)
}
```

### Configuration Options Explained

- **song_duration**: How many seconds to extract from each song (default: 5)
- **silence_duration**: Duration of silence between songs (default: 2)
- **input_directory**: Path to folder containing your Christmas songs
- **output_file**: Name and path for the generated MP3 file
- **fade_in/fade_out**: Smooth transitions (0 = no fade, 0.1 = 100ms fade)
- **sample_rate**: Audio quality (44100 = CD quality, 48000 = higher quality)
- **bitrate**: MP3 compression quality (higher = better quality, larger file)

## Usage Examples

### Basic Usage

```bash
# Place songs in ./songs/ directory and run
python create_christmas_mp3.py
```

### Custom Configuration

1. Edit `config.json` with your preferences
2. Run the script:
   ```bash
   python create_christmas_mp3.py
   ```

### Different Output Location

Edit `config.json`:
```json
{
  "output_file": "/path/to/my_christmas_mix.mp3"
}
```

### Longer Song Snippets

Edit `config.json`:
```json
{
  "song_duration": 10,
  "silence_duration": 3
}
```

## File Structure

```
Mom's Christmas Jukebox/
├── create_christmas_mp3.py    # Main script
├── requirements.txt            # Python dependencies
├── config.json                 # Configuration file
├── song_sources.md             # Guide to legal song sources
├── ableton_import.md           # Ableton Live 12 import guide
├── README.md                   # This file
└── songs/                      # Place your Christmas songs here
    ├── song1.mp3
    ├── song2.mp3
    └── ...
```

## How It Works

1. **Scans** the input directory for audio files
2. **Extracts** the first N seconds from each song (configurable)
3. **Normalizes** audio levels for consistent volume
4. **Applies** fade in/out effects (if configured)
5. **Inserts** silence between each song
6. **Combines** all segments into a single audio file
7. **Exports** as MP3 with specified quality settings

## Getting Christmas Songs

See [song_sources.md](song_sources.md) for information about:
- Legal sources for Christmas music
- Public domain songs
- Free music archives
- Creative Commons licensed music
- Copyright considerations

## Importing into Ableton Live 12

See [ableton_import.md](ableton_import.md) for step-by-step instructions on:
- Importing your MP3 into Ableton
- Further editing and arrangement
- Adding effects
- Export settings

## Troubleshooting

### "ffmpeg is not installed"

Install ffmpeg using your system's package manager:
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt-get install ffmpeg` or equivalent
- **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)

### "No audio files found"

- Ensure audio files are in the `songs/` directory (or your configured directory)
- Check that files have supported extensions: `.mp3`, `.wav`, `.flac`, `.m4a`, `.aac`, `.ogg`
- Verify files are not corrupted

### "Could not decode audio file"

- The file may be corrupted
- Try converting to a different format
- Ensure the file is a valid audio file

### "Permission denied"

- Check file permissions
- Ensure you have write access to the output directory
- On macOS/Linux, you may need to use `chmod` to adjust permissions

### Audio quality issues

- Increase `bitrate` in config.json (e.g., "320k" for higher quality)
- Increase `sample_rate` (e.g., 48000 for higher quality)
- Check that source files are high quality

### Script runs but output is silent

- Check that source audio files have audio content
- Verify files are not corrupted
- Check that `song_duration` is not 0

## Advanced Usage

### Command Line Arguments (Future Enhancement)

The script currently uses `config.json` for all settings. Future versions may support command-line arguments for quick overrides.

### Batch Processing

To create multiple compilations:

1. Create separate directories for different song sets
2. Update `config.json` with different `input_directory` and `output_file` values
3. Run the script multiple times

### Integration with Other Tools

The generated MP3 can be used with:
- Digital Audio Workstations (DAW) like Ableton, Logic, Pro Tools
- Audio editors like Audacity
- Media players
- Streaming services (with proper licensing)

## License

This script is provided as-is for personal use. Ensure you have the legal right to use any music you process with this tool.

## Contributing

Feel free to submit issues or pull requests if you'd like to improve this tool!

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the documentation files (song_sources.md, ableton_import.md)
3. Ensure all dependencies are installed correctly

## Example Output

```
============================================================
Christmas Song MP3 Creator
============================================================

Configuration:
  Song duration: 5 seconds
  Silence duration: 2 seconds
  Input directory: ./songs
  Output file: moms_christmas_jukebox.mp3
  Fade in: 0.1 seconds
  Fade out: 0.1 seconds

Scanning for audio files in './songs'...
Found 10 audio file(s)

Processing songs...
  [1/10] Processing: jingle_bells.mp3
  [2/10] Processing: silent_night.mp3
  ...
  [10/10] Processing: deck_the_halls.mp3

Combining audio segments...

Exporting to 'moms_christmas_jukebox.mp3'...
Successfully created 'moms_christmas_jukebox.mp3'
  File size: 2.45 MB
  Duration: 70.00 seconds (1.17 minutes)

============================================================
Done!
============================================================
```

Enjoy your Christmas compilation! 🎄🎵
