"""Build a self-contained original ODOOM PK3 for a supervised Delta station."""
import argparse
import struct
import zipfile
import zlib
from pathlib import Path


def texture(kind):
    def pixel(x, y):
        edge = min(x, y, 63-x, 63-y)
        if edge < 2:
            return (6, 13, 27)
        if kind == "LABDECK":
            return (33, 58, 76) if edge > 3 else (47, 96, 114)
        if kind == "LABDOOR":
            if abs(x-32) <= 12 and abs(y-32) <= 8:
                return (223, 253, 255) if y not in (28, 29, 30) else (35, 74, 127)
            return (41, 236, 255) if edge <= 5 else (12, 70, 184)
        if kind == "LABGEN":
            radius = (x-32)**2 + (y-32)**2
            if (260 < radius < 410 and y >= 23) or (28 <= x <= 36 and 9 < y <= 33):
                return (238, 255, 193)
            return (33, 231, 154) if edge <= 4 else (6, 93, 75)
        if 13 <= y <= 16:
            return (91, 180, 213)
        return (23, 42, 60) if (x+y)//8 % 2 else (26, 47, 67)

    def chunk(tag, data):
        return struct.pack(">I", len(data))+tag+data+struct.pack(">I", zlib.crc32(tag+data))
    rows = b"".join(b"\0"+b"".join(bytes(pixel(x,y)) for x in range(64)) for y in range(64))
    return (bytes.fromhex("89504e470d0a1a0a") +
            chunk(b"IHDR", struct.pack(">IIBBBBB",64,64,8,2,0,0,0)) +
            chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def map_text():
    blocks = ['namespace = "ZDoom";']
    def block(kind, **fields):
        body = " ".join(f"{key} = {value};" for key, value in fields.items())
        blocks.append(f"{kind} {{ {body} }}")
    for x in (-256, 0, 32, 288):
        for y in (-64, 64):
            block("vertex", x=f"{x}.0", y=f"{y}.0")
    for sector in range(3):
        block("sector", heightfloor=0, heightceiling=0 if sector==1 else 128,
              texturefloor='"LABDECK"', textureceiling='"LABWALL"',
              lightlevel=200, id=71 if sector==1 else 0)
    sides = 0
    def line(a, b, front, back=None, control=0):
        nonlocal sides
        texture = '"LABGEN"' if control==4102 else '"LABWALL"'
        fields = dict(v1=a, v2=b, sidefront=sides)
        if back is None:
            fields.update(blocking="true")
            block("sidedef", sector=front, texturemiddle=texture)
        else:
            fields.update(twosided="true", sideback=sides+1)
            block("sidedef", sector=front, texturetop='"LABDOOR"')
            block("sidedef", sector=back, texturetop='"LABDOOR"')
            sides += 1
        sides += 1
        if control:
            fields.update(id=control, playeruse="true", repeatspecial="true",
                          special=11 if control==4101 else 243)
            if control==4101:
                fields.update(arg0=71, arg1=16)
        block("linedef", **fields)
    line(0,1,0)
    for i in range(3):
        line(2*i+1,2*i+3,i)
        line(2*i+2,2*i,i)
    line(3,2,0,1,4101)
    line(5,4,1,2)
    line(7,6,2,control=4102)
    block("thing", x="-160.0", y="0.0", angle=0, type=1, skill1="true", skill2="true",
          skill3="true", skill4="true", skill5="true", single="true", class1="true",
          class2="true", class3="true")
    return "\n".join(blocks).encode("ascii")


def wad():
    data = map_text()
    offset = 12+len(data)
    return (struct.pack("<4sII", b"PWAD", 3, offset)+data+
            struct.pack("<II8s", 12, 0, b"OWDELTA")+
            struct.pack("<II8s", 12, len(data), b"TEXTMAP")+
            struct.pack("<II8s", offset, 0, b"ENDMAP"))


def build(output):
    with zipfile.ZipFile(output, "x", zipfile.ZIP_DEFLATED) as pk3:
        pk3.writestr("maps/OWDELTA.wad", wad())
        pk3.writestr("ZMAPINFO", 'map OWDELTA "Delta Labs" { next = "EndGame1" }')
        for tile in ("LABWALL", "LABDOOR", "LABDECK", "LABGEN"):
            pk3.writestr(f"textures/{tile}.png", texture(tile))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
