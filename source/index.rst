Pycpdflib: PDF document manipulator
===================================

Pycpdflib is a library providing a huge range of tools for manipulating PDF files.
It is based on ``cpdf``, the command line tool for PDF manipulation. It
requires Python 3.8 or above.

License
-------

Pycpdflib itself is licensed under the BSD 3-clause license. See the file LICENSE
in the distribution.

However, using pycpdf requires the DLLs ``libpycpdf`` and
``libcpdf`` which are free for non-commercial use only. See the
`license file <https://github.com/coherentgraphics/cpdflib-binary/blob/master/LICENSE>`_.

Commercial licenses may be purchased from `Coherent Graphics Ltd
<https://www.coherentpdf.com/>`_.

Enquires to contact@coherentgraphics.co.uk

Documentation
-------------

This documentation should be read alongside the PDF manual `pycpdflibmanual.pdf
<https://coherentpdf.com/pycpdflibmanual.pdf>`_ which describes the command line
tools upon which ``pycpdflib`` is based, together with the Python interface.

There are `some examples
<https://github.com/coherentgraphics/python-libcpdf/tree/master/examples>`_ in
the project's GitHub repository.

Obtaining the libpycpdf and libcpdf DLLs
----------------------------------------

The DLLs required are available to download in binary form for most major
platforms `from here <https:://github.com/coherentgraphics/cpdflib-binary/>`_.
For other platforms, please write to contact@coherentgraphics.co.uk. 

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

Any function may raise the exception ``CPDFError``, carrying a string describing
the error.

Functions which operate on some of the pages of a document take a page range,
called ``r``: a string such as ``"1-12,18-end"``, interpreted with respect to
the document in question. For convenience, a list of page numbers such as
``[1, 2, 6]`` may be given instead. The syntax is described in the PDF manual
and in the ``pycpdflib`` module documentation. A range which refers to pages
which do not exist in the document is an error.

Functions which return lists of things return lists of numbers, strings, or
tuples whose fields are described with each function.

Text arguments and results are in UTF8. Data is of type 'bytes'.

Units are in PDF points (1/72 inch).

Angles are in degrees.


Built-in values
---------------

**Paper sizes**

``a0portrait`` ``a1portrait`` ``a2portrait`` ``a3portrait`` ``a4portrait`` ``a5portrait`` ``a0landscape``
``a1landscape`` ``a2landscape`` ``a3landscape`` ``a4landscape`` ``a5landscape`` ``usletterportrait``
``usletterlandscape`` ``uslegalportrait`` ``uslegallandscape``

**Permissions**

``noEdit`` ``noPrint`` ``noCopy`` ``noAnnot`` ``noForms`` ``noExtract`` ``noAssemble`` ``noHqPrint``

**Encryption methods**

``pdf40bit`` ``pdf128bit`` ``aes128bitfalse`` ``aes128bittrue`` ``aes256bitfalse`` ``aes256bittrue``
``aes256bitisofalse`` ``aes256bitisotrue``

**Positions**

*Positions with two numbers in a tuple e.g (posLeft, 10.0, 20.0)*

``posCentre`` ``posLeft`` ``posRight``

*Positions with one number in a tuple e.g (top, 5.0)*

``top`` ``topLeft`` ``topRight`` ``left`` ``bottomLeft`` ``bottomRight`` ``right``

*Positions with no numbers e.g diagonal*

``diagonal`` ``reverseDiagonal``

**Fonts**

``timesRoman`` ``timesBold`` ``timesItalic`` ``timesBoldItalic`` ``helvetica`` ``helveticaBold``
``helveticaOblique`` ``helveticaBoldOblique`` ``courier`` ``courierBold`` ``courierOblique``
``courierBoldOblique``

**Justification**

``leftJustify`` ``centreJustify`` ``rightJustify``

**Page layouts**

``singlePage`` ``oneColumn`` ``twoColumnLeft`` ``twoColumnRight`` ``twoPageLeft`` ``twoPageRight``

**Page modes**

