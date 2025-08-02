from moviepy.editor import VideoFileClip
import os


def remove_watermark(input_path, crop_x=50, crop_y=50, output_dir='downloads'):
    try:
        base_name = os.path.basename(input_path)
        name, ext = os.path.splitext(base_name)
        output_path = os.path.join(output_dir, f"{name}_no_watermark{ext}")

        with VideoFileClip(input_path) as clip:
            width, height = clip.size
            cropped = clip.crop(
                x1=crop_x,
                y1=crop_y,
                x2=width - crop_x,
                y2=height - crop_y
            )
            cropped.write_videofile(output_path, codec='libx264', audio_codec='aac')

        return output_path, None
    except Exception as e:
        return None, str(e)
