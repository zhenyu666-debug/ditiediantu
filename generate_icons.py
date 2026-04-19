"""
生成 PWA 图标
需要安装 Pillow: pip install Pillow
"""
import os
from PIL import Image, ImageDraw, ImageFont

# 图标尺寸
SIZES = [72, 96, 128, 144, 152, 192, 384, 512]

def create_icon(size, output_path):
    # 创建带alpha通道的图像
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 绘制圆角矩形背景
    radius = int(size * 0.2)
    draw.rounded_rectangle(
        [(0, 0), (size, size)],
        radius=radius,
        fill=(10, 14, 39, 255)  # #0a0e27
    )
    
    # 绘制地铁图标 (圆形 + M)
    center = size // 2
    
    # 外圈
    circle_radius = int(size * 0.35)
    draw.ellipse(
        [(center - circle_radius, center - circle_radius),
         (center + circle_radius, center + circle_radius)],
        outline=(0, 212, 255, 255),  # #00d4ff
        width=max(2, size // 40)
    )
    
    # M 字母
    try:
        font_size = int(size * 0.4)
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    text = "M"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    draw.text(
        (center - text_width // 2, center - text_height // 2 - int(size * 0.05)),
        text,
        fill=(0, 212, 255, 255),  # #00d4ff
        font=font
    )
    
    # 保存
    img.save(output_path, 'PNG')
    print(f"[OK] Generated: {output_path}")

def main():
    # 创建 icons 目录
    icons_dir = os.path.join(os.path.dirname(__file__), 'icons')
    os.makedirs(icons_dir, exist_ok=True)
    
    # 生成各尺寸图标
    for size in SIZES:
        output_path = os.path.join(icons_dir, f'icon-{size}.png')
        create_icon(size, output_path)
    
    print(f"\n[DONE] All icons generated in {icons_dir}")

if __name__ == '__main__':
    main()