``useNone`` ``useOutlines`` ``useThumbs`` ``useOC`` ``useAttachments``

**Page label styles**

``decimalArabic`` ``uppercaseRoman`` ``lowercaseRoman`` ``uppercaseLetters`` ``lowercaseLetters``
``noLabelPrefixOnly``

**PDF/UA subformats**

``PDFUA1`` ``PDFUA2``

**Line cap types**

``capButt`` ``capRound`` ``capSquare``

**Line join types**

``joinMiter`` ``joinRound`` ``joinBevel``

Chapter 0. Preliminaries
------------------------

.. currentmodule:: pycpdflib
.. autoclass:: Pdf
.. autofunction:: loadDLL
.. autoexception:: CPDFError
.. autofunction:: lastError
.. autofunction:: lastErrorString
.. autofunction:: checkerror
.. autofunction:: version
.. autofunction:: setFast
.. autofunction:: setSlow
.. autofunction:: embedStd14
.. autofunction:: embedStd14Dir
.. autofunction:: setProcessStructTrees
.. autofunction:: clearError
.. autofunction:: onExit

Chapter 1. Basics
-----------------

.. autofunction:: fromFile
.. autofunction:: fromFileLazy
.. autofunction:: fromMemory
.. autofunction:: fromMemoryLazy
.. autofunction:: enumeratePDFs
.. autofunction:: ptOfCm
.. autofunction:: ptOfMm
.. autofunction:: ptOfIn
.. autofunction:: cmOfPt
.. autofunction:: mmOfPt
.. autofunction:: inOfPt
.. autofunction:: parsePagespec
.. autofunction:: validatePagespec
.. autofunction:: pages
.. autofunction:: pagesFast
.. autofunction:: toFile
.. autofunction:: toFileExt
.. autofunction:: toMemory
.. autofunction:: toMemoryExt
.. autofunction:: pagesFastMemory
.. autofunction:: isEncrypted
.. autofunction:: toFileEncrypted
.. autofunction:: toFileEncryptedExt
.. autofunction:: toMemoryEncrypted
.. autofunction:: toMemoryEncryptedExt
.. autofunction:: decryptPdf
.. autofunction:: decryptPdfOwner
.. autofunction:: hasPermission
.. autofunction:: encryptionKind
.. autofunction:: loadFont
.. autofunction:: numberRevisions
.. autofunction:: fromFileRevision
.. autofunction:: setToolPath

Chapter 2. Merging and Splitting
--------------------------------

.. autofunction:: mergeSimple
.. autofunction:: merge
.. autofunction:: mergeSame
.. autofunction:: selectPages
.. autofunction:: splitOnBookmarks

Chapter 3. Pages
----------------

.. autofunction:: scalePages
.. autofunction:: scaleToFit
.. autofunction:: scaleToFitPaper
.. autofunction:: scaleContents
.. autofunction:: shiftContents
.. autofunction:: shiftBoxes
.. autofunction:: rotate
.. autofunction:: rotateBy
.. autofunction:: rotateContents
.. autofunction:: upright
.. autofunction:: hFlip
.. autofunction:: vFlip
.. autofunction:: crop
.. autofunction:: removeCrop
.. autofunction:: removeTrim
.. autofunction:: removeArt
.. autofunction:: removeBleed
.. autofunction:: trimMarks
.. autofunction:: showBoxes
.. autofunction:: hardBox
.. autofunction:: copyBox
.. autofunction:: centerToFit
.. autofunction:: centerToFitPaper
.. autofunction:: stretch

Chapter 4. Encryption
---------------------

Encryption covered under Chapter 1 in pycpdflib.

Chapter 5. Compression
----------------------

.. autofunction:: compress
.. autofunction:: decompress
.. autofunction:: squeezeInMemory

Chapter 6. Bookmarks
--------------------

.. autofunction:: getBookmarks
.. autofunction:: setBookmarks
.. autofunction:: getBookmarksJSON
.. autofunction:: setBookmarksJSON
.. autofunction:: bookmarksOpenToLevel
.. autofunction:: tableOfContents

