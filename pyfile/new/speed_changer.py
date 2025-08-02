from moviepy.editor import VideoFileClip
import os

def change_speed(input_path, speed=1.0, output_dir='downloads'):
    try:
        base_name = os.path.basename(input_path)
        name, ext = os.path.splitext(base_name)
        output_path = os.path.join(output_dir, f"{name}_speed{ext}")

        with VideoFileClip(input_path) as clip:
            sped_up = clip.fx(lambda c: c.speedx(speed))
            sped_up.write_videofile(output_path, codec='libx264', audio_codec='aac')

        return output_path, None
    except Exception as e:
        return None, str(e)
