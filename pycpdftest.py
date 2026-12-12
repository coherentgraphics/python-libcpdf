"""Uses every function in pycpdflib. Mirrors cpdflibtest.c in cpdflib-source,
so that the outputs may be compared (see ./differ)."""
import pycpdflib
import sys
import os

# DLL loading depends on your own platform. These are the author's settings.
if sys.platform.startswith('darwin'):
    pycpdflib.loadDLL("/Users/john/repos/python-libcpdf/libpycpdf.so")
elif sys.platform.startswith('linux'):
    pycpdflib.loadDLL("libpycpdf.so")
elif sys.platform.startswith('win32') or sys.platform.startswith('cygwin'):
    os.add_dll_directory("C:\\\\OCaml64/home/JohnWhitington/python-libcpdf/")
    pycpdflib.loadDLL("libpycpdf.dll")

manual = 'testinputs/cpdflibmanual.pdf'


def error(f, *args, expected=False):
    """Call f, which should fail, printing the error as cpdflibtest.c does."""
    if expected:
        print('(expected error) ', end='')
    try:
        f(*args)
    except pycpdflib.CPDFError as e:
        print(f'(1 | {e.message})')


def chapter0():
    print('***** CHAPTER 0. Preliminaries')
    print('---cpdf_startup()')
    print('---cpdf_version()')
    print(f'version = {pycpdflib.version()}')
    print('---cpdf_setFast()')
    pycpdflib.setFast()
    print('---cpdf_setSlow()')
    pycpdflib.setSlow()
    print('---cpdf_embedStd14()')
    pycpdflib.embedStd14(True)
    print('---cpdf_embedStd14Dir()')
    pycpdflib.embedStd14Dir('fonts')
    print('---cpdf_JSONUTF8()')
    pycpdflib.JSONUTF8(True)
    print('---cpdf_clearError()')
    pycpdflib.clearError()


def chapter1():
    print('***** CHAPTER 1. Basics')
    print('---cpdf_fromFile()')
    f = pycpdflib.fromFile(manual, '')
    print('---cpdf_fromFileLazy()')
    f2 = pycpdflib.fromFileLazy(manual, '')
    print('---cpdf_toMemory()')
    buf = pycpdflib.toMemory(f, False, False)
    print('---cpdf_fromMemory()')
    frommem = pycpdflib.fromMemory(buf, '')
    pycpdflib.toFile(frommem, 'testoutputs/01fromMemory.pdf', False, False)
    print('---cpdf_fromMemoryLazy()')
    frommemlazy = pycpdflib.fromMemoryLazy(buf, '')
    pycpdflib.toFile(frommemlazy, 'testoutputs/01fromMemoryLazy.pdf', False,
                     False)
    # As cpdflibtest.c, which deletes f and replaces f2 with frommem.
    del f
    f2 = frommem
    print('---cpdf_enumeratePDFs()')
    print(f'There are {len(pycpdflib.enumeratePDFs())} PDFs')
    print('---cpdf_ptOfIn()')
    print(f'One inch is {pycpdflib.ptOfIn(1.0):.6f} points')
    print('---cpdf_ptOfCm()')
    print(f'One centimetre is {pycpdflib.ptOfCm(1.0):.6f} points')
    print('---cpdf_ptOfMm()')
    print(f'One millimetre is {pycpdflib.ptOfMm(1.0):.6f} points')
    print('---cpdf_inOfPt()')
    print(f'One point is {pycpdflib.inOfPt(1.0):.6f} inches')
    print('---cpdf_cmOfPt()')
    print(f'One point is {pycpdflib.cmOfPt(1.0):.6f} centimetres')
    print('---cpdf_mmOfPt()')
    print(f'One point is {pycpdflib.mmOfPt(1.0):.6f} millimetres')
    print('---cpdf_parsePagespec()')
    pages = pycpdflib.parsePagespec(f2, '1-3,end')
    print('1-3,end is' + ''.join(f' {p}' for p in pages))
    print('---cpdf_validatePagespec()')
    print(f'Validating 1-3,end: {int(pycpdflib.validatePagespec("1-3,end"))}')
    print(f'Validating 1-3,,: {int(pycpdflib.validatePagespec("1-3,,"))}')
    print('---cpdf_pages()')
    print(f'Pages = {pycpdflib.pages(f2)}')
    print('---cpdf_pagesFast()')
    print(f'Pages = {pycpdflib.pagesFast("", manual)}')
    print('---cpdf_toFile()')
    fout = pycpdflib.fromFile(manual, '')
    pycpdflib.toFile(fout, 'testoutputs/01tofile.pdf', False, False)
    print('---cpdf_toFile() linearized')
    pycpdflib.toFile(fout, 'testoutputs/01tofilelinearized.pdf', True, False)
    print('islinearized:'
          f'{pycpdflib.isLinearized("testoutputs/01tofilelinearized.pdf")}')
    print('---cpdf_toMemory() linearized')
    linbuf = pycpdflib.toMemory(fout, True, False)
    linpdf = pycpdflib.fromMemory(linbuf, '')
    print(f'Pages = {pycpdflib.pages(linpdf)}')
    print('---cpdf_toFileEncrypted() linearized')
    linenc = pycpdflib.fromFile(manual, '')
    pycpdflib.toFileEncrypted(linenc, pycpdflib.aes256bitisotrue,
                              [pycpdflib.noEdit], 'owner', 'user', True, False,
                              'testoutputs/01tofilelinearizedencrypted.pdf')
    print('islinearized:' + str(pycpdflib.isLinearized(
        'testoutputs/01tofilelinearizedencrypted.pdf')))
    print('---cpdf_toFileExt()')
    pycpdflib.toFileExt(fout, 'testoutputs/01tofileext.pdf', False, True, True,
                        True, True)
    f3 = pycpdflib.fromFile(manual, '')
    print('---cpdf_isEncrypted()')
    print(f'isencrypted:{pycpdflib.isEncrypted(f3)}')
    print('---cpdf_isLinearized()')
    print(f'islinearized:{pycpdflib.isLinearized(manual)}')
    print('---cpdf_hasObjectStreams()')
    print(f'hasObjectStreams:{pycpdflib.hasObjectStreams(f3)}')
    print('---cpdf_id1()')
    print(f'id1:{pycpdflib.id1(f3)}')
    print('---cpdf_id2()')
    print(f'id2:{pycpdflib.id2(f3)}')
    print('---cpdf_hasAcroForm()')
    print(f'hasAcroForm:{pycpdflib.hasAcroForm(f3)}')
    print('---cpdf_getSubformats()')
    subs = pycpdflib.getSubformats(f3)
    print(f'n subformats: {len(subs)}')
    for s in subs:
        print(f'Subformat: {s}')
    print('---cpdf_toFileEncrypted()')
    pycpdflib.toFileEncrypted(f3, pycpdflib.pdf40bit, [pycpdflib.noEdit],
                              'owner', 'user', False, False,
                              'testoutputs/01encrypted.pdf')
    print('---cpdf_toFileEncryptedExt()')
    pycpdflib.toFileEncryptedExt(f3, pycpdflib.pdf40bit, [pycpdflib.noEdit],
                                 'owner', 'user', False, False, True, True,
                                 True, 'testoutputs/01encryptedext.pdf')
    pdfenc = pycpdflib.fromFile('testoutputs/01encrypted.pdf', 'user')
    print('---cpdf_hasPermission()')
    noedit = pycpdflib.hasPermission(pdfenc, pycpdflib.noEdit)
    nocopy = pycpdflib.hasPermission(pdfenc, pycpdflib.noCopy)
    print(f'Haspermission {noedit}, {nocopy}')
    print('---cpdf_encryptionKind()')
    print(f'encryption kind is {pycpdflib.encryptionKind(pdfenc)}')
    print('---cpdf_decryptPdf()')
    pycpdflib.decryptPdf(pdfenc, 'user')
    print('---cpdf_decryptPdfOwner()')
    pdfenc3 = pycpdflib.fromFile('testoutputs/01encrypted.pdf', '')
    pycpdflib.decryptPdfOwner(pdfenc3, 'owner')


def chapter2():
    print('***** CHAPTER 2. Merging and Splitting')
    mergepdf = pycpdflib.fromFile(manual, '')
    pdfs = [mergepdf, mergepdf, mergepdf]
    print('---cpdf_mergeSimple()')
    merged = pycpdflib.mergeSimple(pdfs)
    pycpdflib.toFile(merged, 'testoutputs/02merged.pdf', False, False)
    print('---cpdf_merge()')
    merged2 = pycpdflib.merge(pdfs, False, False)
    pycpdflib.toFile(merged2, 'testoutputs/02merged2.pdf', False, False)
    print('---cpdf_mergeSame()')
    merged3 = pycpdflib.mergeSame(pdfs, False, False, ['all', 'all', 'all'])
    pycpdflib.toFile(merged3, 'testoutputs/02merged3.pdf', False, False)
    print('---cpdf_selectPages()')
    selected = pycpdflib.selectPages(mergepdf, '1-3')
    pycpdflib.toFile(selected, 'testoutputs/02selected.pdf', False, False)
    print('---cpdf_splitOnBookmarks()')
    splitpdf = pycpdflib.fromFile(manual, '')
    splits = pycpdflib.splitOnBookmarks(splitpdf, 0)
    print(f'Split into {len(splits)} documents')
    for x, s in enumerate(splits[:3]):
        print(f'Document {x} has {pycpdflib.pages(s)} pages')


