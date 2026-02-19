import yt_dlp

link = input("entrer le lien: ")

with yt_dlp.YoutubeDL() as yt:
    yt.download([link])
