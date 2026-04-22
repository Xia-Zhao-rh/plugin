#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成微信公众号封面图片"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_cover_image(title, output_path, width=900, height=500):
    """
    创建封面图片

    Args:
        title: 标题文字
        output_path: 输出路径
        width: 图片宽度
        height: 图片高度
    """
    # 创建图片，使用渐变蓝色背景
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)

    # 绘制渐变背景（从深蓝到浅蓝）
    for i in range(height):
        r = int(41 + (135 - 41) * i / height)
        g = int(128 + (206 - 128) * i / height)
        b = int(185 + (235 - 185) * i / height)
        draw.rectangle([(0, i), (width, i + 1)], fill=(r, g, b))

    # 尝试使用系统字体
    try:
        # macOS 系统中文字体
        font_paths = [
            '/System/Library/Fonts/PingFang.ttc',  # PingFang SC
            '/System/Library/Fonts/STHeiti Medium.ttc',  # 黑体
            '/Library/Fonts/Arial Unicode.ttf',  # Arial Unicode
        ]

        font = None
        for font_path in font_paths:
            if os.path.exists(font_path):
                try:
                    font = ImageFont.truetype(font_path, 60)
                    break
                except:
                    continue

        if font is None:
            # 如果找不到字体，使用默认字体
            font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()

    # 绘制标题文字
    text = title

    # 获取文字边界框
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # 计算文字居中位置
    x = (width - text_width) // 2
    y = (height - text_height) // 2

    # 绘制白色描边效果
    for offset_x in [-2, -1, 0, 1, 2]:
        for offset_y in [-2, -1, 0, 1, 2]:
            if offset_x != 0 or offset_y != 0:
                draw.text((x + offset_x, y + offset_y), text, font=font, fill='white')

    # 绘制主文字（深蓝色）
    draw.text((x, y), text, font=font, fill='#1a365d')

    # 在底部添加装饰线
    draw.rectangle([(50, height - 80), (width - 50, height - 75)], fill='white')

    # 保存图片
    img.save(output_path, 'JPEG', quality=95)
    print(f"封面图片已生成: {output_path}")
    print(f"尺寸: {width}x{height}")
    print(f"大小: {os.path.getsize(output_path) / 1024:.1f} KB")

if __name__ == "__main__":
    create_cover_image("欢迎来到我的公众号", "cover.jpg")
