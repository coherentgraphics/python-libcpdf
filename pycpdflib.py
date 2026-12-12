"""Pycpdflib: a python interface to cpdf.

Before using the library, you must load the libpycpdf and libcpdf DLLs. This is
achieved with the pycpdflib.loadDLL function, given the full path of the
libpycpdf DLL. Keep libcpdf in the same directory as libpycpdf.  """

"""
Loading the libpypcdf and libcpdf DLLs
--------------------------------------

Before using the library, you must load the ``libpycpdf`` and ``libcpdf`` DLLs.
This is achieved with the ``pycpdflib.loadDLL`` function, given the full path
of the ``libpycpdf`` DLL, for example:

    pycpdflib.loadDLL('/path/to/libpycpdf.so')

Keep ``libcpdf`` in the same directory as ``libpycpdf``, so that ``libpycpdf``
can find it. On Windows, this works with Python 3.8 or later, without needing
``os.add_dll_directory``. On macOS and Linux, it requires a ``libpycpdf`` built
to look in its own directory (as ``unixbuild`` does, using ``@loader_path`` or
``$ORIGIN``). Otherwise, ``libcpdf.so`` must be installed where the system
looks for libraries: the location recorded in ``libpycpdf.so`` on macOS (see
``otool -L``), or a directory in ``LD_LIBRARY_PATH`` on Linux.

Conventions
-----------

Any function may raise the exception ``CPDFError``, carrying a string
describing the error.

Text arguments and results are in UTF8.

Data arguments and results are of type ``bytes``.

Units are in PDF points (1/72 inch).

Angles are in degrees.

Functions which return lists of things return lists of numbers, strings, or
tuples whose fields are described with each function.

Page ranges
-----------

Functions which operate on some of the pages of a document take a page range,
called ``r``: a string such as "1-12,18-end", interpreted with respect to the
document in question. For convenience, a list of page numbers such as [1, 2, 6]
may be given instead. Here is the syntax:

* A range must contain no spaces.

* A dash (-) defines ranges, e.g. 1-5 or 6-3.

* A comma (,) allows one to specify several ranges, e.g. 1-2,4-5.

* The word end represents the last page number.

* The words odd and even can be used in place of or at the end of a page range
  to restrict to just the odd or even pages.

* The words portrait and landscape can be used in place of or at the end of a
  page range to restrict to just those pages which are portrait or landscape.
  Note that the meaning of "portrait" and "landscape" does not take account of
  any viewing rotation in place (use upright first, if required). A page with
  equal width and height is considered neither portrait nor landscape.

* The word reverse is the same as end-1.

* The word all is the same as 1-end.

* A tilde (~) defines a page number counting from the end of the document
  rather than the beginning. Page ~1 is the last page, ~2 the penultimate page
  etc.

A range which refers to pages which do not exist in the document is an error.
Use parsePagespec to find the page numbers a range describes, and
validatePagespec to check its syntax.

Built-in values
---------------

Paper sizes:

a0portrait a1portrait a2portrait a3portrait a4portrait a5portrait a0landscape
a1landscape a2landscape a3landscape a4landscape a5landscape usletterportrait
usletterlandscape uslegalportrait uslegallandscape

Permissions:

noEdit noPrint noCopy noAnnot noForms noExtract noAssemble noHqPrint

Encryption methods:

pdf40bit pdf128bit aes128bitfalse aes128bittrue aes256bitfalse aes256bittrue
aes256bitisofalse aes256bitisotrue

Positions:

Positions with two numbers in a tuple e.g (posLeft, 10.0, 20.0)

posCentre posLeft posRight

Positions with one number in a tuple e.g (top, 5.0)

top topLeft topRight left bottomLeft bottomRight right

Positions with no numbers e.g diagonal

diagonal reverseDiagonal

Fonts:

timesRoman timesBold timesItalic timesBoldItalic helvetica helveticaBold
helveticaOblique helveticaBoldOblique courier courierBold courierOblique
courierBoldOblique

Justification:

leftJustify centreJustify rightJustify

Page layouts:

singlePage oneColumn twoColumnLeft twoColumnRight twoPageLeft twoPageRight

Page modes:

useNone useOutlines useThumbs useOC useAttachments

Page label styles:

decimalArabic uppercaseRoman lowercaseRoman uppercaseLetters lowercaseLetters
noLabelPrefixOnly

PDF/UA subformats:

PDFUA1 PDFUA2

Line cap types:

capButt capRound capSquare

Line join types:

joinMiter joinRound joinBevel
"""


from ctypes import *
import os
import sys


class _NotLoaded:
    """Stands in for the DLL until loadDLL is called."""

    def __getattr__(self, name):
        raise CPDFError('pycpdflib.loadDLL must be called before using '
                        'pycpdflib')


libc = _NotLoaded()
_dll_loaded = False

# CHAPTER 0. Preliminaries


class Pdf:
    """The type of PDF documents."""
    pdf = -1

    def __init__(self, pdfnum):
        self.pdf = pdfnum

    def __del__(self):
        if self.pdf > 0 and _dll_loaded:
            libc.pycpdf_deletePdf(self.pdf)


