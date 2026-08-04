# STM32F103 月薪猫动画

在正点原子战舰 STM32F103 开发板的 TFTLCD MCU 屏上循环播放“月薪猫”GIF 动画。

程序把 GIF 的每一帧转换成 RGB565，并使用简单的 RLE 压缩存入单片机 Flash。运行时逐段解压，直接写入 LCD GRAM，不需要文件系统、SD 卡或动态内存。

## 硬件与工程环境

- 开发板：正点原子战舰 F103（STM32F103ZE）
- 显示屏：正点原子 TFTLCD MCU 屏，16 位 8080 并口
- 工程：Keil MDK-ARM
- 主频：72 MHz
- 串口：USART1，115200 baud
- 动画尺寸：240 × 240
- 动画帧数：28 帧
- 帧间隔：40 ms

## 快速开始

1. 用 Keil 打开 `Projects/MDK-ARM/atk_f103.uvprojx`。
2. 编译 `TFTLCD` Target。
3. 将程序下载到开发板。
4. 将 MCU 接口 TFTLCD 插入开发板的 TFTLCD 排座，然后复位。

程序入口是 `User/main.c`。动画数据位于 `User/cat_gif.c`，已经提交到仓库，因此正常编译不依赖 Python。

## 更换动画

安装 Python 依赖：

```powershell
python -m pip install -r requirements.txt
```

把仓库根目录中的 GIF 替换为新的 GIF，然后运行：

```powershell
python tools/generate_cat_gif.py
```

脚本会重新生成：

- `User/cat_gif.c`
- `User/cat_gif.h`

当前生成器会读取仓库根目录匹配到的第一个 `*.gif`。建议根目录只保留一个待转换 GIF。动画需要适配实际 LCD 尺寸；尺寸大于屏幕时，当前居中坐标计算会溢出。

## 目录结构

```text
Drivers/                       CMSIS、系统与 LCD 驱动
Middlewares/                   正点原子示例工程中间件目录
Projects/MDK-ARM/              Keil 工程文件
User/main.c                    月薪猫程序入口
User/cat_gif.c                 生成的 RGB565 RLE 动画数据
User/cat_gif.h                 动画尺寸、帧数和播放间隔
tools/generate_cat_gif.py      GIF 转换脚本
examples/alientek_tftlcd/      原始 TFTLCD 示例入口，未加入当前 Target
```

`Output/` 和 Keil 的个人界面配置不会提交。每次编译会重新生成这些文件。

## 第三方内容与授权

本项目包含正点原子示例工程中的驱动及示例代码，其原始版权声明保留在对应源文件中。本仓库没有用一个新的开源许可证覆盖这些第三方代码。

仓库中的 GIF 文件名表明素材来源于爱给网。公开分发或商用前，请自行确认该素材的下载许可和再分发权限；如果无法确认，建议删除该 GIF、改用自己拥有版权的素材，并重新生成 `cat_gif.c`。
