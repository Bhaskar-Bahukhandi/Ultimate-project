"""Read-only probe: list files inside a Godot 4 PCK embedded in an exe.

Usage: python -I pck_list.py <exe> <out_listing.txt>
Writes the directory listing (path, size) to out_listing.txt and prints a summary.
"""
import struct
import sys


def main():
    exe_path, out_path = sys.argv[1], sys.argv[2]
    with open(exe_path, "rb") as f:
        data = f.read()
    print("exe bytes:", len(data))
    # Embedded pck trailer: ... [pck][uint64 pck_size]["GDPC"]
    if data[-4:] != b"GDPC":
        print("no GDPC trailer at end of exe")
        return
    pck_size = struct.unpack_from("<Q", data, len(data) - 12)[0]
    pck_start = len(data) - 12 - pck_size
    print("embedded pck size:", pck_size, "start:", pck_start)
    if data[pck_start:pck_start + 4] != b"GDPC":
        # search backwards for header magic
        pck_start = data.rfind(b"GDPC", 0, len(data) - 4)
        print("header not at computed start; rfind ->", pck_start)
    off = pck_start + 4
    fmt_ver, vmaj, vmin, vpat = struct.unpack_from("<IIII", data, off)
    off += 16
    print("pack format version:", fmt_ver, "engine:", vmaj, vmin, vpat)
    pack_flags = struct.unpack_from("<I", data, off)[0]
    off += 4
    file_base = struct.unpack_from("<Q", data, off)[0]
    off += 8
    print("pack_flags:", hex(pack_flags), "file_base:", file_base)
    if pack_flags & 1:
        print("directory encrypted; cannot list")
        return
    if fmt_ver >= 3:
        dir_offset = struct.unpack_from("<Q", data, off)[0]
        off += 8
        off += 16 * 4  # reserved
        print("dir_offset:", dir_offset)
        doff = pck_start + dir_offset
    else:
        off += 16 * 4
        doff = off
    count = struct.unpack_from("<I", data, doff)[0]
    doff += 4
    print("file count:", count)
    entries = []
    for _ in range(count):
        slen = struct.unpack_from("<I", data, doff)[0]
        doff += 4
        path = data[doff:doff + slen].rstrip(b"\x00").decode("utf-8", "replace")
        doff += slen
        foff, fsize = struct.unpack_from("<QQ", data, doff)
        doff += 16
        doff += 16  # md5
        flags = struct.unpack_from("<I", data, doff)[0]
        doff += 4
        entries.append((path, fsize, flags))
    with open(out_path, "w", encoding="utf-8") as out:
        for p, s, fl in sorted(entries):
            out.write("%s\t%d\t%d\n" % (p, s, fl))
    print("wrote", out_path)


if __name__ == "__main__":
    main()