# The C signature of each function in libpycpdf, as (restype, argtypes).
# Strings are passed and returned as c_char_p, buffers and arrays returned by
# libcpdf as c_void_p, which are copied and then freed with pycpdf_free.
_sigs = {
    'startup': (c_int, [c_void_p]),
    'lastError': (c_int, []),
    'lastErrorString': (c_char_p, []),
    'clearError': (None, []),
    'version': (c_char_p, []),
    'setFast': (None, []),
    'setSlow': (None, []),
    'embedStd14': (None, [c_int]),
    'embedStd14Dir': (None, [c_char_p]),
    'setProcessStructTrees': (None, [c_int]),
    'free': (None, [c_void_p]),
    'onExit': (None, []),
    'fromFile': (c_int, [c_char_p, c_char_p]),
    'fromFileLazy': (c_int, [c_char_p, c_char_p]),
    'fromMemory': (c_int, [c_void_p, c_int, c_char_p]),
    'fromMemoryLazy': (c_int, [c_void_p, c_int, c_char_p]),
    'deletePdf': (None, [c_int]),
    'replacePdf': (None, [c_int, c_int]),
    'enumeratePDFs': (c_void_p, [POINTER(c_int)]),
    'ptOfCm': (c_double, [c_double]),
    'ptOfMm': (c_double, [c_double]),
    'ptOfIn': (c_double, [c_double]),
    'cmOfPt': (c_double, [c_double]),
    'mmOfPt': (c_double, [c_double]),
    'inOfPt': (c_double, [c_double]),
    'parsePagespec': (c_void_p, [c_int, c_char_p, POINTER(c_int)]),
    'validatePagespec': (c_int, [c_char_p]),
    'pages': (c_int, [c_int]),
    'pagesFast': (c_int, [c_char_p, c_char_p]),
    'toFile': (None, [c_int, c_char_p, c_int, c_int]),
    'toFileExt': (None, [c_int, c_char_p, c_int, c_int, c_int, c_int, c_int]),
    'toMemory': (c_void_p, [c_int, c_int, c_int, POINTER(c_int)]),
    'toMemoryExt': (
        c_void_p, [
            c_int, c_int, c_int, c_int, c_int, c_int, POINTER(c_int)]),
    'pagesFastMemory': (c_int, [c_char_p, c_void_p, c_int]),
    'isEncrypted': (c_int, [c_int]),
    'decryptPdf': (None, [c_int, c_char_p]),
    'decryptPdfOwner': (None, [c_int, c_char_p]),
    'toFileEncrypted': (
        None, [
            c_int, c_int, POINTER(c_int), c_int, c_char_p, c_char_p, c_int,
            c_int, c_char_p]),
    'toFileEncryptedExt': (
        None, [
            c_int, c_int, POINTER(c_int), c_int, c_char_p, c_char_p, c_int,
            c_int, c_int, c_int, c_int, c_char_p]),
    'toMemoryEncrypted': (
        c_void_p, [
            c_int, c_int, POINTER(c_int), c_int, c_char_p, c_char_p, c_int,
            c_int, POINTER(c_int)]),
    'toMemoryEncryptedExt': (
        c_void_p, [
            c_int, c_int, POINTER(c_int), c_int, c_char_p, c_char_p, c_int,
            c_int, c_int, c_int, c_int, POINTER(c_int)]),
    'hasPermission': (c_int, [c_int, c_int]),
    'encryptionKind': (c_int, [c_int]),
    'numberRevisions': (c_int, [c_char_p]),
    'fromFileRevision': (c_int, [c_char_p, c_char_p, c_int]),
    'setToolPath': (None, [c_char_p, c_char_p]),
    'loadFont': (None, [c_char_p, c_char_p]),
    'mergeSimple': (c_int, [POINTER(c_int), c_int]),
    'merge': (c_int, [POINTER(c_int), c_int, c_int, c_int]),
    'mergeSame': (
        c_int, [
            POINTER(c_int), c_int, c_int, c_int, POINTER(c_char_p)]),
    'selectPages': (c_int, [c_int, c_char_p]),
    'splitOnBookmarks': (c_void_p, [c_int, c_int, POINTER(c_int)]),
    'scalePages': (None, [c_int, c_char_p, c_double, c_double]),
    'scaleToFit': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_int]),
    'scaleToFitPaper': (None, [c_int, c_char_p, c_int, c_double, c_int]),
    'scaleContents': (
        None, [
            c_int, c_char_p, c_int, c_double, c_double, c_double]),
    'shiftContents': (None, [c_int, c_char_p, c_double, c_double]),
    'shiftBoxes': (None, [c_int, c_char_p, c_double, c_double]),
    'rotate': (None, [c_int, c_char_p, c_int]),
    'rotateBy': (None, [c_int, c_char_p, c_int]),
    'rotateContents': (None, [c_int, c_char_p, c_double]),
    'upright': (None, [c_int, c_char_p]),
    'hFlip': (None, [c_int, c_char_p]),
    'vFlip': (None, [c_int, c_char_p]),
    'crop': (None, [c_int, c_char_p, c_double, c_double, c_double, c_double]),
    'removeCrop': (None, [c_int, c_char_p]),
    'removeTrim': (None, [c_int, c_char_p]),
    'removeArt': (None, [c_int, c_char_p]),
    'removeBleed': (None, [c_int, c_char_p]),
    'trimMarks': (None, [c_int, c_char_p]),
    'showBoxes': (None, [c_int, c_char_p]),
    'hardBox': (None, [c_int, c_char_p, c_char_p]),
    'copyBox': (None, [c_int, c_char_p, c_char_p, c_char_p, c_int]),
    'centerToFit': (None, [c_int, c_char_p, c_double, c_double]),
    'centerToFitPaper': (None, [c_int, c_char_p, c_int]),
    'stretch': (None, [c_int, c_char_p, c_double, c_double]),
    'compress': (None, [c_int]),
    'decompress': (None, [c_int]),
    'squeezeInMemory': (None, [c_int]),
    'getBookmarks': (c_void_p, [c_int, POINTER(c_int)]),
    'setBookmarks': (None, [c_int, c_void_p, c_int]),
    'getBookmarksJSON': (c_void_p, [c_int, c_int, POINTER(c_int)]),
    'setBookmarksJSON': (None, [c_int, c_void_p, c_int]),
    'bookmarksOpenToLevel': (None, [c_int, c_int]),
    'tableOfContents': (
        None, [
            c_int, c_char_p, c_double, c_char_p, c_int, c_int]),
    'presentation': (
        None, [
            c_int, c_char_p, c_char_p, c_double, c_int, c_int, c_int,
            c_double]),
    'stampOn': (None, [c_int, c_int, c_char_p]),
    'stampUnder': (None, [c_int, c_int, c_char_p]),
    'stampExtended': (
        None, [
            c_int, c_int, c_char_p, c_int, c_int, c_int, c_double, c_double,
            c_char_p]),
    'combinePages': (c_int, [c_int, c_int, c_int, c_int]),
    'addRectangle': (
        None, [
            c_int, c_char_p, c_double, c_double, c_int, c_double, c_double,
            c_double, c_double, c_double, c_int, c_double, c_double, c_char_p,
            c_int]),
    'addText': (
        None, [
            c_int, c_int, c_char_p, c_char_p, c_int, c_double, c_double,
            c_double, c_int, c_int, c_char_p, c_double, c_double, c_double,
            c_double, c_int, c_char_p, c_int, c_double, c_int, c_int, c_int,
            c_int, c_int, c_char_p, c_double]),
    'addTextSimple': (
        None, [
            c_int, c_char_p, c_char_p, c_int, c_double, c_double, c_char_p,
            c_double]),
    'removeText': (None, [c_int, c_char_p]),
    'textWidth': (c_int, [c_char_p, c_char_p]),
    'addContent': (None, [c_char_p, c_int, c_int, c_char_p]),
    'stampAsXObject': (c_char_p, [c_int, c_char_p, c_int]),
    'padBefore': (None, [c_int, c_char_p]),
    'padAfter': (None, [c_int, c_char_p]),
    'padEvery': (None, [c_int, c_int]),
    'padMultiple': (None, [c_int, c_int]),
    'padMultipleBefore': (None, [c_int, c_int]),
    'impose': (
        None, [
            c_int, c_double, c_double, c_int, c_int, c_int, c_int, c_int,
            c_double, c_double, c_double]),
    'chop': (None, [c_int, c_char_p, c_int, c_int, c_int, c_int, c_int]),
    'chopH': (None, [c_int, c_char_p, c_int, c_double]),
    'chopV': (None, [c_int, c_char_p, c_int, c_double]),
    'twoUp': (None, [c_int]),
    'twoUpStack': (None, [c_int]),
    'annotationsJSON': (
        c_void_p, [
            c_int, c_char_p, c_char_p, c_char_p, POINTER(c_int)]),
    'removeAnnotations': (None, [c_int, c_char_p, c_char_p, c_char_p]),
    'setAnnotationsJSON': (None, [c_int, c_void_p, c_int]),
    'flattenAnnotations': (None, [c_int, c_char_p, c_char_p, c_char_p]),
    'copyAnnotations': (None, [c_int, c_int, c_char_p]),
    'addRedactionAnnotation': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_double, c_char_p,
            c_char_p, c_double]),
    'isLinearized': (c_int, [c_char_p]),
    'hasObjectStreams': (c_int, [c_int]),
    'id1': (c_char_p, [c_int]),
    'id2': (c_char_p, [c_int]),
    'hasAcroForm': (c_int, [c_int]),
    'getSubformats': (c_void_p, [c_int, POINTER(c_int)]),
    'getVersion': (c_int, [c_int]),
    'getMajorVersion': (c_int, [c_int]),
    'getTitle': (c_char_p, [c_int]),
    'getAuthor': (c_char_p, [c_int]),
    'getSubject': (c_char_p, [c_int]),
    'getKeywords': (c_char_p, [c_int]),
    'getCreator': (c_char_p, [c_int]),
    'getProducer': (c_char_p, [c_int]),
    'getCreationDate': (c_char_p, [c_int]),
    'getModificationDate': (c_char_p, [c_int]),
    'getTitleXMP': (c_char_p, [c_int]),
    'getAuthorXMP': (c_char_p, [c_int]),
    'getSubjectXMP': (c_char_p, [c_int]),
    'getKeywordsXMP': (c_char_p, [c_int]),
    'getCreatorXMP': (c_char_p, [c_int]),
    'getProducerXMP': (c_char_p, [c_int]),
    'getCreationDateXMP': (c_char_p, [c_int]),
    'getModificationDateXMP': (c_char_p, [c_int]),
    'setTitle': (None, [c_int, c_char_p]),
    'setAuthor': (None, [c_int, c_char_p]),
    'setSubject': (None, [c_int, c_char_p]),
    'setKeywords': (None, [c_int, c_char_p]),
    'setCreator': (None, [c_int, c_char_p]),
    'setProducer': (None, [c_int, c_char_p]),
    'setCreationDate': (None, [c_int, c_char_p]),
    'setModificationDate': (None, [c_int, c_char_p]),
    'setTitleXMP': (None, [c_int, c_char_p]),
    'setAuthorXMP': (None, [c_int, c_char_p]),
    'setSubjectXMP': (None, [c_int, c_char_p]),
    'setKeywordsXMP': (None, [c_int, c_char_p]),
    'setCreatorXMP': (None, [c_int, c_char_p]),
    'setProducerXMP': (None, [c_int, c_char_p]),
    'setCreationDateXMP': (None, [c_int, c_char_p]),
    'setModificationDateXMP': (None, [c_int, c_char_p]),
    'getDateComponents': (
        None, [
            c_char_p, POINTER(c_int), POINTER(c_int), POINTER(c_int),
            POINTER(c_int), POINTER(c_int), POINTER(c_int), POINTER(c_int),
            POINTER(c_int)]),
    'dateStringOfComponents': (
        c_char_p, [
            c_int, c_int, c_int, c_int, c_int, c_int, c_int, c_int]),
    'getPageRotation': (c_int, [c_int, c_int]),
    'numAnnots': (c_int, [c_int, c_int]),
    'hasBox': (c_int, [c_int, c_int, c_char_p]),
    'getMediaBox': (
        None, [
            c_int, c_int, POINTER(c_double), POINTER(c_double),
            POINTER(c_double), POINTER(c_double)]),
    'getCropBox': (
        None, [
            c_int, c_int, POINTER(c_double), POINTER(c_double),
            POINTER(c_double), POINTER(c_double)]),
    'getTrimBox': (
        None, [
            c_int, c_int, POINTER(c_double), POINTER(c_double),
            POINTER(c_double), POINTER(c_double)]),
    'getArtBox': (
        None, [
            c_int, c_int, POINTER(c_double), POINTER(c_double),
            POINTER(c_double), POINTER(c_double)]),
    'getBleedBox': (
        None, [
            c_int, c_int, POINTER(c_double), POINTER(c_double),
            POINTER(c_double), POINTER(c_double)]),
    'setMediaBox': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_double]),
    'setCropBox': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_double]),
    'setTrimBox': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_double]),
    'setArtBox': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_double]),
    'setBleedBox': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_double]),
    'pageInfoJSON': (c_void_p, [c_int, POINTER(c_int)]),
    'markTrapped': (None, [c_int]),
    'markUntrapped': (None, [c_int]),
    'markTrappedXMP': (None, [c_int]),
    'markUntrappedXMP': (None, [c_int]),
    'setPageLayout': (None, [c_int, c_int]),
    'getPageLayout': (c_int, [c_int]),
    'setPageMode': (None, [c_int, c_int]),
    'getPageMode': (c_int, [c_int]),
    'hideToolbar': (None, [c_int, c_int]),
    'getHideToolbar': (c_int, [c_int]),
    'hideMenubar': (None, [c_int, c_int]),
    'getHideMenubar': (c_int, [c_int]),
    'hideWindowUi': (None, [c_int, c_int]),
    'getHideWindowUi': (c_int, [c_int]),
    'fitWindow': (None, [c_int, c_int]),
    'getFitWindow': (c_int, [c_int]),
    'centerWindow': (None, [c_int, c_int]),
    'getCenterWindow': (c_int, [c_int]),
    'displayDocTitle': (None, [c_int, c_int]),
    'getDisplayDocTitle': (c_int, [c_int]),
    'nonFullScreenPageMode': (None, [c_int, c_int]),
    'getNonFullScreenPageMode': (c_int, [c_int]),
    'openAtPage': (None, [c_int, c_int, c_int]),
    'openAtPageCustom': (None, [c_int, c_char_p]),
    'setMetadataFromFile': (None, [c_int, c_char_p]),
    'setMetadataFromByteArray': (None, [c_int, c_void_p, c_int]),
    'getMetadata': (c_void_p, [c_int, POINTER(c_int)]),
    'removeMetadata': (None, [c_int]),
    'createMetadata': (None, [c_int]),
    'setMetadataDate': (None, [c_int, c_char_p]),
    'addPageLabels': (None, [c_int, c_int, c_char_p, c_int, c_char_p, c_int]),
    'removePageLabels': (None, [c_int]),
    'getPageLabelStringForPage': (c_char_p, [c_int, c_int]),
    'getPageLabels': (c_void_p, [c_int, POINTER(c_int)]),
    'compositionJSON': (c_void_p, [c_int, c_int, POINTER(c_int)]),
    'setLanguage': (None, [c_int, c_char_p]),
    'getLanguage': (c_char_p, [c_int]),
    'removeAllMetadata': (None, [c_int]),
    'addPageLabelsJSON': (None, [c_int, c_void_p, c_int]),
    'signatureInfoJSON': (c_void_p, [c_int, POINTER(c_int)]),
    'attachFile': (None, [c_char_p, c_int]),
    'attachFileToPage': (None, [c_char_p, c_int, c_int]),
    'attachFileFromMemory': (None, [c_void_p, c_int, c_char_p, c_int]),
    'attachFileToPageFromMemory': (
        None, [
            c_void_p, c_int, c_char_p, c_int, c_int]),
    'removeAttachedFiles': (None, [c_int]),
    'getAttachments': (c_void_p, [c_int, POINTER(c_int)]),
    'attachFileExtended': (None, [c_char_p, c_int, c_int, c_char_p, c_char_p]),
    'attachmentsJSON': (c_void_p, [c_int, c_int, POINTER(c_int)]),
    'addAttachmentsJSON': (None, [c_int, c_void_p, c_int]),
    'getImages': (c_void_p, [c_int, c_int, POINTER(c_int)]),
    'getImageResolution': (c_void_p, [c_int, c_double, c_int, POINTER(c_int)]),
    'imageResolutionJSON': (
        c_void_p, [
            c_int, POINTER(c_int), c_double, c_int]),
    'imagesJSON': (c_void_p, [c_int, c_int, POINTER(c_int)]),
    'extractImages': (None, [c_int, c_char_p, c_char_p, c_int, c_int]),
    'extractSingleImage': (None, [c_int, c_int, c_char_p, c_int]),
    'processImages': (
        None, [
            c_int, c_char_p, c_double, c_double, c_double, c_char_p, c_double,
            c_double, c_double, c_double, c_int]),
    'rasterize': (None, [c_int, c_char_p, c_char_p, c_double]),
    'outputImages': (None, [c_int, c_char_p, c_char_p, c_char_p, c_double]),
    'getFonts': (c_void_p, [c_int, POINTER(c_int)]),
    'fontsJSON': (c_void_p, [c_int, POINTER(c_int)]),
    'removeFonts': (None, [c_int]),
    'copyFont': (None, [c_int, c_int, c_char_p, c_int, c_char_p]),
    'getMissingFonts': (c_void_p, [c_int, c_char_p, POINTER(c_int)]),
    'embedMissingFonts': (None, [c_char_p, c_char_p]),
    'extractFontFile': (c_void_p, [c_int, c_int, c_char_p, POINTER(c_int)]),
    'getFontTable': (c_void_p, [c_int, c_int, c_char_p, POINTER(c_int)]),
    'JSONUTF8': (None, [c_int]),
    'outputJSON': (None, [c_char_p, c_int, c_int, c_int, c_int]),
    'outputJSONMemory': (
        c_void_p, [
            c_int, c_int, c_int, c_int, POINTER(c_int)]),
    'fromJSON': (c_int, [c_char_p]),
    'fromJSONMemory': (c_int, [c_void_p, c_int]),
    'pageContentJSON': (c_void_p, [c_int, c_char_p, POINTER(c_int)]),
    'getOCGList': (c_void_p, [c_int, POINTER(c_int)]),
    'OCGRename': (None, [c_int, c_char_p, c_char_p]),
    'OCGOrderAll': (None, [c_int]),
    'OCGRemove': (None, [c_int]),
    'OCGReplace': (None, [c_int, c_char_p]),
    'OCGCoalesce': (None, [c_int]),
    'blankDocument': (c_int, [c_double, c_double, c_int]),
    'blankDocumentPaper': (c_int, [c_int, c_int]),
    'textToPDF': (
        c_int, [
            c_double, c_double, c_char_p, c_double, c_double, c_double,
            c_double, c_double, c_char_p]),
    'textToPDFMemory': (
        c_int, [
            c_double, c_double, c_char_p, c_double, c_double, c_double,
            c_double, c_double, c_void_p, c_int]),
    'textToPDFPaper': (
        c_int, [
            c_int, c_char_p, c_double, c_double, c_double, c_double, c_double,
            c_char_p]),
    'textToPDFPaperMemory': (
        c_int, [
            c_int, c_char_p, c_double, c_double, c_double, c_double, c_double,
            c_void_p, c_int]),
    'fromPNG': (c_int, [c_char_p]),
    'fromPNGMemory': (c_int, [c_void_p, c_int]),
    'fromJPEG': (c_int, [c_char_p]),
    'fromJPEGMemory': (c_int, [c_void_p, c_int]),
    'blankDocumentPDFUA': (c_int, [c_int, c_char_p, c_int, c_int]),
    'portfolio': (
        None, [
            c_int, POINTER(c_char_p), POINTER(c_char_p), POINTER(c_char_p),
            c_int]),
    'drawBegin': (None, []),
    'drawEnd': (None, [c_int, c_char_p]),
    'drawEndExtended': (None, [c_int, c_char_p, c_int, c_int, c_char_p]),
    'drawRect': (None, [c_double, c_double, c_double, c_double]),
    'drawTo': (None, [c_double, c_double]),
    'drawLine': (None, [c_double, c_double]),
    'drawBez': (
        None, [
            c_double, c_double, c_double, c_double, c_double, c_double]),
    'drawBez23': (None, [c_double, c_double, c_double, c_double]),
    'drawBez13': (None, [c_double, c_double, c_double, c_double]),
    'drawCircle': (None, [c_double, c_double, c_double]),
    'drawStroke': (None, []),
    'drawFill': (None, []),
    'drawFillEo': (None, []),
    'drawStrokeFill': (None, []),
    'drawStrokeFillEo': (None, []),
    'drawClose': (None, []),
    'drawClip': (None, []),
    'drawClipEo': (None, []),
    'drawStrokeColGrey': (None, [c_double]),
    'drawStrokeColRGB': (None, [c_double, c_double, c_double]),
    'drawStrokeColCYMK': (None, [c_double, c_double, c_double, c_double]),
    'drawFillColGrey': (None, [c_double]),
    'drawFillColRGB': (None, [c_double, c_double, c_double]),
    'drawFillColCYMK': (None, [c_double, c_double, c_double, c_double]),
    'drawThick': (None, [c_double]),
    'drawCap': (None, [c_int]),
    'drawJoin': (None, [c_int]),
    'drawMiter': (None, [c_double]),
    'drawDash': (None, [c_char_p]),
    'drawPush': (None, []),
    'drawPop': (None, []),
    'drawMatrix': (
        None, [
            c_double, c_double, c_double, c_double, c_double, c_double]),
    'drawMTrans': (None, [c_double, c_double]),
    'drawMRot': (None, [c_double, c_double, c_double]),
    'drawMScale': (None, [c_double, c_double, c_double, c_double]),
    'drawMShearX': (None, [c_double, c_double, c_double]),
    'drawMShearY': (None, [c_double, c_double, c_double]),
    'drawXObjBBox': (None, [c_double, c_double, c_double, c_double]),
    'drawXObj': (None, [c_char_p]),
    'drawEndXObj': (None, []),
    'drawUse': (None, [c_char_p]),
    'drawJPEG': (None, [c_char_p, c_char_p]),
    'drawJPEGMemory': (None, [c_char_p, c_void_p, c_int]),
    'drawPNG': (None, [c_char_p, c_char_p]),
    'drawPNGMemory': (None, [c_char_p, c_void_p, c_int]),
    'drawImage': (None, [c_char_p]),
    'drawFillOpacity': (None, [c_double]),
    'drawStrokeOpacity': (None, [c_double]),
    'drawBT': (None, []),
    'drawET': (None, []),
    'drawFont': (None, [c_char_p]),
    'drawFontSize': (None, [c_double]),
    'drawText': (None, [c_char_p]),
    'drawSText': (None, [c_char_p]),
    'drawLeading': (None, [c_double]),
    'drawCharSpace': (None, [c_double]),
    'drawWordSpace': (None, [c_double]),
    'drawTextScale': (None, [c_double]),
    'drawRenderMode': (None, [c_int]),
    'drawRise': (None, [c_double]),
    'drawNL': (None, []),
    'drawNewPage': (None, []),
    'draft': (None, [c_int, c_char_p, c_int]),
    'removeAllText': (None, [c_int, c_char_p]),
    'blackText': (None, [c_int, c_char_p]),
    'blackLines': (None, [c_int, c_char_p]),
    'blackFills': (None, [c_int, c_char_p]),
    'revealText': (None, [c_int, c_char_p]),
    'getSpotColours': (c_void_p, [c_int, POINTER(c_int)]),
    'thinLines': (None, [c_int, c_char_p, c_double]),
    'copyId': (None, [c_int, c_int]),
    'removeId': (None, [c_int]),
    'setVersion': (None, [c_int, c_int]),
    'setFullVersion': (None, [c_int, c_int, c_int]),
    'removeDictEntry': (None, [c_int, c_char_p]),
    'removeDictEntrySearch': (None, [c_int, c_char_p, c_char_p]),
    'replaceDictEntry': (None, [c_int, c_char_p, c_char_p]),
    'replaceDictEntrySearch': (None, [c_int, c_char_p, c_char_p, c_char_p]),
    'getDictEntries': (c_void_p, [c_int, c_char_p, POINTER(c_int)]),
    'removeClipping': (None, [c_int, c_char_p]),
    'removeJavaScript': (None, [c_int]),
    'removeArticleThreads': (None, [c_int]),
    'removePagePiece': (None, [c_int]),
    'removeSearchIndex': (None, [c_int]),
    'removeOutputIntents': (None, [c_int]),
    'removeWebCapture': (None, [c_int]),
    'removeProcsets': (None, [c_int]),
    'removeAcroForm': (None, [c_int]),
    'removeThumbnails': (None, [c_int]),
    'removePageComments': (None, [c_int]),
    'containsJavaScript': (c_int, [c_int]),
    'sanitize': (None, [c_int]),
    'removeMarkedContent': (None, [c_int, c_char_p]),
    'getObjJSON': (c_void_p, [c_int, c_char_p, POINTER(c_int)]),
    'replaceObj': (None, [c_int, c_char_p, c_char_p]),
    'removeObj': (None, [c_int, c_char_p]),
    'extractStream': (c_void_p, [c_int, c_char_p, c_int, POINTER(c_int)]),
    'replaceStream': (None, [c_int, c_char_p, c_char_p]),
    'verifyJSON': (c_void_p, [c_int, c_char_p, POINTER(c_int)]),
    'markAs': (None, [c_int, c_int]),
    'removeMark': (None, [c_int]),
    'extractStructTree': (c_void_p, [c_int, POINTER(c_int)]),
    'replaceStructTree': (None, [c_int, c_void_p, c_int]),
    'removeStructTree': (None, [c_int]),
    'markAsArtifact': (None, [c_int]),
    'redactReset': (None, []),
    'redactSetSpecs': (
        None, [
            c_char_p, c_char_p, c_char_p, c_char_p, c_char_p]),
    'redactSetLinkSpecs': (None, [c_char_p, c_char_p, c_char_p]),
    'redactSetAppearance': (
        None, [
            c_int, c_double, c_double, c_double, c_int, c_double, c_double,
            c_int]),
    'redactSetInvert': (None, [c_int]),
    'redactSetApplyAppearance': (None, [c_int]),
    'redactSetSanitize': (None, [c_int]),
    'redactPages': (None, [c_int, c_char_p]),
    'redactShape': (None, [c_int, c_char_p, c_char_p]),
    'redactApply': (None, [c_int, c_char_p]),
    'redactApplyType': (None, [c_int, c_char_p, c_char_p]),
    'showBoundingBoxes': (None, [c_int, c_char_p]),
}


def loadDLL(f):
    """Load the libpycpdf DLL from a given file, and set up pycpdflib. Must be
    called prior to using any other function in the library. Calling it again
    has no effect.

    Give the full path of libpycpdf, and keep libcpdf in the same directory,
    so that libpycpdf can find it. (On Windows, this works for any DLL with
    Python 3.8 or later. On macOS and Linux it requires libpycpdf to have been
    built to look in its own directory, as unixbuild does.)"""
    global libc, _dll_loaded
    if _dll_loaded:
        return
    # A path, rather than a bare name, is what makes Windows look for
    # libcpdf.dll next to libpycpdf.dll.
    if os.path.exists(f):
        f = os.path.abspath(f)
    dll = CDLL(f)
    for name, (restype, argtypes) in _sigs.items():
        fn = getattr(dll, 'pycpdf_' + name)
        fn.restype = restype
        fn.argtypes = argtypes
    # libcpdf does not use the command line, but the OCaml runtime needs an
    # argv, which it copies. On Windows, the runtime takes wide strings.
    if sys.platform == 'win32':
        argv = (c_wchar_p * 2)('pycpdflib', None)
    else:
        argv = (c_char_p * 2)(b'pycpdflib', None)
    dll.pycpdf_startup(argv)
    libc = dll
    _dll_loaded = True
    checkerror()


def range_arg(r):
    """Convert a page range argument, which is either a string such as
    "1-3,end" or a list of page numbers, to the form libcpdf expects. Not used
    directly."""
    if isinstance(r, str):
        return str.encode(r)
    return str.encode(','.join(str(int(x)) for x in r))


def string_result(s):
    """Check for an error, then decode a string returned by libcpdf. Not used
    directly."""
    checkerror()
    return '' if s is None else s.decode()


def buffer_result(data, length):
    """Check for an error, then copy a buffer returned by libcpdf to a bytes
    object, freeing the original. Not used directly."""
    checkerror()
    if not data:
        return b''
    r = string_at(data, length.value)
    libc.pycpdf_free(data)
    return r


def array_result(data, length, ctype, convert):
    """Check for an error, then convert an array of length elements of a given
    ctypes type returned by libcpdf to a list, using convert on each element,
    freeing the original. Not used directly."""
    checkerror()
    if not data:
        return []
    arr = cast(data, POINTER(ctype))
    r = [convert(arr[i]) for i in range(length.value)]
    libc.pycpdf_free(data)
    return r


def strings_result(data, length):
    """As array_result, for an array of strings. Not used directly."""
    return array_result(data, length, c_char_p, lambda s: s.decode())


def ints_result(data, length):
    """As array_result, for an array of integers. Not used directly."""
    return array_result(data, length, c_int, lambda i: i)


def strings_arg(l):
    """Convert a list of strings to a C array of strings, or None to NULL. Not
    used directly."""
    if l is None:
        return None
    return (c_char_p * len(l))(*[str.encode(s) for s in l])


class CPDFError(Exception):
    """Any function may raise an exception CPDFError, carrying a string
    describing what went wrong."""

    def __init__(self, message):
        self.message = message
        super().__init__(self.message)


def lastError():
    """Return the last error. Not usually used directly, since pycpdflib
    functions raise exceptions."""
    return libc.pycpdf_lastError()


