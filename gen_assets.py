from PIL import Image, ImageDraw, ImageFont
import math

ACCENT1 = (108, 99, 255)   # #6c63ff
ACCENT2 = (167, 139, 250)  # #a78bfa
BG = (10, 12, 18)          # #0a0c12

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def diagonal_gradient(size, c1, c2):
    img = Image.new('RGB', (size, size))
    px = img.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * size)
            px[x, y] = lerp(c1, c2, t)
    return img

def rounded_mask(size, radius):
    mask = Image.new('L', (size, size), 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    return mask

def draw_check(draw, cx, cy, scale, color, width):
    # checkmark polyline points relative to scale
    pts = [(-0.32, 0.02), (-0.10, 0.26), (0.34, -0.24)]
    pts = [(cx + p[0] * scale, cy + p[1] * scale) for p in pts]
    draw.line(pts, fill=color, width=width, joint='curve')
    r = width / 2
    for p in pts:
        draw.ellipse([p[0]-r, p[1]-r, p[0]+r, p[1]+r], fill=color)

def make_icon(size, radius_ratio, out_path, padding_ratio=0.0):
    grad = diagonal_gradient(size, ACCENT1, ACCENT2)
    mask = rounded_mask(size, int(size * radius_ratio))
    icon = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    icon.paste(grad, (0, 0), mask)
    draw = ImageDraw.Draw(icon)
    draw_check(draw, size/2, size/2, size * (0.5 - padding_ratio), (255,255,255,255), max(int(size*0.075),4))
    icon.save(out_path)

def make_foreground(size, out_path):
    # transparent bg, icon centered smaller (for adaptive icon foreground safe zone ~66%)
    img = Image.new('RGBA', (size, size), (0,0,0,0))
    inner = int(size * 0.62)
    grad = diagonal_gradient(inner, ACCENT1, ACCENT2)
    mask = rounded_mask(inner, int(inner * 0.28))
    layer = Image.new('RGBA', (inner, inner), (0,0,0,0))
    layer.paste(grad, (0,0), mask)
    d = ImageDraw.Draw(layer)
    draw_check(d, inner/2, inner/2, inner*0.42, (255,255,255,255), max(int(inner*0.09),4))
    off = (size - inner)//2
    img.paste(layer, (off, off), layer)
    img.save(out_path)

def make_background(size, out_path):
    img = Image.new('RGB', (size, size), BG)
    img.save(out_path)

def make_splash(size, out_path):
    img = Image.new('RGB', (size, size), BG)
    draw = ImageDraw.Draw(img)
    # soft glow circle behind icon
    glow_r = int(size*0.34)
    cx, cy = size//2, size//2
    glow = Image.new('RGBA', (size, size), (0,0,0,0))
    gd = ImageDraw.Draw(glow)
    for i in range(glow_r, 0, -2):
        alpha = int(40 * (1 - i/glow_r))
        gd.ellipse([cx-i, cy-i, cx+i, cy+i], fill=(108,99,255,alpha))
    img = Image.alpha_composite(img.convert('RGBA'), glow).convert('RGB')
    draw = ImageDraw.Draw(img)
    # icon square
    isize = int(size*0.16)
    icon_layer = Image.new('RGBA', (isize, isize), (0,0,0,0))
    grad = diagonal_gradient(isize, ACCENT1, ACCENT2)
    mask = rounded_mask(isize, int(isize*0.30))
    icon_layer.paste(grad, (0,0), mask)
    idraw = ImageDraw.Draw(icon_layer)
    draw_check(idraw, isize/2, isize/2, isize*0.42, (255,255,255,255), max(int(isize*0.09),4))
    img.paste(icon_layer, (cx - isize//2, cy - isize//2), icon_layer)
    img.save(out_path)

import os
os.makedirs('assets', exist_ok=True)
make_icon(1024, 0.22, 'assets/icon-1024.png')
make_foreground(1024, 'assets/icon-foreground-1024.png')
make_background(1024, 'assets/icon-background-1024.png')
make_splash(2732, 'assets/splash-2732.png')
make_splash(2732, 'assets/splash-dark-2732.png')
print("done")