Chapter 7. Presentations
------------------------

.. autofunction:: presentation

Chapter 8. Logos, Watermarks and Stamps
---------------------------------------

.. autofunction:: stampOn
.. autofunction:: stampUnder
.. autofunction:: stampExtended
.. autofunction:: combinePages
.. autofunction:: addText
.. autofunction:: addRectangle
.. autofunction:: addTextSimple
.. autofunction:: removeText
.. autofunction:: textWidth
.. autofunction:: addContent
.. autofunction:: stampAsXObject

Chapter 9. Multipage facilities
-------------------------------

.. autofunction:: twoUp
.. autofunction:: twoUpStack
.. autofunction:: impose
.. autofunction:: chop
.. autofunction:: chopH
.. autofunction:: chopV
.. autofunction:: padBefore
.. autofunction:: padAfter
.. autofunction:: padEvery
.. autofunction:: padMultiple
.. autofunction:: padMultipleBefore

Chapter 10. Annotations
-----------------------

.. autofunction:: annotationsJSON
.. autofunction:: removeAnnotations
.. autofunction:: setAnnotationsJSON
.. autofunction:: flattenAnnotations
.. autofunction:: copyAnnotations
.. autofunction:: addRedactionAnnotation

Chapter 11. Document Information and Metadata
---------------------------------------------

.. autofunction:: isLinearized
.. autofunction:: hasAcroForm
.. autofunction:: getSubformats
.. autofunction:: hasObjectStreams
.. autofunction:: id1
.. autofunction:: id2
.. autofunction:: getVersion
.. autofunction:: getMajorVersion
.. autofunction:: getTitle
.. autofunction:: getAuthor
.. autofunction:: getSubject
.. autofunction:: getKeywords
.. autofunction:: getCreator
.. autofunction:: getProducer
.. autofunction:: getCreationDate
.. autofunction:: getModificationDate
.. autofunction:: getTitleXMP
.. autofunction:: getAuthorXMP
.. autofunction:: getSubjectXMP
.. autofunction:: getKeywordsXMP
.. autofunction:: getCreatorXMP
.. autofunction:: getProducerXMP
.. autofunction:: getCreationDateXMP
.. autofunction:: getModificationDateXMP
.. autofunction:: setTitle
.. autofunction:: setAuthor
.. autofunction:: setSubject
.. autofunction:: setKeywords
.. autofunction:: setCreator
.. autofunction:: setProducer
.. autofunction:: setCreationDate
.. autofunction:: setModificationDate
.. autofunction:: setTitleXMP
.. autofunction:: setAuthorXMP
.. autofunction:: setSubjectXMP
.. autofunction:: setKeywordsXMP
.. autofunction:: setCreatorXMP
.. autofunction:: setProducerXMP
.. autofunction:: setCreationDateXMP
.. autofunction:: setModificationDateXMP
.. autofunction:: getDateComponents
.. autofunction:: dateStringOfComponents
.. autofunction:: getPageRotation
.. autofunction:: hasBox
.. autofunction:: numAnnots
.. autofunction:: getMediaBox
.. autofunction:: getCropBox
.. autofunction:: getTrimBox
.. autofunction:: getArtBox
.. autofunction:: getBleedBox
.. autofunction:: setMediaBox
.. autofunction:: setCropBox
.. autofunction:: setTrimBox
.. autofunction:: setArtBox
.. autofunction:: pageInfoJSON
.. autofunction:: setBleedBox
.. autofunction:: markTrapped
.. autofunction:: markUntrapped
.. autofunction:: markTrappedXMP
.. autofunction:: markUntrappedXMP
.. autofunction:: setPageLayout
.. autofunction:: getPageLayout
.. autofunction:: setPageMode
.. autofunction:: getPageMode
.. autofunction:: hideToolbar
.. autofunction:: getHideToolbar
.. autofunction:: hideMenubar
.. autofunction:: getHideMenubar
.. autofunction:: hideWindowUi
.. autofunction:: getHideWindowUi
.. autofunction:: fitWindow
.. autofunction:: getFitWindow
.. autofunction:: centerWindow
.. autofunction:: getCenterWindow
.. autofunction:: displayDocTitle
.. autofunction:: getDisplayDocTitle
.. autofunction:: nonFullScreenPageMode
.. autofunction:: getNonFullScreenPageMode
.. autofunction:: openAtPage
.. autofunction:: openAtPageCustom
.. autofunction:: setMetadataFromFile
.. autofunction:: setMetadataFromByteArray
.. autofunction:: getMetadata
.. autofunction:: removeMetadata
.. autofunction:: createMetadata
.. autofunction:: setMetadataDate
.. autofunction:: getPageLabels
.. autofunction:: addPageLabels
.. autofunction:: removePageLabels
.. autofunction:: getPageLabelStringForPage
.. autofunction:: compositionJSON
.. autofunction:: setLanguage
.. autofunction:: getLanguage
.. autofunction:: removeAllMetadata
.. autofunction:: addPageLabelsJSON
.. autofunction:: signatureInfoJSON