def lastErrorString():
    """Return the last error string. Not usually used directly, since pycpdflib
    functions raise exceptions."""
    return libc.pycpdf_lastErrorString().decode()


def checkerror():
    """Raise an exception if the last function call resulted in an error. Not
    used directly, since pycpdflib functions will raise the exception
    directly."""
    if lastError() != 0:
        s = lastErrorString()
        clearError()
        raise CPDFError(s)


def version():
    """Return the version number of the pycpdflib library."""
    v = string_result(libc.pycpdf_version())
    checkerror()
    return v


def setFast():
    """Set fast mode. Some operations have a fast mode. The default is 'slow'
    mode, which works even on old-fashioned files. For more details, see
    section 1.13 of the CPDF manual. This function sets the mode globally."""
    libc.pycpdf_setFast()
    checkerror()


def setSlow():
    """Set slow mode. Some operations have a fast mode. The default is 'slow'
    mode, which works even on old-fashioned files. For more details, see
    section 1.13 of the CPDF manual. This function sets the mode globally."""
    libc.pycpdf_setSlow()
    checkerror()


def embedStd14(embed):
    """Calling this function with a true argument sets embedding for the
    Standard 14 fonts.  You must also set the directory to load them from with
    the embedStd14Dir function. Default value: False."""
    libc.pycpdf_embedStd14(embed)
    checkerror()


def embedStd14Dir(d):
    """Set the directory to load Standard 14 fonts for embedding."""
    libc.pycpdf_embedStd14Dir(str.encode(d))
    checkerror()


def setProcessStructTrees(b):
    """Calling this function with a True argument makes operations which can
    do so (stamping, combining pages, imposition, adding text, tables of
    contents, text-to-PDF, image-to-PDF) preserve or create PDF/UA structure
    trees, as cpdf's -process-struct-trees. Default: False."""
    libc.pycpdf_setProcessStructTrees(b)
    checkerror()


def clearError():
    """Clear the current error state."""
    libc.pycpdf_clearError()
    checkerror()


def onExit():
    """A debug function which prints some information about
    resource usage. This can be used to detect if PDFs or ranges are being
    deallocated properly."""
    libc.pycpdf_onExit()
    checkerror()

# CHAPTER 1. Basics


def fromFile(filename, userpw):
    """Load a PDF file from a given file.  Supply a user password (possibly
    blank) in case the file is encrypted. It won't be decrypted, but sometimes
    the password is needed just to load the file."""
    pdf = Pdf(libc.pycpdf_fromFile(str.encode(filename), str.encode(userpw)))
    checkerror()
    return pdf


def fromFileLazy(filename, userpw):
    """Load a PDF from a file, doing only minimal parsing. The objects will be
    read and parsed when they are actually needed.  Use this when the whole
    file won't be required. Also supply a user password (possibly blank) in
    case the file is encrypted. It won't be decrypted, but sometimes the
    password is needed just to load the file."""
    pdf = Pdf(libc.pycpdf_fromFileLazy(
        str.encode(filename), str.encode(userpw)))
    checkerror()
    return pdf


def fromMemory(data, userpw):
    """Load a file from a byte array and the user password (blank if none)."""
    pdf = Pdf(libc.pycpdf_fromMemory(data, len(data), str.encode(userpw)))
    checkerror()
    return pdf


def fromMemoryLazy(data, userpw):
    """Load a file from from a byte array and the user password (blank if
    none), but lazily like fromFileLazy."""
    pdf = Pdf(libc.pycpdf_fromMemoryLazy(data, len(data), str.encode(userpw)))
    checkerror()
    return pdf


def enumeratePDFs():
    """Return the numbers of the PDFs currently allocated in libcpdf. For
    debug."""
    n = c_int()
    data = libc.pycpdf_enumeratePDFs(byref(n))
    return ints_result(data, n)


def ptOfCm(i):
    """Convert a figure in centimetres to points (72 points to 1 inch)."""
    r = libc.pycpdf_ptOfCm(i)
    checkerror()
    return r


def ptOfMm(i):
    """Convert a figure in millimetres to points (72 points to 1 inch)."""
    r = libc.pycpdf_ptOfMm(i)
    checkerror()
    return r


def ptOfIn(i):
    """Convert a figure in inches to points (72 points to 1 inch)."""
    r = libc.pycpdf_ptOfIn(i)
    checkerror()
    return r


def cmOfPt(i):
    """Convert a figure in points to centimetres (72 points to 1 inch)."""
    r = libc.pycpdf_cmOfPt(i)
    checkerror()
    return r


def mmOfPt(i):
    """Convert a figure in points to millimetres (72 points to 1 inch)."""
    r = libc.pycpdf_mmOfPt(i)
    checkerror()
    return r


def inOfPt(i):
    """Convert a figure in points to inches (72 points to 1 inch)."""
    r = libc.pycpdf_inOfPt(i)
    checkerror()
    return r


def parsePagespec(pdf, r):
    """Return the list of page numbers which a page range such as "1-3,8-end"
    describes for a given PDF."""
    n = c_int()
    data = libc.pycpdf_parsePagespec(pdf.pdf, range_arg(r), byref(n))
    return ints_result(data, n)


def validatePagespec(r):
    """Return True if the page range is syntactically valid. It is not checked
    against any particular document."""
    r = libc.pycpdf_validatePagespec(range_arg(r))
    checkerror()
    return r


def pages(pdf):
    """Return the number of pages in a PDF."""
    r = libc.pycpdf_pages(pdf.pdf)
    checkerror()
    return r


def pagesFast(userpw, filename):
    """Return the number of pages in a given PDF, with given user password. It
    tries to do this as fast as possible, without loading the whole file."""
    r = libc.pycpdf_pagesFast(str.encode(userpw), str.encode(filename))
    checkerror()
    return r


def toFile(pdf, filename, linearize, make_id):
    """Write the file to a given filename. If linearize is True, it will be
    linearized. If it cannot be linearized, it is written without
    linearization. If make_id is True, it will be given a new ID.

    It is safe to write to a file which was read from (even lazily): the
    output is then written to a temporary file, and copied over the original
    only once it is complete.

    NB: Unlike with the command line tool, cpdf, streams decompressed during
    processing will not automatically be compressed when writing. Call
    compress() first."""
    libc.pycpdf_toFile(pdf.pdf, str.encode(filename), linearize, make_id)
    checkerror()


def toFileExt(pdf, filename, linearize, make_id, preserve_objstm,
              generate_objstm, compress_objstm):
    """Write the file to a given filename. If linearize is True, it will be
    linearized. If make_id is True, it will be given a new ID.  If
    preserve_objstm is True, existing object streams will be preserved. If
    generate_objstm is True, object streams will be generated even if not
    originally present. If compress_objstm is True, object streams will be
    compressed (what we usually want). When linearizing, object streams are
    used if generate_objstm is True, or if preserve_objstm is True and the
    file had them. WARNING: the pdf argument will be invalid after this call
    and should not be used again."""
    libc.pycpdf_toFileExt(pdf.pdf, str.encode(filename), linearize, make_id,
                          preserve_objstm, generate_objstm, compress_objstm)
    checkerror()


def toMemory(pdf, linearize, make_id):
    """Write a file to memory, returning the buffer as a byte array of type
    bytes. NB: Unlike with the command line tool, cpdf, streams decompressed
    during processing will not automatically be compressed when writing. Call
    compress() first."""
    length = c_int()
    data = libc.pycpdf_toMemory(pdf.pdf, linearize, make_id, byref(length))
    return buffer_result(data, length)


def toMemoryExt(pdf, linearize, make_id, preserve_objstm, generate_objstm,
                compress_objstm):
    """As toMemory, with the object stream options of toFileExt."""
    length = c_int()
    data = libc.pycpdf_toMemoryExt(pdf.pdf, linearize, make_id,
                                   preserve_objstm, generate_objstm,
                                   compress_objstm, byref(length))
    return buffer_result(data, length)


def pagesFastMemory(userpw, data):
    """As pagesFast, but reads the PDF from a byte array."""
    r = libc.pycpdf_pagesFastMemory(str.encode(userpw), data, len(data))
    checkerror()
    return r


def isEncrypted(pdf):
    """Returns True if a documented is encrypted, False otherwise."""
    r = libc.pycpdf_isEncrypted(pdf.pdf)
    checkerror()
    return r


"""Permissions."""
noEdit = 0
noPrint = 1
noCopy = 2
noAnnot = 3
noForms = 4
noExtract = 5
noAssemble = 6
noHqPrint = 7

"""Encryption Methods."""
pdf40bit = 0
pdf128bit = 1
aes128bitfalse = 2
aes128bittrue = 3
aes256bitfalse = 4
aes256bittrue = 5
aes256bitisofalse = 6
aes256bitisotrue = 7


def toFileEncrypted(pdf, method, permissions, ownerpw, userpw, linearize,
                    makeid, filename):
    """Write the file to a given filename encrypted with the given encryption
    method, permissions list, and owener and user passwords. If linearize is
    True, it will be linearized, if supported by libcpdf. If make_id is True,
    it will be given a new ID."""
    c_perms = (c_int * len(permissions))(*permissions)
    libc.pycpdf_toFileEncrypted(pdf.pdf, method, c_perms, len(permissions),
                                str.encode(ownerpw), str.encode(userpw),
                                linearize, makeid, str.encode(filename))
    checkerror()


def toFileEncryptedExt(pdf, method, permissions, ownerpw, userpw, linearize,
                       makeid, preserve_objstm, generate_objstm,
                       compress_objstm, filename):
    """Write the file to a given filename encrypted with the given encryption
    method, permissions list, and owener and user passwords. If linearize is
    True, it will be linearized, if supported by libcpdf. If make_id is True,
    it will be given a new ID. If preserve_objstm is True, existing object
    streams will be preserved. If generate_objstm is True, object streams will
    be generated even if not originally present. If compress_objstm is True,
    object streams will be compressed (what we usually want). WARNING: the pdf
    argument will be invalid after this call and should not be used again."""
    c_perms = (c_int * len(permissions))(*permissions)
    libc.pycpdf_toFileEncryptedExt(pdf.pdf, method, c_perms, len(permissions),
                                   str.encode(ownerpw), str.encode(userpw),
                                   linearize, makeid, preserve_objstm,
                                   generate_objstm, compress_objstm,
                                   str.encode(filename))
    checkerror()


def toMemoryEncrypted(pdf, method, permissions, ownerpw, userpw, linearize,
                      makeid):
    """As toFileEncrypted, but writes to memory, returning the buffer as a byte
    array of type bytes."""
    c_perms = (c_int * len(permissions))(*permissions)
    length = c_int()
    data = libc.pycpdf_toMemoryEncrypted(pdf.pdf, method, c_perms,
                                         len(permissions), str.encode(ownerpw),
                                         str.encode(userpw), linearize, makeid,
                                         byref(length))
    return buffer_result(data, length)


def toMemoryEncryptedExt(pdf, method, permissions, ownerpw, userpw, linearize,
                         makeid, preserve_objstm, generate_objstm,
                         compress_objstm):
    """As toMemoryEncrypted, with the object stream options of
    toFileEncryptedExt. WARNING: the pdf argument will be invalid after this
    call and should not be used again."""
    c_perms = (c_int * len(permissions))(*permissions)
    length = c_int()
    data = libc.pycpdf_toMemoryEncryptedExt(pdf.pdf, method, c_perms,
                                            len(permissions),
                                            str.encode(ownerpw),
                                            str.encode(userpw), linearize,
                                            makeid, preserve_objstm,
                                            generate_objstm, compress_objstm,
                                            byref(length))
    return buffer_result(data, length)


def decryptPdf(pdf, userpw):
    """Attempts to decrypt a PDF using the given user password. An exception is
    raised in the event of a bad password."""
    libc.pycpdf_decryptPdf(pdf.pdf, str.encode(userpw))
    checkerror()


def decryptPdfOwner(pdf, ownerpw):
    """Attempts to decrypt a PDF using the given owner password. An exception
    is raised in the event of a bad password."""
    libc.pycpdf_decryptPdfOwner(pdf.pdf, str.encode(ownerpw))
    checkerror()


def hasPermission(pdf, perm):
    """Returns True if the given permission (restriction) is present."""
    r = libc.pycpdf_hasPermission(pdf.pdf, perm)
    checkerror()
    return r


def encryptionKind(pdf):
    """Return the encryption method currently in use on a document."""
    r = libc.pycpdf_encryptionKind(pdf.pdf)
    checkerror()
    return r


def loadFont(name, filename):
    """Loads a TrueType font from the given file name, and names it. It may
    then be used when adding text or drawing, using the name in place of a
    standard font name. """
    libc.pycpdf_loadFont(str.encode(name), str.encode(filename))
    checkerror()


def numberRevisions(filename):
    """Return the number of revisions in a PDF file. A PDF with no incremental
    updates has one revision."""
    r = libc.pycpdf_numberRevisions(str.encode(filename))
    checkerror()
    return r


def fromFileRevision(filename, userpw, revision):
    """Load a given revision of a PDF file, counting from 1 (the earliest)."""
    pdf = Pdf(libc.pycpdf_fromFileRevision(str.encode(filename),
                                           str.encode(userpw), revision))
    checkerror()
    return pdf


def setToolPath(tool, path):
    """Set the path to an external tool used by some functions. Tools are "gs"
    (Ghostscript, default "gs"), "magick" (ImageMagick, default "magick"),
    "jbig2enc", "jbig2dec" and "pnmtopng" (all default unset)."""
    libc.pycpdf_setToolPath(str.encode(tool), str.encode(path))
    checkerror()

# CHAPTER 2. Merging and Splitting


def mergeSimple(pdfs):
    """Given a list of PDFs, merges the documents into a new PDF, which is
    returned."""
    raw_pdfs = list(map(lambda p: p.pdf, pdfs))
    c_pdfs = (c_int * len(pdfs))(*raw_pdfs)
    r = Pdf(libc.pycpdf_mergeSimple(c_pdfs, len(pdfs)))
    checkerror()
    return r


def merge(pdfs, retain_numbering, remove_duplicate_fonts):
    """Merges the list of PDFs. If retain_numbering is True page labels are not
    rewritten. If remove_duplicate_fonts is True, duplicate fonts are merged.
    This is useful when the source documents for merging originate from the
    same source."""
    raw_pdfs = map(lambda p: p.pdf, pdfs)
    c_pdfs = (c_int * len(pdfs))(*raw_pdfs)
    r = Pdf(libc.pycpdf_merge(c_pdfs, len(pdfs),
            retain_numbering, remove_duplicate_fonts))
    checkerror()
    return r


def mergeSame(pdfs, retain_numbering, remove_duplicate_fonts, ranges):
    """The same as merge, except that it has an additional argument: a list of
    page ranges, one for each PDF, e.g ["1-3", "all"]. This is used to select
    the pages to pick from each PDF. This avoids duplication of information
    when multiple discrete parts of a single source PDF are included."""
    raw_pdfs = map(lambda p: p.pdf, pdfs)
    c_pdfs = (c_int * len(pdfs))(*raw_pdfs)
    c_ranges = (c_char_p * len(ranges))(*map(range_arg, ranges))
    r = Pdf(libc.pycpdf_mergeSame(c_pdfs, len(pdfs),
            retain_numbering, remove_duplicate_fonts, c_ranges))
    checkerror()
    return r


def selectPages(pdf, r):
    """Returns a new document which just those pages in the page range."""
    r = Pdf(libc.pycpdf_selectPages(pdf.pdf, range_arg(r)))
    checkerror()
    return r


def splitOnBookmarks(pdf, level):
    """Split a document at the pages of its bookmarks at the given level (0 =
    top level), returning a list of new documents. Any pages before the first
    such bookmark form a document of their own."""
    n = c_int()
    data = libc.pycpdf_splitOnBookmarks(pdf.pdf, level, byref(n))
    return [Pdf(p) for p in ints_result(data, n)]

# CHAPTER 3. Pages


def scalePages(pdf, r, sx, sy):
    """Scale the page dimensions and content of the given range of pages by
    the given scale (sx, sy), about (0, 0). Other boxes (crop etc. are altered
    as appropriate)."""
    r = range_arg(r)
    libc.pycpdf_scalePages(pdf.pdf, r, sx, sy)
    checkerror()


def scaleToFit(pdf, r, w, h, scale_to_fit_scale, rotate):
    """Scales the pages in the range to fit new page dimensions (w and h)
    multiplied by scale_to_fit_scale (typically 1.0).  Other boxes (crop etc.)
    are altered as appropriate. If rotate is 90 or -90, pages whose orientation
    (portrait or landscape) differs from the new page dimensions are first
    rotated by that amount, clockwise, and made upright. If rotate is 0, no
    pages are rotated."""
    libc.pycpdf_scaleToFit(pdf.pdf, range_arg(r), w, h, scale_to_fit_scale,
                           rotate)
    checkerror()


"""Paper sizes."""
a0portrait = 0
a1portrait = 1
a2portrait = 2
a3portrait = 3
a4portrait = 4
a5portrait = 5
a0landscape = 6
a1landscape = 7
a2landscape = 8
a3landscape = 9
a4landscape = 10
a5landscape = 11
usletterportrait = 12
usletterlandscape = 13
uslegalportrait = 14
uslegallandscape = 15


def scaleToFitPaper(pdf, r, papersize, scale_to_fit_scale, rotate):
    """Scales the given pages to fit the given page size, possibly multiplied
    by scale_to_fit_scale (typically 1.0). The rotate argument is as for
    scaleToFit."""
    libc.pycpdf_scaleToFitPaper(pdf.pdf, range_arg(r), papersize,
                                scale_to_fit_scale, rotate)
    checkerror()


