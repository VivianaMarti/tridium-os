"""Generate a Windows icon using only the Python standard library."""
import struct
from pathlib import Path

def main():
    n=64
    pixels=bytearray()
    for y in reversed(range(n)):
        for x in range(n):
            c=(0,0,0,0)
            if 5<=x<59 and 5<=y<59: c=(225,230,238,255)
            if 10<=x<54 and 10<=y<54: c=(8,13,21,255)
            if (17<=x<26 or 38<=x<47) and 23<=y<41: c=(128,234,255,255)
            r,g,b,a=c
            pixels.extend((b,g,r,a))
    mask=bytes(n*((n+31)//32)*4)
    dib=struct.pack('<IiiHHIIiiII',40,n,n*2,1,32,0,len(pixels),0,0,0,0)+pixels+mask
    header=struct.pack('<HHH',0,1,1)+struct.pack('<BBBBHHII',n,n,0,0,1,32,len(dib),22)
    Path(__file__).with_name('tridy.ico').write_bytes(header+dib)

if __name__=='__main__':
    main()
