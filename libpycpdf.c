#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "cpdflibwrapper.h"

/* Wrappers for libcpdf, for use with Python's ctypes. Lines of the form
 * __AUTO ... are expanded by auto/auto.ml into simple wrappers. The rest are
 * written by hand, mostly because they take a struct cpdf_position (passed
 * here as anchor and two coordinates) or an array of strings.
 *
 * Functions which return a buffer or an array return it as void*: Python
 * copies what it needs and then frees it with pycpdf_free. */


/* CHAPTER 0. Preliminaries */

int pycpdf_startup(char **argv) {
  cpdf_startup(argv);
  return 0;
}

int pycpdf_lastError(void) { return cpdf_lastError; }

char *pycpdf_lastErrorString(void) { return cpdf_lastErrorString; }

void pycpdf_clearError(void) {
  cpdf_clearError();
  cpdf_lastError = 0;
  cpdf_lastErrorString = "";
  return;
}


char* pycpdf_version() {
  return cpdf_version();
}

void pycpdf_setFast() {
  return cpdf_setFast();
}

void pycpdf_setSlow() {
  return cpdf_setSlow();
}

void pycpdf_embedStd14(int embed) {
  return cpdf_embedStd14(embed);
}

void pycpdf_embedStd14Dir(char *d) {
  return cpdf_embedStd14Dir(d);
}

void pycpdf_setProcessStructTrees(int b) {
  return cpdf_setProcessStructTrees(b);
}

void pycpdf_free(void *p) {
  return cpdf_free(p);
}

void pycpdf_onExit() {
  return cpdf_onExit();
}


/* CHAPTER 1. Basics */

int pycpdf_fromFile(char *filename, char *userpw) {
  return cpdf_fromFile(filename, userpw);
}

int pycpdf_fromFileLazy(char *filename, char *userpw) {
  return cpdf_fromFileLazy(filename, userpw);
}

int pycpdf_fromMemory(void *data, int length, char *userpw) {
  return cpdf_fromMemory(data, length, userpw);
}

int pycpdf_fromMemoryLazy(void *data, int len, char *userpw) {
  return cpdf_fromMemoryLazy(data, len, userpw);
}

void pycpdf_deletePdf(int pdf) {
  return cpdf_deletePdf(pdf);
}

void pycpdf_replacePdf(int a, int b) {
  return cpdf_replacePdf(a, b);
}

void* pycpdf_enumeratePDFs(int *n) {
  return cpdf_enumeratePDFs(n);
}

double pycpdf_ptOfCm(double i) {
  return cpdf_ptOfCm(i);
}

double pycpdf_ptOfMm(double i) {
  return cpdf_ptOfMm(i);
}

double pycpdf_ptOfIn(double i) {
  return cpdf_ptOfIn(i);
}

double pycpdf_cmOfPt(double i) {
  return cpdf_cmOfPt(i);
}

double pycpdf_mmOfPt(double i) {
  return cpdf_mmOfPt(i);
}

double pycpdf_inOfPt(double i) {
  return cpdf_inOfPt(i);
}

void* pycpdf_parsePagespec(int pdf, char *range, int *n) {
  return cpdf_parsePagespec(pdf, range, n);
}

int pycpdf_validatePagespec(char *range) {
  return cpdf_validatePagespec(range);
}

int pycpdf_pages(int pdf) {
  return cpdf_pages(pdf);
}

int pycpdf_pagesFast(char *password, char *filename) {
  return cpdf_pagesFast(password, filename);
}

void pycpdf_toFile(int pdf, char *filename, int linearize, int make_id) {
  return cpdf_toFile(pdf, filename, linearize, make_id);
}

void pycpdf_toFileExt(int pdf, char *filename, int linearize, int make_id, int preserve_objstm, int generate_objstm, int compress_objstm) {
  return cpdf_toFileExt(pdf, filename, linearize, make_id, preserve_objstm, generate_objstm, compress_objstm);
}

void* pycpdf_toMemory(int pdf, int linearize, int make_id, int *length) {
  return cpdf_toMemory(pdf, linearize, make_id, length);
}

void* pycpdf_toMemoryExt(int pdf, int linearize, int make_id, int preserve_objstm, int generate_objstm, int compress_objstm, int *length) {
  return cpdf_toMemoryExt(pdf, linearize, make_id, preserve_objstm, generate_objstm, compress_objstm, length);
}

int pycpdf_pagesFastMemory(char *password, void *data, int length) {
  return cpdf_pagesFastMemory(password, data, length);
}

int pycpdf_isEncrypted(int pdf) {
  return cpdf_isEncrypted(pdf);
}

void pycpdf_decryptPdf(int pdf, char *userpw) {
  return cpdf_decryptPdf(pdf, userpw);
}

void pycpdf_decryptPdfOwner(int pdf, char *ownerpw) {
  return cpdf_decryptPdfOwner(pdf, ownerpw);
}

void pycpdf_toFileEncrypted(int pdf, int method, int *permissions, int permlength, char *ownerpw, char *userpw, int linearize, int makeid, char *filename) {
  return cpdf_toFileEncrypted(pdf, method, permissions, permlength, ownerpw, userpw, linearize, makeid, filename);
}

void pycpdf_toFileEncryptedExt(int pdf, int method, int *permissions, int permlength, char *ownerpw, char *userpw, int linearize, int makeid, int preserve_objstm, int generate_objstm, int compress_objstm, char *filename) {
  return cpdf_toFileEncryptedExt(pdf, method, permissions, permlength, ownerpw, userpw, linearize, makeid, preserve_objstm, generate_objstm, compress_objstm, filename);
}

void* pycpdf_toMemoryEncrypted(int pdf, int encryption_method, int *permissions, int permission_length, char *owner_password, char *user_password, int linearize, int makeid, int *length) {
  return cpdf_toMemoryEncrypted(pdf, encryption_method, permissions, permission_length, owner_password, user_password, linearize, makeid, length);
}

void* pycpdf_toMemoryEncryptedExt(int pdf, int encryption_method, int *permissions, int permission_length, char *owner_password, char *user_password, int linearize, int makeid, int preserve_objstm, int generate_objstm, int compress_objstm, int *length) {
  return cpdf_toMemoryEncryptedExt(pdf, encryption_method, permissions, permission_length, owner_password, user_password, linearize, makeid, preserve_objstm, generate_objstm, compress_objstm, length);
}

int pycpdf_hasPermission(int pdf, int permission) {
  return cpdf_hasPermission(pdf, permission);
}

int pycpdf_encryptionKind(int pdf) {
  return cpdf_encryptionKind(pdf);
}

int pycpdf_numberRevisions(char *filename) {
  return cpdf_numberRevisions(filename);
}