def chapter3():
    print('***** CHAPTER 3. Pages')
    r3 = 'all'
    p = [pycpdflib.fromFile(manual, '') for _ in range(20)]
    print('---cpdf_scalePages()')
    pycpdflib.scalePages(p[1], r3, 1.5, 1.8)
    pycpdflib.toFile(p[1], 'testoutputs/03scalepages.pdf', False, False)
    print('---cpdf_scaleToFit()')
    pycpdflib.scaleToFit(p[2], r3, 1.5, 1.8, 0.9, 0)
    pycpdflib.toFile(p[2], 'testoutputs/03scaletofit.pdf', False, False)
    print('---cpdf_scaleToFitPaper()')
    pycpdflib.scaleToFitPaper(p[3], r3, pycpdflib.a4portrait, 0.8, 0)
    pycpdflib.toFile(p[3], 'testoutputs/03scaletofitpaper.pdf', False, False)
    print('---cpdf_scaleToFitPaper() with rotation')
    rotatepdf = pycpdflib.fromFile(manual, '')
    pycpdflib.scaleToFitPaper(rotatepdf, r3, pycpdflib.a4landscape, 1.0, 90)
    pycpdflib.toFile(rotatepdf, 'testoutputs/03scaletofitrotate.pdf', False,
                     False)
    print('Page 1 rotation is now '
          f'{pycpdflib.getPageRotation(rotatepdf, 1)}')
    print('---cpdf_scaleToFit() with a bad rotation')
    error(pycpdflib.scaleToFit, rotatepdf, r3, 100, 100, 1.0, 45)
    print('---cpdf_scaleContents()')
    pycpdflib.scaleContents(p[4], r3, (pycpdflib.topLeft, 20), 2.0)
    pycpdflib.toFile(p[4], 'testoutputs/03scalecontents.pdf', False, False)
    print('---cpdf_shiftContents()')
    pycpdflib.shiftContents(p[5], r3, 1.5, 1.25)
    pycpdflib.toFile(p[5], 'testoutputs/03shiftcontents.pdf', False, False)
    print('---cpdf_shiftBoxes()')
    pycpdflib.shiftBoxes(p[5], r3, 100, 100)
    pycpdflib.toFile(p[5], 'testoutputs/03shiftboxes.pdf', False, False)
    print('---cpdf_rotate()')
    pycpdflib.rotate(p[6], r3, 90)
    pycpdflib.toFile(p[6], 'testoutputs/03rotate.pdf', False, False)
    print('---cpdf_rotateBy()')
    pycpdflib.rotateBy(p[7], r3, 90)
    pycpdflib.toFile(p[7], 'testoutputs/03rotateby.pdf', False, False)
    print('---cpdf_rotateContents()')
    pycpdflib.rotateContents(p[8], r3, 35.0)
    pycpdflib.toFile(p[8], 'testoutputs/03rotatecontents.pdf', False, False)
    print('---cpdf_upright()')
    pycpdflib.upright(p[9], r3)
    pycpdflib.toFile(p[9], 'testoutputs/03upright.pdf', False, False)
    print('---cpdf_hFlip()')
    pycpdflib.hFlip(p[10], r3)
    pycpdflib.toFile(p[10], 'testoutputs/03hflip.pdf', False, False)
    print('---cpdf_vFlip()')
    pycpdflib.vFlip(p[11], r3)
    pycpdflib.toFile(p[11], 'testoutputs/03vflip.pdf', False, False)
    print('---cpdf_crop()')
    pycpdflib.crop(p[12], r3, 0.0, 0.0, 400.0, 500.0)
    pycpdflib.toFile(p[12], 'testoutputs/03crop.pdf', False, False)
    print('---cpdf_trimMarks()')
    pycpdflib.trimMarks(p[13], r3)
    pycpdflib.toFile(p[13], 'testoutputs/03trim_marks.pdf', False, False)
    print('---cpdf_showBoxes()')
    pycpdflib.showBoxes(p[14], r3)
    pycpdflib.toFile(p[14], 'testoutputs/03show_boxes.pdf', False, False)
    print('---cpdf_hardBox()')
    pycpdflib.hardBox(p[15], r3, '/MediaBox')
    pycpdflib.toFile(p[15], 'testoutputs/03hard_box.pdf', False, False)
    print('---cpdf_copyBox()')
    copyboxpdf = pycpdflib.fromFile(manual, '')
    pycpdflib.setCropBox(copyboxpdf, r3, 50, 400, 50, 400)
    pycpdflib.copyBox(copyboxpdf, r3, '/CropBox', '/TrimBox', False)
    tminx, tmaxx, tminy, tmaxy = pycpdflib.getTrimBox(copyboxpdf, 1)
    print(f'Trim box is now {tminx:.6f} {tmaxx:.6f} {tminy:.6f} {tmaxy:.6f}')
    pycpdflib.toFile(copyboxpdf, 'testoutputs/03copybox.pdf', False, False)
    print('---cpdf_removeCrop()')
    pycpdflib.removeCrop(p[16], r3)
    pycpdflib.toFile(p[16], 'testoutputs/03remove_crop.pdf', False, False)
    print('---cpdf_removeTrim()')
    pycpdflib.removeTrim(p[17], r3)
    pycpdflib.toFile(p[17], 'testoutputs/03remove_trim.pdf', False, False)
    print('---cpdf_removeArt()')
    pycpdflib.removeArt(p[18], r3)
    pycpdflib.toFile(p[18], 'testoutputs/03remove_art.pdf', False, False)
    print('---cpdf_removeBleed()')
    pycpdflib.removeBleed(p[19], r3)
    pycpdflib.toFile(p[19], 'testoutputs/03remove_bleed.pdf', False, False)


def chapter5():
    print('***** CHAPTER 5. Compression')
    tocompress = pycpdflib.fromFile(manual, '')
    print('---cpdf_compress()')
    pycpdflib.compress(tocompress)
    pycpdflib.toFile(tocompress, 'testoutputs/05compressed.pdf', False, False)
    print('---cpdf_decompress()')
    pycpdflib.decompress(tocompress)
    pycpdflib.toFile(tocompress, 'testoutputs/05decompressed.pdf', False,
                     False)
    print('---cpdf_squeezeInMemory()')
    pycpdflib.squeezeInMemory(tocompress)
    pycpdflib.toFile(tocompress, 'testoutputs/05squeezedinmemory.pdf', False,
                     False)


def chapter6():
    print('***** CHAPTER 6. Bookmarks')
    markspdf = pycpdflib.fromFile(manual, '')
    print('---cpdf_getBookmarks()')
    marks = pycpdflib.getBookmarks(markspdf)
    print(f'There are {len(marks)} bookmarks')
    for level, page, text, openstatus in marks[:1]:
        print(f'Bookmark at level {level} points to page {page} and has text '
              f'"{text}" and open {int(openstatus)}')
    print('---cpdf_setBookmarks()')
    pycpdflib.setBookmarks(markspdf, [(0, 20, 'New bookmark!', True)])
    pycpdflib.toFile(markspdf, 'testoutputs/06newmarks.pdf', False, False)
    print('---cpdf_getBookmarksJSON()')
    marksjson = pycpdflib.fromFile(manual, '')
    marksdata = pycpdflib.getBookmarksJSON(marksjson, False)
    print(f'Contains {len(marksdata)} bytes of data')
    print('---cpdf_setBookmarksJSON()')
    pycpdflib.setBookmarksJSON(marksjson, marksdata)
    pycpdflib.toFile(marksjson, 'testoutputs/06jsonmarks.pdf', False, False)
    print('---cpdf_tableOfContents()')
    tocfile = pycpdflib.fromFile(manual, '')
    pycpdflib.loadFont('A', 'testinputs/NotoSans-Black.ttf')
    pycpdflib.tableOfContents(tocfile, 'A', 12.0, 'Table of Contents', False,
                              True)
    pycpdflib.toFile(tocfile, 'testoutputs/06toc.pdf', False, False)
    print('---cpdf_bookmarksOpenToLevel()')
    pycpdflib.bookmarksOpenToLevel(tocfile, 1)
    opened = pycpdflib.getBookmarks(tocfile)
    n_open = len([m for m in opened if m[3]])
    print(f'{n_open} of {len(opened)} bookmarks are now open')


