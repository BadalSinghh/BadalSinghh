"""Post-process Platane/snk SVG into The Observatory's long, slow, black serpent."""

from __future__ import annotations

import re
import sys
from pathlib import Path

NUM_SEGMENTS = 14
SPEED_MULTIPLIER = 3.2
MIN_DURATION_MS = 58000


def parse_s0_keyframes(s0_body: str) -> list[tuple[list[float], str]]:
    """Parse keyframe blocks from @keyframes s0{...}."""
    entries: list[tuple[list[float], str]] = []
    for pct_raw, tf_val in re.findall(r"([0-9.,%]+)\{transform:([^}]+)\}", s0_body):
        pcts = [float(p.rstrip("%")) for p in pct_raw.split(",") if p.strip()]
        entries.append((pcts, tf_val.strip()))
    return entries


def extract_active_steps(s0_entries: list[tuple[list[float], str]]) -> tuple[str, list[tuple[float, str]]]:
    """Expand multi-percentage keyframes into a chronologically sorted step list."""
    start_tf = s0_entries[0][1]
    active_steps: list[tuple[float, str]] = []
    for idx, (pcts, tf) in enumerate(s0_entries):
        for p in pcts:
            # Skip initial 0% start frame and final wrap-around back to start_tf
            if idx == 0 and p == 0.0:
                continue
            if tf == start_tf and p > 90.0:
                continue
            active_steps.append((p, tf))
    active_steps.sort(key=lambda item: item[0])
    if not active_steps:
        raise ValueError("No active steps found in @keyframes s0")
    return start_tf, active_steps


