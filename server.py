import os

from flask import Flask, render_template, request, redirect, url_for, session, jsonify, send_file, Response, after_this_request

from src.download_mp3 import download_mp3_from_youtube


app = Flask(__name__, static_folder='static')


@app.route('/')
def index():
    """
    Standard route ('/') when entering the website. Will return the template index.html.

    :returns: html file of index
    """

    return render_template('index.html')


@app.route('/downloadMP3', methods=['POST'])
def downloadMP3():
    link = request.get_json()["ytLink"]
    song_name = request.get_json()["songName"]
    artist_name = request.get_json()["artistName"]
    album_name = request.get_json()["albumName"]

    download_mp3_from_youtube(
        link,
        song_name,
        artist_name,
        album_name
    )

    file_path = f"output/{song_name} - {artist_name}.mp3"

    return send_file(
        file_path,
        mimetype='audio/mpeg',
        as_attachment=True
    )


if __name__ == '__main__':
    app.run(
        debug=True,
        use_reloader=True,
    )