"""Positions with two numbers in a tuple e.g (posLeft, 10.0, 20.0):"""
posCentre = 0
posLeft = 1
posRight = 2
"""Positions with one number in a tuple e.g (top, 5.0):"""
top = 3
topLeft = 4
topRight = 5
left = 6
bottomLeft = 7
bottomRight = 8
right = 9
"""Positions with no numbers e.g diagonal:"""
diagonal = 10
reverseDiagonal = 11


def tripleOfPosition(p):
    if p == diagonal:
        return (p, 0.0, 0.0)
    if p == reverseDiagonal:
        return (p, 0.0, 0.0)
    if p[0] == top:
        return (p[0], p[1], 0.0)
    if p[0] == topLeft:
        return (p[0], p[1], 0.0)
    if p[0] == topRight:
        return (p[0], p[1], 0.0)
    if p[0] == left:
        return (p[0], p[1], 0.0)
    if p[0] == bottomLeft:
        return (p[0], p[1], 0.0)
    if p[0] == bottomRight:
        return (p[0], p[1], 0.0)
    if p[0] == right:
        return (p[0], p[1], 0.0)
    if p[0] == posCentre:
        return (p[0], p[1], p[2])
    if p[0] == posLeft:
        return (p[0], p[1], p[2])
    if p[0] == posRight:
        return (p[0], p[1], p[2])


def scaleContents(pdf, r, pos, scale):
    """Scales the contents of the pages in the range about the point given by
    the position, by the scale given."""
    r = range_arg(r)
    a, b, c = tripleOfPosition(pos)
    libc.pycpdf_scaleContents(pdf.pdf, r, a, b, c, scale)
    checkerror()


def shiftContents(pdf, r, dx, dy):
    """Shift the content of the pages in the range by (dx, dy)."""
    r = range_arg(r)
    libc.pycpdf_shiftContents(pdf.pdf, r, dx, dy)
    checkerror()


def shiftBoxes(pdf, r, dx, dy):
    """Shift the pages boxes in the range by (dx, dy)."""
    r = range_arg(r)
    libc.pycpdf_shiftBoxes(pdf.pdf, r, dx, dy)
    checkerror()


def rotate(pdf, r, rotation):
    """Change the viewing rotation of the pages in the range to an absolute
    value. Appropriate rotations are 0, 90, 180, 270."""
    r = range_arg(r)
    libc.pycpdf_rotate(pdf.pdf, r, rotation)
    checkerror()


def rotateBy(pdf, r, rotation):
    """Change the viewing rotation of the pages in the range by a given number
    of degrees. Appropriate values are 90, 180, 270."""
    r = range_arg(r)
    libc.pycpdf_rotateBy(pdf.pdf, r, rotation)
    checkerror()


def rotateContents(pdf, r, rotation):
    """Rotate the content about the centre of the page by the given number of
    degrees, in a clockwise direction."""
    r = range_arg(r)
    libc.pycpdf_rotateContents(pdf.pdf, r, rotation)
    checkerror()


def upright(pdf, r):
    """Change the viewing rotation of the pages in the range, counter-rotating
    the dimensions and content such that there is no visual change."""
    r = range_arg(r)
    libc.pycpdf_upright(pdf.pdf, r)
    checkerror()


def hFlip(pdf, r):
    """Flip horizontally the pages in the range."""
    r = range_arg(r)
    libc.pycpdf_hFlip(pdf.pdf, r)
    checkerror()


def vFlip(pdf, r):
    """Flip vertically the pages in the range."""
    r = range_arg(r)
    libc.pycpdf_vFlip(pdf.pdf, r)
    checkerror()


def crop(pdf, r, x, y, w, h):
    """Crop a page to the box defined by (x, y, w, h), replacing any existing
    crop box."""
    r = range_arg(r)
    libc.pycpdf_crop(pdf.pdf, r, x, y, w, h)
    checkerror()


def removeCrop(pdf, r):
    """Remove any crop box from pages in the range."""
    r = range_arg(r)
    libc.pycpdf_removeCrop(pdf.pdf, r)
    checkerror()


def removeTrim(pdf, r):
    """Remove any trim box from pages in the range."""
    r = range_arg(r)
    libc.pycpdf_removeTrim(pdf.pdf, r)
    checkerror()


def removeArt(pdf, r):
    """Remove any art box from pages in the range."""
    r = range_arg(r)
    libc.pycpdf_removeArt(pdf.pdf, r)
    checkerror()


def removeBleed(pdf, r):
    """Remove any bleed box from pages in the range."""
    r = range_arg(r)
    libc.pycpdf_removeBleed(pdf.pdf, r)
    checkerror()


def trimMarks(pdf, r):
    """Add trim marks to the given pages, if the trimbox exists."""
    r = range_arg(r)
    libc.pycpdf_trimMarks(pdf.pdf, r)
    checkerror()


def showBoxes(pdf, r):
    """Show the boxes on the given pages, for debug."""
    r = range_arg(r)
    libc.pycpdf_showBoxes(pdf.pdf, r)
    checkerror()


def hardBox(pdf, r, boxname):
    """Make a given box a 'hard box' i.e clip it explicitly. Boxname could be,
    for example "/TrimBox"."""
    r = range_arg(r)
    libc.pycpdf_hardBox(pdf.pdf, r, str.encode(boxname))
    checkerror()


def copyBox(pdf, r, f, t, mediabox_if_missing):
    """Copy one box to another on the given pages, e.g. from "/MediaBox" to
    "/CropBox". If mediabox_if_missing is True, the media box is used when the
    'from' box is missing from a page."""
    libc.pycpdf_copyBox(pdf.pdf, range_arg(r), str.encode(f), str.encode(t),
                        mediabox_if_missing)
    checkerror()


def centerToFit(pdf, r, w, h):
    """Center the pages in the range on new pages of the given size, without
    scaling."""
    libc.pycpdf_centerToFit(pdf.pdf, range_arg(r), w, h)
    checkerror()


def centerToFitPaper(pdf, r, papersize):
    """Center the pages in the range on new pages of the given paper size,
    without scaling."""
    libc.pycpdf_centerToFitPaper(pdf.pdf, range_arg(r), papersize)
    checkerror()


def stretch(pdf, r, w, h):
    """Scale pages in the range to the given size, without preserving aspect
    ratio."""
    libc.pycpdf_stretch(pdf.pdf, range_arg(r), w, h)
    checkerror()

# CHAPTER 4. Encryption

# Encryption covered under Chapter 1 in pycpdflib

# CHAPTER 5. Compression


def compress(pdf):
    """Compress any uncompressed streams in the given PDF using the Flate
    algorithm."""
    libc.pycpdf_compress(pdf.pdf)
    checkerror()


def decompress(pdf):
    """Decompress any streams in the given PDF, so long as the compression
    method is supported."""
    libc.pycpdf_decompress(pdf.pdf)
    checkerror()


def squeezeInMemory(pdf):
    """squeezeToMemory(pdf) squeezes a pdf in memory. Squeezing is a lossless
    compression method which works by rearrangement of a PDFs internal
    structure."""
    libc.pycpdf_squeezeInMemory(pdf.pdf)
    checkerror()

# CHAPTER 6. Bookmarks


class _Bookmark(Structure):
    _fields_ = [('level', c_int), ('page', c_int), ('text', c_char_p),
                ('open', c_int)]


def getBookmarks(pdf):
    """Get the bookmarks for a PDF, in order, as a list of tuples of the form:
    (level : int, page : int, text : string, openstatus : bool). Level 0 is
    the top level. A bookmark is open if its children are shown."""
    n = c_int()
    data = libc.pycpdf_getBookmarks(pdf.pdf, byref(n))
    return array_result(data, n, _Bookmark,
                        lambda b: (b.level, b.page, b.text.decode(),
                                   bool(b.open)))


def setBookmarks(pdf, marks):
    """Replace the bookmarks of a PDF with those given, as a list of tuples of
    the form: (level : int, page : int, text : string, openstatus : bool)"""
    arr = (_Bookmark * len(marks))()
    for i, (level, page, text, openstatus) in enumerate(marks):
        arr[i] = _Bookmark(level, page, str.encode(text), openstatus)
    libc.pycpdf_setBookmarks(pdf.pdf, arr, len(marks))
    checkerror()


def getBookmarksJSON(pdf, preserve_actions):
    """Get the bookmarks in JSON format. If preserve_actions is True, the
    original destinations and actions are preserved, rather than simplified,
    so that they round-trip through setBookmarksJSON."""
    length = c_int()
    data = libc.pycpdf_getBookmarksJSON(pdf.pdf, preserve_actions,
                                        byref(length))
    return buffer_result(data, length)


def setBookmarksJSON(pdf, data):
    """Sets the bookmarks from JSON bookmark data."""
    libc.pycpdf_setBookmarksJSON(pdf.pdf, data, len(data))
    checkerror()


def bookmarksOpenToLevel(pdf, level):
    """Set the bookmarks to be open down to the given level (0 = all closed, 1
    = top level open etc.), and closed below it."""
    libc.pycpdf_bookmarksOpenToLevel(pdf.pdf, level)
    checkerror()


def tableOfContents(pdf, font, fontsize, title, bookmark, dotleader):
    """Typesets a table of contents from existing bookmarks and prepends it to
    the document. If bookmark is set, the table of contents gets its own
    bookmark. If dotleader is set, entries are joined to their page numbers by
    dots."""
    libc.pycpdf_tableOfContents(pdf.pdf, str.encode(font), fontsize,
                                str.encode(title), bookmark, dotleader)
    checkerror()

# CHAPTER 7. Presentations


def presentation(pdf, r, transition, duration, horizontal, inward, direction,
                 effect_duration):
    """Add presentation transitions to pages in the range. transition is one
    of "Split", "Blinds", "Box", "Wipe", "Dissolve", "Glitter" or "" for none.
    duration is the time in seconds each page is displayed, or negative for no
    automatic advance. horizontal and inward apply to "Split", "Blinds" and
    "Box". direction is in degrees (0, 90, 180, 270 or 315) for "Wipe" and
    "Glitter". effect_duration is the length of the transition itself in
    seconds."""
    libc.pycpdf_presentation(pdf.pdf, range_arg(r), str.encode(transition),
                             duration, horizontal, inward, direction,
                             effect_duration)
    checkerror()

# CHAPTER 8. Logos, Watermarks and Stamps


def stampOn(pdf, pdf2, r):
    """Stamps pdf on top of all the pages in pdf2 which are in the range. The
    stamp is placed with its origin at the origin of the target document."""
    r = range_arg(r)
    libc.pycpdf_stampOn(pdf.pdf, pdf2.pdf, r)
    checkerror()


def stampUnder(pdf, pdf2, r):
    """Stamps pdf under under all the pages in pdf2 which are in the range. The
    stamp is placed with its origin at the origin of the target document."""
    r = range_arg(r)
    libc.pycpdf_stampUnder(pdf.pdf, pdf2.pdf, r)
    checkerror()


def stampExtended(pdf, pdf2, r, isover, scale_stamp_to_fit, pos,
                  relative_to_box):
    """A stamping function with extra features:

     - isover True, pdf goes over pdf2, isover False, pdf goes under pdf2
     - scale_stamp_to_fit scales the stamp to fit the page
     - pos gives the position to put the stamp
     - relative_to_box: the box pos is relative to: "/MediaBox", "/CropBox",
       "/BleedBox", "/TrimBox" or "/ArtBox".
    """
    a, b, c = tripleOfPosition(pos)
    libc.pycpdf_stampExtended(pdf.pdf, pdf2.pdf, range_arg(r), isover,
                              scale_stamp_to_fit, a, b, c,
                              str.encode(relative_to_box))
    checkerror()


def combinePages(pdf, pdf2, scale_to_fit, underneath):
    """Combines the PDFs page-by-page, putting each page of pdf2 over each page
    of pdf. If scale_to_fit is True, the pdf2 pages are scaled to fit. If
    underneath is True, pdf2 is instead put underneath pdf. Returns a new
    PDF."""
    output = libc.pycpdf_combinePages(pdf.pdf, pdf2.pdf, scale_to_fit,
                                      underneath)
    checkerror()
    return Pdf(output)


"""Fonts."""
timesRoman = "Times-Roman"
timesBold = "Times-Bold"
timesItalic = "Times-Italic"
timesBoldItalic = "Times-BoldItalic"
helvetica = "Helvetica"
helveticaBold = "Helvetica-Bold"
helveticaOblique = "Helvetica-Oblique"
helveticaBoldOblique = "Helvetica-BoldOblique"
courier = "Courier"
courierBold = "Courier-Bold"
courierOblique = "Courier-Oblique"
courierBoldOblique = "Courier-BoldOblique"


"""Justifications."""
leftJustify = 0
centreJustify = 1
rightJustify = 2


def addText(metrics, pdf, r, text, p, line_spacing, bates, bates_pad_to, font,
            size, red, green, blue, underneath, relative_to_box, outline,
            opacity, justification, midline, topline, rotate, link_border,
            filename, line_width):
    """Adding text. Adds text to a PDF, if the characters exist in the font.

         * metrics: If True, don't actually add text but collect metrics.
         * pdf:	Document
         * r: Page Range
         * text: The text to add
         * p: Position to add text at
         * line_spacing: Linespacing, 1.0 = normal
         * bates: Starting Bates number
         * bates_pad_to: Pad Bates numbers with leading zeros to this width
           (0 = none)
         * font: Font
         * size: Font size in points
         * red: Red component of colour, 0.0 - 1.0
         * green: Green component of colour, 0.0 - 1.0
         * blue: Blue component of colour, 0.0 - 1.0
         * underneath: If True, text is added underneath rather than on top
         * relative_to_box: Box position is relative to: "/MediaBox",
           "/CropBox", "/BleedBox", "/TrimBox" or "/ArtBox"
         * outline: If True, text is outline rather than filled
         * opacity: Opacity, 1.0 = opaque, 0.0 = wholly transparent
         * justification: Justification
         * midline: If True, position is relative to midline of text, not
           baseline
         * topline: If True, position is relative to topline of text, not
           baseline
         * rotate: Rotation of text: 0, 90, 180 or 270
         * link_border: If True, add a border to %URL links
         * filename: filename that this document was read from (optional)
         * line_width: line width

    Special codes

      * %Page     Page number in arabic notation (1, 2, 3...)
      * %roman    Page number in lower-case roman notation (i, ii, iii...)
      * %Roman    Page number in upper-case roman notation (I, II, III...)
      * %EndPage  Last page of document in arabic notation
      * %Label    The page label of the page
      * %EndLabel The page label of the last page
      * %filename The full file name of the input document
      * %a        Abbreviated weekday name (Sun, Mon etc.)
      * %A        Full weekday name (Sunday, Monday etc.)
      * %b        Abbreviated month name (Jan, Feb etc.)
      * %B        Full month name (January, February etc.)
      * %d        Day of the month (01-31)
      * %e        Day of the month (1-31)
      * %H        Hour in 24-hour clock (00-23)
      * %I        Hour in 12-hour clock (01-12)
      * %j        Day of the year (001-366)
      * %m        Month of the year (01-12)
      * %M        Minute of the hour (00-59)
      * %p        "a.m" or "p.m"
      * %S        Second of the minute (00-61)
      * %T        Same as %H:%M:%S
      * %u        Weekday (1-7, 1 = Monday)
      * %w        Weekday (0-6, 0 = Monday)
      * %Y        Year (0000-9999)
      * %%        The % character"""
    a, b, c = tripleOfPosition(p)
    libc.pycpdf_addText(metrics, pdf.pdf, range_arg(r), str.encode(text), a, b,
                        c, line_spacing, bates, bates_pad_to, str.encode(font),
                        size, red, green, blue, underneath,
                        str.encode(relative_to_box), outline, opacity,
                        justification, midline, topline, rotate, link_border,
                        str.encode(filename), line_width)
    checkerror()


def addRectangle(pdf, r, w, h, p, red, green, blue, outline, line_width,
                 opacity, relative_to_box, underneath):
    """Add a rectangle of size w * h at the given position to each page in the
    range, in the given colour (components 0.0 - 1.0). If outline is True, it
    is outlined with the given line width rather than filled. Opacity is 1.0
    for opaque. relative_to_box is as for addText. If underneath is True, it
    is added underneath the existing content."""
    a, b, c = tripleOfPosition(p)
    libc.pycpdf_addRectangle(pdf.pdf, range_arg(r), w, h, a, b, c, red, green,
                             blue, outline, line_width, opacity,
                             str.encode(relative_to_box), underneath)
    checkerror()


def addTextSimple(pdf, r, text, p, font, size):
    """Like addText, but with most parameters default

         * pdf = the document
         * r = the range
         * text = the text
         * p = the position
         * font = the font
         * size = the font size
    NB: %filename cannot be used here. """

    a, b, c = tripleOfPosition(p)
    r = range_arg(r)
    libc.pycpdf_addTextSimple(
        pdf.pdf, r, str.encode(text), a, b, c, str.encode(font), size)
    checkerror()


def removeText(pdf, r):
    """Remove any text added by libcpdf from the given pages."""
    r = range_arg(r)
    libc.pycpdf_removeText(pdf.pdf, r)
    checkerror()


def textWidth(font, string):
    """Return the width of a given string in the given font in thousandths of a
    point."""
    r = libc.pycpdf_textWidth(str.encode(font), str.encode(string))
    checkerror()
    return r