int pycpdf_fromFileRevision(char *filename, char *userpw, int revision) {
  return cpdf_fromFileRevision(filename, userpw, revision);
}

void pycpdf_setToolPath(char *tool, char *path) {
  return cpdf_setToolPath(tool, path);
}

void pycpdf_loadFont(char *name, char *filename) {
  return cpdf_loadFont(name, filename);
}


/* CHAPTER 2. Merging and Splitting */

int pycpdf_mergeSimple(int *pdfs, int length) {
  return cpdf_mergeSimple(pdfs, length);
}

int pycpdf_merge(int *pdfs, int len, int retain_numbering, int remove_duplicate_fonts) {
  return cpdf_merge(pdfs, len, retain_numbering, remove_duplicate_fonts);
}


int pycpdf_mergeSame(int *pdfs, int len, int retain_numbering,
                     int remove_duplicate_fonts, char **ranges) {
  return cpdf_mergeSame(pdfs, len, retain_numbering, remove_duplicate_fonts,
                        (const char **)ranges);
}

int pycpdf_selectPages(int pdf, char *range) {
  return cpdf_selectPages(pdf, range);
}

void* pycpdf_splitOnBookmarks(int pdf, int level, int *n) {
  return cpdf_splitOnBookmarks(pdf, level, n);
}


/* CHAPTER 3. Pages */

void pycpdf_scalePages(int pdf, char *range, double sx, double sy) {
  return cpdf_scalePages(pdf, range, sx, sy);
}

void pycpdf_scaleToFit(int pdf, char *range, double width, double height, double scale, int rotate) {
  return cpdf_scaleToFit(pdf, range, width, height, scale, rotate);
}

void pycpdf_scaleToFitPaper(int pdf, char *range, int papersize, double scale, int rotate) {
  return cpdf_scaleToFitPaper(pdf, range, papersize, scale, rotate);
}


void pycpdf_scaleContents(int pdf, char *range, int pos, double p1, double p2,
                          double scale) {
  struct cpdf_position p = {
      .cpdf_anchor = pos, .cpdf_coord1 = p1, .cpdf_coord2 = p2};
  cpdf_scaleContents(pdf, range, p, scale);
}

void pycpdf_shiftContents(int pdf, char *range, double dx, double dy) {
  return cpdf_shiftContents(pdf, range, dx, dy);
}

void pycpdf_shiftBoxes(int pdf, char *range, double dx, double dy) {
  return cpdf_shiftBoxes(pdf, range, dx, dy);
}

void pycpdf_rotate(int pdf, char *range, int rotation) {
  return cpdf_rotate(pdf, range, rotation);
}

void pycpdf_rotateBy(int pdf, char *range, int rotation) {
  return cpdf_rotateBy(pdf, range, rotation);
}

void pycpdf_rotateContents(int pdf, char *range, double angle) {
  return cpdf_rotateContents(pdf, range, angle);
}

void pycpdf_upright(int pdf, char *range) {
  return cpdf_upright(pdf, range);
}

void pycpdf_hFlip(int pdf, char *range) {
  return cpdf_hFlip(pdf, range);
}

void pycpdf_vFlip(int pdf, char *range) {
  return cpdf_vFlip(pdf, range);
}

void pycpdf_crop(int pdf, char *range, double x, double y, double w, double h) {
  return cpdf_crop(pdf, range, x, y, w, h);
}

void pycpdf_removeCrop(int pdf, char *range) {
  return cpdf_removeCrop(pdf, range);
}

void pycpdf_removeTrim(int pdf, char *range) {
  return cpdf_removeTrim(pdf, range);
}

void pycpdf_removeArt(int pdf, char *range) {
  return cpdf_removeArt(pdf, range);
}

void pycpdf_removeBleed(int pdf, char *range) {
  return cpdf_removeBleed(pdf, range);
}

void pycpdf_trimMarks(int pdf, char *range) {
  return cpdf_trimMarks(pdf, range);
}

void pycpdf_showBoxes(int pdf, char *range) {
  return cpdf_showBoxes(pdf, range);
}

void pycpdf_hardBox(int pdf, char *range, char *boxname) {
  return cpdf_hardBox(pdf, range, boxname);
}

void pycpdf_copyBox(int pdf, char *range, char *from_, char *to, int mediabox_if_missing) {
  return cpdf_copyBox(pdf, range, from_, to, mediabox_if_missing);
}

void pycpdf_centerToFit(int pdf, char *range, double width, double height) {
  return cpdf_centerToFit(pdf, range, width, height);
}

void pycpdf_centerToFitPaper(int pdf, char *range, int papersize) {
  return cpdf_centerToFitPaper(pdf, range, papersize);
}

void pycpdf_stretch(int pdf, char *range, double width, double height) {
  return cpdf_stretch(pdf, range, width, height);
}

void pycpdf_compress(int pdf) {
  return cpdf_compress(pdf);
}


/* CHAPTER 4. Encryption */


/* CHAPTER 5. Compression */

void pycpdf_decompress(int pdf) {
  return cpdf_decompress(pdf);
}

void pycpdf_squeezeInMemory(int pdf) {
  return cpdf_squeezeInMemory(pdf);
}


/* CHAPTER 6. Bookmarks */

void* pycpdf_getBookmarks(int pdf, int *n) {
  return cpdf_getBookmarks(pdf, n);
}

void pycpdf_setBookmarks(int pdf, void *bookmarks, int n) {
  return cpdf_setBookmarks(pdf, bookmarks, n);
}

void* pycpdf_getBookmarksJSON(int pdf, int preserve_actions, int *length) {
  return cpdf_getBookmarksJSON(pdf, preserve_actions, length);
}

void pycpdf_setBookmarksJSON(int pdf, void *data, int datalength) {
  return cpdf_setBookmarksJSON(pdf, data, datalength);
}

void pycpdf_bookmarksOpenToLevel(int pdf, int level) {
  return cpdf_bookmarksOpenToLevel(pdf, level);
}

void pycpdf_tableOfContents(int pdf, char *font, double fontsize, char *title, int bookmark, int dotleader) {
  return cpdf_tableOfContents(pdf, font, fontsize, title, bookmark, dotleader);
}


/* CHAPTER 7. Presentations */

void pycpdf_presentation(int pdf, char *range, char *transition, double duration, int horizontal, int inward, int direction, double effect_duration) {
  return cpdf_presentation(pdf, range, transition, duration, horizontal, inward, direction, effect_duration);
}


/* CHAPTER 8. Logos, Watermarks and Stamps */

void pycpdf_stampOn(int stamp_pdf, int pdf, char *range) {
  return cpdf_stampOn(stamp_pdf, pdf, range);
}

