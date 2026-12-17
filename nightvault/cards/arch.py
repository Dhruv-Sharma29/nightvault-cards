"""A moonlit abbey in the mountains. All scenery uses local, reusable SVG shapes."""

from random import Random

from . import pointed, svg
from .art import frame, glow, gradient, rule, star, text, title

W, H = 840, 232
SKY = {
    "dark": ("#0f0f1e", "#29192f", "#904258", "#f99670"),
    "light": ("#ecd4b6", "#fff2d9", "#efbc99", "#b06063"),
}
RIDGES = {
    "dark": ("#774156", "#47273e", "#27182f", "#100e19"),
    "light": ("#cd927f", "#af6964", "#784255", "#44263c"),
}


def tower(x, y, scale, ink, shadow):
    return (
        f'<g transform="translate({x} {y}) scale({scale})" fill="{ink}">'
        '<path d="M-10 81V5L-13 0H-9L-3-26L0-48L3-27L9 0H13L10 5V81Z"/>'
        f'<path d="M0-40L7 0H0ZM0 5H8V66H0Z" fill="{shadow}"/>'
        f'<path d="M0-55V-42M-3-51H3M-10 1V-9M10 1V-9" stroke="{ink}"/>'
        '<path d="M-6 19V10L-5 7L-4 10V19ZM-2 19V10L-1 7L0 10V19ZM4 19V10L5 7L6 10V19Z'
        'M2 37V31L3 28L4 31V37Z" fill="#ffce86"/></g>'
    )


def abbey(t):
    _, _, stone, ink = RIDGES[t.name]
    out = [
        tower(60, 122, 0.74, stone, ink),
        tower(145, 112, 0.88, stone, ink),
        tower(98, 85, 1.12, ink, stone),
        tower(122, 94, 0.87, ink, stone),
        f'<path fill="{ink}" d="M60 171V128H80L97 99L132 120H154L193 149V176Z"/>',
        f'<path fill="{stone}" d="M86 158V124L98 107L110 124V158Z"/>',
        tower(76, 119, 0.62, ink, stone),
        tower(159, 140, 0.55, ink, stone),
        (
            '<circle cx="98" cy="126" r="5" fill="#ffca81"/>'
            f'<path d="M93 126H103M98 121V131M95 123L101 129M95 129L101 123" stroke="{ink}"/>'
        ),
    ]
    for x in [91, 96, 101, 117, 123, 129, 135, 141, 147]:
        out.append(f'<path d="{pointed(x, x + 2.6, 137, 146)}" fill="#ffc581"/>')
    return "".join(out)