def chapter8():
    print('***** CHAPTER 8. Logos, Watermarks and Stamps')
    textpos = (pycpdflib.topLeft, 20)
    textfile = pycpdflib.fromFile(manual, '')
    pycpdflib.loadFont('A', 'testinputs/NotoSans-Black.ttf')
    print('---cpdf_addText()')
    pycpdflib.addText(False,                   # Just get metrics
                      textfile,                # pdf
                      'all',                   # range
                      'Some Text~~~~~~~~~~!',  # text
                      textpos,                 # position
                      1.0,                     # line spacing
                      1,                       # starting bates number
                      0,                       # bates padding
                      'A',                     # font
                      20,                      # font size
                      0.5,                     # r
                      0.5,                     # g
                      0.5,                     # b
                      False,                   # underneath
                      '/CropBox',              # relative to crop box
                      True,                    # outline text
                      0.5,                     # opacity
                      pycpdflib.leftJustify,   # justification
                      False,                   # midline
                      False,                   # topline
                      0,                       # rotation
                      False,                   # URL border
                      '',                      # filename
                      1.0)                     # line width
    print('---cpdf_addText() rotated, Bates numbered')
    rotpos = (pycpdflib.left, 30.0)
    pycpdflib.addText(False, textfile, 'all', 'Page %Bates', rotpos, 1.0, 7, 6,
                      'Helvetica', 14.0, 0.0, 0.0, 1.0, False, '/MediaBox',
                      False, 1.0, pycpdflib.centreJustify, True, False, 90,
                      False, '', 1.0)
    print('---cpdf_addText() bad rotation')
    error(pycpdflib.addText, False, textfile, 'all', 'x', rotpos, 1.0, 0, 0,
          'Helvetica', 14.0, 0.0, 0.0, 0.0, False, '/MediaBox', False, 1.0,
          pycpdflib.leftJustify, False, False, 45, False, '', 1.0,
          expected=True)
    print('---cpdf_addRectangle()')
    pycpdflib.addRectangle(textfile, 'all', 100.0, 50.0,
                           (pycpdflib.bottomLeft, 20.0), 1.0, 0.0, 0.0, True,
                           2.0, 0.8, '/CropBox', False)
    print('---cpdf_addTextSimple()')
    pycpdflib.addTextSimple(textfile, 'all', 'The text!', textpos,
                            pycpdflib.timesRoman, 50.0)
    pycpdflib.toFile(textfile, 'testoutputs/08added_text.pdf', False, False)
    print('---cpdf_removeText()')
    pycpdflib.removeText(textfile, 'all')
    pycpdflib.toFile(textfile, 'testoutputs/08removed_text.pdf', False, False)
    print('---cpdf_textWidth()')
    width = pycpdflib.textWidth(pycpdflib.timesRoman,
                                'What is the width of this?')
    print(f'width is {width} thousandths of a point')
    stamp = pycpdflib.fromFile('logo.pdf', '')
    stampee = pycpdflib.fromFile(manual, '')
    print('---cpdf_stampOn()')
    pycpdflib.stampOn(stamp, stampee, 'all')
    print('---cpdf_stampUnder()')
    pycpdflib.stampUnder(stamp, stampee, 'all')
    print('---cpdf_stampExtended()')
    pycpdflib.stampExtended(stamp, stampee, 'all', True, True,
                            (pycpdflib.topLeft, 20), '/CropBox')
    pycpdflib.toFile(stamp, 'testoutputs/08stamp_after.pdf', False, False)
    pycpdflib.toFile(stampee, 'testoutputs/08stampee_after.pdf', False, False)
    c1 = pycpdflib.fromFile('logo.pdf', '')
    c2 = pycpdflib.fromFile(manual, '')
    print('---cpdf_combinePages()')
    c3 = pycpdflib.combinePages(c1, c2, False, False)
    pycpdflib.toFile(c3, 'testoutputs/08c3after.pdf', False, False)
    c4 = pycpdflib.combinePages(c2, c1, True, True)
    pycpdflib.toFile(c4, 'testoutputs/08c4underneath.pdf', False, False)
    undoc = pycpdflib.fromFile(manual, '')
    logo = pycpdflib.fromFile('logo.pdf', '')
    print('---cpdf_stampAsXObject()')
    name = pycpdflib.stampAsXObject(undoc, 'all', logo)
    content = (f'q 1 0 0 1 100 100 cm {name} Do Q q 1 0 0 1 300 300 cm {name} '
               f'Do Q q 1 0 0 1 500 500 cm {name} Do Q')
    print('---cpdf_addContent()')
    pycpdflib.addContent(content, True, undoc, 'all')
    pycpdflib.toFile(undoc, 'testoutputs/08demo.pdf', False, False)


def chapter9():
    print('***** CHAPTER 9. Multipage facilities')
    mp = pycpdflib.fromFile(manual, '')
    print('---cpdf_twoUp()')
    pycpdflib.twoUp(mp)
    pycpdflib.toFile(mp, 'testoutputs/09mp.pdf', False, False)
    print('---cpdf_twoUpStack()')
    mp2 = pycpdflib.fromFile(manual, '')
    pycpdflib.twoUpStack(mp2)
    pycpdflib.toFile(mp2, 'testoutputs/09mp2.pdf', False, False)
    print('---cpdf_impose()')
    mp25 = pycpdflib.fromFile(manual, '')
    pycpdflib.impose(mp25, 5.0, 4.0, False, False, False, False, False, 40.0,
                     20.0, 2.0)
    pycpdflib.toFile(mp25, 'testoutputs/09mp25.pdf', False, False)
    mp26 = pycpdflib.fromFile(manual, '')
    pycpdflib.impose(mp26, 2000, 1000, True, False, False, False, False, 40.0,
                     20.0, 2.0)
    pycpdflib.toFile(mp26, 'testoutputs/09mp26.pdf', False, False)
    print('---cpdf_chop()')
    mp25a = pycpdflib.fromFile(manual, '')
    pycpdflib.chop(mp25a, 'all', 2, 3, False, False, False)
    pycpdflib.toFile(mp25a, 'testoutputs/09mp25a.pdf', False, False)
    print('---cpdf_chopH()')
    mp25b = pycpdflib.fromFile(manual, '')
    pycpdflib.chopH(mp25b, 'all', False, 200.)
    pycpdflib.toFile(mp25b, 'testoutputs/09mp25b.pdf', False, False)
    print('---cpdf_chopV()')
    mp25c = pycpdflib.fromFile(manual, '')
    pycpdflib.chopV(mp25c, 'all', True, 300.)
    pycpdflib.toFile(mp25c, 'testoutputs/09mp25c.pdf', False, False)
    print('---cpdf_padBefore()')
    mp3 = pycpdflib.fromFile(manual, '')
    pycpdflib.padBefore(mp3, '1-10')
    pycpdflib.toFile(mp3, 'testoutputs/09mp3.pdf', False, False)
    print('---cpdf_padAfter()')
    mp4 = pycpdflib.fromFile(manual, '')
    pycpdflib.padAfter(mp4, '1-10')
    pycpdflib.toFile(mp4, 'testoutputs/09mp4.pdf', False, False)
    print('---cpdf_padEvery()')
    mp5 = pycpdflib.fromFile(manual, '')
    pycpdflib.padEvery(mp5, 5)
    pycpdflib.toFile(mp5, 'testoutputs/09mp5.pdf', False, False)
    print('---cpdf_padMultiple()')
    mp6 = pycpdflib.fromFile(manual, '')
    pycpdflib.padMultiple(mp6, 10)
    pycpdflib.toFile(mp6, 'testoutputs/09mp6.pdf', False, False)
    print('---cpdf_padMultipleBefore()')
    mp7 = pycpdflib.fromFile(manual, '')
    pycpdflib.padMultipleBefore(mp7, 23)
    pycpdflib.toFile(mp7, 'testoutputs/09mp7.pdf', False, False)


def chapter10():
    print('***** CHAPTER 10. Annotations')
    annot = pycpdflib.fromFile(manual, '')
    print('---cpdf_annotationsJSON()')
    data = pycpdflib.annotationsJSON(annot, 'all', '', '')
    print('---cpdf_annotationsJSON() links only')
    pycpdflib.addRedactionAnnotation(annot, '1', 10.0, 10.0, 50.0, 50.0, '',
                                     'Helvetica', 10.0)
    data = pycpdflib.annotationsJSON(annot, 'all', '', '')
    linkdata = pycpdflib.annotationsJSON(annot, 'all', '/Link', '')
    nonlinkdata = pycpdflib.annotationsJSON(annot, 'all', '', '/Link')
    ordered = len(data) > len(linkdata) > len(nonlinkdata) > 10
    print(f'all > links only > non-links > empty: {int(ordered)}')
    print(f'Contains {len(data)} bytes of data')
    print('---cpdf_removeAnnotations()')
    pycpdflib.removeAnnotations(annot, '1', '', '')
    print('---cpdf_setAnnotationsJSON()')
    pycpdflib.setAnnotationsJSON(annot, data)


