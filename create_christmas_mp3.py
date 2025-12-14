#!/usr/bin/env python3
"""
Mom's Christmas Jukebox
Creates an MP3 file with Christmas songs (5 seconds each) separated by silence (2 seconds).
"""

import json
import os
import sys
import shutil
import random
from pathlib import Path
from typing import List, Optional
from pydub import AudioSegment
from pydub.exceptions import CouldntDecodeError


def load_config(config_path: str = "config.json") -> dict:
    """Load configuration from JSON file."""
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        print(f"Error: Config file '{config_path}' not found.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in config file: {e}")
        sys.exit(1)


def check_ffmpeg():
    """Check if ffmpeg is available."""
    if shutil.which("ffmpeg") is None:
        print("Error: ffmpeg is not installed or not in PATH.")
        print("Please install ffmpeg:")
        print("  macOS: brew install ffmpeg")
        print("  Linux: sudo apt-get install ffmpeg")
        print("  Windows: Download from https://ffmpeg.org/download.html")
        sys.exit(1)


def extract_snippet(audio_file: str, duration: float, fade_in: float = 0.0, fade_out: float = 0.0) -> AudioSegment:
    """
    Extract the first N seconds from an audio file.
    
    Args:
        audio_file: Path to the audio file
        duration: Duration in seconds to extract
        fade_in: Fade in duration in seconds
        fade_out: Fade out duration in seconds
    
    Returns:
        AudioSegment containing the snippet
    """
    try:
        audio = AudioSegment.from_file(audio_file)
        
        # Convert duration to milliseconds
        duration_ms = int(duration * 1000)
        fade_in_ms = int(fade_in * 1000)
        fade_out_ms = int(fade_out * 1000)
        
        # Extract snippet
        snippet = audio[:duration_ms]
        
        # Apply fades if specified
        if fade_in_ms > 0:
            snippet = snippet.fade_in(fade_in_ms)
        if fade_out_ms > 0:
            snippet = snippet.fade_out(fade_out_ms)
        
        return snippet
    except CouldntDecodeError:
        print(f"Error: Could not decode audio file '{audio_file}'. It may be corrupted or in an unsupported format.")
        raise
    except Exception as e:
        print(f"Error processing '{audio_file}': {e}")
        raise


def create_silence(duration: float, sample_rate: int = 44100) -> AudioSegment:
    """
    Create a silence segment of specified duration.
    
    Args:
        duration: Duration in seconds
        sample_rate: Sample rate in Hz
    
    Returns:
        AudioSegment containing silence
    """
    duration_ms = int(duration * 1000)
    return AudioSegment.silent(duration=duration_ms, frame_rate=sample_rate)


def combine_audio(segments: List[AudioSegment]) -> AudioSegment:
    """
    Concatenate multiple audio segments.
    
    Args:
        segments: List of AudioSegment objects
    
    Returns:
        Combined AudioSegment
    """
    if not segments:
        raise ValueError("No audio segments to combine")
    
    combined = segments[0]
    for segment in segments[1:]:
        combined += segment
    
    return combined


def normalize_audio(audio: AudioSegment) -> AudioSegment:
    """
    Normalize audio to prevent clipping and ensure consistent volume.
    
    Args:
        audio: AudioSegment to normalize
    
    Returns:
        Normalized AudioSegment
    """
    # Normalize to -20dBFS (safe headroom)
    target_dBFS = -20.0
    change_in_dBFS = target_dBFS - audio.dBFS
    return audio.apply_gain(change_in_dBFS)


def get_audio_files(directory: str) -> List[str]:
    """
    Get all audio files from a directory.
    
    Args:
        directory: Path to directory
    
    Returns:
        List of audio file paths
    """
    audio_extensions = ['.mp3', '.wav', '.flac', '.m4a', '.aac', '.ogg']
    audio_files = []
    
    dir_path = Path(directory)
    if not dir_path.exists():
        print(f"Error: Directory '{directory}' does not exist.")
        sys.exit(1)
    
    if not dir_path.is_dir():
        print(f"Error: '{directory}' is not a directory.")
        sys.exit(1)
    
    for file_path in dir_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in audio_extensions:
            audio_files.append(str(file_path))
    
    if not audio_files:
        print(f"Error: No audio files found in '{directory}'.")
        print(f"Supported formats: {', '.join(audio_extensions)}")
        sys.exit(1)
    
    # Randomize the order of files
    random.shuffle(audio_files)
    return audio_files


