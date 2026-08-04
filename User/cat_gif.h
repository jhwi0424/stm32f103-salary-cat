#ifndef __CAT_GIF_H
#define __CAT_GIF_H

#include <stdint.h>

#define CAT_GIF_WIDTH          240U
#define CAT_GIF_HEIGHT         240U
#define CAT_GIF_FRAME_COUNT    28U
#define CAT_GIF_FRAME_DELAY_MS 40U

extern const uint8_t g_cat_gif_data[];
extern const uint32_t g_cat_gif_frame_offsets[CAT_GIF_FRAME_COUNT + 1U];

#endif