def chapter11():
    print('***** CHAPTER 11. Document Information and Metadata')
    info = pycpdflib.fromFile(manual, '')
    r_info = 'all'
    print('---cpdf_getVersion()')
    print(f'minor version:{pycpdflib.getVersion(info)}')
    print('---cpdf_getMajorVersion()')
    print(f'major version:{pycpdflib.getMajorVersion(info)}')
    for name in ['Title', 'Author', 'Subject', 'Keywords', 'Creator',
                 'Producer', 'CreationDate', 'ModificationDate', 'TitleXMP',
                 'AuthorXMP', 'SubjectXMP', 'KeywordsXMP', 'CreatorXMP',
                 'ProducerXMP', 'CreationDateXMP', 'ModificationDateXMP']:
        print(f'---cpdf_get{name}()')
        value = getattr(pycpdflib, 'get' + name)(info)
        print(f'{name[0].lower() + name[1:]}: {value}'.replace(
            'creationDate', 'creationdate').replace('modificationDate',
                                                    'modificationdate'))
    print('---cpdf_pageInfoJSON()')
    pijson = pycpdflib.fromFile(manual, '')
    pidata = pycpdflib.pageInfoJSON(pijson)
    print(f'Contains {len(pidata)} bytes of data')
    for name, value in [('Title', 'title'), ('Author', 'author'),
                        ('Subject', 'subject'), ('Keywords', 'keywords'),
                        ('Creator', 'creator'), ('Producer', 'producer'),
                        ('CreationDate', 'now'), ('ModificationDate', 'now'),
                        ('TitleXMP', 'title'), ('AuthorXMP', 'author'),
                        ('SubjectXMP', 'subject'), ('KeywordsXMP', 'keywords'),
                        ('CreatorXMP', 'creator'), ('ProducerXMP', 'producer'),
                        ('CreationDateXMP', 'now'),
                        ('ModificationDateXMP', 'now')]:
        print(f'---cpdf_set{name}()')
        getattr(pycpdflib, 'set' + name)(info, value)
    pycpdflib.toFile(info, 'testoutputs/11setinfo.pdf', False, False)
    print('---cpdf_getDateComponents()')
    components = pycpdflib.getDateComponents('D:20061108125017Z')
    print('D:20061108125017Z = ' + ', '.join(str(c) for c in components))
    print('---cpdf_dateStringOfComponents()')
    print(pycpdflib.dateStringOfComponents(components))
    print('---cpdf_getPageRotation()')
    print(f'/Rotate on page 1 = {pycpdflib.getPageRotation(info, 1)}')
    print('---cpdf_hasBox()')
    print(f'hasbox: {pycpdflib.hasBox(info, 1, "/CropBox")}')
    print('---cpdf_numAnnots()')
    print(f'numAnnots: {pycpdflib.numAnnots(info, 1)}')
    for name, short in [('MediaBox', 'Media'), ('CropBox', 'Crop'),
                        ('BleedBox', 'Bleed'), ('ArtBox', 'Art'),
                        ('TrimBox', 'Trim')]:
        print(f'---cpdf_get{name}()')
        box = getattr(pycpdflib, 'get' + name)(info, 1)
        print(f'{short}: ' + ' '.join(f'{x:.6f}' for x in box))
    for name in ['MediaBox', 'CropBox', 'TrimBox', 'ArtBox', 'BleedBox']:
        print(f'---cpdf_set{name}()')
        getattr(pycpdflib, 'set' + name)(info, r_info, 100, 500, 150, 550)
    pycpdflib.toFile(info, 'testoutputs/11setboxes.pdf', False, False)
    print('---cpdf_markTrapped()')
    pycpdflib.markTrapped(info)
    print('---cpdf_markTrappedXMP()')
    pycpdflib.markTrappedXMP(info)
    pycpdflib.toFile(info, 'testoutputs/11trapped.pdf', False, False)
    print('---cpdf_markUntrapped()')
    pycpdflib.markUntrapped(info)
    print('---cpdf_markUntrappedXMP()')
    pycpdflib.markUntrappedXMP(info)
    pycpdflib.toFile(info, 'testoutputs/11untrapped.pdf', False, False)
    print('---cpdf_setPageLayout()')
    pycpdflib.setPageLayout(info, pycpdflib.twoColumnLeft)
    print('---cpdf_getPageLayout()')
    pycpdflib.getPageLayout(info)
    print('---cpdf_setPageMode()')
    pycpdflib.setPageMode(info, pycpdflib.useOutlines)
    print('---cpdf_getPageMode()')
    pycpdflib.getPageMode(info)
    print('---cpdf_hideToolbar()')
    pycpdflib.hideToolbar(info, True)
    print('---cpdf_getHideToolbar()')
    pycpdflib.getHideToolbar(info)
    print('---cpdf_hideMenubar()')
    pycpdflib.hideMenubar(info, True)
    print('---cpdf_getHideMenubar()')
    pycpdflib.getHideMenubar(info)
    print('---cpdf_hideWindowUi()')
    pycpdflib.hideWindowUi(info, True)
    print('---cpdf_getHideWindowUi()')
    pycpdflib.getHideWindowUi(info)
    print('---cpdf_fitWindow()')
    pycpdflib.fitWindow(info, True)
    print('---cpdf_getFitWindow()')
    pycpdflib.getFitWindow(info)
    print('---cpdf_centerWindow()')
    pycpdflib.centerWindow(info, True)
    print('---cpdf_getCenterWindow()')
    pycpdflib.getCenterWindow(info)
    print('---cpdf_displayDocTitle()')
    pycpdflib.displayDocTitle(info, True)
    print('---cpdf_getDisplayDocTitle()')
    pycpdflib.getDisplayDocTitle(info)
    print('---cpdf_nonFullScreenPageMode()')
    pycpdflib.nonFullScreenPageMode(info, pycpdflib.useOutlines)
    print('---cpdf_getNonFullScreenPageMode()')
    pycpdflib.getNonFullScreenPageMode(info)
    print('---cpdf_openAtPage()')
    pycpdflib.openAtPage(info, True, 4)
    print('---cpdf_openAtPageCustom()')
    pycpdflib.openAtPageCustom(info, '[4 /FitR 100 100 300 300]')
    pycpdflib.toFile(info, 'testoutputs/11open.pdf', False, False)
    print('---cpdf_setMetadataFromFile()')
    pycpdflib.setMetadataFromFile(info, manual)
    pycpdflib.toFile(info, 'testoutputs/11metadata1.pdf', False, False)
    print('---cpdf_setMetadataFromByteArray()')
    pycpdflib.setMetadataFromByteArray(info, b'BYTEARRAY')
    pycpdflib.toFile(info, 'testoutputs/11metadata2.pdf', False, False)
    print('---cpdf_getMetadata()')
    pycpdflib.getMetadata(info)
    print('---cpdf_removeMetadata()')
    pycpdflib.removeMetadata(info)
    print('---cpdf_createMetadata()')
    pycpdflib.createMetadata(info)
    pycpdflib.toFile(info, 'testoutputs/11metadata3.pdf', False, False)
    print('---cpdf_setMetadataDate()')
    pycpdflib.setMetadataDate(info, 'now')
    pycpdflib.toFile(info, 'testoutputs/11metadata4.pdf', False, False)
    print('---cpdf_addPageLabels()')
    pycpdflib.addPageLabels(info, (pycpdflib.uppercaseRoman, 'PREFIX-', 1,
                                   r_info), False)
    print('---cpdf_getPageLabels()')
    labels = pycpdflib.getPageLabels(info)
    print(f'There are {len(labels)} labels')
    style, prefix, startpage, startvalue = labels[0]
    print(f'Page label: {style}, {prefix}, {startpage}, {startvalue}')
    print('---cpdf_removePageLabels()')
    pycpdflib.removePageLabels(info)
    pycpdflib.toFile(info, 'testoutputs/11pagelabels.pdf', False, False)
    print('---cpdf_getPageLabelStringForPage()')
    print('Label string is '
          f'{pycpdflib.getPageLabelStringForPage(info, 1)}')
    print('---cpdf_compositionJSON()')
    compjson = pycpdflib.fromFile(manual, '')
    compdata = pycpdflib.compositionJSON(1000000, compjson)
    print(f'Contains {len(compdata)} bytes of data')


def chapter12():
    print('***** CHAPTER 12. File Attachments')
    attachments = pycpdflib.fromFile('testinputs/has_attachments.pdf', '')
    print('---cpdf_attachFile()')
    pycpdflib.attachFile('testinputs/image.pdf', attachments)
    print('---cpdf_attachFileToPage()')
    pycpdflib.attachFileToPage('testinputs/image.pdf', attachments, 1)
    print('---cpdf_attachFileFromMemory()')
    pycpdflib.attachFileFromMemory(b'', 'metadata.txt', attachments)
    print('---cpdf_attachFileToPageFromMemory()')
    pycpdflib.attachFileToPageFromMemory(b'', 'metadata.txt', attachments, 1)
    pycpdflib.toFile(attachments, 'testoutputs/12with_attachments.pdf', False,
                     False)
    print('---cpdf_getAttachments()')
    atts = pycpdflib.getAttachments(attachments)
    print(f'There are {len(atts)} attachments to get')
    for x, (name, page, data, _, _) in enumerate(atts):
        print(f'Attachment {x} is named {name}')
        print(f'It is on page {page}')
        print(f'Contains {len(data)} bytes of data')
    print('---cpdf_attachmentsJSON()')
    attjson = pycpdflib.attachmentsJSON(attachments, True)
    print(f'Contains {len(attjson)} bytes of data')
    attjson_nodata = pycpdflib.attachmentsJSON(attachments, False)
    print(f'Without data: {attjson_nodata.decode()}')
    print('---cpdf_removeAttachedFiles()')
    pycpdflib.removeAttachedFiles(attachments)
    pycpdflib.toFile(attachments, 'testoutputs/12removed_attachments.pdf',
                     False, False)
    print('---cpdf_addAttachmentsJSON()')
    pycpdflib.addAttachmentsJSON(attachments, attjson)
    readded = pycpdflib.getAttachments(attachments)
    print(f'There are {len(readded)} attachments after adding from JSON')
    for name, page, data, _, _ in readded:
        print(f'{name} on page {page}, {len(data)} bytes')
    pycpdflib.toFile(attachments, 'testoutputs/12attachmentsjson.pdf', False,
                     False)
    print('---cpdf_addAttachmentsJSON() with bad JSON')
    error(pycpdflib.addAttachmentsJSON, attachments, b'[{"Page": 0}]')


def chapter13():
    print('***** CHAPTER 13. Images')
    print('---cpdf_getImages()')
    images2 = pycpdflib.fromFile('testinputs/image.pdf', '')
    for i in pycpdflib.getImages(images2, True):
        print('IMAGE: ' + ', '.join(str(x) for x in i))
    print('---cpdf_getImageResolution()')
    images = pycpdflib.fromFile('testinputs/image.pdf', '')
    for (page, name, xpixels, ypixels, xres, yres, objnum) in \
            pycpdflib.getImageResolution(images, 500000., True):
        print(f'IMAGE: {page}, {name}, {xpixels}, {ypixels}, {xres:.6f}, '
              f'{yres:.6f}, {objnum}')
    print('---cpdf_imageResolutionJSON()')
    irdata = pycpdflib.imageResolutionJSON(images, 300., True)
    print(f'Contains {len(irdata)} bytes of data')
    print('---cpdf_imagesJSON()')
    irdata2 = pycpdflib.imagesJSON(images, True)
    print(f'Contains {len(irdata2)} bytes of data')


