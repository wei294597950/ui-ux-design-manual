"""WCAG 2.x contrast for named sRGB pairs. Python 3.8+, no dependencies."""

import argparse
import re


def rgba(value):
    if not re.fullmatch(r"#?(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", value):
        raise ValueError(f"无效颜色 {value!r}，请使用 RGB、RGBA、RRGGBB 或 RRGGBBAA")
    raw = value.lstrip("#")
    if len(raw) <= 4:
        raw = "".join(c * 2 for c in raw)
    if len(raw) == 6:
        raw += "ff"
    return tuple(int(raw[i:i + 2], 16) / 255 for i in range(0, 8, 2))


def over(front, back):
    alpha = front[3]
    return tuple(f * alpha + b * (1 - alpha) for f, b in zip(front[:3], back))


def luminance(rgb):
    def linear(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return sum(w * linear(c) for w, c in zip((0.2126, 0.7152, 0.0722), rgb))


def evaluate(pair):
    parts = pair.split(":")
    if len(parts) < 4 or not parts[1].strip():
        raise ValueError("格式为 类型:名称:前景:背景[:底层…]")
    kind, name, fg, *backgrounds = parts
    thresholds = {"text": 4.5, "large": 3.0, "ui": 3.0}
    if kind not in thresholds:
        raise ValueError("类型须为 text、large 或 ui")
    base = rgba(backgrounds.pop())
    if base[3] != 1:
        raise ValueError("最后一层必须不透明，请补充实际底色")
    bg = base[:3]
    for layer in reversed(backgrounds):
        bg = over(rgba(layer), bg)
    a, b = sorted((luminance(over(rgba(fg), bg)), luminance(bg)))
    ratio = (b + 0.05) / (a + 0.05)
    return name, ratio, thresholds[kind]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", nargs="+", help="如 text:按钮:fff:0052d9 或 ui:图标:fffc:0008:111")
    args = parser.parse_args()
    failed = False
    for pair in args.pairs:
        try:
            name, ratio, minimum = evaluate(pair)
        except ValueError as error:
            parser.error(f"{pair!r}: {error}")
        passed = ratio >= minimum
        failed |= not passed
        print(f"{'PASS' if passed else 'FAIL'} {name} {ratio:.4f}:1 (≥ {minimum:g}:1)")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