void pycpdf_stampUnder(int stamp_pdf, int pdf, char *range) {
  return cpdf_stampUnder(stamp_pdf, pdf, range);
}


void pycpdf_stampExtended(int pdf, int pdf2, char *range, int isover,
                          int scale_stamp_to_fit, int pos, double c1, double c2,
                          char *relative_to_box) {
  struct cpdf_position position = {
      .cpdf_anchor = pos, .cpdf_coord1 = c1, .cpdf_coord2 = c2};
  cpdf_stampExtended(pdf, pdf2, range, isover, scale_stamp_to_fit, position,
                     relative_to_box);
}

int pycpdf_combinePages(int under, int over, int scale_to_fit, int underneath) {
  return cpdf_combinePages(under, over, scale_to_fit, underneath);
}


void pycpdf_addText(int metrics, int pdf, char *range, char *text, int pos,
                    double p1, double p2, double line_spacing, int bates,
                    int bates_pad_to, char *font, double size, double red,
                    double green, double blue, int underneath,
                    char *relative_to_box, int outline, double opacity,
                    int justification, int midline, int topline, int rotate,
                    int link_border, char *filename, double line_width) {
  struct cpdf_position position = {
      .cpdf_anchor = pos, .cpdf_coord1 = p1, .cpdf_coord2 = p2};
  cpdf_addText(metrics, pdf, range, text, position, line_spacing, bates,
               bates_pad_to, font, size, red, green, blue, underneath,
               relative_to_box, outline, opacity, justification, midline,
               topline, rotate, link_border, filename, line_width);
}


void pycpdf_addRectangle(int pdf, char *range, double w, double h, int pos,
                         double p1, double p2, double r, double g, double b,
                         int outline, double linewidth, double opacity,
                         char *relative_to_box, int underneath) {
  struct cpdf_position position = {
      .cpdf_anchor = pos, .cpdf_coord1 = p1, .cpdf_coord2 = p2};
  cpdf_addRectangle(pdf, range, w, h, position, r, g, b, outline, linewidth,
                    opacity, relative_to_box, underneath);
}


void pycpdf_addTextSimple(int pdf, char *range, char *text, int pos, double p1,
                          double p2, char *font, double size) {
  struct cpdf_position position = {
      .cpdf_anchor = pos, .cpdf_coord1 = p1, .cpdf_coord2 = p2};
  cpdf_addTextSimple(pdf, range, text, position, font, size);
}

void pycpdf_removeText(int pdf, char *range) {
  return cpdf_removeText(pdf, range);
}

int pycpdf_textWidth(char *font, char *string) {
  return cpdf_textWidth(font, string);
}

void pycpdf_addContent(char *content, int before, int pdf, char *range) {
  return cpdf_addContent(content, before, pdf, range);
}

char* pycpdf_stampAsXObject(int pdf, char *range, int stamp_pdf) {
  return cpdf_stampAsXObject(pdf, range, stamp_pdf);
}


/* CHAPTER 9. Multipage facilities */

void pycpdf_padBefore(int pdf, char *range) {
  return cpdf_padBefore(pdf, range);
}

void pycpdf_padAfter(int pdf, char *range) {
  return cpdf_padAfter(pdf, range);
}

void pycpdf_padEvery(int pdf, int n) {
  return cpdf_padEvery(pdf, n);
}

void pycpdf_padMultiple(int pdf, int n) {
  return cpdf_padMultiple(pdf, n);
}

void pycpdf_padMultipleBefore(int pdf, int n) {
  return cpdf_padMultipleBefore(pdf, n);
}

void pycpdf_impose(int pdf, double x, double y, int fit, int columns, int rtl, int btt, int center, double margin, double spacing, double linewidth) {
  return cpdf_impose(pdf, x, y, fit, columns, rtl, btt, center, margin, spacing, linewidth);
}

void pycpdf_chop(int pdf, char *range, int x, int y, int columns, int rtl, int btt) {
  return cpdf_chop(pdf, range, x, y, columns, rtl, btt);
}

void pycpdf_chopH(int pdf, char *range, int columns, double y) {
  return cpdf_chopH(pdf, range, columns, y);
}

void pycpdf_chopV(int pdf, char *range, int columns, double x) {
  return cpdf_chopV(pdf, range, columns, x);
}

void pycpdf_twoUp(int pdf) {
  return cpdf_twoUp(pdf);
}

void pycpdf_twoUpStack(int pdf) {
  return cpdf_twoUpStack(pdf);
}


/* CHAPTER 10. Annotations */

void* pycpdf_annotationsJSON(int pdf, char *range, char *subtypes, char *subtypes_no, int *length) {
  return cpdf_annotationsJSON(pdf, range, subtypes, subtypes_no, length);
}

void pycpdf_removeAnnotations(int pdf, char *range, char *subtypes, char *subtypes_no) {
  return cpdf_removeAnnotations(pdf, range, subtypes, subtypes_no);
}

void pycpdf_setAnnotationsJSON(int pdf, void *data, int length) {
  return cpdf_setAnnotationsJSON(pdf, data, length);
}

void pycpdf_flattenAnnotations(int pdf, char *range, char *subtypes, char *subtypes_no) {
  return cpdf_flattenAnnotations(pdf, range, subtypes, subtypes_no);
}

void pycpdf_copyAnnotations(int from_, int to, char *range) {
  return cpdf_copyAnnotations(from_, to, range);
}

void pycpdf_addRedactionAnnotation(int pdf, char *range, double minx, double miny, double maxx, double maxy, char *overlay_text, char *font, double fontsize) {
  return cpdf_addRedactionAnnotation(pdf, range, minx, miny, maxx, maxy, overlay_text, font, fontsize);
}


/* CHAPTER 11. Document Information and Metadata */

int pycpdf_isLinearized(char *filename) {
  return cpdf_isLinearized(filename);
}

int pycpdf_hasObjectStreams(int pdf) {
  return cpdf_hasObjectStreams(pdf);
}

char* pycpdf_id1(int pdfs) {
  return cpdf_id1(pdfs);
}

char* pycpdf_id2(int pdfs) {
  return cpdf_id2(pdfs);
}

int pycpdf_hasAcroForm(int pdf) {
  return cpdf_hasAcroForm(pdf);
}

void* pycpdf_getSubformats(int pdf, int *n) {
  return cpdf_getSubformats(pdf, n);
}

int pycpdf_getVersion(int pdf) {
  return cpdf_getVersion(pdf);
}

int pycpdf_getMajorVersion(int pdf) {
  return cpdf_getMajorVersion(pdf);
}

char* pycpdf_getTitle(int pdf) {
  return cpdf_getTitle(pdf);
}

