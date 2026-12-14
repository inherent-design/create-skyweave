"""Read-only native NBT and palette decoding shared by Debug World verification."""
import struct
import numpy as np

class NBT:
    def __init__(self, data): self.data, self.pos = data, 0
    def take(self, n):
        v = self.data[self.pos:self.pos+n]; self.pos += n
        if len(v) != n: raise ValueError('Truncated NBT')
        return v
    def number(self, fmt): return struct.unpack(fmt, self.take(struct.calcsize(fmt)))[0]
    def string(self): return self.take(self.number('>H')).decode('utf-8', errors='replace')
    def payload(self, t):
        if t in range(1,7): return self.number({1:'>b',2:'>h',3:'>i',4:'>q',5:'>f',6:'>d'}[t])
        if t == 7: return self.take(self.number('>i'))
        if t == 8: return self.string()
        if t == 9:
            tag, length = self.number('>B'), self.number('>i')
            return [self.payload(tag) for _ in range(length)]
        if t == 10:
            result = {}
            while (tag := self.number('>B')) != 0:
                key = self.string(); result[key] = self.payload(tag)
            return result
        if t in (11,12):
            length = self.number('>i'); width = 4 if t == 11 else 8
            return np.frombuffer(self.take(length*width), dtype='>i4' if t==11 else '>u8')
        raise ValueError(f'Unknown NBT tag {t}')
    def root(self):
        tag = self.number('>B'); self.string(); return self.payload(tag)

def palette_indices(states):
    palette = states['palette']
    if len(palette) == 1: return np.zeros(4096, dtype=np.uint16)
    bits = max(4, (len(palette)-1).bit_length())
    per = 64 // bits
    words = np.asarray(states['data'], dtype=np.uint64)
    values = ((words[:,None] >> (np.arange(per, dtype=np.uint64)*bits)) & ((1<<bits)-1)).reshape(-1)[:4096]
    if len(values) != 4096 or int(values.max()) >= len(palette): raise ValueError('Invalid palette array')
    return values
