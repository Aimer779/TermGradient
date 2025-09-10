import os
import sys
from pyfiglet import Figlet
from colorsys import hls_to_rgb

def get_terminal_size():
    """获取终端大小"""
    try:
        cols, rows = os.get_terminal_size()
        return cols, rows
    except OSError:
        return 80, 24  # 默认值

def generate_gradient_text(text, start_hue=0.6, end_hue=0.9, font='slant'):
    """生成渐变色文本"""
    # 创建FIGlet对象并渲染文本
    f = Figlet(font=font)
    ascii_art = f.renderText(text)
    lines = ascii_art.split('\n')
    
    # 获取终端宽度
    terminal_width, _ = get_terminal_size()
    
    # 计算每行需要的缩进量以实现居中
    max_line_length = max(len(line) for line in lines)
    indent = (terminal_width - max_line_length) // 2
    if indent < 0:
        indent = 0
    
    # 生成渐变色文本
    result = []
    for i, line in enumerate(lines):
        # 计算当前行的颜色进度
        progress = i / max(len(lines) - 1, 1)
        # 计算当前色调（在start_hue和end_hue之间插值）
        hue = start_hue + (end_hue - start_hue) * progress
        
        # 转换为RGB
        r, g, b = [int(c * 255) for c in hls_to_rgb(hue, 0.7, 1.0)]
        
        # 创建渐变色行
        colored_line = f"\033[38;2;{r};{g};{b}m{line}\033[0m"
        result.append(" " * indent + colored_line)
    
    return "\n".join(result)

def get_user_input():
    """获取用户输入的文本和样式选项"""
    text = input("请输入要显示的文本: ").strip()
    if not text:
        text = "DeepSeek"  # 默认文本
    
    print("\n可选字体样式:")
    fonts = ['slant', 'block', 'bubble', 'digital', 'ivrit', 'mini', 'script', 'shadow', 'standard', 'stop']
    for i, font in enumerate(fonts, 1):
        print(f"{i}. {font}")
    
    font_choice = input("请选择字体样式 (输入数字，默认为1): ").strip()
    try:
        font_index = int(font_choice) - 1
        if 0 <= font_index < len(fonts):
            selected_font = fonts[font_index]
        else:
            selected_font = 'slant'
    except ValueError:
        selected_font = 'slant'
    
    return text, selected_font

if __name__ == "__main__":
    # 检查pyfiglet是否安装
    try:
        import pyfiglet
    except ImportError:
        print("请先安装pyfiglet: pip install pyfiglet")
        sys.exit(1)
    
    # 获取用户输入
    text, font = get_user_input()
    
    # 生成并打印渐变文本
    gradient_text = generate_gradient_text(text, font=font)
    print("\n" + gradient_text)