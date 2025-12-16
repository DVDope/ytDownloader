

async function downloadSong(event) {
    try {
        event.preventDefault();

        console.log("Start download");

        let urlInput = document.getElementById("urlInput").value;
        let songName = document.getElementById("songName").value;
        let artistName = document.getElementById("artistName").value;
        let albumName = document.getElementById("albumName").value;

        const formData = {
            ytLink: urlInput,
            songName: songName,
            artistName: artistName,
            albumName: albumName
        }

        const response = await fetch('http://127.0.0.1:5000/downloadMP3', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        })

        if (!response.ok) {
            throw new Error('Server error: ' + response.status);
        }

        const contentDisposition = response.headers.get('Content-Disposition');
        let filename = 'deinSong.mp3';

        if (contentDisposition) {
            const match = contentDisposition.match(/filename="?(.+?)"?$/);
            if (match) {
                filename = match[1]
            }
        }

        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        a.remove();
        window.URL.revokeObjectURL(url)

        console.log("Download successful");

    } catch (error) {
        console.log("Download error:", error)
    }
}

document.getElementById("urlDownload").addEventListener('submit', downloadSong);
