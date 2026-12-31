#!/usr/bin/env python3
"""
imagehashes.py — dependency-light perceptual hashing (PIL only).

Two 64-bit hashes, both invariant to resizing and mild JPEG re-compression:

* dhash: 9x8 grayscale, bit = left pixel > right pixel (captures gradient structure)
* ahash: 8x8 grayscale, bit = pixel > mean pixel (captures coarse brightness pattern)

Similarity = 1 - hamming_distance / 64. These hashes are candidates generators only: a low
hamming distance is a *lead* that must be confirmed by inspecting the images and their captions.

Used by detect_duplicate_images.py. Unit tests in tests/test_pipeline.py.
"""
from __future__ import annotations

from PIL import Image


def _gray(path_or_img) -> Image.Image:
    img = path_or_img if isinstance(path_or_img, Image.Image) else Image.open(path_or_img)
    return img.convert("L")


def dhash(path_or_img, size: int = 8) -> int:
    img = _gray(path_or_img).resize((size + 1, size), Image.Resampling.LANCZOS)
    px = list(img.tobytes())  # 'L' mode: one byte per pixel, row order
    bits = 0
    for row in range(size):
        for col in range(size):
            left = px[row * (size + 1) + col]
            right = px[row * (size + 1) + col + 1]
            bits = (bits << 1) | (1 if left > right else 0)
    return bits


def ahash(path_or_img, size: int = 8) -> int:
    img = _gray(path_or_img).resize((size, size), Image.Resampling.LANCZOS)
    px = list(img.tobytes())  # 'L' mode: one byte per pixel, row order
    mean = sum(px) / len(px)
    bits = 0
    for p in px:
        bits = (bits << 1) | (1 if p > mean else 0)
    return bits


def hamming(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


def similarity(a: int, b: int) -> float:
    return 1.0 - hamming(a, b) / 64.0
