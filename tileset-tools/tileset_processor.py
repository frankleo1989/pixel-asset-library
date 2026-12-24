#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tileset_processor.py —— AI 生成 tileset 的后处理工具

解决 AI 出的 tile「有边框、不能无缝平铺」的核心问题，并输出引擎可用的交付格式。

三大功能：
  1) seamless  去边框 + 无缝化（偏移一半法），输出无缝纹理 + 2x2 平铺预览
  2) slice     tileset 大图切片 + 生成 Tiled JSON tileset（.json，可被 Tiled/Godot/Unity 导入）
  3) bleed     edge bleeding（把每个 tile 边缘像素外扩 1px，解决引擎渲染时出现缝隙/网格线）

依赖：Pillow, numpy
用法示例：
  python tileset_processor.py seamless -i grass.png -o grass_seamless.png --crop 16
  python tileset_processor.py slice -i tileset.png -o out_dir --tile 32
  python tileset_processor.py bleed -i tileset.png -o tileset_bleed.png --tile 32
"""

import argparse
import json
import os
import sys

import numpy as np
from PIL import Image


# ---------- 基础工具 ----------

def load_rgb(path):
    """以 RGB 模式读取（用于无缝化等纹理处理）"""
    return Image.open(path).convert("RGB")


def load_keep(path):
    """保持原模式读取（用于切片，保留透明通道）"""
    return Image.open(path)


def crop_border(img, crop):
    """裁剪掉四周 crop 像素的边框"""
    if crop <= 0:
        return img
    w, h = img.size
    if 2 * crop >= w or 2 * crop >= h:
        print(f"  [警告] crop={crop} 对 {w}x{h} 过大，已跳过裁剪")
        return img
    return img.crop((crop, crop, w - crop, h - crop))


def make_seamless(img, repair=1):
    """
    偏移一半法做无缝化（业界「Make Seamless」同款思路）：
      把纹理水平/垂直各偏移一半，让外边缘自然对接，中心留下的十字接缝再用相邻像素覆盖修复。
    纯像素搬移，不引入新颜色，保住像素风调色板。
    """
    w, h = img.size
    arr = np.array(img)
    shifted = np.roll(np.roll(arr, h // 2, axis=0), w // 2, axis=1)
    out = shifted.copy()

    if repair > 0:
        cx, cy = w // 2, h // 2
        # 中心暗带 = 原图边缘（暗）；用「中心外侧」的亮内容列/行去覆盖
        src_x = min(cx + repair + 1, w - 1)
        src_y = min(cy + repair + 1, h - 1)
        for i in range(-repair, repair + 1):
            x = cx + i
            if 0 <= x < w:
                out[:, x] = shifted[:, src_x]
            y = cy + i
            if 0 <= y < h:
                out[y, :] = shifted[src_y, :]

    return Image.fromarray(out)


def tile_preview(img, cols=2, rows=2):
    """生成 cols x rows 的平铺预览，直观检查无缝效果"""
    w, h = img.size
    canvas = Image.new("RGB", (w * cols, h * rows))
    for r in range(rows):
        for c in range(cols):
            canvas.paste(img, (c * w, r * h))
    return canvas


# ---------- 三大命令 ----------

def cmd_seamless(args):
    img = load_rgb(args.input)
    print(f"  原图: {img.size[0]}x{img.size[1]}")
    img = crop_border(img, args.crop)
    print(f"  去边框后: {img.size[0]}x{img.size[1]}")
    seamless = make_seamless(img, repair=args.repair)
    seamless.save(args.output)
    print(f"  已输出无缝图: {args.output}")

    if not args.no_preview:
        preview_path = os.path.splitext(args.output)[0] + "_preview2x2.png"
        tile_preview(seamless).save(preview_path)
        print(f"  已输出平铺预览: {preview_path}")


def cmd_slice(args):
    img = load_keep(args.input)
    w, h = img.size
    tile = args.tile
    cols, rows = w // tile, h // tile
    if cols == 0 or rows == 0:
        print(f"  [错误] tile={tile} 大于图片 {w}x{h}，无法切片")
        sys.exit(1)

    os.makedirs(args.output, exist_ok=True)
    tiles_dir = os.path.join(args.output, "tiles")
    if not args.no_single:
        os.makedirs(tiles_dir, exist_ok=True)

    tilecount = 0
    for r in range(rows):
        for c in range(cols):
            box = (c * tile, r * tile, (c + 1) * tile, (r + 1) * tile)
            piece = img.crop(box)
            if not args.no_single:
                piece.save(os.path.join(tiles_dir, f"tile_{r:03d}_{c:03d}.png"))
            tilecount += 1

    base = os.path.splitext(os.path.basename(args.input))[0]
    tiled_json = {
        "columns": cols,
        "image": os.path.basename(args.input),
        "imageheight": h,
        "imagewidth": w,
        "margin": 0,
        "name": base,
        "spacing": 0,
        "tilecount": tilecount,
        "tileheight": tile,
        "tilewidth": tile,
        "type": "tileset",
        "version": "1.10",
    }
    json_path = os.path.join(args.output, base + ".json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(tiled_json, f, ensure_ascii=False, indent=2)

    print(f"  切片完成: {cols}列 x {rows}行 = {tilecount} 个 tile")
    print(f"  已生成 Tiled tileset: {json_path}")
    if not args.no_single:
        print(f"  单个 tile 已保存到: {tiles_dir}/")


def cmd_bleed(args):
    img = load_keep(args.input)
    w, h = img.size
    tile = args.tile
    bleed = args.bleed
    cols, rows = w // tile, h // tile

    # 目标：每个 tile 四周各复制 bleed 像素，tile 之间留 bleed 缝隙
    gap = bleed
    new_w = cols * tile + (cols - 1) * gap
    new_h = rows * tile + (rows - 1) * gap
    out = Image.new(img.mode, (new_w, new_h), 0)

    for r in range(rows):
        for c in range(cols):
            box = (c * tile, r * tile, (c + 1) * tile, (r + 1) * tile)
            piece = img.crop(box)
            # 目标位置（含缝隙偏移）
            dx = c * (tile + gap)
            dy = r * (tile + gap)
            out.paste(piece, (dx, dy))
            # 四周复制边缘像素做 bleed
            left = piece.crop((0, 0, 1, tile))
            right = piece.crop((tile - 1, 0, tile, tile))
            top = piece.crop((0, 0, tile, 1))
            bottom = piece.crop((0, tile - 1, tile, tile))
            if gap > 0:
                # 左、右 bleed 填充
                for k in range(gap):
                    out.paste(right, (dx + tile + k, dy))
                for k in range(gap):
                    out.paste(left, (dx - gap + k, dy))
                # 上、下 bleed 填充
                for k in range(gap):
                    out.paste(bottom, (dx, dy + tile + k))
                for k in range(gap):
                    out.paste(top, (dx, dy - gap + k))

    out.save(args.output)
    print(f"  edge bleeding 完成: {cols}列 x {rows}行, bleed={bleed}px")
    print(f"  已输出: {args.output} (尺寸 {new_w}x{new_h})")
    print(f"  提示: 在 Tiled 中设置 spacing={gap} 与 margin=0 配合使用")


# ---------- 入口 ----------

def main():
    parser = argparse.ArgumentParser(description="AI tileset 后处理工具")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("seamless", help="去边框 + 无缝化")
    p.add_argument("-i", "--input", required=True)
    p.add_argument("-o", "--output", required=True)
    p.add_argument("--crop", type=int, default=16, help="裁剪边缘边框像素数，默认 16")
    p.add_argument("--repair", type=int, default=1, help="接缝修复宽度，默认 1")
    p.add_argument("--no-preview", action="store_true", help="不生成 2x2 预览")
    p.set_defaults(func=cmd_seamless)

    p = sub.add_parser("slice", help="切片 + 生成 Tiled JSON")
    p.add_argument("-i", "--input", required=True)
    p.add_argument("-o", "--output", required=True, help="输出目录")
    p.add_argument("--tile", type=int, required=True, help="单个 tile 像素尺寸，如 16/32")
    p.add_argument("--no-single", action="store_true", help="不切单个 tile 文件")
    p.set_defaults(func=cmd_slice)

    p = sub.add_parser("bleed", help="edge bleeding")
    p.add_argument("-i", "--input", required=True)
    p.add_argument("-o", "--output", required=True)
    p.add_argument("--tile", type=int, required=True)
    p.add_argument("--bleed", type=int, default=1)
    p.set_defaults(func=cmd_bleed)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