def addContent(content, before, pdf, r):
    """Add page content before (if True) or after (if False) the existing
    content to pages in the given range in the given PDF. Warning: this a low
    level function requiring understanding of the PDF format."""
    r = range_arg(r)
    libc.pycpdf_addContent(str.encode(content), before, pdf.pdf, r)
    checkerror()


def stampAsXObject(pdf, r, stamp_pdf):
    """Stamps stamp_pdf onto the pages in the given range in pdf as a shared
    Form XObject. The name of the newly-created XObject is returned, for use
    with addContent. """
    r = range_arg(r)
    r2 = string_result(libc.pycpdf_stampAsXObject(
        pdf.pdf, r, stamp_pdf.pdf))
    checkerror()
    return r2


# CHAPTER 9. Multipage facilities

def twoUp(pdf):
    """Impose a document two up by retaining the existing page size, scaling
    pages down."""
    libc.pycpdf_twoUp(pdf.pdf)
    checkerror()


def twoUpStack(pdf):
    """Impose a document two up by doubling the page size, to fit two pages on
    one."""
    libc.pycpdf_twoUpStack(pdf.pdf)
    checkerror()


def impose(pdf, x, y, fit, columns, rtl, btt, center, margin, spacing, linewidth):
    """Impose a PDF. There are two modes: imposing x * y, or imposing to fit a
    page of size x * y. This is controlled by fit. Columns imposes by columns
    rather than rows. rtl is right-to-left, btt bottom-to-top. Center is unused
    for now. Margin is the margin around the output, spacing the spacing
    between imposed inputs."""
    libc.pycpdf_impose(pdf.pdf, x, y, fit, columns, rtl,
                       btt, center, margin, spacing, linewidth)
    checkerror()


def chop(pdf, r, x, y, columns, rtl, btt):
    """Chop each page in the range into x * y pieces. If columns is set, the
    pieces go by columns instead of rows. If rtl is set, the pieces are taken
    right-to-left. If btt is set, the pieces are taken from bottom to top. """
    r = range_arg(r)
    libc.pycpdf_chop(pdf.pdf, r, x, y, columns, rtl, btt)
    checkerror()


def chopH(pdf, r, columns, y):
    """Chop each page in the range horizontally at position y. If columns is
    set, the pieces are arranged in reverse order. """
    r = range_arg(r)
    libc.pycpdf_chopH(pdf.pdf, r, columns, y)
    checkerror()


def chopV(pdf, r, columns, x):
    """Chop each page in the range vertically at position x. If columns is
    set, the pieces are arranged in reverse order. """
    r = range_arg(r)
    libc.pycpdf_chopV(pdf.pdf, r, columns, x)
    checkerror()


def padBefore(pdf, r):
    """Adds a blank page before each page in the given range."""
    r = range_arg(r)
    libc.pycpdf_padBefore(pdf.pdf, r)
    checkerror()


def padAfter(pdf, r):
    """Adds a blank page after each page in the given range."""
    r = range_arg(r)
    libc.pycpdf_padAfter(pdf.pdf, r)
    checkerror()


def padEvery(pdf, n):
    """Adds a blank page after every n pages."""
    libc.pycpdf_padEvery(pdf.pdf, n)
    checkerror()


def padMultiple(pdf, n):
    """Adds pages at the end to pad the file to a multiple of n pages in
    length."""
    libc.pycpdf_padMultiple(pdf.pdf, n)
    checkerror()


def padMultipleBefore(pdf, n):
    """Adds pages at the beginning to pad the file to a multiple of n pages in
    length."""
    libc.pycpdf_padMultipleBefore(pdf.pdf, n)
    checkerror()

# CHAPTER 10. Annotations


def annotationsJSON(pdf, r, subtypes, subtypes_no):
    """Get the annotations on pages in the range in JSON format.

    Annotation subtypes, for this and other functions which take them, are
    given in PDF syntax, e.g "/Link /Highlight". The subtypes argument selects
    only those subtypes, the subtypes_no argument excludes those subtypes. In
    each case, "" means no filter."""
    length = c_int()
    data = libc.pycpdf_annotationsJSON(pdf.pdf, range_arg(r),
                                       str.encode(subtypes),
                                       str.encode(subtypes_no), byref(length))
    return buffer_result(data, length)


def removeAnnotations(pdf, r, subtypes, subtypes_no):
    """Removes annotations from pages in the given range. Subtypes are as for
    annotationsJSON."""
    libc.pycpdf_removeAnnotations(pdf.pdf, range_arg(r), str.encode(subtypes),
                                  str.encode(subtypes_no))
    checkerror()


def setAnnotationsJSON(pdf, data):
    """Adds the annotations given in JSON format to the PDF, on top of any
    existing annotations."""
    libc.pycpdf_setAnnotationsJSON(pdf.pdf, data, len(data))
    checkerror()


def flattenAnnotations(pdf, r, subtypes, subtypes_no):
    """Flatten the annotations on pages in the range, burning their
    appearances into the page content. Subtypes are as for
    annotationsJSON."""
    libc.pycpdf_flattenAnnotations(pdf.pdf, range_arg(r), str.encode(subtypes),
                                   str.encode(subtypes_no))
    checkerror()


def copyAnnotations(pdf, pdf2, r):
    """Copy the annotations on the given pages from pdf to pdf2."""
    libc.pycpdf_copyAnnotations(pdf.pdf, pdf2.pdf, range_arg(r))
    checkerror()


def addRedactionAnnotation(pdf, r, minx, miny, maxx, maxy, overlay_text, font,
                           fontsize):
    """Add a redaction annotation covering the given rectangle to each page in
    the range. It can later be applied with redactApply. overlay_text, if not
    "", is shown in the given font and size once applied."""
    libc.pycpdf_addRedactionAnnotation(pdf.pdf, range_arg(r), minx, miny, maxx,
                                       maxy, str.encode(overlay_text),
                                       str.encode(font), fontsize)
    checkerror()

# CHAPTER 11. Document Information and Metadata


def isLinearized(filename):
    """Finds out if a document is linearized as quickly as possible without
    loading it."""
    r = libc.pycpdf_isLinearized(str.encode(filename))
    checkerror()
    return r


def hasAcroForm(pdf):
    """Returns True if the document has an AcroForm."""
    r = libc.pycpdf_hasAcroForm(pdf.pdf)
    checkerror()
    return r


def getSubformats(pdf):
    """Returns a list of the subformats of the PDF, if any, such as
    "PDF/UA-1"."""
    n = c_int()
    data = libc.pycpdf_getSubformats(pdf.pdf, byref(n))
    return strings_result(data, n)


def hasObjectStreams(pdf):
    """Returns True if a document was written using object streams."""
    r = libc.pycpdf_hasObjectStreams(pdf.pdf)
    checkerror()
    return r


def id1(pdf):
    """Return the first ID string of the PDF, if any, in hexadecimal string
    format."""
    r = string_result(libc.pycpdf_id1(pdf.pdf))
    checkerror()
    return r


def id2(pdf):
    """Return the second ID string of the PDF, if any, in hexadecimal string
    format."""
    r = string_result(libc.pycpdf_id2(pdf.pdf))
    checkerror()
    return r


def getVersion(pdf):
    """Return the minor version number of a document."""
    r = libc.pycpdf_getVersion(pdf.pdf)
    checkerror()
    return r


def getMajorVersion(pdf):
    """Return the minor version number of a document."""
    r = libc.pycpdf_getMajorVersion(pdf.pdf)
    checkerror()
    return r


def getTitle(pdf):
    """Return the title of a document."""
    r = string_result(libc.pycpdf_getTitle(pdf.pdf))
    checkerror()
    return r


def getAuthor(pdf):
    """Return the subject of a document."""
    r = string_result(libc.pycpdf_getAuthor(pdf.pdf))
    checkerror()
    return r


def getSubject(pdf):
    """Return the subject of a document."""
    r = string_result(libc.pycpdf_getSubject(pdf.pdf))
    checkerror()
    return r


def getKeywords(pdf):
    """Return the keywords of a document."""
    r = string_result(libc.pycpdf_getKeywords(pdf.pdf))
    checkerror()
    return r


def getCreator(pdf):
    """Return the creator of a document."""
    r = string_result(libc.pycpdf_getCreator(pdf.pdf))
    checkerror()
    return r


def getProducer(pdf):
    """Return the producer of a document."""
    r = string_result(libc.pycpdf_getProducer(pdf.pdf))
    checkerror()
    return r


def getCreationDate(pdf):
    """Return the creation date of a document."""
    r = string_result(libc.pycpdf_getCreationDate(pdf.pdf))
    checkerror()
    return r


def getModificationDate(pdf):
    """Return the modification date of a document."""
    r = string_result(libc.pycpdf_getModificationDate(pdf.pdf))
    checkerror()
    return r


def getTitleXMP(pdf):
    """Return the XMP title of a document."""
    r = string_result(libc.pycpdf_getTitleXMP(pdf.pdf))
    checkerror()
    return r


def getAuthorXMP(pdf):
    """Return the XMP author of a document."""
    r = string_result(libc.pycpdf_getAuthorXMP(pdf.pdf))
    checkerror()
    return r


def getSubjectXMP(pdf):
    """Return the XMP subject of a document."""
    r = string_result(libc.pycpdf_getSubjectXMP(pdf.pdf))
    checkerror()
    return r


def getKeywordsXMP(pdf):
    """Return the XMP keywords of a document."""
    r = string_result(libc.pycpdf_getKeywordsXMP(pdf.pdf))
    checkerror()
    return r


def getCreatorXMP(pdf):
    """Return the XMP creator of a document."""
    r = string_result(libc.pycpdf_getCreatorXMP(pdf.pdf))
    checkerror()
    return r


def getProducerXMP(pdf):
    """Return the XMP producer of a document."""
    r = string_result(libc.pycpdf_getProducerXMP(pdf.pdf))
    checkerror()
    return r


def getCreationDateXMP(pdf):
    """Return the XMP creation date of a document."""
    r = string_result(libc.pycpdf_getCreationDateXMP(pdf.pdf))
    checkerror()
    return r


def getModificationDateXMP(pdf):
    """Return the XMP modification date of a document."""
    r = string_result(libc.pycpdf_getModificationDateXMP(pdf.pdf))
    checkerror()
    return r


def setTitle(pdf, s):
    """Set the title of a document."""
    libc.pycpdf_setTitle(pdf.pdf, str.encode(s))
    checkerror()


def setAuthor(pdf, s):
    """Set the author of a document."""
    libc.pycpdf_setAuthor(pdf.pdf, str.encode(s))
    checkerror()


def setSubject(pdf, s):
    """Set the subject of a document."""
    libc.pycpdf_setSubject(pdf.pdf, str.encode(s))
    checkerror()


def setKeywords(pdf, s):
    """Set the keywords of a document."""
    libc.pycpdf_setKeywords(pdf.pdf, str.encode(s))
    checkerror()


def setCreator(pdf, s):
    """Set the creator of a document."""
    libc.pycpdf_setCreator(pdf.pdf, str.encode(s))
    checkerror()


def setProducer(pdf, s):
    """Set the producer of a document."""
    libc.pycpdf_setProducer(pdf.pdf, str.encode(s))
    checkerror()


def setCreationDate(pdf, s):
    """Set the creation date of a document."""
    libc.pycpdf_setCreationDate(pdf.pdf, str.encode(s))
    checkerror()


def setModificationDate(pdf, s):
    """Set the modifcation date of a document."""
    libc.pycpdf_setModificationDate(pdf.pdf, str.encode(s))
    checkerror()


def setTitleXMP(pdf, s):
    """Set the XMP title of a document."""
    libc.pycpdf_setTitleXMP(pdf.pdf, str.encode(s))
    checkerror()


def setAuthorXMP(pdf, s):
    """Set the XMP author of a document."""
    libc.pycpdf_setAuthorXMP(pdf.pdf, str.encode(s))
    checkerror()


def setSubjectXMP(pdf, s):
    """Set the XMP subject of a document."""
    libc.pycpdf_setSubjectXMP(pdf.pdf, str.encode(s))
    checkerror()


def setKeywordsXMP(pdf, s):
    """Set the XMP keywords of a document."""
    libc.pycpdf_setKeywordsXMP(pdf.pdf, str.encode(s))
    checkerror()


def setCreatorXMP(pdf, s):
    """Set the XMP creator of a document."""
    libc.pycpdf_setCreatorXMP(pdf.pdf, str.encode(s))
    checkerror()


def setProducerXMP(pdf, s):
    """Set the XMP producer of a document."""
    libc.pycpdf_setProducerXMP(pdf.pdf, str.encode(s))
    checkerror()


def setCreationDateXMP(pdf, s):
    """Set the XMP creation date of a document."""
    libc.pycpdf_setCreationDateXMP(pdf.pdf, str.encode(s))
    checkerror()


def setModificationDateXMP(pdf, s):
    """Set the XMP modification date of a document."""
    libc.pycpdf_setModificationDateXMP(pdf.pdf, str.encode(s))
    checkerror()


def getDateComponents(string):
    """Return the components (year, month, day, hour, minute, second,
    hour_offset, minute_offset) from a PDF date string.

    Month 1-31, day 1-31, hours (0-23), minutes (0-59), seconds (0-59),
    hour_offset is the offset from UT in hours (-23 to 23); minute_offset is
    the offset from UT in minutes (-59 to 59)."""

    year = c_int(0)
    month = c_int(0)
    day = c_int(0)
    hour = c_int(0)
    minute = c_int(0)
    second = c_int(0)
    hour_offset = c_int(0)
    minute_offset = c_int(0)
    libc.pycpdf_getDateComponents(str.encode(string), byref(year),
                                  byref(month), byref(day), byref(hour),
                                  byref(minute), byref(second),
                                  byref(hour_offset), byref(minute_offset))
    checkerror()
    return (year.value, month.value, day.value, hour.value, minute.value,
            second.value, hour_offset.value, minute_offset.value)


def dateStringOfComponents(cs):
    """Build a PDF date string a (year, month, day, hour, minute, second,
    hour_offset, minute_offset) tuple.

    Dates: Month 1-31, day 1-31, hours (0-23), minutes (0-59), seconds (0-59),
    hour_offset is the offset from UT in hours (-23 to 23); minute_offset is
    the offset from UT in minutes (-59 to 59)."""
    year, month, day, hour, minute, second, hour_offset, minute_offset = cs
    return string_result(libc.pycpdf_dateStringOfComponents(
        year, month, day, hour, minute, second, hour_offset, minute_offset))


def getPageRotation(pdf, pagenumber):
    """Get the viewing rotation for a given page."""
    r = libc.pycpdf_getPageRotation(pdf.pdf, pagenumber)
    checkerror()
    return r


def hasBox(pdf, pagenumber, boxname):
    """Returns True, if the page has the given box. E.g "/CropBox"."""
    r = libc.pycpdf_hasBox(pdf.pdf, pagenumber, str.encode(boxname))
    checkerror()
    return r


def numAnnots(pdf, pagenumber):
    """Return the number of annotations on the given page in the given PDF."""
    r = libc.pycpdf_numAnnots(pdf.pdf, pagenumber)
    checkerror()
    return r


def getMediaBox(pdf, pagenumber):
    """Get a mediabox box given the document, page range, min x, max x, min y,
    max y in points. Only suceeds if such a box exists, as checked by
    hasBox."""
    minx = c_double(0.0)
    maxx = c_double(0.0)
    miny = c_double(0.0)
    maxy = c_double(0.0)
    libc.pycpdf_getMediaBox(pdf.pdf, pagenumber, byref(
        minx), byref(maxx), byref(miny), byref(maxy))
    checkerror()
    return (minx.value, maxx.value, miny.value, maxy.value)


def getCropBox(pdf, pagenumber):
    """Get a crop box given the document, page range, min x, max x, min y, max
    y in points. Only suceeds if such a box exists, as checked by hasBox."""
    minx = c_double(0.0)
    maxx = c_double(0.0)
    miny = c_double(0.0)
    maxy = c_double(0.0)
    libc.pycpdf_getCropBox(pdf.pdf, pagenumber, byref(
        minx), byref(maxx), byref(miny), byref(maxy))
    checkerror()
    return (minx.value, maxx.value, miny.value, maxy.value)


def getTrimBox(pdf, pagenumber):
    """Get a trim box given the document, page range, min x, max x, min y, max
    y in points. Only suceeds if such a box exists, as checked by hasBox."""
    minx = c_double(0.0)
    maxx = c_double(0.0)
    miny = c_double(0.0)
    maxy = c_double(0.0)
    libc.pycpdf_getTrimBox(pdf.pdf, pagenumber, byref(
        minx), byref(maxx), byref(miny), byref(maxy))
    checkerror()
    return (minx.value, maxx.value, miny.value, maxy.value)


def getArtBox(pdf, pagenumber):
    """Get an art box given the document, page range, min x, max x, min y, max
    y in points. Only suceeds if such a box exists, as checked by hasBox."""
    minx = c_double(0.0)
    maxx = c_double(0.0)
    miny = c_double(0.0)
    maxy = c_double(0.0)
    libc.pycpdf_getArtBox(pdf.pdf, pagenumber, byref(
        minx), byref(maxx), byref(miny), byref(maxy))
    checkerror()
    return (minx.value, maxx.value, miny.value, maxy.value)


def getBleedBox(pdf, pagenumber):
    """Get a bleed box given the document, page range, min x, max x, min y, max
    y in points. Only suceeds if such a box exists, as checked by hasBox."""
    minx = c_double(0.0)
    maxx = c_double(0.0)
    miny = c_double(0.0)
    maxy = c_double(0.0)
    libc.pycpdf_getBleedBox(pdf.pdf, pagenumber, byref(
        minx), byref(maxx), byref(miny), byref(maxy))
    checkerror()
    return (minx.value, maxx.value, miny.value, maxy.value)


