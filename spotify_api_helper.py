#!/usr/bin/env python3
"""
Spotify API Helper for Mom's Christmas Jukebox
Extracts track information from Spotify URLs using the Spotify Web API.
"""

import sys
import re
import json

try:
    import spotipy
    from spotipy.oauth2 import SpotifyClientCredentials
    SPOTIPY_AVAILABLE = True
except ImportError:
    SPOTIPY_AVAILABLE = False

def extract_track_ids(urls):
    """Extract track IDs from Spotify URLs."""
    track_ids = []
    for url in urls:
        url = url.strip()
        if not url:
            continue
        
        # Extract track ID from URL
        match = re.search(r'/track/([a-zA-Z0-9]+)', url)
        if match:
            track_ids.append(match.group(1))
    
    return track_ids

def get_tracks_with_api(track_ids, client_id, client_secret):
    """Get track information using Spotify API."""
    try:
        client_credentials_manager = SpotifyClientCredentials(
            client_id=client_id,
            client_secret=client_secret
        )
        sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)
        
        tracks = []
        # Spotify API allows up to 50 tracks per request
        for i in range(0, len(track_ids), 50):
            batch = track_ids[i:i+50]
            results = sp.tracks(batch)
            
            for track in results['tracks']:
                if track:
                    tracks.append({
                        'track': track['name'],
                        'artist': ', '.join([artist['name'] for artist in track['artists']])
                    })
        
        return tracks
    except Exception as e:
        print(f"Error accessing Spotify API: {e}")
        return None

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
    if not SPOTIPY_AVAILABLE:
        print("=" * 60)
        print("Spotify API Helper")
        print("=" * 60)
        print()
        print("ERROR: spotipy library is not installed.")
        print()
        print("To install:")
        print("  pip install spotipy")
        print()
        print("You also need Spotify API credentials:")
        print("  1. Go to https://developer.spotify.com/dashboard")
        print("  2. Create a new app (free)")
        print("  3. Get your Client ID and Client Secret")
        print()
        print("Then run:")
        print("  python3 spotify_api_helper.py <playlist_file.txt> <client_id> <client_secret>")
        print()
        sys.exit(1)
    
    if len(sys.argv) < 4:
        print("=" * 60)
        print("Spotify API Helper for Mom's Christmas Jukebox")
        print("=" * 60)
        print()
        print("Usage:")
        print("  python3 spotify_api_helper.py <playlist_file.txt> <client_id> <client_secret>")
        print()
        print("Arguments:")
        print("  playlist_file.txt  - File containing Spotify track URLs (one per line)")
        print("  client_id          - Your Spotify API Client ID")
        print("  client_secret      - Your Spotify API Client Secret")
        print()
        print("To get API credentials:")
        print("  1. Go to https://developer.spotify.com/dashboard")
        print("  2. Create a new app (it's free)")
        print("  3. Copy your Client ID and Client Secret")
        print()
        print("Install spotipy first:")
        print("  pip install spotipy")
        print()
        sys.exit(1)
    
    playlist_file = sys.argv[1]
    client_id = sys.argv[2]
    client_secret = sys.argv[3]
    
    try:
        # Read URLs from file
        with open(playlist_file, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip()]
        
        print("=" * 60)
        print("Extracting Track Information from Spotify")
        print("=" * 60)
        print()
        print(f"Found {len(urls)} Spotify track URLs")
        print()
        
        # Extract track IDs
        track_ids = extract_track_ids(urls)
        print(f"Extracted {len(track_ids)} track IDs")
        print()
        print("Fetching track information from Spotify API...")
        
        # Get track information
        tracks = get_tracks_with_api(track_ids, client_id, client_secret)
        
        if not tracks:
            print("Error: Could not retrieve track information.")
            sys.exit(1)
        
        print(f"Successfully retrieved {len(tracks)} tracks")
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
        print(f"Error: File '{playlist_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