def check_disk_space(output_file: str, estimated_size_mb: float):
    """
    Check if there's enough disk space for the output file.
    
    Args:
        output_file: Path to output file
        estimated_size_mb: Estimated file size in MB
    """
    output_path = Path(output_file)
    if output_path.exists():
        # Check if we can overwrite (file exists)
        if not os.access(output_path, os.W_OK):
            print(f"Error: Cannot write to '{output_file}'. Permission denied.")
            sys.exit(1)
    
    # Check parent directory
    parent_dir = output_path.parent
    if not os.access(parent_dir, os.W_OK):
        print(f"Error: Cannot write to directory '{parent_dir}'. Permission denied.")
        sys.exit(1)


def export_mp3(audio: AudioSegment, filename: str, bitrate: str = "192k"):
    """
    Export audio segment to MP3 file.
    
    Args:
        audio: AudioSegment to export
        filename: Output filename
        bitrate: MP3 bitrate (e.g., "192k", "320k")
    """
    try:
        print(f"Exporting to '{filename}'...")
        audio.export(filename, format="mp3", bitrate=bitrate)
        
        # Check if file was created before getting size
        if os.path.exists(filename):
            print(f"Successfully created '{filename}'")
            file_size = os.path.getsize(filename) / (1024 * 1024)  # Size in MB
            duration = len(audio) / 1000.0  # Duration in seconds
            print(f"  File size: {file_size:.2f} MB")
            print(f"  Duration: {duration:.2f} seconds ({duration/60:.2f} minutes)")
        else:
            print(f"Warning: File '{filename}' may not have been created successfully.")
    except Exception as e:
        print(f"Error exporting MP3: {e}")
        raise


def main():
    """Main function to create Christmas song compilation."""
    print("=" * 60)
    print("Mom's Christmas Jukebox")
    print("=" * 60)
    print()
    
    # Check for ffmpeg
    check_ffmpeg()
    
    # Load configuration
    config = load_config()
    
    song_duration = config.get("song_duration", 5)
    silence_duration = config.get("silence_duration", 2)
    input_directory = config.get("input_directory", "./songs")
    output_file = config.get("output_file", "christmas_compilation.mp3")
    fade_in = config.get("fade_in", 0.1)
    fade_out = config.get("fade_out", 0.1)
    sample_rate = config.get("sample_rate", 44100)
    bitrate = config.get("bitrate", "192k")
    
    print(f"Configuration:")
    print(f"  Song duration: {song_duration} seconds")
    print(f"  Silence duration: {silence_duration} seconds")
    print(f"  Input directory: {input_directory}")
    print(f"  Output file: {output_file}")
    print(f"  Fade in: {fade_in} seconds")
    print(f"  Fade out: {fade_out} seconds")
    print()
    
    # Get audio files
    print(f"Scanning for audio files in '{input_directory}'...")
    audio_files = get_audio_files(input_directory)
    print(f"Found {len(audio_files)} audio file(s)")
    print()
    
    # Estimate output size (rough estimate: ~1MB per minute at 192kbps)
    estimated_duration = len(audio_files) * (song_duration + silence_duration)
    estimated_size_mb = (estimated_duration / 60) * 1.0
    check_disk_space(output_file, estimated_size_mb)
    
    # Process each song
    print("Processing songs...")
    segments = []
    
    for i, audio_file in enumerate(audio_files, 1):
        filename = os.path.basename(audio_file)
        print(f"  [{i}/{len(audio_files)}] Processing: {filename}")
        
        try:
            # Extract snippet
            snippet = extract_snippet(audio_file, song_duration, fade_in, fade_out)
            
            # Normalize audio
            snippet = normalize_audio(snippet)
            
            segments.append(snippet)
            
            # Add silence after each song (except after the last one)
            if i < len(audio_files):
                silence = create_silence(silence_duration, sample_rate)
                segments.append(silence)
        except Exception as e:
            print(f"    Error: {e}")
            print(f"    Skipping '{filename}'...")
            continue
    
    if not segments:
        print("Error: No valid audio segments were created.")
        sys.exit(1)
    
    print()
    print("Combining audio segments...")
    
    # Combine all segments
    try:
        final_audio = combine_audio(segments)
    except Exception as e:
        print(f"Error combining audio: {e}")
        sys.exit(1)
    
    # Export to MP3
    print()
    export_mp3(final_audio, output_file, bitrate)
    
    print()
    print("=" * 60)
    print("Done!")
    print("=" * 60)


if __name__ == "__main__":
    main()
