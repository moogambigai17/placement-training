import struct 
n = float(input())
n = struct.unpack('f', struct.pack('f', n))[0]
print(f"{n:.5f}")
print(f"{n:.4f}")
print(f"{n:.3f}")
print(f"{n:.2f}")
print(f"{n:.1f}")
print(f"{n:.0f}")
