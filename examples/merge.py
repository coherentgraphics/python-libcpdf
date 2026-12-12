#Merge example
import os
import sys
sys.path.insert(0,'..')
import pycpdflib

# Load libpycpdf by its full path. libcpdf must be in the same directory.
dll = 'libpycpdf.dll' if sys.platform == 'win32' else 'libpycpdf.so'
pycpdflib.loadDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               '..', dll))

#We will take the input hello.pdf and repeat it three times
mergepdf = pycpdflib.fromFile('../hello.pdf', '')

#The list of PDFs to merge
pdfs = [mergepdf, mergepdf, mergepdf]

#Merge them
merged = pycpdflib.mergeSimple(pdfs)

#Write output
pycpdflib.toFile(merged, 'merged.pdf', False, False)