def chapter14():
    print('***** CHAPTER 14. Fonts')
    fonts = pycpdflib.fromFile(manual, '')
    fonts2 = pycpdflib.fromFile('testinputs/frontmatter.pdf', '')
    print('---cpdf_getFonts()')
    for page, name, typ, encoding in pycpdflib.getFonts(fonts)[:1]:
        print(f'Page {page}, font {name} has type {typ} and encoding '
              f'{encoding}')
    print('---cpdf_fontsJSON()')
    fontsjson = pycpdflib.fromFile(manual, '')
    fontsdata = pycpdflib.fontsJSON(fontsjson)
    print(f'Contains {len(fontsdata)} bytes of data')
    print('---cpdf_copyFont()')
    pycpdflib.copyFont(fonts, fonts2, 'all', 1, '/F55')
    pycpdflib.toFile(fonts2, 'testoutputs/14copy_font.pdf', False, False)
    for page, name, _, _ in pycpdflib.getFonts(fonts2):
        if page == 1:
            print(f'After copy, page 1 has font {name}')
    print('---cpdf_copyFont() with a missing font')
    error(pycpdflib.copyFont, fonts, fonts2, 'all', 1, '/NoSuchFont')
    print('---cpdf_getMissingFonts()')
    hello = pycpdflib.fromFile('hello.pdf', '')
    missing = pycpdflib.getMissingFonts(hello, 'all')
    print(f'There are {len(missing)} missing fonts')
    for page, name, typ, basefont, encoding in missing:
        print(f'Page {page}, font {name}, type {typ}, basefont {basefont}, '
              f'encoding {encoding}')
    print('---cpdf_embedMissingFonts()')
    pycpdflib.setToolPath('gs', '/no/such/gs')
    error(pycpdflib.embedMissingFonts, 'hello.pdf',
          'testoutputs/14embedded.pdf', expected=True)
    pycpdflib.setToolPath('gs', 'gs')
    print('---cpdf_extractFontFile()')
    fontfile = pycpdflib.extractFontFile(fonts, 1, '/F55')
    print(f'Font file has {len(fontfile)} bytes')
    print('---cpdf_extractFontFile() by base font name')
    fontfile = pycpdflib.extractFontFile(fonts, 1, '/MBTGWJ+NimbusSanL-Bold')
    print(f'Font file has {len(fontfile)} bytes')
    print('---cpdf_extractFontFile() with a missing font')
    error(pycpdflib.extractFontFile, fonts, 1, '/NoSuchFont', expected=True)
    print('---cpdf_getFontTable()')
    table = pycpdflib.getFontTable(fonts, 1, '/F55')
    print(f'Font table has {len(table)} entries')
    for code, unicode, utf8, unicodename, glyphname in table[:3]:
        print(f'{code} = U+{unicode} ({utf8} - {unicodename}) = {glyphname}')
    print('---cpdf_getFontTable() by base font name')
    table = pycpdflib.getFontTable(fonts, 1, '/MBTGWJ+NimbusSanL-Bold')
    print(f'Font table has {len(table)} entries')
    print('---cpdf_removeFonts()')
    pycpdflib.removeFonts(fonts)
    pycpdflib.toFile(fonts, 'testoutputs/14remove_fonts.pdf', False, False)


def chapter15():
    print('***** CHAPTER 15. PDF and JSON')
    print('---cpdf_outputJSON()')


def chapter16():
    ocg = pycpdflib.fromFile('testinputs/has_ocgs.pdf', '')
    print('***** CHAPTER 16. Optional Content Groups')
    print('---cpdf_getOCGList()')
    print(pycpdflib.getOCGList(ocg)[0])
    print('---cpdf_OCGCoalesce()')
    pycpdflib.OCGCoalesce(ocg)
    print('---cpdf_OCGRename()')
    pycpdflib.OCGRename(ocg, 'Layer 1', 'Layer 2')
    print('---cpdf_OCGOrderAll()')
    pycpdflib.OCGOrderAll(ocg)


def chapter17():
    print('***** CHAPTER 17. Creating New PDFs')
    print('---cpdf_blankDocument()')
    blankdoc = pycpdflib.blankDocument(100.0, 200.0, 20)
    pycpdflib.toFile(blankdoc, 'testoutputs/17blank.pdf', False, False)
    print('---cpdf_blankDocumentPaper()')
    blanksized = pycpdflib.blankDocumentPaper(pycpdflib.a4portrait, 10)
    pycpdflib.toFile(blanksized, 'testoutputs/17blanka4.pdf', False, False)
    print('---cpdf_textToPDF()')
    ttpdf = pycpdflib.textToPDF(500.0, 600.0, 'A', 8.0, 0.0, 0.0, 0.5, 72.0,
                                'pycpdftest.py')
    pycpdflib.toFile(ttpdf, 'testoutputs/17ttpdf.pdf', False, False)
    print('---cpdf_textToPDFMemory()')
    s = b'Hello, World!'
    ttpdf2 = pycpdflib.textToPDFMemory(500.0, 600.0, 'A', 8.0, 0.0, 0.0, 0.0,
                                       -1.0, s)
    pycpdflib.toFile(ttpdf2, 'testoutputs/17ttpdf2.pdf', False, False)
    print('---cpdf_textToPDFPaper()')
    ttpdfpaper = pycpdflib.textToPDFPaper(pycpdflib.a4portrait, 'A', 10.0, 0.0,
                                          0.0, 0.0, -1.0, 'pycpdftest.py')
    pycpdflib.toFile(ttpdfpaper, 'testoutputs/17ttpdfpaper.pdf', False, False)
    print('---cpdf_textToPDFPaperMemory()')
    ttpdfpaper2 = pycpdflib.textToPDFPaperMemory(pycpdflib.a4portrait, 'A',
                                                 10.0, 1.0, 0.0, 0.0, 36.0, s)
    pycpdflib.toFile(ttpdfpaper2, 'testoutputs/17ttpdfpaper2.pdf', False,
                     False)
    print('---cpdf_fromPNG()')
    png = pycpdflib.fromPNG('testinputs/png.png')
    pycpdflib.toFile(png, 'testoutputs/17png.pdf', False, False)
    print('---cpdf_fromPNGMemory()')
    with open('testinputs/png.png', 'rb') as fh:
        pngdata = fh.read()
    png2 = pycpdflib.fromPNGMemory(pngdata)
    pycpdflib.toFile(png2, 'testoutputs/17png2.pdf', False, False)
    print('---cpdf_fromJPEG()')
    jpg = pycpdflib.fromJPEG('testinputs/jpg.jpg')
    pycpdflib.toFile(jpg, 'testoutputs/17jpg.pdf', False, False)
    print('---cpdf_fromJPEGMemory()')
    with open('testinputs/jpg.jpg', 'rb') as fh:
        jpgdata = fh.read()
    jpg2 = pycpdflib.fromJPEGMemory(jpgdata)
    pycpdflib.toFile(jpg2, 'testoutputs/17jpg2.pdf', False, False)