def setMediaBox(pdf, r, minx, maxx, miny, maxy):
    """Set the media box given the document, page range, min x, max x, min y,
    max y in points."""
    rn = range_arg(r)
    libc.pycpdf_setMediaBox(pdf.pdf, rn, minx, maxx, miny, maxy)
    checkerror()


def setCropBox(pdf, r, minx, maxx, miny, maxy):
    """Set the crop box given the document, page range, min x, max x, min y,
    max y in points."""
    rn = range_arg(r)
    libc.pycpdf_setCropBox(pdf.pdf, rn, minx, maxx, miny, maxy)
    checkerror()


def setTrimBox(pdf, r, minx, maxx, miny, maxy):
    """Set the trim box given the document, page range, min x, max x, min y,
    max y in points."""
    rn = range_arg(r)
    libc.pycpdf_setTrimBox(pdf.pdf, rn, minx, maxx, miny, maxy)
    checkerror()


def setArtBox(pdf, r, minx, maxx, miny, maxy):
    """Set the art box given the document, page range, min x, max x, min y, max
    y in points."""
    rn = range_arg(r)
    libc.pycpdf_setArtBox(pdf.pdf, rn, minx, maxx, miny, maxy)
    checkerror()


def pageInfoJSON(pdf):
    """Returns JSON data for the page information."""
    length = c_int()
    data = libc.pycpdf_pageInfoJSON(pdf.pdf, byref(length))
    return buffer_result(data, length)


def setBleedBox(pdf, r, minx, maxx, miny, maxy):
    """Set the bleed box given the document, page range, min x, max x,
    min y, max y in points."""
    rn = range_arg(r)
    libc.pycpdf_setBleedBox(pdf.pdf, rn, minx, maxx, miny, maxy)
    checkerror()


def markTrapped(pdf):
    """Mark a document as trapped."""
    libc.pycpdf_markTrapped(pdf.pdf)
    checkerror()


def markUntrapped(pdf):
    """Mark a document as untrapped."""
    libc.pycpdf_markUntrapped(pdf.pdf)
    checkerror()


def markTrappedXMP(pdf):
    """Mark a document as trapped in XMP metadata."""
    libc.pycpdf_markTrappedXMP(pdf.pdf)
    checkerror()


def markUntrappedXMP(pdf):
    """Mark a document as untrapped in XMP metadata."""
    libc.pycpdf_markUntrappedXMP(pdf.pdf)
    checkerror()


"""Page layouts."""
singlePage = 0
oneColumn = 1
twoColumnLeft = 2
twoColumnRight = 3
twoPageLeft = 4
twoPageRight = 5


def setPageLayout(pdf, layout):
    """Set the page layout for a document."""
    libc.pycpdf_setPageLayout(pdf.pdf, layout)
    checkerror()


def getPageLayout(pdf):
    """Get the page layout for a document."""
    r = libc.pycpdf_getPageLayout(pdf.pdf)
    checkerror()
    return r


"""Page modes."""
useNone = 0
useOutlines = 1
useThumbs = 2
useOC = 3
useAttachments = 4


def setPageMode(pdf, mode):
    """Set the page mode for a document."""
    libc.pycpdf_setPageMode(pdf.pdf, mode)
    checkerror()


def getPageMode(pdf):
    """Get the page mode for a document"""
    r = libc.pycpdf_getPageMode(pdf.pdf)
    checkerror()
    return r


def hideToolbar(pdf, flag):
    """Sets the hide toolbar flag."""
    libc.pycpdf_hideToolbar(pdf.pdf, flag)
    checkerror()


def getHideToolbar(pdf):
    """Get the hide toolbar flag."""
    r = libc.pycpdf_getHideToolbar(pdf.pdf)
    checkerror()
    return r


def hideMenubar(pdf, flag):
    """Set the hide menu bar flag."""
    libc.pycpdf_hideMenubar(pdf.pdf, flag)
    checkerror()


def getHideMenubar(pdf):
    """Get the hide menubar flag."""
    r = libc.pycpdf_getHideMenubar(pdf.pdf)
    checkerror()
    return r


def hideWindowUi(pdf, flag):
    """Set the hide window UI flag."""
    libc.pycpdf_hideWindowUi(pdf.pdf, flag)
    checkerror()


def getHideWindowUi(pdf):
    """Get the hide window UI flag."""
    r = libc.pycpdf_getHideWindowUi(pdf.pdf)
    checkerror()
    return r


def fitWindow(pdf, flag):
    """Set the fit window flag."""
    libc.pycpdf_fitWindow(pdf.pdf, flag)
    checkerror()


def getFitWindow(pdf):
    """Get the fit window flag."""
    r = libc.pycpdf_getFitWindow(pdf.pdf)
    checkerror()
    return r


def centerWindow(pdf, flag):
    """Set the center window flag."""
    libc.pycpdf_centerWindow(pdf.pdf, flag)
    checkerror()


def getCenterWindow(pdf):
    """Get the center window flag."""
    r = libc.pycpdf_getCenterWindow(pdf.pdf)
    checkerror()
    return r


def displayDocTitle(pdf, flag):
    """Set the display document title flag."""
    libc.pycpdf_displayDocTitle(pdf.pdf, flag)
    checkerror()


def getDisplayDocTitle(pdf):
    """Get the display document title flag."""
    r = libc.pycpdf_getDisplayDocTitle(pdf.pdf)
    checkerror()
    return r


def nonFullScreenPageMode(pdf, flag):
    """set the non full screen page mode flag."""
    libc.pycpdf_nonFullScreenPageMode(pdf.pdf, flag)
    checkerror()


def getNonFullScreenPageMode(pdf):
    """get the non full screen page mode flag."""
    r = libc.pycpdf_getNonFullScreenPageMode(pdf.pdf)
    checkerror()
    return r


def openAtPage(pdf, fitflag, pagenumber):
    """Set the PDF to open, possibly with zoom-to-fit, at the given page number.
    """
    libc.pycpdf_openAtPage(pdf.pdf, fitflag, pagenumber)
    checkerror()


def openAtPageCustom(pdf, custom):
    """Set a custom openAtPage description."""
    libc.pycpdf_openAtPageCustom(pdf.pdf, str.encode(custom))
    checkerror()


def setMetadataFromFile(pdf, filename):
    """Set the XMP metadata of a document, given a file name."""
    libc.pycpdf_setMetadataFromFile(pdf.pdf, str.encode(filename))
    checkerror()


def setMetadataFromByteArray(pdf, data):
    """Set the XMP metadata from an array of bytes."""
    libc.pycpdf_setMetadataFromByteArray(pdf.pdf, data, len(data))
    checkerror()


def getMetadata(pdf):
    """Return the XMP metadata as a byte array of type bytes"""
    length = c_int()
    data = libc.pycpdf_getMetadata(pdf.pdf, byref(length))
    return buffer_result(data, length)


def removeMetadata(pdf):
    """Remove the XMP metadata from a document."""
    libc.pycpdf_removeMetadata(pdf.pdf)
    checkerror()


def createMetadata(pdf):
    """Builds fresh XMP metadata as good as possible from existing
    metadata in the document."""
    libc.pycpdf_createMetadata(pdf.pdf)
    checkerror()


def setMetadataDate(pdf, date):
    """Set the metadata date for a PDF. The date is given in PDF date format --
    cpdf will convert it to XMP format. The date 'now' means now."""
    libc.pycpdf_setMetadataDate(pdf.pdf, str.encode(date))
    checkerror()


"""Label styles."""
decimalArabic = 0
uppercaseRoman = 1
lowercaseRoman = 2
uppercaseLetters = 3
lowercaseLetters = 4
noLabelPrefixOnly = 5


class _PageLabel(Structure):
    _fields_ = [('style', c_int), ('prefix', c_char_p), ('startpage', c_int),
                ('startvalue', c_int)]


def getPageLabels(pdf):
    """Get the page label definitions of a PDF as a list of tuples (style,
    prefix, startpage, startvalue). Each applies from startpage until the
    start page of the next definition, or the end of the document. startvalue
    is the number given to startpage.

    For example, a document might have five pages of introduction with roman
    numerals, followed by the rest of the pages in decimal arabic, numbered
    from one:

    * (lowercaseRoman, "", 1, 1)
    * (decimalArabic, "", 6, 1)"""
    n = c_int()
    data = libc.pycpdf_getPageLabels(pdf.pdf, byref(n))
    return array_result(data, n, _PageLabel,
                        lambda l: (l.style, l.prefix.decode(), l.startpage,
                                   l.startvalue))


def addPageLabels(pdf, label, progress):
    """Add one group of page labels from a tuple (style, prefix, offset, range).

    The prefix is prefix text for each label. The range is the page range the
    labels apply to. Offset can be used to shift the numbering up or down."""
    style, prefix, offset, plrange = label
    rn = range_arg(plrange)
    libc.pycpdf_addPageLabels(pdf.pdf, style, str.encode(
        prefix), offset, rn, progress)
    checkerror()


def removePageLabels(pdf):
    """Removes all page labels from the document."""
    libc.pycpdf_removePageLabels(pdf.pdf)
    checkerror()


def getPageLabelStringForPage(pdf, pagenumber):
    """Calculate the full label string for a given page, and return it."""
    r = string_result(libc.pycpdf_getPageLabelStringForPage(
        pdf.pdf, pagenumber))
    checkerror()
    return r


def compositionJSON(filesize, pdf):
    """Get the composition in JSON format."""
    length = c_int()
    data = libc.pycpdf_compositionJSON(filesize, pdf.pdf, byref(length))
    return buffer_result(data, length)


def setLanguage(pdf, language):
    """Set the document's language, for example "en-US"."""
    libc.pycpdf_setLanguage(pdf.pdf, str.encode(language))
    checkerror()


def getLanguage(pdf):
    """Return the document's language, or "" if not set."""
    return string_result(libc.pycpdf_getLanguage(pdf.pdf))


def removeAllMetadata(pdf):
    """Remove all metadata streams from the document, not just the
    document-level one."""
    libc.pycpdf_removeAllMetadata(pdf.pdf)
    checkerror()


def addPageLabelsJSON(pdf, data):
    """Add page labels given in the JSON format used by "cpdf
    -print-page-labels-json"."""
    libc.pycpdf_addPageLabelsJSON(pdf.pdf, data, len(data))
    checkerror()


def signatureInfoJSON(pdf):
    """Return basic information about any digital signatures in the document
    as a JSON array."""
    length = c_int()
    data = libc.pycpdf_signatureInfoJSON(pdf.pdf, byref(length))
    return buffer_result(data, length)

# CHAPTER 12. File Attachments


def attachFile(filename, pdf):
    """Attach a file to the pdf. It is attached at document level."""
    libc.pycpdf_attachFile(str.encode(filename), pdf.pdf)
    checkerror()


def attachFileToPage(filename, pdf, pagenumber):
    """Attach a file, given its file name, pdf, and the page number to which
    it should be attached."""
    libc.pycpdf_attachFileToPage(str.encode(filename), pdf.pdf, pagenumber)
    checkerror()


def attachFileFromMemory(data, filename, pdf):
    """Attach a file from a byte array. It is attached at document level."""
    libc.pycpdf_attachFileFromMemory(
        data, len(data), str.encode(filename), pdf.pdf)
    checkerror()


def attachFileToPageFromMemory(data, filename, pdf, pagenumber):
    """Attach a file to a given pag from a byte array. It is attached at
    document level."""
    libc.pycpdf_attachFileToPageFromMemory(
        data, len(data), str.encode(filename), pdf.pdf, pagenumber)
    checkerror()


def removeAttachedFiles(pdf):
    """Remove all page- and document-level attachments from a document."""
    libc.pycpdf_removeAttachedFiles(pdf.pdf)
    checkerror()


class _Attachment(Structure):
    _fields_ = [('name', c_char_p), ('page', c_int), ('description', c_char_p),
                ('relationship', c_char_p), ('data', c_void_p),
                ('length', c_int)]


def getAttachments(pdf):
    """List the page- and document-level attachments of a PDF, including their
    data. Returns a list of tuples (name, page number, data, description,
    relationship). Page 0 = document-level attachment. The description and
    associated file relationship (e.g "Source") are "" if absent."""
    n = c_int()
    data = libc.pycpdf_getAttachments(pdf.pdf, byref(n))
    return array_result(data, n, _Attachment,
                        lambda a: (a.name.decode(), a.page,
                                   string_at(a.data, a.length) if a.data
                                   else b'',
                                   a.description.decode(),
                                   a.relationship.decode()))


def attachFileExtended(filename, pdf, pagenumber, relationship, description):
    """Attach a file, with an optional associated file relationship and
    description ("" for none). If pagenumber is zero, it is attached to the
    document, otherwise to the given page."""
    libc.pycpdf_attachFileExtended(str.encode(filename), pdf.pdf, pagenumber,
                                   str.encode(relationship),
                                   str.encode(description))
    checkerror()


def attachmentsJSON(pdf, include_data):
    """Return the attachments of a PDF as JSON, in the format of cpdf
    -list-attached-files -json, including their data if include_data is
    True."""
    length = c_int()
    data = libc.pycpdf_attachmentsJSON(pdf.pdf, include_data, byref(length))
    return buffer_result(data, length)


def addAttachmentsJSON(pdf, data):
    """Add attachments from JSON in the format returned by attachmentsJSON
    with include_data True. "Name" and "Data" are required; "Page" (0 or
    absent = document-level), "Description" and "Relationship" are
    optional."""
    libc.pycpdf_addAttachmentsJSON(pdf.pdf, data, len(data))
    checkerror()

# CHAPTER 13. Images


class _ImageResolution(Structure):
    _fields_ = [('page', c_int), ('name', c_char_p), ('xpixels', c_int),
                ('ypixels', c_int), ('xres', c_double), ('yres', c_double),
                ('objnum', c_int)]


def getImageResolution(pdf, resolution, inline):
    """Return a list of all uses of images in the PDF which do not meet the
    minimum required resolution in dpi (so a very high value returns all
    uses), including inline images if inline is True, as tuples of:
    (pagenumber, name, x pixels, y pixels, x resolution, y resolution, objnum).
    The object number is 0 for an inline image."""
    n = c_int()
    data = libc.pycpdf_getImageResolution(pdf.pdf, resolution, inline,
                                          byref(n))
    return array_result(data, n, _ImageResolution,
                        lambda i: (i.page, i.name.decode(), i.xpixels,
                                   i.ypixels, i.xres, i.yres, i.objnum))


def imageResolutionJSON(pdf, resolution, inline):
    """Return the image resolution data in JSON format, including inline
    images if inline is True."""
    length = c_int()
    data = libc.pycpdf_imageResolutionJSON(pdf.pdf, byref(length), resolution,
                                           inline)
    return buffer_result(data, length)


class _Image(Structure):
    _fields_ = [('objnum', c_int), ('pages', c_char_p), ('name', c_char_p),
                ('width', c_int), ('height', c_int), ('size', c_int),
                ('bpc', c_int), ('colspace', c_char_p), ('filter', c_char_p)]


def getImages(pdf, inline):
    """Return a list of images in the PDF, including inline images if inline
    is True, as tuples of:
    (object number, pages occurring, image name, width, height, size,
     bitspercomponent, color space, filter)
    The object number is 0 for an inline image. The pages are given as a page
    range."""
    n = c_int()
    data = libc.pycpdf_getImages(pdf.pdf, inline, byref(n))
    return array_result(data, n, _Image,
                        lambda i: (i.objnum, i.pages.decode(), i.name.decode(),
                                   i.width, i.height, i.size, i.bpc,
                                   i.colspace.decode(), i.filter.decode()))


def imagesJSON(pdf, inline):
    """Return the list of images in the PDF in JSON format, including inline
    images if inline is True."""
    length = c_int()
    data = libc.pycpdf_imagesJSON(pdf.pdf, inline, byref(length))
    return buffer_result(data, length)


def extractImages(pdf, r, output_spec, merge_masks, inline):
    """Extract the images on pages in the range to files. output_spec is as
    for cpdf's -extract-images -o, e.g "out/image%%%" to number them. If
    merge_masks is True, soft masks are combined with their images. If inline
    is True, inline images are extracted too."""
    libc.pycpdf_extractImages(pdf.pdf, range_arg(r), str.encode(output_spec),
                              merge_masks, inline)
    checkerror()


def extractSingleImage(pdf, objnum, filename, merge_masks):
    """Extract the image with the given object number (as returned by
    getImages) to the given file (without extension)."""
    libc.pycpdf_extractSingleImage(pdf.pdf, objnum, str.encode(filename),
                                   merge_masks)
    checkerror()


def processImages(pdf, r, jpeg_quality, jpeg_quality_lossless,
                  jpeg2000_quality_lossless, onebppmethod, dpi_threshold,
                  resample_factor, jpeg_to_jpeg_scale, jpeg_to_jpeg_dpi,
                  force):
    """Recompress or resample images on pages in the range. Qualities are
    0..100, with 101 meaning "do not convert" for the lossless options.
    onebppmethod is "JBIG2", "JBIG2Lossy", "CCITT", "CCITTG4" or "None".
    resample_factor is a percentage (101 means do not resample) applied to
    images above dpi_threshold dpi (0 means all). jpeg_to_jpeg_scale
    (percentage, 100 = none) and jpeg_to_jpeg_dpi (0 = none) rescale JPEGs.
    force processes images even if the result is larger. Needs ImageMagick for
    most operations, and jbig2enc for JBIG2; see setToolPath."""
    libc.pycpdf_processImages(pdf.pdf, range_arg(r), jpeg_quality,
                              jpeg_quality_lossless, jpeg2000_quality_lossless,
                              str.encode(onebppmethod), dpi_threshold,
                              resample_factor, jpeg_to_jpeg_scale,
                              jpeg_to_jpeg_dpi, force)
    checkerror()