char* pycpdf_getAuthor(int pdf) {
  return cpdf_getAuthor(pdf);
}

char* pycpdf_getSubject(int pdf) {
  return cpdf_getSubject(pdf);
}

char* pycpdf_getKeywords(int pdf) {
  return cpdf_getKeywords(pdf);
}

char* pycpdf_getCreator(int pdf) {
  return cpdf_getCreator(pdf);
}

char* pycpdf_getProducer(int pdf) {
  return cpdf_getProducer(pdf);
}

char* pycpdf_getCreationDate(int pdf) {
  return cpdf_getCreationDate(pdf);
}

char* pycpdf_getModificationDate(int pdf) {
  return cpdf_getModificationDate(pdf);
}

char* pycpdf_getTitleXMP(int pdf) {
  return cpdf_getTitleXMP(pdf);
}

char* pycpdf_getAuthorXMP(int pdf) {
  return cpdf_getAuthorXMP(pdf);
}

char* pycpdf_getSubjectXMP(int pdf) {
  return cpdf_getSubjectXMP(pdf);
}

char* pycpdf_getKeywordsXMP(int pdf) {
  return cpdf_getKeywordsXMP(pdf);
}

char* pycpdf_getCreatorXMP(int pdf) {
  return cpdf_getCreatorXMP(pdf);
}

char* pycpdf_getProducerXMP(int pdf) {
  return cpdf_getProducerXMP(pdf);
}

char* pycpdf_getCreationDateXMP(int pdf) {
  return cpdf_getCreationDateXMP(pdf);
}

char* pycpdf_getModificationDateXMP(int pdf) {
  return cpdf_getModificationDateXMP(pdf);
}

void pycpdf_setTitle(int pdf, char *s) {
  return cpdf_setTitle(pdf, s);
}

void pycpdf_setAuthor(int pdf, char *s) {
  return cpdf_setAuthor(pdf, s);
}

void pycpdf_setSubject(int pdf, char *s) {
  return cpdf_setSubject(pdf, s);
}

void pycpdf_setKeywords(int pdf, char *s) {
  return cpdf_setKeywords(pdf, s);
}

void pycpdf_setCreator(int pdf, char *s) {
  return cpdf_setCreator(pdf, s);
}

void pycpdf_setProducer(int pdf, char *s) {
  return cpdf_setProducer(pdf, s);
}

void pycpdf_setCreationDate(int pdf, char *s) {
  return cpdf_setCreationDate(pdf, s);
}

void pycpdf_setModificationDate(int pdf, char *s) {
  return cpdf_setModificationDate(pdf, s);
}

void pycpdf_setTitleXMP(int pdf, char *s) {
  return cpdf_setTitleXMP(pdf, s);
}

void pycpdf_setAuthorXMP(int pdf, char *s) {
  return cpdf_setAuthorXMP(pdf, s);
}

void pycpdf_setSubjectXMP(int pdf, char *s) {
  return cpdf_setSubjectXMP(pdf, s);
}

void pycpdf_setKeywordsXMP(int pdf, char *s) {
  return cpdf_setKeywordsXMP(pdf, s);
}

void pycpdf_setCreatorXMP(int pdf, char *s) {
  return cpdf_setCreatorXMP(pdf, s);
}

void pycpdf_setProducerXMP(int pdf, char *s) {
  return cpdf_setProducerXMP(pdf, s);
}

void pycpdf_setCreationDateXMP(int pdf, char *s) {
  return cpdf_setCreationDateXMP(pdf, s);
}

void pycpdf_setModificationDateXMP(int pdf, char *s) {
  return cpdf_setModificationDateXMP(pdf, s);
}

void pycpdf_getDateComponents(char *str, int *year, int *month, int *day, int *hour, int *minute, int *second, int *hour_offset, int *minute_offset) {
  return cpdf_getDateComponents(str, year, month, day, hour, minute, second, hour_offset, minute_offset);
}

char* pycpdf_dateStringOfComponents(int year, int month, int day, int hour, int minute, int second, int hour_offset, int minute_offset) {
  return cpdf_dateStringOfComponents(year, month, day, hour, minute, second, hour_offset, minute_offset);
}

int pycpdf_getPageRotation(int pdf, int pagenumber) {
  return cpdf_getPageRotation(pdf, pagenumber);
}

int pycpdf_numAnnots(int pdf, int pagenumber) {
  return cpdf_numAnnots(pdf, pagenumber);
}

int pycpdf_hasBox(int pdf, int pagenumber, char *boxname) {
  return cpdf_hasBox(pdf, pagenumber, boxname);
}

void pycpdf_getMediaBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) {
  return cpdf_getMediaBox(pdf, pagenumber, minx, maxx, miny, maxy);
}

void pycpdf_getCropBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) {
  return cpdf_getCropBox(pdf, pagenumber, minx, maxx, miny, maxy);
}

void pycpdf_getTrimBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) {
  return cpdf_getTrimBox(pdf, pagenumber, minx, maxx, miny, maxy);
}

void pycpdf_getArtBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) {
  return cpdf_getArtBox(pdf, pagenumber, minx, maxx, miny, maxy);
}

void pycpdf_getBleedBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) {
  return cpdf_getBleedBox(pdf, pagenumber, minx, maxx, miny, maxy);
}


void pycpdf_setMediaBox(int pdf, char *range, double minx, double maxx,
                        double miny, double maxy) {
  cpdf_setMediabox(pdf, range, minx, maxx, miny, maxy);
}

void pycpdf_setCropBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) {
  return cpdf_setCropBox(pdf, range, minx, maxx, miny, maxy);
}

void pycpdf_setTrimBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) {
  return cpdf_setTrimBox(pdf, range, minx, maxx, miny, maxy);
}

void pycpdf_setArtBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) {
  return cpdf_setArtBox(pdf, range, minx, maxx, miny, maxy);
}

void pycpdf_setBleedBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) {
  return cpdf_setBleedBox(pdf, range, minx, maxx, miny, maxy);
}

void* pycpdf_pageInfoJSON(int pdf, int *size) {
  return cpdf_pageInfoJSON(pdf, size);
}

void pycpdf_markTrapped(int pdf) {
  return cpdf_markTrapped(pdf);
}

void pycpdf_markUntrapped(int pdf) {
  return cpdf_markUntrapped(pdf);
}

void pycpdf_markTrappedXMP(int pdf) {
  return cpdf_markTrappedXMP(pdf);
}

void pycpdf_markUntrappedXMP(int pdf) {
  return cpdf_markUntrappedXMP(pdf);
}

void pycpdf_setPageLayout(int pdf, int layout) {
  return cpdf_setPageLayout(pdf, layout);
}