def chapter18():
    print('***** CHAPTER 18. Drawing on PDFs')
    draw = pycpdflib.fromFile('hello.pdf', '')
    p = pycpdflib
    print('---cpdf_drawBegin()')
    p.drawBegin()
    print('---cpdf_drawTo()')
    p.drawTo(0, 0)
    print('---cpdf_drawLine()')
    p.drawLine(100, 100)
    print('---cpdf_drawStroke()')
    p.drawStroke()
    print('---cpdf_drawRect()')
    p.drawRect(200.0, 200.0, 300.0, 300.0)
    p.drawFill()
    print('---cpdf_drawBez()')
    p.drawTo(300.0, 300.0)
    p.drawStrokeColRGB(1.0, 0.0, 0.0)
    p.drawBez(100.0, 200.0, 100.0, 100.0, 200.0, 250.0)
    print('---cpdf_drawBez23()')
    p.drawBez23(50.0, 450.0, 200.0, 50.0)
    print('---cpdf_drawBez13()')
    p.drawBez13(75.0, 150.0, 123.0, 456.0)
    p.drawStroke()
    print('---cpdf_drawCircle()')
    p.drawFillColRGB(0.0, 1.0, 0.5)
    p.drawCircle(500.0, 400.0, 50.0)
    p.drawFill()
    print('---cpdf_drawStrokeColGrey()')
    p.drawStrokeColGrey(0.5)
    p.drawCircle(500.0, 420.0, 50.0)
    p.drawStroke()
    print('---cpdf_drawStrokeColRGB()')
    p.drawStrokeColRGB(0.5, 0.0, 0.5)
    p.drawCircle(500.0, 440.0, 50.0)
    p.drawStroke()
    print('---cpdf_drawStrokeColCYMK()')
    p.drawStrokeColCYMK(0.3, 0.4, 0.5, 0.1)
    p.drawCircle(500.0, 460.0, 50.0)
    p.drawStroke()
    print('---cpdf_drawFillColGrey()')
    p.drawFillColGrey(0.5)
    p.drawCircle(500.0, 480.0, 50.0)
    p.drawFill()
    print('---cpdf_drawFillColRGB()')
    p.drawFillColRGB(0.5, 0.0, 0.5)
    p.drawCircle(500.0, 500.0, 50.0)
    p.drawFill()
    print('---cpdf_drawFillColCYMK()')
    p.drawFillColCYMK(0.3, 0.4, 0.5, 0.1)
    p.drawCircle(500.0, 520.0, 50.0)
    p.drawFill()
    print('---cpdf_drawFill()')
    p.drawFill()

    def star(x, y):
        p.drawTo(x, y)
        p.drawLine(x, y + 200)
        p.drawLine(x + 100, y)
        p.drawLine(x - 100, y + 100)
        p.drawLine(x + 100, y + 100)
        p.drawClose()
    star(100, 100)
    print('---cpdf_drawFillEo()')
    p.drawFill()
    p.drawFillColRGB(0, 0.5, 0)
    star(100, 100)
    print('---cpdf_drawFillEo()')
    p.drawFillEo()
    star(300, 300)
    print('---cpdf_drawStrokeFill()')
    p.drawStrokeFill()
    p.drawFillColRGB(0, 0, 0.5)
    p.drawStrokeColRGB(0, 0.5, 0.5)
    p.drawFillEo()
    star(300, 300)
    print('---cpdf_drawStrokeFillEo()')
    p.drawStrokeFillEo()
    print('---cpdf_drawClose()')
    p.drawClose()
    p.drawPush()
    p.drawCircle(300, 300, 100)
    print('---cpdf_drawClip()')
    p.drawClip()
    p.drawCircle(300, 350, 100)
    p.drawFill()
    p.drawCircle(500, 500, 300)
    print('---cpdf_drawClipEo()')
    p.drawClipEo()
    p.drawCircle(500, 550, 300)
    p.drawFill()
    p.drawPop()
    print('---cpdf_drawThick()')
    p.drawThick(20.0)
    p.drawTo(0, 0)
    p.drawLine(100, 50)
    p.drawStroke()
    print('---cpdf_drawCap()')
    p.drawCap(p.capRound)
    p.drawTo(100, 100)
    p.drawLine(150, 100)
    p.drawStroke()
    print('---cpdf_drawJoin()')
    p.drawJoin(p.joinRound)
    p.drawTo(200, 200)
    p.drawLine(250, 200)
    p.drawLine(350, 0)
    p.drawStroke()
    print('---cpdf_drawMiter()')
    p.drawMiter(0.0)
    print('---cpdf_drawDash()')
    p.drawDash('30 20 10')
    p.drawStrokeColRGB(0, 0.0, 0.9)
    p.drawTo(200, 200)
    p.drawLine(250, 200)
    p.drawLine(350, 0)
    p.drawStroke()
    # Use push/pop and the translation functions to draw a rectangle,
    # transformed
    p.drawThick(5)
    p.drawRect(100, 500, 100, 100)
    p.drawStroke()
    print('---cpdf_drawPush()')
    p.drawPush()
    print('---cpdf_drawPop()')
    p.drawPop()
    for title, f, args in [('drawMTrans', p.drawMTrans, (20.0, 20.0)),
                           ('drawMRot', p.drawMRot, (0.0, 0.0, 0.1)),
                           ('drawMScale', p.drawMScale, (0.0, 0.0, 0.9, 1.1)),
                           ('drawShearX', p.drawMShearX, (100.0, 500.0, 0.5)),
                           ('drawShearY', p.drawMShearY, (100.0, 500.0, 0.5)),
                           ('drawMatrix', p.drawMatrix,
                            (0.0, 1.0, 2.0, 3.0, 4.0, 5.0))]:
        print(f'---cpdf_{title}()')
        p.drawPush()
        f(*args)
        p.drawRect(100, 500, 100, 100)
        p.drawStroke()
        p.drawPop()
    print('---cpdf_drawXObjBBox()')
    p.drawXObjBBox(0.0, 0.0, 1000.0, 1000.0)
    print('---cpdf_drawXObj()')
    p.drawXObj('A')
    p.drawCircle(0.0, 0.0, 200.0)
    p.drawStroke()
    print('---cpdf_drawEndXObj()')
    p.drawEndXObj()
    print('---cpdf_drawUse()')
    p.drawUse('A')
    p.drawMTrans(100, 100)
    p.drawUse('A')
    p.drawPush()
    p.drawMScale(0, 0, 100, 100)
    print('---cpdf_drawJPEG()')
    p.drawJPEG('A', 'testinputs/jpg.jpg')
    print('---cpdf_drawJPEGMemory()')
    with open('testinputs/jpg.jpg', 'rb') as fh:
        p.drawJPEGMemory('A2', fh.read())
    print('---cpdf_drawPNG()')
    p.drawPNG('B', 'testinputs/png.png')
    print('---cpdf_drawPNGMemory()')
    with open('testinputs/png.png', 'rb') as fh:
        p.drawPNGMemory('B2', fh.read())
    print('---cpdf_drawImage()')
    p.drawImage('A')
    p.drawMScale(0, 0, 0.95, 0.95)
    p.drawImage('B')
    p.drawMScale(0, 0, 0.95, 0.95)
    p.drawImage('A2')
    p.drawMScale(0, 0, 0.95, 0.95)
    p.drawImage('B2')
    p.drawPop()
    print('---cpdf_drawFillOpacity()')
    p.drawFillOpacity(0.5)
    print('---cpdf_drawStrokeOpacity()')
    p.drawStrokeOpacity(0.5)
    p.drawCircle(0., 0., 300.)
    p.drawStrokeFill()
    print('---cpdf_drawBT()')
    p.drawBT()
    print('---cpdf_loadFont()')
    p.loadFont('A', 'testinputs/NotoSans-Black.ttf')
    print('---cpdf_drawFont()')
    p.drawFont('Times-Roman')
    print('---cpdf_drawFontSize()')
    p.drawFontSize(15.0)
    print('---cpdf_drawText()')
    p.drawText('Hello!')
    p.drawFont('A')
    print('---cpdf_drawSText()')
    p.drawSText('Page %Page with bates |%Bates|')
    print('---cpdf_drawET()')
    p.drawET()
    p.drawMTrans(100, 100)
    p.drawDash('0')
    p.drawStrokeColGrey(1.0)
    p.drawThick(0.5)
    print('---cpdf_drawCharSpace()')
    p.drawCharSpace(10.0)
    print('---cpdf_drawWordSpace()')
    p.drawWordSpace(20.0)
    print('---cpdf_drawTextScale()')
    p.drawTextScale(70.0)
    print('---cpdf_drawRenderMode()')
    p.drawRenderMode(1)
    print('---cpdf_drawRise()')
    p.drawRise(10.0)
    p.drawBT()
    p.drawText('With parameters...')
    print('---cpdf_drawLeading()')
    p.drawLeading(30.0)
    print('---cpdf_drawNL()')
    p.drawNL()
    p.drawText('another line...')
    p.drawNL()
    p.drawText('and yet more......')
    p.drawET()
    print('---cpdf_drawNewPage()')
    p.drawNewPage()
    p.drawBT()
    p.drawText('Another page')
    p.drawET()
    print('---cpdf_drawEndExtended()')
    p.drawEndExtended(draw, 'all', True, 10, 'filename.txt')
    p.toFile(draw, 'testoutputs/drawn.pdf', False, False)


def chapter19():
    print('***** CHAPTER 19. Miscellaneous')
    misc = [pycpdflib.fromFile(manual, '') for _ in range(13)]
    misclogo = pycpdflib.fromFile('logo.pdf', '')
    misc_r = 'all'
    print('---cpdf_draft()')
    pycpdflib.draft(misc[1], misc_r, True)
    pycpdflib.toFile(misc[1], 'testoutputs/99draft.pdf', False, False)
    print('---cpdf_removeAllText()')
    pycpdflib.removeAllText(misc[2], misc_r)
    pycpdflib.toFile(misc[2], 'testoutputs/99removealltext.pdf', False, False)
    print('---cpdf_blackText()')
    pycpdflib.blackText(misc[3], misc_r)
    pycpdflib.toFile(misc[3], 'testoutputs/99blacktext.pdf', False, False)
    print('---cpdf_blackLines()')
    pycpdflib.blackLines(misc[4], misc_r)
    pycpdflib.toFile(misc[4], 'testoutputs/99blacklines.pdf', False, False)
    print('---cpdf_blackFills()')
    pycpdflib.blackFills(misc[5], misc_r)
    print('---cpdf_revealText()')
    reveal = pycpdflib.fromFile(manual, '')
    pycpdflib.revealText(reveal, misc_r)
    pycpdflib.toFile(reveal, 'testoutputs/99revealtext.pdf', False, False)
    print('---cpdf_getSpotColours()')
    spot = pycpdflib.fromFile('testinputs/spot.pdf', '')
    spots = pycpdflib.getSpotColours(spot)
    print(f'There are {len(spots)} spot colours')
    for s in spots:
        print(f'Spot colour {s}')
    pycpdflib.toFile(misc[5], 'testoutputs/99blackfills.pdf', False, False)
    print('---cpdf_thinLines()')
    pycpdflib.thinLines(misc[6], misc_r, 2.0)
    pycpdflib.toFile(misc[6], 'testoutputs/99thinlines.pdf', False, False)
    print('---cpdf_copyId()')
    pycpdflib.copyId(misclogo, misc[7])
    pycpdflib.toFile(misc[7], 'testoutputs/99copyid.pdf', False, False)
    print('---cpdf_removeId()')
    pycpdflib.removeId(misc[8])
    pycpdflib.toFile(misc[8], 'testoutputs/99removeid.pdf', False, False)
    print('---cpdf_setVersion()')
    pycpdflib.setVersion(misc[9], 1)
    pycpdflib.toFile(misc[9], 'testoutputs/99setversion.pdf', False, False)
    print('---cpdf_setFullVersion()')
    pycpdflib.setFullVersion(misc[10], 2, 0)
    pycpdflib.toFile(misc[10], 'testoutputs/99setfullversion.pdf', False,
                     False)
    print('---cpdf_removeDictEntry()')
    misc13 = pycpdflib.fromFile(manual, '')
    misc14 = pycpdflib.fromFile(manual, '')
    misc15 = pycpdflib.fromFile(manual, '')
    misc16 = pycpdflib.fromFile(manual, '')
    pycpdflib.removeDictEntry(misc[11], '/Producer')
    pycpdflib.toFile(misc[11], 'testoutputs/99removedictentry.pdf', False,
                     False)
    print('---cpdf_removeDictEntrySearch()')
    pycpdflib.removeDictEntrySearch(misc13, '/Producer', '1')
    pycpdflib.toFile(misc13, 'testoutputs/99removedictentrysearch.pdf', False,
                     False)
    print('---cpdf_replaceDictEntry()')
    pycpdflib.replaceDictEntry(misc14, '/Producer', '"NewProducer"')
    pycpdflib.toFile(misc14, 'testoutputs/99replacedictentry.pdf', False,
                     False)
    print('---cpdf_replaceDictEntrySearch()')
    pycpdflib.replaceDictEntrySearch(misc15, '/Producer', '"NewProducer2"',
                                     '"pdfTeX-1.40.22"')
    pycpdflib.toFile(misc15, 'testoutputs/99replacedictentrysearch.pdf', False,
                     False)
    print('---cpdf_getDictEntries()')
    geddata = pycpdflib.getDictEntries(misc16, '/Producer')
    print(f'length of entries data = {len(geddata)}')
    print('---cpdf_removeClipping()')
    pycpdflib.removeClipping(misc[12], misc_r)
    pycpdflib.toFile(misc[12], 'testoutputs/99removeclipping.pdf', False,
                     False)


