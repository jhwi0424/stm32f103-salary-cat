"""Convert the bundled GIF to RGB565 RLE data for the STM32 firmware."""

from pathlib import Path

from PIL import Image, ImageSequence


ROOT = Path(__file__).resolve().parents[1]
GIF_PATH = next(ROOT.glob("*.gif"))
OUT_C = ROOT / "User" / "cat_gif.c"
OUT_H = ROOT / "User" / "cat_gif.h"


def rgb565(pixel):
    red, green, blue = pixel
    return ((red >> 3) << 11) | ((green >> 2) << 5) | (blue >> 3)


def encode_frame(frame):
    pixels = [rgb565(pixel) for pixel in frame.convert("RGB").getdata()]
    encoded = bytearray()
    color = pixels[0]
    count = 0

    for pixel in pixels:
        if pixel == color and count < 255:
            count += 1
        else:
            encoded.extend((count, color & 0xFF, color >> 8))
            color = pixel
            count = 1

    encoded.extend((count, color & 0xFF, color >> 8))
    return encoded


def write_header(width, height, frame_count, duration):
    content = (
        "#ifndef __CAT_GIF_H\n"
        "#define __CAT_GIF_H\n\n"
        "#include <stdint.h>\n\n"
        f"#define CAT_GIF_WIDTH          {width}U\n"
        f"#define CAT_GIF_HEIGHT         {height}U\n"
        f"#define CAT_GIF_FRAME_COUNT    {frame_count}U\n"
        f"#define CAT_GIF_FRAME_DELAY_MS {duration}U\n\n"
        "extern const uint8_t g_cat_gif_data[];\n"
        "extern const uint32_t g_cat_gif_frame_offsets[CAT_GIF_FRAME_COUNT + 1U];\n\n"
        "#endif\n"
    )
    OUT_H.write_text(content, encoding="ascii", newline="\n")


def write_source(data, offsets):
    with OUT_C.open("w", encoding="ascii", newline="\n") as output:
        output.write('#include "cat_gif.h"\n\n')
        output.write("/* Each RLE item is: count, RGB565 low byte, RGB565 high byte. */\n")
        output.write("const uint8_t g_cat_gif_data[] =\n{\n")
        for start in range(0, len(data), 18):
            chunk = data[start : start + 18]
            output.write("    " + ", ".join(f"0x{value:02X}" for value in chunk) + ",\n")
        output.write("};\n\n")
        output.write("const uint32_t g_cat_gif_frame_offsets[CAT_GIF_FRAME_COUNT + 1U] =\n{\n    ")
        output.write(", ".join(f"{offset}U" for offset in offsets))
        output.write("\n};\n")


def main():
    image = Image.open(GIF_PATH)
    duration = image.info.get("duration", 40)
    data = bytearray()
    offsets = [0]

    # Encode each iterator frame immediately. Pillow reuses the same image
    # object while seeking, so retaining iterator items would duplicate the
    # final frame instead of preserving the animation.
    for frame in ImageSequence.Iterator(image):
        data.extend(encode_frame(frame))
        offsets.append(len(data))

    frame_count = len(offsets) - 1
    write_header(image.width, image.height, frame_count, duration)
    write_source(data, offsets)
    print(f"Generated {frame_count} frames, {len(data)} bytes of RLE data")


if __name__ == "__main__":
    main()
