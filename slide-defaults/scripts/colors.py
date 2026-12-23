"""Name colors in plain words."""
import colorsys

FAMILIES = ((30, "red or orange"), (70, "yellow or amber"), (160, "green"), (195, "teal"), (255, "blue"), (290, "purple"), (345, "pink"), (361, "red or orange"))


def parts(color):
    return [int(color[place:place + 2], 16) / 255 for place in (1, 3, 5)]


def is_dark(color):
    red, green, blue = parts(color)
    return 0.299 * red + 0.587 * green + 0.114 * blue < 0.5


def family_of(color):
    """Name the color family, or return None for black, white, gray and very dark or pale tones."""
    hue, light, _ = colorsys.rgb_to_hls(*parts(color))
    if not 0.25 <= light < 0.85 or max(parts(color)) - min(parts(color)) < 0.2:
        return None
    return next(name for limit, name in FAMILIES if hue * 360 < limit)
