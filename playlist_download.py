import yt_dlp
import os

playlist_link = input("Entrer le lien de la playlist: ")

output_dir = input("Dossier de téléchargement (laisser vide pour './playlist'): ").strip()
if not output_dir:
    output_dir = "./playlist"

os.makedirs(output_dir, exist_ok=True)

ydl_opts = {
    "format": "bestvideo+bestaudio/best",          # Meilleure qualité
    "outtmpl": f"{output_dir}/%(playlist_index)s - %(title)s.%(ext)s",  # Numérotation automatique
    "merge_output_format": "mp4",                  # Format de sortie
    "ignoreerrors": True,                           # Ignorer les vidéos indisponibles
    "yes_playlist": True,                          # Forcer le téléchargement de la playlist entière
    "progress_hooks": [lambda d: print(f"[{d['status']}] {d.get('filename', '')}") if d["status"] in ("downloading", "finished") else None],
}

print(f"\n📥 Téléchargement de la playlist dans : {output_dir}\n")

with yt_dlp.YoutubeDL(ydl_opts) as yt:
    info = yt.extract_info(playlist_link, download=True)
    playlist_title = info.get("title", "Playlist inconnue")
    total = len(info.get("entries", []))
    print(f"\n✅ Playlist '{playlist_title}' téléchargée — {total} vidéo(s).")