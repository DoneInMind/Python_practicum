import sys
import struct

header = struct.Struct('<4sI4s4sIHHIIHH4sI')
data = sys.stdin.buffer.read(header.size)

if len(data) < header.size:
    sys.stdout.buffer.write(b"NO\n")
else:
    riff, size, wave, fmt, fmt_len, typ, ch, rate, br, al, bits, dm, ds = header.unpack(data)
    if riff != b'RIFF' or wave != b'WAVE' or fmt != b'fmt ' or dm != b'data':
        sys.stdout.buffer.write(b"NO\n")
    else:
        out = f"Size={size}, Type={typ}, Channels={ch}, Rate={rate}, Bits={bits}, Data size={ds}\n"
        sys.stdout.buffer.write(out.encode('utf-8'))