int pycpdf_getPageLayout(int pdf) {
  return cpdf_getPageLayout(pdf);
}

void pycpdf_setPageMode(int pdf, int mode) {
  return cpdf_setPageMode(pdf, mode);
}

int pycpdf_getPageMode(int pdf) {
  return cpdf_getPageMode(pdf);
}

void pycpdf_hideToolbar(int pdf, int flag) {
  return cpdf_hideToolbar(pdf, flag);
}

int pycpdf_getHideToolbar(int pdf) {
  return cpdf_getHideToolbar(pdf);
}

void pycpdf_hideMenubar(int pdf, int flag) {
  return cpdf_hideMenubar(pdf, flag);
}

int pycpdf_getHideMenubar(int pdf) {
  return cpdf_getHideMenubar(pdf);
}

void pycpdf_hideWindowUi(int pdf, int flag) {
  return cpdf_hideWindowUi(pdf, flag);
}

int pycpdf_getHideWindowUi(int pdf) {
  return cpdf_getHideWindowUi(pdf);
}

void pycpdf_fitWindow(int pdf, int flag) {
  return cpdf_fitWindow(pdf, flag);
}

int pycpdf_getFitWindow(int pdf) {
  return cpdf_getFitWindow(pdf);
}

void pycpdf_centerWindow(int pdf, int flag) {
  return cpdf_centerWindow(pdf, flag);
}

int pycpdf_getCenterWindow(int pdf) {
  return cpdf_getCenterWindow(pdf);
}

void pycpdf_displayDocTitle(int pdf, int flag) {
  return cpdf_displayDocTitle(pdf, flag);
}

int pycpdf_getDisplayDocTitle(int pdf) {
  return cpdf_getDisplayDocTitle(pdf);
}

void pycpdf_nonFullScreenPageMode(int pdf, int pagemode) {
  return cpdf_nonFullScreenPageMode(pdf, pagemode);
}

int pycpdf_getNonFullScreenPageMode(int pdf) {
  return cpdf_getNonFullScreenPageMode(pdf);
}

void pycpdf_openAtPage(int pdf, int fit, int pagenumber) {
  return cpdf_openAtPage(pdf, fit, pagenumber);
}

void pycpdf_openAtPageCustom(int pdf, char *destination) {
  return cpdf_openAtPageCustom(pdf, destination);
}

void pycpdf_setMetadataFromFile(int pdf, char *filename) {
  return cpdf_setMetadataFromFile(pdf, filename);
}

void pycpdf_setMetadataFromByteArray(int pdf, void *data, int length) {
  return cpdf_setMetadataFromByteArray(pdf, data, length);
}

void* pycpdf_getMetadata(int pdf, int *length) {
  return cpdf_getMetadata(pdf, length);
}

void pycpdf_removeMetadata(int pdf) {
  return cpdf_removeMetadata(pdf);
}

void pycpdf_createMetadata(int pdf) {
  return cpdf_createMetadata(pdf);
}

void pycpdf_setMetadataDate(int pdf, char *date) {
  return cpdf_setMetadataDate(pdf, date);
}

void pycpdf_addPageLabels(int pdf, int style, char *prefix, int offset, char *range, int progress) {
  return cpdf_addPageLabels(pdf, style, prefix, offset, range, progress);
}

void pycpdf_removePageLabels(int pdf) {
  return cpdf_removePageLabels(pdf);
}

char* pycpdf_getPageLabelStringForPage(int pdf, int pagenumber) {
  return cpdf_getPageLabelStringForPage(pdf, pagenumber);
}

void* pycpdf_getPageLabels(int pdf, int *n) {
  return cpdf_getPageLabels(pdf, n);
}

void* pycpdf_compositionJSON(int filesize, int pdf, int *size) {
  return cpdf_compositionJSON(filesize, pdf, size);
}

void pycpdf_setLanguage(int pdf, char *language) {
  return cpdf_setLanguage(pdf, language);
}

char* pycpdf_getLanguage(int pdf) {
  return cpdf_getLanguage(pdf);
}

void pycpdf_removeAllMetadata(int pdf) {
  return cpdf_removeAllMetadata(pdf);
}

void pycpdf_addPageLabelsJSON(int pdf, void *data, int length) {
  return cpdf_addPageLabelsJSON(pdf, data, length);
}

void* pycpdf_signatureInfoJSON(int pdf, int *length) {
  return cpdf_signatureInfoJSON(pdf, length);
}


/* CHAPTER 12. File Attachments */

void pycpdf_attachFile(char *filename, int pdf) {
  return cpdf_attachFile(filename, pdf);
}

void pycpdf_attachFileToPage(char *filename, int pdf, int pagenumber) {
  return cpdf_attachFileToPage(filename, pdf, pagenumber);
}

void pycpdf_attachFileFromMemory(void *memory, int length, char *filename, int pdf) {
  return cpdf_attachFileFromMemory(memory, length, filename, pdf);
}

void pycpdf_attachFileToPageFromMemory(void *memory, int length, char *filename, int pdf, int pagenumber) {
  return cpdf_attachFileToPageFromMemory(memory, length, filename, pdf, pagenumber);
}

void pycpdf_removeAttachedFiles(int pdf) {
  return cpdf_removeAttachedFiles(pdf);
}

void* pycpdf_getAttachments(int pdf, int *n) {
  return cpdf_getAttachments(pdf, n);
}

void pycpdf_attachFileExtended(char *filename, int pdf, int pagenumber, char *relationship, char *description) {
  return cpdf_attachFileExtended(filename, pdf, pagenumber, relationship, description);
}

void* pycpdf_attachmentsJSON(int pdf, int include_data, int *retlen) {
  return cpdf_attachmentsJSON(pdf, include_data, retlen);
}

void pycpdf_addAttachmentsJSON(int pdf, void *data, int length) {
  return cpdf_addAttachmentsJSON(pdf, data, length);
}


/* CHAPTER 13. Images. */

void* pycpdf_getImages(int pdf, int inline_, int *n) {
  return cpdf_getImages(pdf, inline_, n);
}

void* pycpdf_getImageResolution(int pdf, double min_required_resolution, int inline_, int *n) {
  return cpdf_getImageResolution(pdf, min_required_resolution, inline_, n);
}

void* pycpdf_imageResolutionJSON(int pdf, int *length, double min_required_resolution, int inline_) {
  return cpdf_imageResolutionJSON(pdf, length, min_required_resolution, inline_);
}

void* pycpdf_imagesJSON(int pdf, int inline_, int *length) {
  return cpdf_imagesJSON(pdf, inline_, length);
}

