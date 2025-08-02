from moviepy.video.io.VideoFileClip import VideoFileClip
import os

def trim_video(input_path, start_time, end_time, output_dir='downloads'):
    try:
        os.makedirs(output_dir, exist_ok=True)
        base_name = os.path.basename(input_path)
        name, ext = os.path.splitext(base_name)
        output_path = os.path.join(output_dir, f"{name}_trimmed{ext}")

        with VideoFileClip(input_path) as clip:
            if start_time >= end_time or end_time > clip.duration:
                return None, "Invalid trim range"

            trimmed = clip.subclip(start_time, end_time)
            trimmed.write_videofile(output_path, codec='libx264', audio_codec='aac')

        return output_path, None
    except Exception as e:
        return None, str(e)