Chapter 12. File Attachments
----------------------------

.. autofunction:: attachFile
.. autofunction:: attachFileToPage
.. autofunction:: attachFileFromMemory
.. autofunction:: attachFileToPageFromMemory
.. autofunction:: removeAttachedFiles
.. autofunction:: getAttachments
.. autofunction:: attachFileExtended
.. autofunction:: attachmentsJSON
.. autofunction:: addAttachmentsJSON

Chapter 13. Images
------------------

.. autofunction:: getImageResolution
.. autofunction:: imageResolutionJSON
.. autofunction:: getImages
.. autofunction:: imagesJSON
.. autofunction:: extractImages
.. autofunction:: extractSingleImage
.. autofunction:: processImages
.. autofunction:: rasterize
.. autofunction:: outputImages

Chapter 14. Fonts
-----------------

.. autofunction:: getFonts
.. autofunction:: fontsJSON
.. autofunction:: removeFonts
.. autofunction:: copyFont
.. autofunction:: getMissingFonts
.. autofunction:: embedMissingFonts
.. autofunction:: extractFontFile
.. autofunction:: getFontTable

Chapter 15. PDF and JSON
------------------------

.. autofunction:: JSONUTF8
.. autofunction:: outputJSON
.. autofunction:: outputJSONMemory
.. autofunction:: fromJSON
.. autofunction:: fromJSONMemory
.. autofunction:: pageContentJSON

Chapter 16. Optional Content Groups
-----------------------------------

.. autofunction:: getOCGList
.. autofunction:: OCGRename
.. autofunction:: OCGOrderAll
.. autofunction:: OCGRemove
.. autofunction:: OCGReplace
.. autofunction:: OCGCoalesce

Chapter 17. Making New PDFs
---------------------------

.. autofunction:: blankDocument
.. autofunction:: blankDocumentPaper
.. autofunction:: textToPDF
.. autofunction:: textToPDFMemory
.. autofunction:: textToPDFPaper
.. autofunction:: textToPDFPaperMemory
.. autofunction:: fromPNG
.. autofunction:: fromPNGMemory
.. autofunction:: fromJPEG
.. autofunction:: fromJPEGMemory
.. autofunction:: blankDocumentPDFUA
.. autofunction:: portfolio

Chapter 18. Drawing on PDFs
---------------------------

