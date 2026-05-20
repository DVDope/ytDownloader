import os
from mutagen.easyid3 import EasyID3

import yt_dlp


class DownloadMp3:
    def __init__(self):
        self.main_output_folder = "output"
        self.base_song_name = "currentSong"

    def _validate_output_path(self):
        if not os.path.exists(self.main_output_folder):
            os.makedirs(self.main_output_folder)

    def _delete_all_files_in_output_folder(self):
        for file_name in os.listdir(f"{self.main_output_folder}/"):
            try:
                os.remove(f"{self.main_output_folder}/{file_name}")
            except PermissionError:
                print("Permission denied for file:", file_name)

    def __add_mp3_metadata(self, song_name: str, artist_name: str, album_name: str) -> None:
        audio = EasyID3(f"{self.main_output_folder}/{self.base_song_name}.mp3")

        audio["title"] = song_name
        audio["artist"] = artist_name
        audio["album"] = album_name

        audio.save()

    def __rename_mp3_file(self, song_name: str, artist_name: str) -> None:
        os.rename(f"{self.main_output_folder}/{self.base_song_name}.mp3", f"{self.main_output_folder}/{song_name} - {artist_name}.mp3")

    def _download(
            self,
            youtube_link: str,
            song_name: str,
            artist_name: str,
            album_name: str
    ) -> None:

        download_options = {
            "format": "bestaudio/best",
            "noplaylist": True,
            "postprocessors": [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320'
            }],
            "outtmpl": f"{self.main_output_folder}/{self.base_song_name}",
        }

        with yt_dlp.YoutubeDL(download_options) as ydl:
            ydl.download([youtube_link])

        self.__add_mp3_metadata(song_name, artist_name, album_name)

        self.__rename_mp3_file(song_name, artist_name)

    def run(self, youtube_link: str, song_name: str, artist_name: str, album_name: str) -> None:
        self._validate_output_path()
        self._delete_all_files_in_output_folder()
        self._download(youtube_link, song_name, artist_name, album_name)