void pycpdf_extractImages(int pdf, char *range, char *output_spec, int merge_masks, int inline_) {
  return cpdf_extractImages(pdf, range, output_spec, merge_masks, inline_);
}

void pycpdf_extractSingleImage(int pdf, int objnum, char *filename, int merge_masks) {
  return cpdf_extractSingleImage(pdf, objnum, filename, merge_masks);
}

void pycpdf_processImages(int pdf, char *range, double jpeg_quality, double jpeg_quality_lossless, double jpeg2000_quality_lossless, char *onebppmethod, double dpi_threshold, double resample_factor, double jpeg_to_jpeg_scale, double jpeg_to_jpeg_dpi, int force) {
  return cpdf_processImages(pdf, range, jpeg_quality, jpeg_quality_lossless, jpeg2000_quality_lossless, onebppmethod, dpi_threshold, resample_factor, jpeg_to_jpeg_scale, jpeg_to_jpeg_dpi, force);
}

void pycpdf_rasterize(int pdf, char *range, char *device, double resolution) {
  return cpdf_rasterize(pdf, range, device, resolution);
}

void pycpdf_outputImages(int pdf, char *range, char *output_spec, char *device, double resolution) {
  return cpdf_outputImages(pdf, range, output_spec, device, resolution);
}


/* CHAPTER 14. Fonts. */

void* pycpdf_getFonts(int pdf, int *n) {
  return cpdf_getFonts(pdf, n);
}

void* pycpdf_fontsJSON(int pdf, int *size) {
  return cpdf_fontsJSON(pdf, size);
}

void pycpdf_removeFonts(int pdf) {
  return cpdf_removeFonts(pdf);
}

void pycpdf_copyFont(int from_, int to, char *range, int pagenumber, char *fontname) {
  return cpdf_copyFont(from_, to, range, pagenumber, fontname);
}

void* pycpdf_getMissingFonts(int pdf, char *range, int *n) {
  return cpdf_getMissingFonts(pdf, range, n);
}

void pycpdf_embedMissingFonts(char *infile, char *outfile) {
  return cpdf_embedMissingFonts(infile, outfile);
}

void* pycpdf_extractFontFile(int pdf, int pagenumber, char *fontname, int *retlen) {
  return cpdf_extractFontFile(pdf, pagenumber, fontname, retlen);
}

void* pycpdf_getFontTable(int pdf, int pagenumber, char *fontname, int *n) {
  return cpdf_getFontTable(pdf, pagenumber, fontname, n);
}


/* CHAPTER 15. PDF and JSON */

void pycpdf_JSONUTF8(int utf8) {
  return cpdf_JSONUTF8(utf8);
}

void pycpdf_outputJSON(char *filename, int parse_content, int no_stream_data, int decompress_streams, int pdf) {
  return cpdf_outputJSON(filename, parse_content, no_stream_data, decompress_streams, pdf);
}

void* pycpdf_outputJSONMemory(int pdf, int parse_content, int no_stream_data, int decompress_streams, int *length) {
  return cpdf_outputJSONMemory(pdf, parse_content, no_stream_data, decompress_streams, length);
}

int pycpdf_fromJSON(char *filename) {
  return cpdf_fromJSON(filename);
}

int pycpdf_fromJSONMemory(void *data, int len) {
  return cpdf_fromJSONMemory(data, len);
}

void* pycpdf_pageContentJSON(int pdf, char *range, int *length) {
  return cpdf_pageContentJSON(pdf, range, length);
}


/* CHAPTER 16. Optional Content Groups */

void* pycpdf_getOCGList(int pdf, int *n) {
  return cpdf_getOCGList(pdf, n);
}

void pycpdf_OCGRename(int pdf, char *from_, char *to) {
  return cpdf_OCGRename(pdf, from_, to);
}

void pycpdf_OCGOrderAll(int pdf) {
  return cpdf_OCGOrderAll(pdf);
}

void pycpdf_OCGRemove(int pdf) {
  return cpdf_OCGRemove(pdf);
}

void pycpdf_OCGReplace(int pdf, char *filename) {
  return cpdf_OCGReplace(pdf, filename);
}

void pycpdf_OCGCoalesce(int pdf) {
  return cpdf_OCGCoalesce(pdf);
}


/* CHAPTER 17. Creating New PDFs */

int pycpdf_blankDocument(double width, double height, int num_pages) {
  return cpdf_blankDocument(width, height, num_pages);
}

int pycpdf_blankDocumentPaper(int papersize, int num_pages) {
  return cpdf_blankDocumentPaper(papersize, num_pages);
}

int pycpdf_textToPDF(double w, double h, char *font, double fontsize, double r, double g, double b, double margin, char *filename) {
  return cpdf_textToPDF(w, h, font, fontsize, r, g, b, margin, filename);
}

int pycpdf_textToPDFMemory(double w, double h, char *font, double fontsize, double r, double g, double b, double margin, void *data, int length) {
  return cpdf_textToPDFMemory(w, h, font, fontsize, r, g, b, margin, data, length);
}

int pycpdf_textToPDFPaper(int papersize, char *font, double fontsize, double r, double g, double b, double margin, char *filename) {
  return cpdf_textToPDFPaper(papersize, font, fontsize, r, g, b, margin, filename);
}

int pycpdf_textToPDFPaperMemory(int papersize, char *font, double fontsize, double r, double g, double b, double margin, void *data, int length) {
  return cpdf_textToPDFPaperMemory(papersize, font, fontsize, r, g, b, margin, data, length);
}

int pycpdf_fromPNG(char *filename) {
  return cpdf_fromPNG(filename);
}

int pycpdf_fromPNGMemory(void *data, int length) {
  return cpdf_fromPNGMemory(data, length);
}

int pycpdf_fromJPEG(char *filename) {
  return cpdf_fromJPEG(filename);
}

int pycpdf_fromJPEGMemory(void *data, int length) {
  return cpdf_fromJPEGMemory(data, length);
}

int pycpdf_blankDocumentPDFUA(int subformat, char *title, int papersize, int pages) {
  return cpdf_blankDocumentPDFUA(subformat, title, papersize, pages);
}


void pycpdf_portfolio(int pdf, char **filenames, char **relationships,
                      char **descriptions, int n) {
  cpdf_portfolio(pdf, (const char **)filenames, (const char **)relationships,
                 (const char **)descriptions, n);
}


/* CHAPTER 18. Drawing on PDFs */

void pycpdf_drawBegin() {
  return cpdf_drawBegin();
}

void pycpdf_drawEnd(int pdf, char *range) {
  return cpdf_drawEnd(pdf, range);
}

void pycpdf_drawEndExtended(int pdf, char *range, int underneath, int bates, char *filename) {
  return cpdf_drawEndExtended(pdf, range, underneath, bates, filename);
}

