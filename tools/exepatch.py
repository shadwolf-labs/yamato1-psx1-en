"""Build the patched game program SLPS_019.00 (bytes). Translation code and data live in a block of RESERVE
bytes loaded just below the original program:

  - The EXE header now loads from BASE = $8010E800 - RESERVE (the BIOS copies the whole file to RAM),
    so our block sits at BASE.. and the original program stays at exactly the same addresses.
  - The heap (InitHeap($80010000, $FE800) at $8011C4F0) is shrunk by RESERVE so it ends at BASE.
    (In the scenes measured the top ~230 KB of the heap was never used: NOTES.md.)
  - English font: the library routine at $80168A8C (Krom2RawAdd wrapper: Shift-JIS code -> 16x15 1-bit glyph,
    2 bytes per row, bit 7 of the first byte = leftmost pixel) now jumps to GLYPH first. A code below $8140
    (never valid Shift-JIS) is two ASCII letters: high byte = left letter, low byte = right letter; GLYPH builds
    the 16x15 cell from the 8x15 font in tools/font8.py. Other codes go on to the original routine.

  python -I tools/exepatch.py OUT.EXE      write the patched program (for checks)
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
from mipsasm import assemble

ORIG_BASE = 0x8010E800
RESERVE = 0x4000
BASE = ORIG_BASE - RESERVE

ASM = r"""
GLYPH:                      # entered by 'j GLYPH' at $80168A8C; a0 = character code
    andi t0, a0, 0xffff
    ori t1, zero, 0x8140    # (sltiu would sign-extend $8140)
    sltu t1, t0, t1
    bne t1, zero, PAIR
    nop
    addiu sp, sp, -32       # the two instructions our jump replaced
    j 0x80168a94
    sw s1, 20(sp)
PAIR:
    la t9, FONT
    srl t1, t0, 8           # left letter
    addiu t1, t1, -32
    sltiu t2, t1, 95
    bne t2, zero, L_OK
    nop
    move t1, zero           # not printable: blank
L_OK:
    sll t2, t1, 4
    subu t1, t2, t1         # * 15
    addu t1, t1, t9         # left glyph
    andi t3, t0, 0xff       # right letter
    addiu t3, t3, -32
    sltiu t2, t3, 95
    bne t2, zero, R_OK
    nop
    move t3, zero
R_OK:
    sll t2, t3, 4
    subu t3, t2, t3
    addu t3, t3, t9         # right glyph
    la v0, BUF
    move t4, v0
    li t5, 15
ROW:
    lbu t6, 0(t1)
    lbu t7, 0(t3)
    sb t6, 0(t4)
    sb t7, 1(t4)
    addiu t1, t1, 1
    addiu t3, t3, 1
    addiu t5, t5, -1
    bne t5, zero, ROW
    addiu t4, t4, 2
    jr ra
    nop
    .align 2
BUF:
    .space 32
FONT:
"""


JUMP_ADDR = BASE + RESERVE - 4   # test builds: 16-bit scene number for the jump hook (cheat code target)

JUMP_ASM = r"""
JUMPHOOK:                   # replaces 'jal malloc' at $8011B480 in the scene loader (a0 = s3 = bytes)
    la t0, JUMPIDX
    lhu t1, 0(t0)
    nop                     # load delay slot
    beq t1, zero, J_GO
    ori t2, zero, 5
    bne s4, t2, J_GO        # not DATA05
    andi t3, s5, 0xffff
    ori t2, zero, A01SEC
    bne t3, t2, J_GO        # not the prologue scene scn_a01 (only loaded by NEW GAME)
    sll t1, t1, 2
    la t0, JTABLE-4
    addu t0, t0, t1
    lhu s5, 0(t0)           # sector of the wanted scene file
    lhu t4, 2(t0)
    nop                     # load delay slot
    sll s3, t4, 11          # its size in bytes (sectors * 2048)
    move a0, s3
J_GO:
    j 0x80147a9c
    nop
"""


def block(jump=None):
    """jump: None (release) or (scn_a01 sector, [(sector, count), ...] for scene numbers 1..n, start number)"""
    from font8 import font_bytes
    src = ASM
    ext = {}
    if jump:
        a01, table, start = jump
        rows = "".join("    .half %d, %d\n" % st for st in table)
        src = ASM.replace("FONT:", JUMP_ASM + "    .align 2\nJTABLE:\n" + rows + "FONT:")
        ext = {"A01SEC": a01, "JUMPIDX": JUMP_ADDR}
    code, sym = assemble(src, BASE, ext)
    data = code + font_bytes()
    assert len(data) <= RESERVE - 4, len(data)
    data = data + bytes(RESERVE - len(data))
    if jump:
        data = data[:-4] + struct.pack("<I", jump[2])
    return data, sym


def build(orig=None, jump=None):
    p = bytearray(orig or open(os.path.join(paths.ROOT, "work", "disc", "SLPS_019.00"), "rb").read())
    hdr, text = p[:0x800], p[0x800:]
    t_addr, t_size = struct.unpack_from("<II", hdr, 0x18)
    assert t_addr == ORIG_BASE, "program already patched?"
    blk, sym = block(jump)
    out = bytearray(hdr) + blk + text
    struct.pack_into("<II", out, 0x18, BASE, t_size + RESERVE)

    def put(addr, words, expect=None):
        o = 0x800 + addr - BASE
        if expect is not None:
            got = struct.unpack_from("<%dI" % len(expect), out, o)
            assert list(got) == expect, "unexpected code at %08x: %s" % (addr, [hex(g) for g in got])
        struct.pack_into("<%dI" % len(words), out, o, *words)

    # heap size $FE800 -> $FE800 - RESERVE  (ori a1, a1, 0xe800)
    put(0x8011C4F8, [0x34A50000 | ((0xFE800 - RESERVE) & 0xFFFF)], [0x34A5E800])
    assert (0xFE800 - RESERVE) >> 16 == 0xF, "lui a1, 0x000f would need changing too"
    # font hook
    put(0x80168A8C, [0x08000000 | (sym["GLYPH"] >> 2) & 0x3FFFFFF, 0], [0x27BDFFE0, 0xAFB10014])
    if jump:  # test builds only
        put(0x8011B480, [0x0C000000 | (sym["JUMPHOOK"] >> 2) & 0x3FFFFFF], [0x0C051EA7])
    return bytes(out)


if __name__ == "__main__":
    open(sys.argv[1], "wb").write(build())
    print("written", sys.argv[1])