def extract_keyframes_block(style_text: str, name: str) -> str | None:
    """Extract the inner body of `@keyframes <name>{...}` using brace matching."""
    marker = f"@keyframes {name}{{"
    start = style_text.find(marker)
    if start == -1:
        return None
    idx = start + len(marker)
    depth = 1
    while idx < len(style_text) and depth > 0:
        ch = style_text[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        idx += 1
    if depth != 0:
        return None
    return style_text[start + len(marker) : idx - 1]


def detect_step_delta(style_text: str, orig_ms: int) -> float:
    """Detect single-step percentage delta between s0 and s1."""
    s0_body = extract_keyframes_block(style_text, "s0")
    s1_body = extract_keyframes_block(style_text, "s1")
    if s0_body and s1_body:
        k0 = parse_s0_keyframes(s0_body)
        k1 = parse_s0_keyframes(s1_body)
        if len(k0) >= 2 and len(k1) >= 3:
            delta = k1[2][0][0] - k0[1][0][0]
            if 0.05 < delta < 5.0:
                return delta
    return 100.0 / max(1.0, orig_ms / 100.0)


def scale_non_snake_keyframes(style_text: str, scale: float) -> str:
    """Scale keyframe percentages for c* and u* blocks so grid dots stay synced."""
    def _scale_block(match: re.Match[str]) -> str:
        prefix = match.group(1)
        body = match.group(2)

        def _scale_pct(pm: re.Match[str]) -> str:
            val = float(pm.group(1))
            if val >= 99.99:
                return "100%"
            return f"{val * scale:.2f}%"

        scaled_body = re.sub(r"(\d+(?:\.\d+)?)%", _scale_pct, body)
        return f"{prefix}{scaled_body}}}"

    return re.sub(r"(@keyframes (?:c|u)[a-z0-9]+\{)((?:[^{}]|\{[^{}]*\})*)\}", _scale_block, style_text)


def build_snake_css_and_rects(
    start_tf: str,
    active_steps: list[tuple[float, str]],
    dt: float,
    scale: float,
) -> tuple[str, str]:
    """Generate CSS keyframes, segment styles, and SVG rects for a 14-segment black serpent."""
    end_tf = active_steps[-1][1]
    dt_s = dt * scale

    css_parts: list[str] = []
    rect_parts: list[str] = []

    for k in range(NUM_SEGMENTS):
        t_frac = k / max(1, NUM_SEGMENTS - 1)
        # Tapering segment size from 14.6px head to 5.4px tail tip
        size = 14.6 - 9.2 * (t_frac ** 0.85)
        offset = (16.0 - size) / 2.0
        radius = max(2.2, size * 0.34)

        # Opacity fades gently along the shadow tail
        seg_opacity = 0.98 - 0.78 * (t_frac ** 0.9)
        stroke_width = 1.0 - 0.55 * t_frac
        stroke_opacity = 0.62 - 0.50 * (t_frac ** 0.8)
        stroke_color = "#d8dde8" if k == 0 else "#a8b0c0"

        shift = k * dt_s
        first_pct = active_steps[0][0] * scale + shift
        last_pct = active_steps[-1][0] * scale + shift

        kf_lines: list[str] = []
        if k == 0:
            kf_lines.append(f"0%{{transform:{start_tf};opacity:0}}")
        else:
            t_enter = max(0.01, shift)
            kf_lines.append(f"0%,{t_enter:.2f}%{{transform:{start_tf};opacity:0}}")

        for idx, (orig_pct, tf) in enumerate(active_steps):
            p = orig_pct * scale + shift
            if idx == len(active_steps) - 1:
                # Fade back into void as segment leaves the grid
                kf_lines.append(f"{p:.2f}%{{transform:{tf};opacity:0}}")
            else:
                kf_lines.append(f"{p:.2f}%{{transform:{tf};opacity:{seg_opacity:.2f}}}")

        if last_pct < 99.85:
            kf_lines.append(f"99.88%{{transform:{end_tf};opacity:0}}")
        kf_lines.append(f"99.94%,100%{{transform:{start_tf};opacity:0}}")

        css_parts.append(f"@keyframes s{k}{{{''.join(kf_lines)}}}")
        css_parts.append(
            f".s.s{k}{{transform:{start_tf};opacity:0;animation-name:s{k};"
            f"fill:var(--cs);stroke:{stroke_color};stroke-width:{stroke_width:.2f}px;"
            f"stroke-opacity:{stroke_opacity:.2f}}}"
        )

        # Build rect (later rects paint on top, so we reverse order below)
        rect_parts.append(
            f'<rect class="s s{k}" x="{offset:.1f}" y="{offset:.1f}" '
            f'width="{size:.1f}" height="{size:.1f}" rx="{radius:.1f}" ry="{radius:.1f}"/>'
        )

    # Reverse rects so tail renders beneath body and head renders cleanly on top
    rect_parts.reverse()
    return "".join(css_parts), "".join(rect_parts)


def customize_snake_svg(svg_text: str) -> str:
    """Transform a Platane/snk SVG into a slow, long, black Observatory serpent."""
    style_match = re.search(r"<style>(.*?)</style>", svg_text, re.DOTALL)
    if not style_match:
        raise ValueError("Missing <style> block in SVG")
    style_text = style_match.group(1)

    dur_match = re.search(r"(\d+)ms", style_text)
    if not dur_match:
        raise ValueError("Could not locate animation duration in SVG")
    orig_ms = int(dur_match.group(1))
    new_ms = max(MIN_DURATION_MS, round(orig_ms * SPEED_MULTIPLIER))

    s0_body = extract_keyframes_block(style_text, "s0")
    if not s0_body:
        raise ValueError("Could not locate @keyframes s0 in SVG")
    s0_entries = parse_s0_keyframes(s0_body)
    start_tf, active_steps = extract_active_steps(s0_entries)

    dt = detect_step_delta(style_text, orig_ms)
    last_active_pct = active_steps[-1][0]
    scale = min(0.88, 94.0 / (last_active_pct + (NUM_SEGMENTS - 1) * dt))

    # 1. Replace :root variables with monochrome eclipse palette & black snake
    observatory_root = (
        ":root{--cb:#1b1f2318;--cs:#020203;--ce:#101114;"
        "--c0:#101114;--c1:#1e2128;--c2:#323742;--c3:#545b6b;--c4:#9ea6b8}"
    )
    style_text = re.sub(r":root\{[^}]+\}", observatory_root, style_text, count=1)

    # 2. Strip existing snake keyframes & .s.sN rules
    style_text = re.sub(
        r"@keyframes s\d+\{(?:[^{}]|\{[^{}]*\})*\}\.s\.s\d+\{[^}]+\}",
        "",
        style_text,
    )

    # 3. Scale grid dot & progress bar keyframes
    style_text = scale_non_snake_keyframes(style_text, scale)

    # 4. Apply slow duration across .c, .u, .s
    style_text = style_text.replace(f"{orig_ms}ms", f"{new_ms}ms")

    # 5. Append mysterious 14-segment black serpent CSS
    snake_css, snake_rects = build_snake_css_and_rects(start_tf, active_steps, dt, scale)
    style_text = style_text + snake_css

    # 6. Replace <style> and existing <rect class="s sN".../> elements
    svg_text = svg_text[: style_match.start(1)] + style_text + svg_text[style_match.end(1) :]
    svg_text = re.sub(r'<rect class="s s\d+"[^/]*/>', "", svg_text)
    svg_text = svg_text.replace("</svg>", f"{snake_rects}</svg>")
    return svg_text


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: customize_snake.py <input.svg> [output.svg]", file=sys.stderr)
        return 1
    in_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else in_path
    transformed = customize_snake_svg(in_path.read_text(encoding="utf-8"))
    out_path.write_text(transformed, encoding="utf-8")
    print(f"Customized snake SVG written to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