def rasterize(pdf, r, device, resolution):
    """Replace pages in the range with images of themselves, using
    Ghostscript. device is a Ghostscript device, e.g "png16m", "png16malpha",
    "pnggray", "pngmono", "jpeg", "jpeggray". Resolution is in dpi."""
    libc.pycpdf_rasterize(pdf.pdf, range_arg(r), str.encode(device),
                          resolution)
    checkerror()


def outputImages(pdf, r, output_spec, device, resolution):
    """Render pages in the range to image files using Ghostscript. output_spec
    is as for cpdf's -output-image -o, e.g "out/page%%%.png". device and
    resolution are as for rasterize."""
    libc.pycpdf_outputImages(pdf.pdf, range_arg(r), str.encode(output_spec),
                             str.encode(device), resolution)
    checkerror()


# CHAPTER 14. Fonts


class _Font(Structure):
    _fields_ = [('page', c_int), ('name', c_char_p), ('type', c_char_p),
                ('encoding', c_char_p)]


def getFonts(pdf):
    """Get a list of (pagenumber, fontname, fonttype, fontencoding) tuples,
    showing each font used on each page."""
    n = c_int()
    data = libc.pycpdf_getFonts(pdf.pdf, byref(n))
    return array_result(data, n, _Font,
                        lambda f: (f.page, f.name.decode(), f.type.decode(),
                                   f.encoding.decode()))


def fontsJSON(pdf):
    """Return font information in JSON format."""
    length = c_int()
    data = libc.pycpdf_fontsJSON(pdf.pdf, byref(length))
    return buffer_result(data, length)


def removeFonts(pdf):
    """Remove all font data from a file."""
    libc.pycpdf_removeFonts(pdf.pdf)
    checkerror()


def copyFont(pdf, pdf2, r, pagenumber, fontname):
    """Copy the font with the given resource name (e.g "/F0", as reported by
    getFonts) from the given page of pdf to the pages in the range of pdf2.
    The name may be a chain through Form XObjects, e.g "/X1/F0". The new font
    is stored under its /BaseFont name. It is an error if the font is not
    found."""
    libc.pycpdf_copyFont(pdf.pdf, pdf2.pdf, range_arg(r), pagenumber,
                         str.encode(fontname))
    checkerror()


class _MissingFont(Structure):
    _fields_ = [('page', c_int), ('name', c_char_p), ('type', c_char_p),
                ('basefont', c_char_p), ('encoding', c_char_p)]


def getMissingFonts(pdf, r):
    """Return the fonts used but not embedded on the given pages, as a list of
    tuples (pagenumber, name, type, basefont, encoding), e.g (1, "/F0",
    "/Type1", "/Helvetica", "Built-in")."""
    n = c_int()
    data = libc.pycpdf_getMissingFonts(pdf.pdf, range_arg(r), byref(n))
    return array_result(data, n, _MissingFont,
                        lambda f: (f.page, f.name.decode(), f.type.decode(),
                                   f.basefont.decode(), f.encoding.decode()))


def embedMissingFonts(infile, outfile):
    """Embed missing fonts by running the file infile through Ghostscript,
    writing the result to outfile. Set the path to gs with setToolPath("gs",
    ...) if it is not on the PATH."""
    libc.pycpdf_embedMissingFonts(str.encode(infile), str.encode(outfile))
    checkerror()


def extractFontFile(pdf, pagenumber, fontname):
    """Return the embedded font file of the given font on the given page. The
    font is given by its resource name (e.g "/F0", or a chain through Form
    XObjects, e.g "/X1/F0") or its base font name (e.g "/Times-Italic"). It is
    an error if the font is not found or not embedded."""
    length = c_int()
    data = libc.pycpdf_extractFontFile(pdf.pdf, pagenumber,
                                       str.encode(fontname), byref(length))
    return buffer_result(data, length)


class _FontTableEntry(Structure):
    _fields_ = [('code', c_int), ('unicode', c_char_p), ('utf8', c_char_p),
                ('unicodename', c_char_p), ('glyphname', c_char_p)]


def getFontTable(pdf, pagenumber, fontname):
    """Return the encoding table of the given font (named as for
    extractFontFile) on the given page, as cpdf -print-font-table does: a list
    of tuples (code, unicode, utf8, unicodename, glyphname) for each code
    which maps to a glyph. For example (65, "0041", "A", "LATIN CAPITAL LETTER
    A", "A"). The unicode codepoint is in hex, or "" if unknown. The utf8 is
    "<nonprintable>" if the character is not printable."""
    n = c_int()
    data = libc.pycpdf_getFontTable(pdf.pdf, pagenumber, str.encode(fontname),
                                    byref(n))
    return array_result(data, n, _FontTableEntry,
                        lambda e: (e.code, e.unicode.decode(),
                                   e.utf8.decode(), e.unicodename.decode(),
                                   e.glyphname.decode()))

# CHAPTER 15. PDF and JSON


def JSONUTF8(utf8):
    """Set the JSON output format. If true, the newer UTF8 format is used.
    Default: False."""
    libc.pycpdf_JSONUTF8(utf8)
    checkerror()


def outputJSON(filename, parse_content, no_stream_data, decompress_streams, pdf):
    """Output a PDF in JSON format to the given filename. If parse_content is
    True, page content is parsed. If decompress_streams is True, streams are
    decompressed. If no_stream_data is True, all stream data is suppressed
    entirely."""
    libc.pycpdf_outputJSON(str.encode(filename),
                           parse_content, no_stream_data, decompress_streams, pdf.pdf)
    checkerror()


def outputJSONMemory(pdf, parse_content, no_stream_data, decompress_streams):
    """Like outputJSON, but writes to a byte array in memory, which is
    returned."""
    length = c_int()
    data = libc.pycpdf_outputJSONMemory(pdf.pdf, parse_content,
                                        no_stream_data, decompress_streams,
                                        byref(length))
    return buffer_result(data, length)


def fromJSON(filename):
    """Load a PDF from a JSON file given its filename."""
    pdf = Pdf(libc.pycpdf_fromJSON(str.encode(filename)))
    checkerror()
    return pdf


def fromJSONMemory(data):
    """ Load a PDF from JSON data in memory."""
    pdf = Pdf(libc.pycpdf_fromJSONMemory(data, len(data)))
    checkerror()
    return pdf


def pageContentJSON(pdf, r):
    """Return the content of pages in the range, interpreted, as JSON."""
    length = c_int()
    data = libc.pycpdf_pageContentJSON(pdf.pdf, range_arg(r), byref(length))
    return buffer_result(data, length)


# CHAPTER 16. Optional Content Groups


def getOCGList(pdf):
    """Return a list of Optional Content Groups in the given pdf as strings."""
    n = c_int()
    data = libc.pycpdf_getOCGList(pdf.pdf, byref(n))
    return strings_result(data, n)


def OCGRename(pdf, n_from, n_to):
    """Rename an optional content group."""
    libc.pycpdf_OCGRename(pdf.pdf, str.encode(n_from), str.encode(n_to))
    checkerror()


def OCGOrderAll(pdf):
    """Ensure that every optional content group appears in the OCG order list.
    """
    libc.pycpdf_OCGOrderAll(pdf.pdf)
    checkerror()


def OCGRemove(pdf):
    """Remove all optional content from a document."""
    libc.pycpdf_OCGRemove(pdf.pdf)
    checkerror()


def OCGReplace(pdf, filename):
    """Replace the optional content information of a document with that from a
    JSON file in the format output by "cpdf -ocg-list-json"."""
    libc.pycpdf_OCGReplace(pdf.pdf, str.encode(filename))
    checkerror()


def OCGCoalesce(pdf):
    """Coalesce optional content groups. For example, if we merge or stamp two
    files both with an OCG called "Layer 1", we will have two different
    optional content groups. This function will merge the two into a single
    optional content group."""
    libc.pycpdf_OCGCoalesce(pdf.pdf)
    checkerror()

# CHAPTER 17. Making New PDFs


def blankDocument(w, h, pages):
    """Create a blank document with pages of the given width (in points),
    height (in points), and number of pages."""
    pdf = Pdf(libc.pycpdf_blankDocument(w, h, pages))
    checkerror()
    return pdf


def blankDocumentPaper(papersize, pages):
    """Create a blank document with pages of the given paper size, and number
    of pages."""
    r = Pdf(libc.pycpdf_blankDocumentPaper(papersize, pages))
    checkerror()
    return r


def textToPDF(w, h, font, fontsize, r, g, b, margin, filename):
    """Typesets a UTF8 text file ragged right on a page of size w * h in points
    in the given font, font size and colour (components 0.0 - 1.0), with the
    given margin in points (negative for the default)."""
    pdf = Pdf(libc.pycpdf_textToPDF(w, h, str.encode(font), fontsize, r, g, b,
                                    margin, str.encode(filename)))
    checkerror()
    return pdf


def textToPDFMemory(w, h, font, fontsize, r, g, b, margin, data):
    """As textToPDF, but reading the text from a byte array."""
    pdf = Pdf(libc.pycpdf_textToPDFMemory(w, h, str.encode(font), fontsize, r,
                                          g, b, margin, data, len(data)))
    checkerror()
    return pdf


def textToPDFPaper(papersize, font, fontsize, r, g, b, margin, filename):
    """As textToPDF, but using a paper size."""
    pdf = Pdf(libc.pycpdf_textToPDFPaper(papersize, str.encode(font), fontsize,
                                         r, g, b, margin,
                                         str.encode(filename)))
    checkerror()
    return pdf


def textToPDFPaperMemory(papersize, font, fontsize, r, g, b, margin, data):
    """As textToPDFPaper, but reading the text from a byte array."""
    pdf = Pdf(libc.pycpdf_textToPDFPaperMemory(papersize, str.encode(font),
                                               fontsize, r, g, b, margin, data,
                                               len(data)))
    checkerror()
    return pdf


def fromPNG(filename):
    """Builds a PDF from a non-interlaced non-transparent PNG file."""
    pdf = Pdf(libc.pycpdf_fromPNG(str.encode(filename)))
    checkerror()
    return pdf


def fromPNGMemory(data):
    """Builds a PDF from a non-interlaced non-transparent PNG file bytearray."""
    pdf = Pdf(libc.pycpdf_fromPNGMemory(data, len(data)))
    checkerror()
    return pdf


def fromJPEG(filename):
    """Builds a PDF from a JPEG file."""
    pdf = Pdf(libc.pycpdf_fromJPEG(str.encode(filename)))
    checkerror()
    return pdf


def fromJPEGMemory(data):
    """Builds a PDF from a JPEG file bytearray."""
    pdf = Pdf(libc.pycpdf_fromJPEGMemory(data, len(data)))
    checkerror()
    return pdf


"""PDF/UA subformats."""
PDFUA1 = 0
PDFUA2 = 1


def blankDocumentPDFUA(subformat, title, papersize, pages):
    """Create a blank PDF/UA document of the given subformat (PDFUA1 or
    PDFUA2) with the given title, paper size and number of pages."""
    pdf = Pdf(libc.pycpdf_blankDocumentPDFUA(subformat, str.encode(title),
                                             papersize, pages))
    checkerror()
    return pdf


def portfolio(pdf, filenames, relationships, descriptions):
    """Make the PDF into a PDF portfolio containing the files given in the
    list filenames. relationships and descriptions are lists of strings, one
    for each file, any of which may be "", or may themselves be None if none
    are required."""
    libc.pycpdf_portfolio(pdf.pdf, strings_arg(filenames),
                          strings_arg(relationships),
                          strings_arg(descriptions), len(filenames))
    checkerror()

# CHAPTER 18. Drawing on PDFs


def drawBegin():
    """Sets up the drawing process. It must be called before any other draw*
    function."""
    libc.pycpdf_drawBegin()
    checkerror()


# Data given to drawJPEGMemory since the last drawEnd.
_drawData = []


def _keepDrawData(pdf):
    """Make data given to drawJPEGMemory live as long as the PDF it was drawn
    on."""
    global _drawData
    if _drawData:
        pdf._data = getattr(pdf, '_data', []) + _drawData
        _drawData = []


def drawEnd(pdf, r):
    """Commits the drawing to the given PDF on pages in the given range."""
    libc.pycpdf_drawEnd(pdf.pdf, range_arg(r))
    _keepDrawData(pdf)
    checkerror()


def drawEndExtended(pdf, r, underneath, bates, filename):
    """The same as drawEnd, but provides the special parameters which may be
    required when using drawSText."""
    libc.pycpdf_drawEndExtended(pdf.pdf, range_arg(r), underneath, bates,
                                str.encode(filename))
    _keepDrawData(pdf)
    checkerror()


def drawRect(x, y, w, h):
    """Add a rectangle to the current path."""
    libc.pycpdf_drawRect(x, y, w, h)
    checkerror()


def drawTo(x, y):
    """Move the current point to (x, y)."""
    libc.pycpdf_drawTo(x, y)
    checkerror()


def drawLine(x, y):
    """Adds a line from the current point to (x, y) to the current path."""
    libc.pycpdf_drawLine(x, y)
    checkerror()


def drawBez(x1, y1, x2, y2, x3, y3):
    """Adds a Bezier curve to the current path."""
    libc.pycpdf_drawBez(x1, y1, x2, y2, x3, y3)
    checkerror()


def drawBez23(x2, y2, x3, y3):
    """Adds a Bezier curve twith (x1, y1) = current point."""
    libc.pycpdf_drawBez23(x2, y2, x3, y3)
    checkerror()


def drawBez13(x1, y1, x3, y3):
    """Adds a Bezier curve with (x3, y3) = new current point."""
    libc.pycpdf_drawBez13(x1, y1, x3, y3)
    checkerror()


def drawCircle(x, y, r):
    """Adds a circle to the current path."""
    libc.pycpdf_drawCircle(x, y, r)
    checkerror()


def drawStroke():
    """Stroke the current path and clear it."""
    libc.pycpdf_drawStroke()
    checkerror()


def drawFill():
    """Fills the current path with a non-zero winding rule, and clears it. """
    libc.pycpdf_drawFill()
    checkerror()


def drawFillEo():
    """Fills the current path with an even-odd winding rule, and clears it. """
    libc.pycpdf_drawFillEo()
    checkerror()


def drawStrokeFill():
    """Fills and then strokes the current path with a non-zero winding rule,
    and clears it. """
    libc.pycpdf_drawStrokeFill()
    checkerror()


def drawStrokeFillEo():
    """Fills and then strokes the current path with an even-odd winding rule,
    and clears it. """
    libc.pycpdf_drawStrokeFillEo()
    checkerror()


def drawClose():
    """Closes the current path by appending a straight line segment from the
    current point to the starting point of the subpath. """
    libc.pycpdf_drawClose()
    checkerror()


def drawClip():
    """Uses the current path as a clipping region, using the non-zero winding
    rule. """
    libc.pycpdf_drawClip()
    checkerror()


def drawClipEo():
    """Uses the current path as a clipping region, using the even-odd winding
    rule. """
    libc.pycpdf_drawClipEo()
    checkerror()


def drawStrokeColGrey(g):
    """Changes to a greyscale stroke colourspace and sets the stroke colour.
    """
    libc.pycpdf_drawStrokeColGrey(g)
    checkerror()


def drawStrokeColRGB(r, g, b):
    """Changes to an RGB stroke colourspace and sets the stroke colour. """
    libc.pycpdf_drawStrokeColRGB(r, g, b)
    checkerror()


def drawStrokeColCYMK(c, y, m, k):
    """Changes to a CYMK stroke colourspace and sets the stroke colour. """
    libc.pycpdf_drawStrokeColCYMK(c, y, m, k)
    checkerror()


def drawFillColGrey(g):
    """Changes to a greyscale fill colourspace and sets the fill colour. """
    libc.pycpdf_drawFillColGrey(g)
    checkerror()


def drawFillColRGB(r, g, b):
    """Changes to an RGB fill colourspace and sets the fill colour. """
    libc.pycpdf_drawFillColRGB(r, g, b)
    checkerror()


def drawFillColCYMK(c, y, m, k):
    """Changes to a CYMK fill colourspace and sets the fill colour. """
    libc.pycpdf_drawFillColCYMK(c, y, m, k)
    checkerror()


def drawThick(thickness):
    """Sets the line thickness."""
    libc.pycpdf_drawThick(thickness)
    checkerror()


"""Cap types."""
capButt = 0
capRound = 1
capSquare = 2


def drawCap(captype):
    """Sets the line cap."""
    libc.pycpdf_drawCap(captype)
    checkerror()


"""Join types."""
joinMiter = 0
joinRound = 1
joinBevel = 2


def drawJoin(jointype):
    """Sets the line join type"""
    libc.pycpdf_drawJoin(jointype)
    checkerror()


def drawMiter(miter):
    """Sets the miter limit."""
    libc.pycpdf_drawMiter(miter)
    checkerror()


def drawDash(description):
    """Sets the line dash style"""
    libc.pycpdf_drawDash(str.encode(description))
    checkerror()


def drawPush():
    """Saves the current graphics state on the stack. """
    libc.pycpdf_drawPush()
    checkerror()


def drawPop():
    """Restores the graphics state from the stack. """
    libc.pycpdf_drawPop()
    checkerror()


