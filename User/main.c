#include "./SYSTEM/sys/sys.h"
#include "./SYSTEM/usart/usart.h"
#include "./SYSTEM/delay/delay.h"
#include "./BSP/LED/led.h"
#include "./BSP/LCD/lcd.h"
#include "cat_gif.h"

/**
 * @brief Display one RLE-compressed frame of the bundled salary-cat GIF.
 */
static void cat_gif_show_frame(uint8_t frame)
{
    const uint8_t *data;
    const uint8_t *end;
    uint16_t x;
    uint16_t y;
    uint16_t color;
    uint8_t count;

    x = (lcddev.width - CAT_GIF_WIDTH) / 2U;
    y = (lcddev.height - CAT_GIF_HEIGHT) / 2U;
    data = &g_cat_gif_data[g_cat_gif_frame_offsets[frame]];
    end = &g_cat_gif_data[g_cat_gif_frame_offsets[frame + 1U]];

    lcd_set_window(x, y, CAT_GIF_WIDTH, CAT_GIF_HEIGHT);
    lcd_write_ram_prepare();

    while (data < end)
    {
        count = *data++;
        color = *data++;
        color |= (uint16_t)(*data++) << 8;

        while (count != 0U)
        {
            LCD->LCD_RAM = color;
            count--;
        }
    }
}

int main(void)
{
    uint8_t frame = 0;

    sys_stm32_clock_init(9);    /* 72 MHz */
    delay_init(72);
    usart_init(72, 115200);
    led_init();
    lcd_init();
    lcd_clear(BLACK);

    while (1)
    {
        cat_gif_show_frame(frame);
        delay_ms(CAT_GIF_FRAME_DELAY_MS);

        frame++;
        if (frame >= CAT_GIF_FRAME_COUNT)
        {
            frame = 0;
            LED0_TOGGLE();
        }
    }
}