void pycpdf_drawRect(double x, double y, double w, double h) {
  return cpdf_drawRect(x, y, w, h);
}

void pycpdf_drawTo(double x, double y) {
  return cpdf_drawTo(x, y);
}

void pycpdf_drawLine(double x, double y) {
  return cpdf_drawLine(x, y);
}

void pycpdf_drawBez(double x1, double y1, double x2, double y2, double x3, double y3) {
  return cpdf_drawBez(x1, y1, x2, y2, x3, y3);
}

void pycpdf_drawBez23(double x2, double y2, double x3, double y3) {
  return cpdf_drawBez23(x2, y2, x3, y3);
}

void pycpdf_drawBez13(double x1, double y1, double x3, double y3) {
  return cpdf_drawBez13(x1, y1, x3, y3);
}

void pycpdf_drawCircle(double x, double y, double r) {
  return cpdf_drawCircle(x, y, r);
}

void pycpdf_drawStroke() {
  return cpdf_drawStroke();
}

void pycpdf_drawFill() {
  return cpdf_drawFill();
}

void pycpdf_drawFillEo() {
  return cpdf_drawFillEo();
}

void pycpdf_drawStrokeFill() {
  return cpdf_drawStrokeFill();
}

void pycpdf_drawStrokeFillEo() {
  return cpdf_drawStrokeFillEo();
}

void pycpdf_drawClose() {
  return cpdf_drawClose();
}

void pycpdf_drawClip() {
  return cpdf_drawClip();
}

void pycpdf_drawClipEo() {
  return cpdf_drawClipEo();
}

void pycpdf_drawStrokeColGrey(double g) {
  return cpdf_drawStrokeColGrey(g);
}

void pycpdf_drawStrokeColRGB(double r, double g, double b) {
  return cpdf_drawStrokeColRGB(r, g, b);
}

void pycpdf_drawStrokeColCYMK(double c, double y, double m, double k) {
  return cpdf_drawStrokeColCYMK(c, y, m, k);
}

void pycpdf_drawFillColGrey(double g) {
  return cpdf_drawFillColGrey(g);
}

void pycpdf_drawFillColRGB(double r, double g, double b) {
  return cpdf_drawFillColRGB(r, g, b);
}

void pycpdf_drawFillColCYMK(double c, double y, double m, double k) {
  return cpdf_drawFillColCYMK(c, y, m, k);
}

void pycpdf_drawThick(double thickness) {
  return cpdf_drawThick(thickness);
}

void pycpdf_drawCap(int captype) {
  return cpdf_drawCap(captype);
}

void pycpdf_drawJoin(int jointype) {
  return cpdf_drawJoin(jointype);
}

void pycpdf_drawMiter(double m) {
  return cpdf_drawMiter(m);
}

void pycpdf_drawDash(char *description) {
  return cpdf_drawDash(description);
}

void pycpdf_drawPush() {
  return cpdf_drawPush();
}

void pycpdf_drawPop() {
  return cpdf_drawPop();
}

void pycpdf_drawMatrix(double a, double b, double c, double d, double e, double f) {
  return cpdf_drawMatrix(a, b, c, d, e, f);
}

void pycpdf_drawMTrans(double tx, double ty) {
  return cpdf_drawMTrans(tx, ty);
}

void pycpdf_drawMRot(double x, double y, double a) {
  return cpdf_drawMRot(x, y, a);
}

void pycpdf_drawMScale(double x, double y, double sx, double sy) {
  return cpdf_drawMScale(x, y, sx, sy);
}

void pycpdf_drawMShearX(double x, double y, double a) {
  return cpdf_drawMShearX(x, y, a);
}

void pycpdf_drawMShearY(double x, double y, double a) {
  return cpdf_drawMShearY(x, y, a);
}

void pycpdf_drawXObjBBox(double x, double y, double w, double h) {
  return cpdf_drawXObjBBox(x, y, w, h);
}

void pycpdf_drawXObj(char *name) {
  return cpdf_drawXObj(name);
}

void pycpdf_drawEndXObj() {
  return cpdf_drawEndXObj();
}

void pycpdf_drawUse(char *name) {
  return cpdf_drawUse(name);
}

void pycpdf_drawJPEG(char *name, char *filename) {
  return cpdf_drawJPEG(name, filename);
}

void pycpdf_drawJPEGMemory(char *name, void *data, int length) {
  return cpdf_drawJPEGMemory(name, data, length);
}

void pycpdf_drawPNG(char *name, char *filename) {
  return cpdf_drawPNG(name, filename);
}

void pycpdf_drawPNGMemory(char *name, void *data, int len) {
  return cpdf_drawPNGMemory(name, data, len);
}

void pycpdf_drawImage(char *name) {
  return cpdf_drawImage(name);
}

void pycpdf_drawFillOpacity(double n) {
  return cpdf_drawFillOpacity(n);
}

void pycpdf_drawStrokeOpacity(double n) {
  return cpdf_drawStrokeOpacity(n);
}

void pycpdf_drawBT() {
  return cpdf_drawBT();
}

void pycpdf_drawET() {
  return cpdf_drawET();
}

void pycpdf_drawFont(char *fontname) {
  return cpdf_drawFont(fontname);
}

void pycpdf_drawFontSize(double n) {
  return cpdf_drawFontSize(n);
}

void pycpdf_drawText(char *text) {
  return cpdf_drawText(text);
}

void pycpdf_drawSText(char *text) {
  return cpdf_drawSText(text);
}

void pycpdf_drawLeading(double n) {
  return cpdf_drawLeading(n);
}

void pycpdf_drawCharSpace(double n) {
  return cpdf_drawCharSpace(n);
}

void pycpdf_drawWordSpace(double n) {
  return cpdf_drawWordSpace(n);
}

void pycpdf_drawTextScale(double n) {
  return cpdf_drawTextScale(n);
}

void pycpdf_drawRenderMode(int n) {
  return cpdf_drawRenderMode(n);
}

void pycpdf_drawRise(double n) {
  return cpdf_drawRise(n);
}

void pycpdf_drawNL() {
  return cpdf_drawNL();
}

void pycpdf_drawNewPage() {
  return cpdf_drawNewPage();
}


/* CHAPTER 19. Miscellaneous */

void pycpdf_draft(int pdf, char *range, int boxes) {
  return cpdf_draft(pdf, range, boxes);
}

void pycpdf_removeAllText(int pdf, char *range) {
  return cpdf_removeAllText(pdf, range);
}

void pycpdf_blackText(int pdf, char *range) {
  return cpdf_blackText(pdf, range);
}