def drawMatrix(a, b, c, d, e, f):
    """Appends the given matrix to the Current Transformation Matrix. """
    libc.pycpdf_drawMatrix(a, b, c, d, e, f)
    checkerror()


def drawMTrans(tx, ty):
    """Appends a translation by (tx, ty) to the Current Transformation Matrix.
    """
    libc.pycpdf_drawMTrans(tx, ty)
    checkerror()


def drawMRot(x, y, a):
    """Appends a rotation by a around (a, y) to the Current Transformation
    Matrix. """
    libc.pycpdf_drawMRot(x, y, a)
    checkerror()


def drawMScale(x, y, sx, sy):
    """Appends a scaling by (sx, sy) around (x, y) to the Current
    Transformation Matrix. """
    libc.pycpdf_drawMScale(x, y, sx, sy)
    checkerror()


def drawMShearX(x, y, a):
    """Appends an X shearing of angle a around (x, y) to the Current
    Transformation Matrix. """
    libc.pycpdf_drawMShearX(x, y, a)
    checkerror()


def drawMShearY(x, y, a):
    """Appends an X shearing of angle a around (x, y) to the Current
    Transformation Matrix. """
    libc.pycpdf_drawMShearY(x, y, a)
    checkerror()


def drawXObjBBox(x, y, w, h):
    """Sets the XObject bounding box. """
    libc.pycpdf_drawXObjBBox(x, y, w, h)
    checkerror()


def drawXObj(name):
    """Begins the storing of an XObject. """
    libc.pycpdf_drawXObj(str.encode(name))
    checkerror()


def drawEndXObj():
    """Ends the storing of an XObject."""
    libc.pycpdf_drawEndXObj()
    checkerror()


def drawUse(name):
    """Uses the named XObject. """
    libc.pycpdf_drawUse(str.encode(name))
    checkerror()


def drawJPEG(name, filename):
    """Loads a JPEG from the given file, storing it under the given name. """
    libc.pycpdf_drawJPEG(str.encode(name), str.encode(filename))
    checkerror()


def drawJPEGMemory(name, data):
    """Loads a JPEG from the given bytearray, storing it under the given name.
    """
    libc.pycpdf_drawJPEGMemory(str.encode(name), data, len(data))
    checkerror()
    # libcpdf uses the data in place, rather than copying it, so it must live
    # as long as the PDF it is eventually drawn on. See drawEnd.
    _drawData.append(data)


def drawPNG(name, filename):
    """Loads a non-interlaced non-transparent PNG from the given file, storing
    it under the given name. """
    libc.pycpdf_drawPNG(str.encode(name), str.encode(filename))
    checkerror()


def drawPNGMemory(name, data):
    """Loads a non-interlaced non-transparent PNG from the given bytearray,
    storing it under the given name. """
    libc.pycpdf_drawPNGMemory(str.encode(name), data, len(data))
    checkerror()


def drawImage(name):
    """Draws a stored image. To draw at the expected size, it is required to
    scale the Current Transformation Matrix by the width and height of the
    image. """
    libc.pycpdf_drawImage(str.encode(name))
    checkerror()


def drawFillOpacity(n):
    """Sets the fill opacity."""
    libc.pycpdf_drawFillOpacity(n)
    checkerror()


def drawStrokeOpacity(n):
    """Sets the stroke opacity."""
    libc.pycpdf_drawStrokeOpacity(n)
    checkerror()


def drawBT():
    """Begins a text section."""
    libc.pycpdf_drawBT()
    checkerror()


def drawET():
    """Ends a text section."""
    libc.pycpdf_drawET()
    checkerror()


def drawFont(name):
    """Sets the font."""
    libc.pycpdf_drawFont(str.encode(name))
    checkerror()


def drawFontSize(n):
    """Sets the font size."""
    libc.pycpdf_drawFontSize(n)
    checkerror()


def drawText(text):
    """Draws text."""
    libc.pycpdf_drawText(str.encode(text))
    checkerror()


def drawSText(text):
    """draws text with %Specials. You may need to use cpdf_drawEndExtended
    instead of cpdf_drawEnd later, to provide the extra information required.
    """
    libc.pycpdf_drawSText(str.encode(text))
    checkerror()


def drawLeading(n):
    """Sets the leading."""
    libc.pycpdf_drawLeading(n)
    checkerror()


def drawCharSpace(n):
    """Sets the character spacing."""
    libc.pycpdf_drawCharSpace(n)
    checkerror()


def drawWordSpace(n):
    """Sets the word spacing."""
    libc.pycpdf_drawWordSpace(n)
    checkerror()


def drawTextScale(n):
    """Sets the text scaling."""
    libc.pycpdf_drawTextScale(n)
    checkerror()


def drawRenderMode(n):
    """Sets the text rendering mode."""
    libc.pycpdf_drawRenderMode(n)
    checkerror()


def drawRise(n):
    """Sets the text rise."""
    libc.pycpdf_drawRise(n)
    checkerror()


def drawNL():
    """Moves to the next line. """
    libc.pycpdf_drawNL()
    checkerror()


def drawNewPage():
    """Moves to the next page, creating it if necessary, and setting the range
    to just that new page. """
    libc.pycpdf_drawNewPage()
    checkerror()

# CHAPTER 19. Miscellaneous


def draft(pdf, r, boxes):
    """Remove images on the given pages, replacing them with crossed boxes if
    'boxes' is True."""
    r = range_arg(r)
    libc.pycpdf_draft(pdf.pdf, r, boxes)
    checkerror()


def removeAllText(pdf, r):
    """Remove all text from the given pages in a document."""
    r = range_arg(r)
    libc.pycpdf_removeAllText(pdf.pdf, r)
    checkerror()


def blackText(pdf, r):
    """Blacken all text on the given pages."""
    r = range_arg(r)
    libc.pycpdf_blackText(pdf.pdf, r)
    checkerror()


def blackLines(pdf, r):
    """Blacken all lines on the given pages."""
    r = range_arg(r)
    libc.pycpdf_blackLines(pdf.pdf, r)
    checkerror()


def blackFills(pdf, r):
    """Blacken all fills on the given pages."""
    r = range_arg(r)
    libc.pycpdf_blackFills(pdf.pdf, r)
    checkerror()


def revealText(pdf, r):
    """Reveal hidden text on the given pages, such as the invisible text layer
    of an OCR'd scan, by removing all text rendering mode operators, so text
    is drawn in the default (fill) mode."""
    libc.pycpdf_revealText(pdf.pdf, range_arg(r))
    checkerror()


def getSpotColours(pdf):
    """Return a list of the names of the separation (spot) colours used in a
    PDF, without duplicates."""
    n = c_int()
    data = libc.pycpdf_getSpotColours(pdf.pdf, byref(n))
    return strings_result(data, n)


def thinLines(pdf, r, linewidth):
    """Thicken every line less than linewidth to linewidth. Thickness given in
    points."""
    r = range_arg(r)
    libc.pycpdf_thinLines(pdf.pdf, r, linewidth)
    checkerror()


def copyId(pdf, pdf2):
    """Copy the /ID from one pdf to pdf2."""
    libc.pycpdf_copyId(pdf.pdf, pdf2.pdf)
    checkerror()


def removeId(pdf):
    """Remove a document's /ID"""
    libc.pycpdf_removeId(pdf.pdf)
    checkerror()


def setVersion(pdf, version):
    """Set the minor version number of a document."""
    libc.pycpdf_setVersion(pdf.pdf, version)
    checkerror()


def setFullVersion(pdf, major, minor):
    """Set the major and minor version number of a document."""
    libc.pycpdf_setFullVersion(pdf.pdf, major, minor)
    checkerror()


def removeDictEntry(pdf, key):
    """Remove any dictionary entry with the given key anywhere in the
    document."""
    libc.pycpdf_removeDictEntry(pdf.pdf, str.encode(key))
    checkerror()


def removeDictEntrySearch(pdf, key, searchterm):
    """Remove any dictionary entry with the given key anywhere in the document,
    if its value matches the given search term."""
    libc.pycpdf_removeDictEntrySearch(
        pdf.pdf, str.encode(key), str.encode(searchterm))
    checkerror()


def replaceDictEntry(pdf, key, newvalue):
    """Replace any dictionary entry with the given key anywhere in the document
    using the new value given."""
    libc.pycpdf_replaceDictEntry(
        pdf.pdf, str.encode(key), str.encode(newvalue))
    checkerror()


def replaceDictEntrySearch(pdf, key, newvalue, searchterm):
    """Replace any dictionary entry with the given key anywhere in the
    document, if its value matches the given search term, with the new value
    given."""
    libc.pycpdf_replaceDictEntrySearch(
        pdf.pdf, str.encode(key), str.encode(newvalue), str.encode(searchterm))
    checkerror()


def getDictEntries(pdf, key):
    """Return JSON of any dict entries with the given key."""
    length = c_int()
    data = libc.pycpdf_getDictEntries(pdf.pdf, str.encode(key), byref(length))
    return buffer_result(data, length)


def removeClipping(pdf, r):
    """Remove all clipping from pages in the given range"""
    r = range_arg(r)
    libc.pycpdf_removeClipping(pdf.pdf, r)
    checkerror()


def removeJavaScript(pdf):
    """Remove all JavaScript from a document."""
    libc.pycpdf_removeJavaScript(pdf.pdf)
    checkerror()


def removeArticleThreads(pdf):
    """Remove article threads from a document."""
    libc.pycpdf_removeArticleThreads(pdf.pdf)
    checkerror()


def removePagePiece(pdf):
    """Remove page piece dictionaries from a document."""
    libc.pycpdf_removePagePiece(pdf.pdf)
    checkerror()


def removeSearchIndex(pdf):
    """Remove any search index from a document."""
    libc.pycpdf_removeSearchIndex(pdf.pdf)
    checkerror()


def removeOutputIntents(pdf):
    """Remove output intents from a document."""
    libc.pycpdf_removeOutputIntents(pdf.pdf)
    checkerror()


def removeWebCapture(pdf):
    """Remove web capture information from a document."""
    libc.pycpdf_removeWebCapture(pdf.pdf)
    checkerror()


def removeProcsets(pdf):
    """Remove procedure sets from a document."""
    libc.pycpdf_removeProcsets(pdf.pdf)
    checkerror()


def removeAcroForm(pdf):
    """Remove the interactive form and its fields from a document."""
    libc.pycpdf_removeAcroForm(pdf.pdf)
    checkerror()


def removeThumbnails(pdf):
    """Remove page thumbnails from a document."""
    libc.pycpdf_removeThumbnails(pdf.pdf)
    checkerror()


def removePageComments(pdf):
    """Remove comments in page content streams from a document."""
    libc.pycpdf_removePageComments(pdf.pdf)
    checkerror()


def containsJavaScript(pdf):
    """Return True if the document contains JavaScript."""
    r = libc.pycpdf_containsJavaScript(pdf.pdf)
    checkerror()
    return r


def sanitize(pdf):
    """Remove attachments, JavaScript, metadata, link annotations, thumbnails,
    page comments and invisible text, and blank the document information
    dictionary."""
    libc.pycpdf_sanitize(pdf.pdf)
    checkerror()


def removeMarkedContent(pdf, r):
    """Remove marked content from pages in the range."""
    libc.pycpdf_removeMarkedContent(pdf.pdf, range_arg(r))
    checkerror()


"""Object specifications for the following functions are as for cpdf's -obj:
an object number e.g "4", a chain of keys from the trailer e.g "/Root/Pages",
from an object number e.g "4/Resources", or from a page e.g "P1/Contents"."""


def getObjJSON(pdf, objspec):
    """Return the object given by the object specification in JSON format."""
    length = c_int()
    data = libc.pycpdf_getObjJSON(pdf.pdf, str.encode(objspec), byref(length))
    return buffer_result(data, length)


def replaceObj(pdf, chain, json):
    """Replace the object at the given chain of keys from the trailer, e.g
    "/Root/PageMode", with the one given in CPDFJSON format, e.g
    '{"N": "/UseThumbs"}' for a name."""
    libc.pycpdf_replaceObj(pdf.pdf, str.encode(chain), str.encode(json))
    checkerror()


def removeObj(pdf, objnum):
    """Remove the object with the given number, given as a string e.g "4"."""
    libc.pycpdf_removeObj(pdf.pdf, str.encode(objnum))
    checkerror()


def extractStream(pdf, objspec, decompress):
    """Return the data of a stream object, decompressed if decompress is
    True."""
    length = c_int()
    data = libc.pycpdf_extractStream(pdf.pdf, str.encode(objspec), decompress,
                                     byref(length))
    return buffer_result(data, length)


def replaceStream(pdf, objspec, filename):
    """Replace the data of a stream object with the contents of the given
    file."""
    libc.pycpdf_replaceStream(pdf.pdf, str.encode(objspec),
                              str.encode(filename))
    checkerror()

# CHAPTER 20. Accessibility (PDF/UA)


def verifyJSON(pdf, test):
    """Run the PDF/UA-1 Matterhorn protocol tests, or only the named one (e.g
    "01-005") if test is not "", returning failures as a JSON array."""
    length = c_int()
    data = libc.pycpdf_verifyJSON(pdf.pdf, str.encode(test), byref(length))
    return buffer_result(data, length)


def markAs(pdf, subformat):
    """Mark the document as conforming to PDF/UA-1 or PDF/UA-2 (PDFUA1 or
    PDFUA2). It does not check conformance."""
    libc.pycpdf_markAs(pdf.pdf, subformat)
    checkerror()


def removeMark(pdf):
    """Remove any PDF/UA conformance mark."""
    libc.pycpdf_removeMark(pdf.pdf)
    checkerror()


def extractStructTree(pdf):
    """Return the structure tree as JSON."""
    length = c_int()
    data = libc.pycpdf_extractStructTree(pdf.pdf, byref(length))
    return buffer_result(data, length)


def replaceStructTree(pdf, data):
    """Replace the structure tree with one, edited, from extractStructTree."""
    libc.pycpdf_replaceStructTree(pdf.pdf, data, len(data))
    checkerror()


def removeStructTree(pdf):
    """Remove the whole structure tree."""
    libc.pycpdf_removeStructTree(pdf.pdf)
    checkerror()


def markAsArtifact(pdf):
    """Mark all page content as artifact."""
    libc.pycpdf_markAsArtifact(pdf.pdf)
    checkerror()

# CHAPTER 21. Redaction

"""Redaction is controlled by settings which persist between calls until
changed or reset with redactReset."""


def redactReset():
    """Restore the default redaction settings."""
    libc.pycpdf_redactReset()
    checkerror()


def redactSetSpecs(text, images, inline_images, vectors, annotations):
    """Set what happens to each kind of content within the redacted area. Each
    is "leave", or "remove" or "chop" optionally followed by ",touches",
    ",encloses" or ",covers<n>" (n a percentage 0..99) e.g "remove,encloses".
    Defaults: text "remove,covers25", others "leave"."""
    libc.pycpdf_redactSetSpecs(str.encode(text), str.encode(images),
                               str.encode(inline_images), str.encode(vectors),
                               str.encode(annotations))
    checkerror()


def redactSetLinkSpecs(bookmarks, links, structure):
    """Set what happens to bookmarks and links ("leave", "remove,touches" or
    "remove,page") and to the structure tree ("leave", "remove,innermost",
    "remove,containing" or "remove,all"). Defaults: all "leave"."""
    libc.pycpdf_redactSetLinkSpecs(str.encode(bookmarks), str.encode(links),
                                   str.encode(structure))
    checkerror()


def redactSetAppearance(show, r, g, b, outline, opacity, linewidth,
                        underneath):
    """Set whether and how redacted areas are drawn: colour, whether outlined
    (with line width) rather than filled, opacity, and whether underneath the
    remaining content. Defaults: show, black, filled, opacity 1, linewidth 1,
    not underneath."""
    libc.pycpdf_redactSetAppearance(show, r, g, b, outline, opacity, linewidth,
                                    underneath)
    checkerror()


def redactSetInvert(invert):
    """If invert is True, redact everything outside the shapes rather than
    inside. Default: False."""
    libc.pycpdf_redactSetInvert(invert)
    checkerror()


def redactSetApplyAppearance(b):
    """If True, use the appearance from redaction annotations when applying
    them. Default: False."""
    libc.pycpdf_redactSetApplyAppearance(b)
    checkerror()


def redactSetSanitize(b):
    """If True, additionally sanitize the document (see sanitize) after
    redacting. Default: False."""
    libc.pycpdf_redactSetSanitize(b)
    checkerror()


def redactPages(pdf, r):
    """Redact the whole of each page in the range."""
    libc.pycpdf_redactPages(pdf.pdf, range_arg(r))
    checkerror()


def redactShape(pdf, r, rectangles):
    """Redact the given rectangles on each page in the range. Rectangles are
    as for cpdf's -redact-shape e.g "100 100 200 300" (x y w h) or several
    separated by semicolons."""
    libc.pycpdf_redactShape(pdf.pdf, range_arg(r), str.encode(rectangles))
    checkerror()


def redactApply(pdf, r):
    """Apply the redaction annotations on pages in the range."""
    libc.pycpdf_redactApply(pdf.pdf, range_arg(r))
    checkerror()


def redactApplyType(pdf, r, subtype):
    """Apply annotations of another subtype, e.g "Square" or "Highlight", as
    redactions."""
    libc.pycpdf_redactApplyType(pdf.pdf, range_arg(r), str.encode(subtype))
    checkerror()


def showBoundingBoxes(pdf, r):
    """Draw the bounding boxes of page content on pages in the range, which
    can help in choosing redaction shapes."""
    libc.pycpdf_showBoundingBoxes(pdf.pdf, range_arg(r))
    checkerror()
