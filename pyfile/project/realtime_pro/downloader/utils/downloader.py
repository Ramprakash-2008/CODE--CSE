import yt_dlp

def download_video(url, format_choice='best', output_path='downloads'):
    try:
        ydl_opts = {
            'format': format_choice,
            'outtmpl': f'{output_path}/%(title)s.%(ext)s',
            'quiet': True,
            'noplaylist': True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            return filename, info.get('title'), info.get('uploader')
    except Exception as e:
        return None, None, f"Error: {str(e)}"
