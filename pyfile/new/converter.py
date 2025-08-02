from moviepy.editor import VideoFileClip
import os

def convert_video(input_path, output_format="mp4", output_dir='downloads'):
    try:
        base_name = os.path.basename(input_path)
        name, _ = os.path.splitext(base_name)
        output_path = os.path.join(output_dir, f"{name}.{output_format}")

        with VideoFileClip(input_path) as clip:
            clip.write_videofile(output_path, codec='libx264', audio_codec='aac')

        return output_path, None
    except Exception as e:
        return None, str(e)