def newfunctions():
    """Functions added for cpdf 2.8 - 2.9.3, by chapter."""
    print('***** NEW FUNCTIONS (cpdf 2.8 - 2.9.3)')

    # CHAPTER 1. Basics
    print('---cpdf_numberRevisions()')
    print(f'revisions = {pycpdflib.numberRevisions(manual)}')
    print('---cpdf_fromFileRevision()')
    rev = pycpdflib.fromFileRevision(manual, '', 1)
    print(f'pages = {pycpdflib.pages(rev)}')
    print('---cpdf_setToolPath()')
    pycpdflib.setToolPath('gs', 'gs')
    pycpdflib.setToolPath('magick', 'magick')
    error(pycpdflib.setToolPath, 'nosuchtool', 'x', expected=True)
    print('---cpdf_toMemoryExt()')
    n1 = pycpdflib.fromFile(manual, '')
    mem = pycpdflib.toMemoryExt(n1, False, False, True, True, True)
    print('---cpdf_pagesFastMemory()')
    print(f'pages = {pycpdflib.pagesFastMemory("", mem)}')
    perms = [pycpdflib.noEdit, pycpdflib.noCopy]
    print('---cpdf_toMemoryEncrypted()')
    n1 = pycpdflib.fromFile(manual, '')
    mem = pycpdflib.toMemoryEncrypted(n1, pycpdflib.aes256bitisotrue, perms,
                                      'owner', 'user', False, False)
    pycpdflib.fromMemory(mem, 'user')
    print('encrypted in memory, read back with user password: '
          f'{pycpdflib.pagesFastMemory("user", mem)} pages')
    print('---cpdf_toMemoryEncryptedExt()')
    n1b = pycpdflib.fromFile(manual, '')
    mem = pycpdflib.toMemoryEncryptedExt(n1b, pycpdflib.aes128bittrue, perms,
                                         'owner', '', False, False, True, True,
                                         True)
    print(f'encrypted length > 0: {int(len(mem) > 0)}')

    # CHAPTER 0. Preliminaries
    print('---cpdf_setProcessStructTrees()')
    pycpdflib.setProcessStructTrees(True)
    uastamp = pycpdflib.blankDocumentPDFUA(pycpdflib.PDFUA2,
                                           'Stamped PDF/UA-2',
                                           pycpdflib.a4portrait, 1)
    pycpdflib.addTextSimple(uastamp, 'all',
                            'Added with struct tree processing',
                            (pycpdflib.top, 50.0), 'Helvetica', 20.0)
    pycpdflib.toFile(uastamp, 'testoutputs/00processstructtrees.pdf', False,
                     False)
    pycpdflib.setProcessStructTrees(False)

    # CHAPTER 6. Bookmarks
    print('---cpdf_getBookmarksJSON() preserving actions')
    n6 = pycpdflib.fromFile(manual, '')
    n6data = pycpdflib.getBookmarksJSON(n6, True)
    pycpdflib.setBookmarksJSON(n6, n6data)
    pycpdflib.toFile(n6, 'testoutputs/06bookmarksjsonactions.pdf', False,
                     False)

    # CHAPTER 3. Pages
    n3 = pycpdflib.fromFile(manual, '')
    print('---cpdf_centerToFit()')
    pycpdflib.centerToFit(n3, 'all', 800.0, 900.0)
    pycpdflib.toFile(n3, 'testoutputs/03centertofit.pdf', False, False)
    print('---cpdf_centerToFitPaper()')
    pycpdflib.centerToFitPaper(n3, 'all', pycpdflib.a3portrait)
    pycpdflib.toFile(n3, 'testoutputs/03centertofitpaper.pdf', False, False)
    print('---cpdf_stretch()')
    pycpdflib.stretch(n3, 'all', 300.0, 600.0)
    pycpdflib.toFile(n3, 'testoutputs/03stretch.pdf', False, False)

    # CHAPTER 7. Presentations
    print('---cpdf_presentation()')
    n7 = pycpdflib.fromFile(manual, '')
    pycpdflib.presentation(n7, '1-5', 'Split', 10.0, True, True, 0, 1.0)
    pycpdflib.toFile(n7, 'testoutputs/07presentation.pdf', False, False)

    # CHAPTER 10. Annotations
    n10 = pycpdflib.fromFile(manual, '')
    n10b = pycpdflib.fromFile(manual, '')
    print('---cpdf_flattenAnnotations()')
    pycpdflib.flattenAnnotations(n10, 'all', '', '/Link')
    pycpdflib.toFile(n10, 'testoutputs/10flattened.pdf', False, False)
    print('---cpdf_copyAnnotations()')
    pycpdflib.removeAnnotations(n10b, 'all', '', '')
    pycpdflib.copyAnnotations(n10, n10b, 'all')
    pycpdflib.toFile(n10b, 'testoutputs/10copyannotations.pdf', False, False)
    print('---cpdf_addRedactionAnnotation()')
    n10c = pycpdflib.fromFile(manual, '')
    pycpdflib.addRedactionAnnotation(n10c, '1', 100.0, 100.0, 300.0, 200.0,
                                     'REDACTED', 'Helvetica', 14.0)
    print(f'annotations on page 1 = {pycpdflib.numAnnots(n10c, 1)}')
    pycpdflib.toFile(n10c, 'testoutputs/10redactionannotation.pdf', False,
                     False)

    # CHAPTER 11. Document Information and Metadata
    n11 = pycpdflib.fromFile(manual, '')
    print('---cpdf_setLanguage()')
    pycpdflib.setLanguage(n11, 'en-GB')
    print('---cpdf_getLanguage()')
    print(f'language = {pycpdflib.getLanguage(n11)}')
    print('---cpdf_removeAllMetadata()')
    pycpdflib.removeAllMetadata(n11)
    pycpdflib.toFile(n11, 'testoutputs/11removeallmetadata.pdf', False, False)
    print('---cpdf_addPageLabelsJSON()')
    pljson = (b'[{"labelstyle": "UppercaseRoman", "labelprefix": "Intro-", '
              b'"startpage": 1, "startvalue": 1}, '
              b'{"labelstyle": "DecimalArabic", "labelprefix": null, '
              b'"startpage": 3, "startvalue": 1}]')
    pycpdflib.removePageLabels(n11)
    pycpdflib.addPageLabelsJSON(n11, pljson)
    print('label for page 2 = '
          f'{pycpdflib.getPageLabelStringForPage(n11, 2)}')
    pycpdflib.toFile(n11, 'testoutputs/11pagelabelsjson.pdf', False, False)
    print('---cpdf_signatureInfoJSON()')
    print(f'signature info: {pycpdflib.signatureInfoJSON(n11).decode()}')

    # CHAPTER 12. File Attachments
    n12 = pycpdflib.fromFile(manual, '')
    print('---cpdf_attachFileExtended()')
    pycpdflib.attachFileExtended('testinputs/OFL.txt', n12, 0, 'Supplement',
                                 'The font licence')
    pycpdflib.attachFileExtended('testinputs/png.png', n12, 1, '', '')
    pycpdflib.toFile(n12, 'testoutputs/12attachextended.pdf', False, False)
    print('---cpdf_getAttachments()')
    for name, page, _, description, relationship in \
            pycpdflib.getAttachments(n12):
        print(f"attachment {name}, page {page}, description '{description}', "
              f"relationship '{relationship}'")

    # CHAPTER 13. Images
    n13 = pycpdflib.fromFile('testinputs/image.pdf', '')
    print('---cpdf_extractImages()')
    pycpdflib.extractImages(n13, 'all', 'testoutputs/13extracted%%%', False,
                            True)
    pycpdflib.extractImages(n13, 'all', 'testoutputs/13extractedmerged%%%',
                            True, False)
    print('---cpdf_extractSingleImage()')
    pycpdflib.extractSingleImage(n13, 5, 'testoutputs/13extractedsingle',
                                 False)
    print('---cpdf_processImages()')
    pycpdflib.processImages(n13, 'all', 100.0, 50.0, 101.0, 'None', 0.0,
                            101.0, 100.0, 0.0, False)
    pycpdflib.toFile(n13, 'testoutputs/13processimages.pdf', False, False)
    n13b = pycpdflib.fromFile('hello.pdf', '')
    print('---cpdf_rasterize()')
    pycpdflib.rasterize(n13b, 'all', 'png16m', 72.0)
    pycpdflib.toFile(n13b, 'testoutputs/13rasterize.pdf', False, False)
    print('---cpdf_outputImages()')
    n13c = pycpdflib.fromFile('hello.pdf', '')
    pycpdflib.outputImages(n13c, 'all', 'testoutputs/13outputimage%%%.png',
                           'png16m', 72.0)

    # CHAPTER 15. PDF and JSON
    print('---cpdf_pageContentJSON()')
    n15 = pycpdflib.fromFile('hello.pdf', '')
    pcjdata = pycpdflib.pageContentJSON(n15, 'all')
    print(f'page content JSON length > 0: {int(len(pcjdata) > 0)}')

    # CHAPTER 16. Optional Content Groups
    n16 = pycpdflib.fromFile('testinputs/has_ocgs.pdf', '')
    print('---cpdf_OCGReplace()')
    pycpdflib.OCGReplace(n16, 'testinputs/ocgs.json')
    for o in pycpdflib.getOCGList(n16):
        print(f'OCG: {o}')
    pycpdflib.toFile(n16, 'testoutputs/16ocgreplace.pdf', False, False)
    print('---cpdf_OCGRemove()')
    pycpdflib.OCGRemove(n16)
    print(f'OCGs after removal = {len(pycpdflib.getOCGList(n16))}')
    pycpdflib.toFile(n16, 'testoutputs/16ocgremove.pdf', False, False)

    # CHAPTER 17. Creating New PDFs
    print('---cpdf_blankDocumentPDFUA()')
    ua1 = pycpdflib.blankDocumentPDFUA(pycpdflib.PDFUA1, 'PDF/UA-1 Document',
                                       pycpdflib.a4portrait, 2)
    pycpdflib.toFile(ua1, 'testoutputs/17pdfua1.pdf', False, False)
    ua2 = pycpdflib.blankDocumentPDFUA(pycpdflib.PDFUA2, 'PDF/UA-2 Document',
                                       pycpdflib.usletterportrait, 1)
    pycpdflib.toFile(ua2, 'testoutputs/17pdfua2.pdf', False, False)
    print('---cpdf_portfolio()')
    n17 = pycpdflib.fromFile('logo.pdf', '')
    pycpdflib.portfolio(n17, ['hello.pdf', 'testinputs/png.png'],
                        ['Source', ''], ['A hello world PDF', ''])
    pycpdflib.toFile(n17, 'testoutputs/17portfolio.pdf', False, False)

    # CHAPTER 19. Miscellaneous
    n19 = pycpdflib.fromFile(manual, '')
    print('---cpdf_containsJavaScript()')
    print(f'contains JavaScript = {pycpdflib.containsJavaScript(n19)}')
    for name in ['JavaScript', 'ArticleThreads', 'PagePiece', 'SearchIndex',
                 'OutputIntents', 'WebCapture', 'Procsets', 'AcroForm',
                 'Thumbnails', 'PageComments']:
        print(f'---cpdf_remove{name}()')
        getattr(pycpdflib, 'remove' + name)(n19)
    print('---cpdf_removeMarkedContent()')
    pycpdflib.removeMarkedContent(n19, 'all')
    pycpdflib.toFile(n19, 'testoutputs/19removals.pdf', False, False)
    print('---cpdf_sanitize()')
    n19b = pycpdflib.fromFile('testinputs/has_attachments.pdf', '')
    pycpdflib.sanitize(n19b)
    print('attachments after sanitize = '
          f'{len(pycpdflib.getAttachments(n19b))}')
    pycpdflib.toFile(n19b, 'testoutputs/19sanitize.pdf', False, False)
    print('---cpdf_getObjJSON()')
    objdata = pycpdflib.getObjJSON(n19, '/Root/PageMode')
    print(f'/Root/PageMode = {objdata.decode()}')
    print('---cpdf_replaceObj()')
    pycpdflib.replaceObj(n19, '/Root/PageMode', '{"N": "/UseThumbs"}')
    objdata = pycpdflib.getObjJSON(n19, '/Root/PageMode')
    print(f'/Root/PageMode = {objdata.decode()}')
    print('---cpdf_extractStream()')
    n19s = pycpdflib.fromFile(manual, '')
    streamdata = pycpdflib.extractStream(n19s, 'P1/Contents', True)
    print('decompressed page 1 content length > 0: '
          f'{int(len(streamdata) > 0)}')
    with open('testoutputs/19stream.txt', 'wb') as fh:
        fh.write(streamdata)
    print('---cpdf_replaceStream()')
    pycpdflib.replaceStream(n19s, 'P1/Contents', 'testoutputs/19stream.txt')
    pycpdflib.toFile(n19s, 'testoutputs/19replacestream.pdf', False, False)
    print('---cpdf_removeObj()')
    n19c = pycpdflib.fromFile('hello.pdf', '')
    pycpdflib.removeObj(n19c, '1')

    # CHAPTER 20. Accessibility (PDF/UA)
    print('***** CHAPTER 20. Accessibility (PDF/UA)')
    print('---cpdf_verifyJSON()')
    verdata = pycpdflib.verifyJSON(ua1, '')
    print('PDF/UA-1 verification of blank PDF/UA-1 document: '
          f'{verdata.decode()}')
    n20 = pycpdflib.fromFile(manual, '')
    verdata = pycpdflib.verifyJSON(n20, '')
    print('PDF/UA-1 verification of manual has failures: '
          f'{int(len(verdata) > 5)}')
    print('---cpdf_markAs()')
    pycpdflib.markAs(n20, pycpdflib.PDFUA1)
    pycpdflib.toFile(n20, 'testoutputs/20markas.pdf', False, False)
    print('---cpdf_removeMark()')
    pycpdflib.removeMark(n20)
    pycpdflib.toFile(n20, 'testoutputs/20removemark.pdf', False, False)
    print('---cpdf_extractStructTree()')
    stdata = pycpdflib.extractStructTree(ua1)
    print(f'structure tree JSON length > 0: {int(len(stdata) > 0)}')
    print('---cpdf_replaceStructTree()')
    pycpdflib.replaceStructTree(ua1, stdata)
    pycpdflib.toFile(ua1, 'testoutputs/20replacestructtree.pdf', False, False)
    print('---cpdf_removeStructTree()')
    pycpdflib.removeStructTree(ua2)
    pycpdflib.toFile(ua2, 'testoutputs/20removestructtree.pdf', False, False)
    print('---cpdf_markAsArtifact()')
    pycpdflib.markAsArtifact(n20)
    pycpdflib.toFile(n20, 'testoutputs/20markasartifact.pdf', False, False)

    # CHAPTER 21. Redaction
    print('***** CHAPTER 21. Redaction')
    n21 = pycpdflib.fromFile(manual, '')
    print('---cpdf_redactReset()')
    pycpdflib.redactReset()
    print('---cpdf_redactSetSpecs()')
    pycpdflib.redactSetSpecs('remove,touches', 'remove', 'remove', 'chop',
                             'remove')
    error(pycpdflib.redactSetSpecs, 'bad', 'leave', 'leave', 'leave', 'leave',
          expected=True)
    print('---cpdf_redactSetLinkSpecs()')
    pycpdflib.redactSetLinkSpecs('remove,touches', 'remove,touches', 'leave')
    print('---cpdf_redactSetAppearance()')
    pycpdflib.redactSetAppearance(True, 1.0, 0.0, 0.0, False, 1.0, 1.0, False)
    print('---cpdf_redactSetInvert()')
    pycpdflib.redactSetInvert(False)
    print('---cpdf_redactShape()')
    pycpdflib.redactShape(n21, '1', '50 400 500 200')
    pycpdflib.toFile(n21, 'testoutputs/21redactshape.pdf', False, False)
    print('---cpdf_redactPages()')
    pycpdflib.redactPages(n21, '2')
    pycpdflib.toFile(n21, 'testoutputs/21redactpages.pdf', False, False)
    print('---cpdf_redactSetApplyAppearance()')
    pycpdflib.redactSetApplyAppearance(True)
    print('---cpdf_redactApply()')
    n21b = pycpdflib.fromFile(manual, '')
    pycpdflib.addRedactionAnnotation(n21b, '1', 100.0, 100.0, 400.0, 300.0,
                                     'REDACTED', 'Helvetica', 14.0)
    pycpdflib.redactApply(n21b, '1')
    print('annotations on page 1 after apply = '
          f'{pycpdflib.numAnnots(n21b, 1)}')
    pycpdflib.toFile(n21b, 'testoutputs/21redactapply.pdf', False, False)
    print('---cpdf_redactApplyType()')
    pycpdflib.redactApplyType(n21b, 'all', 'Link')
    pycpdflib.toFile(n21b, 'testoutputs/21redactapplytype.pdf', False, False)
    print('---cpdf_redactSetSanitize()')
    pycpdflib.redactSetSanitize(True)
    n21c = pycpdflib.fromFile('testinputs/has_attachments.pdf', '')
    pycpdflib.redactPages(n21c, '1')
    pycpdflib.toFile(n21c, 'testoutputs/21redactsanitize.pdf', False, False)
    pycpdflib.redactReset()
    print('---cpdf_showBoundingBoxes()')
    n21d = pycpdflib.fromFile(manual, '')
    pycpdflib.showBoundingBoxes(n21d, '1')
    pycpdflib.toFile(n21d, 'testoutputs/21showboundingboxes.pdf', False,
                     False)


chapter0()
chapter1()
chapter2()
chapter3()
chapter5()
chapter6()
chapter8()
chapter9()
chapter10()
chapter11()
chapter12()
chapter13()
chapter14()
chapter15()
chapter16()
chapter17()
chapter18()
chapter19()
newfunctions()