def build(user, t):
    name = (user.get("name") or "").strip() or user["login"]
    tag = (user.get("tagline") or "").strip()[:70]
    far, mid, near, ink = RIDGES[t.name]
    rng = Random(80)
    out = [
        "<defs>",
        gradient("sky", SKY[t.name]),
        glow("halo", "#ffe1a3", 0.42),
        glow("shade", t.card, 0.94),
        glow("mist", "#ffccb1", 0.36),
        '<clipPath id="scene"><path d="M12 0H828L840 12V220L828 232H12L0 220V12Z"/></clipPath>',
        '<path id="fir" d="M0 0L-4 18L-1 16L-7 28L-3 26L-10 39L-4 37L-13 50L-5 47L-15 60L-2 56V65H2V56L14 60L6 48L12 50L5 37L9 39L3 26L7 28L2 16L4 18Z"/>',
        '</defs><g clip-path="url(#scene)">',
        f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
        (
            '<circle cx="709" cy="83" r="115" fill="url(#halo)"/>'
            '<circle cx="709" cy="83" r="40" fill="#fff0c7"/>'
            '<g fill="#e09e73" opacity=".18"><path d="M673 82Q677 57 699 49L691 62L698 67L688 76L691 86L681 94Z'
            'M720 51Q744 64 743 87L737 76L731 80L726 74L733 66Z"/>'
            '<circle cx="696" cy="83" r="4"/><circle cx="722" cy="96" r="6"/></g>'
        ),
    ]
    for _ in range(82):
        x, y = rng.randint(15, 825), rng.randint(12, 141)
        if 222 < x < 618 and y > 34 or (x - 709) ** 2 + (y - 83) ** 2 < 45**2:
            continue
        out.append(
            f'<circle cx="{x}" cy="{y}" r="{rng.choice([0.6, 0.9, 1.1])}" fill="{t.gold}" opacity=".72"/>'
        )
    for x, y in [(42, 71), (151, 40), (216, 82), (288, 37), (569, 30), (636, 63), (770, 46), (791, 94)]:
        out.append(star(x, y, 5, t.number))
    out.append(
        '<path d="M657 85Q686 77 699 83Q738 88 773 80Q744 93 709 87Z'
        'M682 98Q720 92 739 99Q766 102 799 98Q764 106 717 100Z" fill="#da8a83" opacity=".5"/>'
    )
    for x, y, s in [(655, 89, 1), (676, 75, 0.64), (647, 68, 0.45), (189, 92, 0.66), (173, 87, 0.36)]:
        out.append(
            f'<path transform="translate({x} {y}) scale({s})" fill="{ink}" '
            'd="M-13-5Q-6-6-1-1L0-4L2-2Q7-9 14-8Q8-6 9-2Q3-3 1 4Q-3-1-8 1Q-7-3-13-5Z"/>'
        )
    out += [
        f'<path fill="{far}" d="M0 104L40 146L116 142L191 110L216 128L230 124L286 159L315 147L400 187L472 178L539 153L550 157L610 119L634 143L679 122L708 131L773 97L840 135V232H0Z"/>',
        f'<path fill="{mid}" d="M0 138L61 176L162 142L206 152L223 144L240 158L263 154L358 192L445 201L562 170L598 172L685 136L727 146L783 107L840 96V232H0Z"/>',
        f'<path fill="{near}" d="M0 131Q257 167 345 213L459 227L626 179L675 161L733 155L840 120V232H0Z"/>',
        '<ellipse cx="420" cy="95" rx="354" ry="146" fill="url(#shade)"/>',
        abbey(t),
    ]
    for offset, count in [(0, 34), (536, 55)]:
        for _ in range(count):
            x = offset + rng.randrange(300)
            y = 132 + min(x, W - x) * 0.30
            scale = rng.uniform(0.18, 0.63)
            out.append(
                f'<use href="#fir" fill="{near}" transform="translate({x} {y - 39 * scale:.0f}) scale({scale:.2f})"/>'
            )
    out.append(
        '<g class="fog"><ellipse cx="290" cy="189" rx="245" ry="19" fill="url(#mist)"/>'
        '<ellipse cx="620" cy="178" rx="186" ry="15" fill="url(#mist)"/></g>'
    )
    out.append(
        f'<path fill="{ink}" d="M0 143L59 152L124 150L178 159L196 177L229 182L260 201L302 209Q424 234 543 209L662 191L708 171L759 174L840 129V232H0Z"/>'
    )
    for x, y, scale in [
        (0, 49, 2.1),
        (28, 77, 1.55),
        (48, 112, 1),
        (185, 133, 0.8),
        (200, 150, 0.66),
        (234, 159, 0.72),
        (654, 158, 0.64),
        (683, 139, 1),
        (720, 120, 1.25),
        (740, 135, 0.96),
        (760, 80, 1.82),
        (780, 105, 1.48),
        (802, 54, 2.1),
        (824, 77, 1.8),
        (840, 29, 2.58),
    ]:
        out.append(f'<use href="#fir" fill="{ink}" transform="translate({x} {y}) scale({scale})"/>')
    out += [
        "</g>",
        frame(W, H, t, background=False),
        rule(420, 37, 97, t),
        title(name, 420, 118 if tag else 130, 74, t.text, 415, "middle"),
        text(tag, 420, 153, 17, t.text, "middle", width=376, italic=True) if tag else "",
        rule(420, 181, 136, t),
    ]
    motion = (
        ".fog{animation:drift 32s ease-in-out infinite alternate}"
        "@keyframes drift{from{transform:translateX(-50px)}to{transform:translateX(50px)}}"
    )
    return svg(W, H, name, tag or f"{name} on GitHub", "".join(out), motion=motion)
