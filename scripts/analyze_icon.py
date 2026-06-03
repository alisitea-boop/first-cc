from PIL import Image
import base64

b64 = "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"

with open(r'D:\first cc\ref_icon.png', 'wb') as f:
    f.write(base64.b64decode(b64))

img = Image.open(r'D:\first cc\ref_icon.png').convert('RGBA')
print(f"Size: {img.size}")

w, h = img.size
# Find circle bounds
px = [x for x in range(w) for y in range(h) if img.getpixel((x, y))[3] > 128]
py = [y for x in range(w) for y in range(h) if img.getpixel((x, y))[3] > 128]
if px and py:
    cx = (min(px) + max(px)) / 2
    cy = (min(py) + max(py)) / 2
    rx = (max(px) - min(px)) / 2
    ry = (max(py) - min(py)) / 2
    print(f"Circle: center=({cx:.0f},{cy:.0f}), rx={rx:.0f}, ry={ry:.0f}")

    # Find white arc pixels and group by y
    print("\nWhite arc rows (normalized to circle):")
    rows = {}
    for y in range(h):
        white_x = []
        for x in range(w):
            r, g, b, a = img.getpixel((x, y))
            if a > 128 and r > 200 and g > 200 and b > 200:
                white_x.append(x)
        if white_x and len(white_x) >= 2:
            # Normalize: center relative to circle center, scale by radius
            nx_min = (white_x[0] - cx) / rx
            nx_max = (white_x[-1] - cx) / rx
            ny = (y - cy) / ry
            rows[y] = {
                'ny': ny,
                'nx_min': nx_min,
                'nx_max': nx_max,
                'width': nx_max - nx_min,
                'count': len(white_x)
            }

    # Group the rows into the three arcs
    # Print all rows sorted by y
    arcs = []
    current_arc = None
    sorted_rows = sorted(rows.items())
    for y, data in sorted_rows:
        print(f"  y={y} (norm={data['ny']:+.2f}): x={data['nx_min']:.2f} to {data['nx_max']:.2f}, width={data['width']:.2f}, count={data['count']}")
