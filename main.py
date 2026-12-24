#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy

A wordless crime scene: chalk outline of a fish, paw prints, one very innocent cat.
Original flat illustration drawn with Pillow shapes.
"""

import math, os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def cat(d, cx, cy, s, fur=(245,166,80), belly=(255,240,220), hat=None):
    # tail
    d.arc([cx+0.55*s, cy-0.1*s, cx+1.35*s, cy+0.75*s], 300, 140, fill=fur, width=int(0.16*s))
    # body
    d.ellipse([cx-0.62*s, cy-0.05*s, cx+0.62*s, cy+1.05*s], fill=fur)
    d.ellipse([cx-0.34*s, cy+0.28*s, cx+0.34*s, cy+1.0*s], fill=belly)
    # head + ears
    d.polygon([(cx-0.52*s,cy-0.55*s),(cx-0.42*s,cy-1.05*s),(cx-0.08*s,cy-0.72*s)], fill=fur)
    d.polygon([(cx+0.52*s,cy-0.55*s),(cx+0.42*s,cy-1.05*s),(cx+0.08*s,cy-0.72*s)], fill=fur)
    d.ellipse([cx-0.58*s, cy-0.85*s, cx+0.58*s, cy+0.25*s], fill=fur)
    # stripes
    for i in (-1,0,1):
        d.line([cx+i*0.18*s, cy-0.82*s, cx+i*0.18*s, cy-0.62*s], fill=(190,110,40), width=int(0.05*s))
    # eyes (smug half-closed), nose, mouth, whiskers
    for sx in (-1,1):
        d.arc([cx+sx*0.34*s-0.13*s, cy-0.42*s, cx+sx*0.34*s+0.13*s, cy-0.16*s], 15, 165, fill=(40,30,25), width=int(0.045*s))
        for k in (-1,0,1):
            d.line([cx+sx*0.30*s, cy-0.02*s+k*0.05*s, cx+sx*0.78*s, cy-0.10*s+k*0.11*s], fill=(90,70,60), width=3)
    d.polygon([(cx-0.07*s,cy-0.12*s),(cx+0.07*s,cy-0.12*s),(cx,cy-0.02*s)], fill=(220,110,120))
    d.arc([cx-0.16*s, cy-0.10*s, cx, cy+0.06*s], 0, 110, fill=(40,30,25), width=4)
    d.arc([cx, cy-0.10*s, cx+0.16*s, cy+0.06*s], 70, 180, fill=(40,30,25), width=4)
    # paws
    d.ellipse([cx-0.55*s, cy+0.88*s, cx-0.12*s, cy+1.08*s], fill=fur)
    d.ellipse([cx+0.12*s, cy+0.88*s, cx+0.55*s, cy+1.08*s], fill=fur)
    if hat == "santa":
        d.polygon([(cx-0.5*s,cy-0.72*s),(cx+0.45*s,cy-0.72*s),(cx+0.75*s,cy-1.35*s)], fill=(200,40,45))
        d.rounded_rectangle([cx-0.55*s,cy-0.82*s,cx+0.55*s,cy-0.60*s], radius=int(0.1*s), fill=(255,255,255))
        d.ellipse([cx+0.62*s,cy-1.48*s,cx+0.92*s,cy-1.18*s], fill=(255,255,255))
    if hat == "baker":
        d.ellipse([cx-0.5*s,cy-1.35*s,cx+0.5*s,cy-0.72*s], fill=(255,255,255))
        d.rounded_rectangle([cx-0.52*s,cy-0.92*s,cx+0.52*s,cy-0.62*s], radius=int(0.08*s), fill=(240,240,240))

def save(img):
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"))

def main():
    img = Image.new("RGB", (W,H), (38,42,58)); d = ImageDraw.Draw(img)
    d.rectangle([0,720,W,H], fill=(52,56,72))
    # chalk fish outline
    d.ellipse([180,760,560,920], outline=(240,240,240), width=8)
    d.polygon([(540,840),(660,760),(660,920)], outline=(240,240,240), width=8)
    d.ellipse([255,805,285,835], outline=(240,240,240), width=6)
    # evidence markers + paw prints
    for i,(x,y) in enumerate([(150,700),(620,700),(430,940)]):
        d.polygon([(x,y),(x+70,y),(x+35,y-60)], fill=(245,200,60))
        d.text((x+24,y-48), str(i+1), font=font(36), fill=(40,35,20))
    for x,y in [(700,900),(780,850),(850,910)]:
        d.ellipse([x,y,x+44,y+34], fill=(200,200,210))
        for dx in (-16,0,16): d.ellipse([x+12+dx,y-26,x+32+dx,y-6], fill=(200,200,210))
    cat(d, 760, 330, 270, fur=(150,155,170), belly=(225,228,235))
    # police tape
    d.rectangle([0,120,W,185], fill=(245,200,60))
    d.text((60,132), "DO NOT CROSS   DO NOT CROSS   DO NOT CROSS", font=font(40), fill=(40,35,20))
    save(img)

if __name__ == "__main__":
    main()

# Revision 2026-12-24: re-ran locally, output verified.
