import os

import yt_dlp

from mutagen.easyid3 import EasyID3


def delete_all_files_in_output_folder():
    for file_name in os.listdir(f"output/"):
        try:
            os.remove(f"output/{file_name}")
        except PermissionError:
            print("Permission denied for file:", file_name)


def add_mp3_metadata(song_name: str, artist_name: str, album_name: str):
    audio = EasyID3("output/currentSong.mp3")

    audio["title"] = song_name
    audio["artist"] = artist_name
    audio["album"] = album_name

    audio.save()


def rename_mp3_file(song_name: str, artist_name: str):
    os.rename('output/currentSong.mp3', f'output/{song_name} - {artist_name}.mp3')


def validate_output_path():
    if not os.path.exists("output"):
        os.makedirs("output")


def download_using_yt_dlp(youtube_link: str, song_name: str, artist_name: str, album_name: str) -> None:
    download_options = {
        "format": "bestaudio/best",
        "noplaylist": True,
        "postprocessors": [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320'
        }],
        "outtmpl": "output/currentSong"
    }

    with yt_dlp.YoutubeDL(download_options) as ydl:
        ydl.download([youtube_link])

    add_mp3_metadata(song_name, artist_name, album_name)

    rename_mp3_file(song_name, artist_name)


def download_mp3_from_youtube(youtube_link: str, song_name: str, artist_name: str, album_name: str) -> None:
    delete_all_files_in_output_folder()
    validate_output_path()
    download_using_yt_dlp(youtube_link, song_name, artist_name, album_name)
