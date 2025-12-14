#!/usr/bin/env python3
"""
Spotify Playlist Helper for Mom's Christmas Jukebox
Extracts track information from a Spotify playlist URL to help you find the songs.
"""

import sys
import re
import json
from urllib.parse import urlparse, parse_qs

def extract_playlist_id(spotify_url):
    """
    Extract playlist ID from various Spotify URL formats.
    
    Supports:
    - https://open.spotify.com/playlist/PLAYLIST_ID
    - spotify:playlist:PLAYLIST_ID
    - https://open.spotify.com/playlist/PLAYLIST_ID?si=...
    """
    # Handle spotify: URI
    if spotify_url.startswith('spotify:playlist:'):
        return spotify_url.split(':')[-1]
    
    # Handle web URLs
    if 'open.spotify.com' in spotify_url:
        # Extract from URL path
        match = re.search(r'/playlist/([a-zA-Z0-9]+)', spotify_url)
        if match:
            return match.group(1)
    
    return None

def print_instructions():
    """Print instructions for using the helper."""
    print("=" * 60)
    print("Spotify Playlist Helper for Mom's Christmas Jukebox")
    print("=" * 60)
    print()
    print("This helper extracts track information from Spotify playlists.")
    print("Since Spotify doesn't allow direct downloads, this script will:")
    print("  1. Extract track names and artists from your playlist")
    print("  2. Create a list you can use to find songs from legal sources")
    print()
    print("To use this script, you have two options:")
    print()
    print("OPTION 1: Manual Export (Easiest)")
    print("  1. Open your Spotify playlist in a web browser")
    print("  2. Select all tracks (Cmd/Ctrl + A)")
    print("  3. Copy the track information")
    print("  4. Paste it into a text file")
    print("  5. This script can parse that file")
    print()
    print("OPTION 2: Use Spotify Web API (Requires API access)")
    print("  - Requires Spotify Developer account and API credentials")
    print("  - More complex setup required")
    print()
    print("RECOMMENDED: Use the manual export method, then run:")
    print("  python3 spotify_playlist_helper.py <your_playlist_text_file.txt>")
    print()
    print("=" * 60)

def parse_spotify_export(text_content):
    """
    Parse a Spotify playlist export (copied text from Spotify web player).
    
    Expected format (from Spotify web player):
    Track Name - Artist Name
    Track Name - Artist Name
    ...
    """
    tracks = []
    lines = text_content.strip().split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Try to parse "Track - Artist" format
        if ' - ' in line:
            parts = line.split(' - ', 1)
            if len(parts) == 2:
                track_name = parts[0].strip()
                artist_name = parts[1].strip()
                tracks.append({
                    'track': track_name,
                    'artist': artist_name
                })
        else:
            # If no separator, treat whole line as track name
            tracks.append({
                'track': line,
                'artist': 'Unknown'
            })
    
    return tracks

def create_song_list(tracks, output_file='spotify_song_list.txt'):
    """Create a formatted list of songs for reference."""
    with open(output_file, 'w') as f:
        f.write("Spotify Playlist Song List\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Total tracks: {len(tracks)}\n\n")
        f.write("Use this list to find songs from legal sources:\n")
        f.write("- Your personal music library\n")
        f.write("- Free music archives (see song_sources.md)\n")
        f.write("- Purchase from iTunes, Amazon Music, etc.\n\n")
        f.write("=" * 60 + "\n\n")
        
        for i, track in enumerate(tracks, 1):
            f.write(f"{i}. {track['track']} - {track['artist']}\n")
    
    print(f"Created song list: {output_file}")
    print(f"Total tracks: {len(tracks)}")

def main():
    """Main function."""
    if len(sys.argv) < 2:
        print_instructions()
        print()
        print("Usage:")
        print("  python3 spotify_playlist_helper.py <spotify_export.txt>")
        print()
        print("Or provide a Spotify playlist URL (requires API setup):")
        print("  python3 spotify_playlist_helper.py <spotify_url>")
        sys.exit(1)
    
    input_arg = sys.argv[1]
    
    # Check if it's a file
    try:
        with open(input_arg, 'r', encoding='utf-8') as f:
            content = f.read()
        
        print("Parsing Spotify playlist export...")
        tracks = parse_spotify_export(content)
        
        if not tracks:
            print("Error: No tracks found in the file.")
            print("Make sure the file contains track information in the format:")
            print("  Track Name - Artist Name")
            sys.exit(1)
        
        print(f"Found {len(tracks)} tracks")
        print()
        
        # Create song list
        create_song_list(tracks)
        
        print()
        print("Next steps:")
        print("1. Review the song list in 'spotify_song_list.txt'")
        print("2. Find these songs from legal sources (see song_sources.md)")
        print("3. Download or copy the MP3 files to the 'songs/' directory")
        print("4. Run: python3 create_christmas_mp3.py")
        
    except FileNotFoundError:
        # Might be a URL - check if it's a Spotify URL
        if 'spotify.com' in input_arg or input_arg.startswith('spotify:'):
            playlist_id = extract_playlist_id(input_arg)
            if playlist_id:
                print("=" * 60)
                print("Spotify Playlist URL Detected")
                print("=" * 60)
                print()
                print(f"Playlist ID: {playlist_id}")
                print()
                print("To extract tracks from a Spotify playlist URL, you need:")
                print("1. A Spotify Developer account (free)")
                print("2. Create an app at https://developer.spotify.com/dashboard")
                print("3. Get Client ID and Client Secret")
                print("4. Install spotipy: pip install spotipy")
                print()
                print("Alternatively, use the manual method:")
                print("1. Open the playlist in Spotify web player")
                print("2. Select all tracks (Cmd/Ctrl + A)")
                print("3. Copy and paste into a text file")
                print("4. Run: python3 spotify_playlist_helper.py <text_file.txt>")
                print()
                sys.exit(0)
            else:
                print("Error: Could not extract playlist ID from URL.")
                print("Please provide a valid Spotify playlist URL or a text file.")
                sys.exit(1)
        else:
            print(f"Error: File '{input_arg}' not found.")
            print("Please provide a valid file path or Spotify playlist URL.")
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