.. autofunction:: drawBegin
.. autofunction:: drawEnd
.. autofunction:: drawEndExtended
.. autofunction:: drawRect
.. autofunction:: drawTo
.. autofunction:: drawLine
.. autofunction:: drawBez
.. autofunction:: drawBez23
.. autofunction:: drawBez13
.. autofunction:: drawCircle
.. autofunction:: drawStroke
.. autofunction:: drawFill
.. autofunction:: drawFillEo
.. autofunction:: drawStrokeFill
.. autofunction:: drawStrokeFillEo
.. autofunction:: drawClose
.. autofunction:: drawClip
.. autofunction:: drawClipEo
.. autofunction:: drawStrokeColGrey
.. autofunction:: drawStrokeColRGB
.. autofunction:: drawStrokeColCYMK
.. autofunction:: drawFillColGrey
.. autofunction:: drawFillColRGB
.. autofunction:: drawFillColCYMK
.. autofunction:: drawThick
.. autofunction:: drawCap
.. autofunction:: drawJoin
.. autofunction:: drawMiter
.. autofunction:: drawDash
.. autofunction:: drawPush
.. autofunction:: drawPop
.. autofunction:: drawMatrix
.. autofunction:: drawMTrans
.. autofunction:: drawMRot
.. autofunction:: drawMScale
.. autofunction:: drawMShearX
.. autofunction:: drawMShearY
.. autofunction:: drawXObjBBox
.. autofunction:: drawXObj
.. autofunction:: drawEndXObj
.. autofunction:: drawUse
.. autofunction:: drawJPEG
.. autofunction:: drawJPEGMemory
.. autofunction:: drawPNG
.. autofunction:: drawPNGMemory
.. autofunction:: drawImage
.. autofunction:: drawFillOpacity
.. autofunction:: drawStrokeOpacity
.. autofunction:: drawBT
.. autofunction:: drawET
.. autofunction:: drawFont
.. autofunction:: drawFontSize
.. autofunction:: drawText
.. autofunction:: drawSText
.. autofunction:: drawLeading
.. autofunction:: drawCharSpace
.. autofunction:: drawWordSpace
.. autofunction:: drawTextScale
.. autofunction:: drawRenderMode
.. autofunction:: drawRise
.. autofunction:: drawNL
.. autofunction:: drawNewPage

Chapter 19. Miscellaneous
-------------------------

.. autofunction:: draft
.. autofunction:: removeAllText
.. autofunction:: blackText
.. autofunction:: blackLines
.. autofunction:: blackFills
.. autofunction:: revealText
.. autofunction:: getSpotColours
.. autofunction:: thinLines
.. autofunction:: copyId
.. autofunction:: removeId
.. autofunction:: setVersion
.. autofunction:: setFullVersion
.. autofunction:: removeDictEntry
.. autofunction:: removeDictEntrySearch
.. autofunction:: replaceDictEntry
.. autofunction:: replaceDictEntrySearch
.. autofunction:: getDictEntries
.. autofunction:: removeClipping
.. autofunction:: removeJavaScript
.. autofunction:: removeArticleThreads
.. autofunction:: removePagePiece
.. autofunction:: removeSearchIndex
.. autofunction:: removeOutputIntents
.. autofunction:: removeWebCapture
.. autofunction:: removeProcsets
.. autofunction:: removeAcroForm
.. autofunction:: removeThumbnails
.. autofunction:: removePageComments
.. autofunction:: containsJavaScript
.. autofunction:: sanitize
.. autofunction:: removeMarkedContent
.. autofunction:: getObjJSON
.. autofunction:: replaceObj
.. autofunction:: removeObj
.. autofunction:: extractStream
.. autofunction:: replaceStream

Chapter 20. Accessibility (PDF/UA)
----------------------------------

.. autofunction:: verifyJSON
.. autofunction:: markAs
.. autofunction:: removeMark
.. autofunction:: extractStructTree
.. autofunction:: replaceStructTree
.. autofunction:: removeStructTree
.. autofunction:: markAsArtifact

Chapter 21. Redaction
---------------------

.. autofunction:: redactReset
.. autofunction:: redactSetSpecs
.. autofunction:: redactSetLinkSpecs
.. autofunction:: redactSetAppearance
.. autofunction:: redactSetInvert
.. autofunction:: redactSetApplyAppearance
.. autofunction:: redactSetSanitize
.. autofunction:: redactPages
.. autofunction:: redactShape
.. autofunction:: redactApply
.. autofunction:: redactApplyType
.. autofunction:: showBoundingBoxes
