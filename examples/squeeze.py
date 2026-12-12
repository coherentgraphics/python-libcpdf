#Squeeze example
import os
import sys
sys.path.insert(0,'..')
import pycpdflib

# Load libpycpdf by its full path. libcpdf must be in the same directory.
dll = 'libpycpdf.dll' if sys.platform == 'win32' else 'libpycpdf.so'
pycpdflib.loadDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               '..', dll))

#Load file
pdf = pycpdflib.fromFile('../pycpdflibmanual.pdf', '')

#Squeeze it
pycpdflib.squeezeInMemory(pdf)

#Write output. We make sure to use toFileExt, and make object streams.
pycpdflib.toFileExt(pdf, 'squeezed.pdf', False, False, True, True, True)