void pycpdf_blackLines(int pdf, char *range) {
  return cpdf_blackLines(pdf, range);
}

void pycpdf_blackFills(int pdf, char *range) {
  return cpdf_blackFills(pdf, range);
}

void pycpdf_revealText(int pdf, char *range) {
  return cpdf_revealText(pdf, range);
}

void* pycpdf_getSpotColours(int pdf, int *n) {
  return cpdf_getSpotColours(pdf, n);
}

void pycpdf_thinLines(int pdf, char *range, double min_thickness) {
  return cpdf_thinLines(pdf, range, min_thickness);
}

void pycpdf_copyId(int from_, int to) {
  return cpdf_copyId(from_, to);
}

void pycpdf_removeId(int pdf) {
  return cpdf_removeId(pdf);
}

void pycpdf_setVersion(int pdf, int version) {
  return cpdf_setVersion(pdf, version);
}

void pycpdf_setFullVersion(int pdf, int major_version, int minor_version) {
  return cpdf_setFullVersion(pdf, major_version, minor_version);
}

void pycpdf_removeDictEntry(int pdf, char *key) {
  return cpdf_removeDictEntry(pdf, key);
}

void pycpdf_removeDictEntrySearch(int pdf, char *key, char *seachterm) {
  return cpdf_removeDictEntrySearch(pdf, key, seachterm);
}

void pycpdf_replaceDictEntry(int pdf, char *key, char *newvalue) {
  return cpdf_replaceDictEntry(pdf, key, newvalue);
}

void pycpdf_replaceDictEntrySearch(int pdf, char *key, char *newvalue, char *searchterm) {
  return cpdf_replaceDictEntrySearch(pdf, key, newvalue, searchterm);
}

void* pycpdf_getDictEntries(int pdf, char *key, int *length) {
  return cpdf_getDictEntries(pdf, key, length);
}

void pycpdf_removeClipping(int pdf, char *range) {
  return cpdf_removeClipping(pdf, range);
}

void pycpdf_removeJavaScript(int pdf) {
  return cpdf_removeJavaScript(pdf);
}

void pycpdf_removeArticleThreads(int pdf) {
  return cpdf_removeArticleThreads(pdf);
}

void pycpdf_removePagePiece(int pdf) {
  return cpdf_removePagePiece(pdf);
}

void pycpdf_removeSearchIndex(int pdf) {
  return cpdf_removeSearchIndex(pdf);
}

void pycpdf_removeOutputIntents(int pdf) {
  return cpdf_removeOutputIntents(pdf);
}

void pycpdf_removeWebCapture(int pdf) {
  return cpdf_removeWebCapture(pdf);
}

void pycpdf_removeProcsets(int pdf) {
  return cpdf_removeProcsets(pdf);
}

void pycpdf_removeAcroForm(int pdf) {
  return cpdf_removeAcroForm(pdf);
}

void pycpdf_removeThumbnails(int pdf) {
  return cpdf_removeThumbnails(pdf);
}

void pycpdf_removePageComments(int pdf) {
  return cpdf_removePageComments(pdf);
}

int pycpdf_containsJavaScript(int pdf) {
  return cpdf_containsJavaScript(pdf);
}

void pycpdf_sanitize(int pdf) {
  return cpdf_sanitize(pdf);
}

void pycpdf_removeMarkedContent(int pdf, char *range) {
  return cpdf_removeMarkedContent(pdf, range);
}

void* pycpdf_getObjJSON(int pdf, char *objspec, int *length) {
  return cpdf_getObjJSON(pdf, objspec, length);
}

void pycpdf_replaceObj(int pdf, char *chain, char *json) {
  return cpdf_replaceObj(pdf, chain, json);
}

void pycpdf_removeObj(int pdf, char *objnum) {
  return cpdf_removeObj(pdf, objnum);
}

void* pycpdf_extractStream(int pdf, char *objspec, int decompress, int *length) {
  return cpdf_extractStream(pdf, objspec, decompress, length);
}

void pycpdf_replaceStream(int pdf, char *objspec, char *filename) {
  return cpdf_replaceStream(pdf, objspec, filename);
}


/* CHAPTER 20. Accessibility (PDF/UA) */

void* pycpdf_verifyJSON(int pdf, char *test, int *length) {
  return cpdf_verifyJSON(pdf, test, length);
}

void pycpdf_markAs(int pdf, int subformat) {
  return cpdf_markAs(pdf, subformat);
}

void pycpdf_removeMark(int pdf) {
  return cpdf_removeMark(pdf);
}

void* pycpdf_extractStructTree(int pdf, int *length) {
  return cpdf_extractStructTree(pdf, length);
}

void pycpdf_replaceStructTree(int pdf, void *data, int length) {
  return cpdf_replaceStructTree(pdf, data, length);
}

void pycpdf_removeStructTree(int pdf) {
  return cpdf_removeStructTree(pdf);
}

void pycpdf_markAsArtifact(int pdf) {
  return cpdf_markAsArtifact(pdf);
}


/* CHAPTER 21. Redaction */

void pycpdf_redactReset() {
  return cpdf_redactReset();
}

void pycpdf_redactSetSpecs(char *text, char *images, char *inline_images, char *vectors, char *annotations) {
  return cpdf_redactSetSpecs(text, images, inline_images, vectors, annotations);
}

void pycpdf_redactSetLinkSpecs(char *bookmarks, char *links, char *structure) {
  return cpdf_redactSetLinkSpecs(bookmarks, links, structure);
}

void pycpdf_redactSetAppearance(int show, double r, double g, double b, int outline, double opacity, double linewidth, int underneath) {
  return cpdf_redactSetAppearance(show, r, g, b, outline, opacity, linewidth, underneath);
}

void pycpdf_redactSetInvert(int invert) {
  return cpdf_redactSetInvert(invert);
}

void pycpdf_redactSetApplyAppearance(int b) {
  return cpdf_redactSetApplyAppearance(b);
}

void pycpdf_redactSetSanitize(int b) {
  return cpdf_redactSetSanitize(b);
}

void pycpdf_redactPages(int pdf, char *range) {
  return cpdf_redactPages(pdf, range);
}

void pycpdf_redactShape(int pdf, char *range, char *rectangles) {
  return cpdf_redactShape(pdf, range, rectangles);
}

void pycpdf_redactApply(int pdf, char *range) {
  return cpdf_redactApply(pdf, range);
}

void pycpdf_redactApplyType(int pdf, char *range, char *subtype) {
  return cpdf_redactApplyType(pdf, range, subtype);
}

void pycpdf_showBoundingBoxes(int pdf, char *range) {
  return cpdf_showBoundingBoxes(pdf, range);
}

