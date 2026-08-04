# 正点原子 TFTLCD 原始示例入口

这里保存了工程原先附带的三个入口文件，便于参考：

- `color_cycle.c`：循环切换背景色并显示 LCD 信息。
- `fast_fill.c`：直接写 GRAM 的填色示例。
- `scan_direction.c`：演示八种 LCD 扫描方向。

它们没有加入当前 Keil Target。若要单独测试其中一个，请先从 Target 中移除 `User/main.c`，再添加对应源文件，避免出现多个 `main()`。
