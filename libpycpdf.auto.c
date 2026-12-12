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


/* __AUTO char* version() */
/* __AUTO void setFast() */
/* __AUTO void setSlow() */
/* __AUTO void embedStd14(int embed) */
/* __AUTO void embedStd14Dir(char *d) */
/* __AUTO void setProcessStructTrees(int b) */
/* __AUTO void free(void *p) */
/* __AUTO void onExit() */

/* CHAPTER 1. Basics */

/* __AUTO int fromFile(char *filename, char *userpw) */
/* __AUTO int fromFileLazy(char *filename, char *userpw) */
/* __AUTO int fromMemory(void *data, int length, char *userpw) */
/* __AUTO int fromMemoryLazy(void *data, int len, char *userpw) */
/* __AUTO void deletePdf(int pdf) */
/* __AUTO void replacePdf(int a, int b) */
/* __AUTO void* enumeratePDFs(int *n) */
/* __AUTO double ptOfCm(double i) */
/* __AUTO double ptOfMm(double i) */
/* __AUTO double ptOfIn(double i) */
/* __AUTO double cmOfPt(double i) */
/* __AUTO double mmOfPt(double i) */
/* __AUTO double inOfPt(double i) */
/* __AUTO void* parsePagespec(int pdf, char *range, int *n) */
/* __AUTO int validatePagespec(char *range) */
/* __AUTO int pages(int pdf) */
/* __AUTO int pagesFast(char *password, char *filename) */
/* __AUTO void toFile(int pdf, char *filename, int linearize, int make_id) */
/* __AUTO void toFileExt(int pdf, char *filename, int linearize, int make_id, int preserve_objstm, int generate_objstm, int compress_objstm) */
/* __AUTO void* toMemory(int pdf, int linearize, int make_id, int *length) */
/* __AUTO void* toMemoryExt(int pdf, int linearize, int make_id, int preserve_objstm, int generate_objstm, int compress_objstm, int *length) */
/* __AUTO int pagesFastMemory(char *password, void *data, int length) */
/* __AUTO int isEncrypted(int pdf) */
/* __AUTO void decryptPdf(int pdf, char *userpw) */
/* __AUTO void decryptPdfOwner(int pdf, char *ownerpw) */
/* __AUTO void toFileEncrypted(int pdf, int method, int *permissions, int permlength, char *ownerpw, char *userpw, int linearize, int makeid, char *filename) */
/* __AUTO void toFileEncryptedExt(int pdf, int method, int *permissions, int permlength, char *ownerpw, char *userpw, int linearize, int makeid, int preserve_objstm, int generate_objstm, int compress_objstm, char *filename) */
/* __AUTO void* toMemoryEncrypted(int pdf, int encryption_method, int *permissions, int permission_length, char *owner_password, char *user_password, int linearize, int makeid, int *length) */
/* __AUTO void* toMemoryEncryptedExt(int pdf, int encryption_method, int *permissions, int permission_length, char *owner_password, char *user_password, int linearize, int makeid, int preserve_objstm, int generate_objstm, int compress_objstm, int *length) */
/* __AUTO int hasPermission(int pdf, int permission) */
/* __AUTO int encryptionKind(int pdf) */
/* __AUTO int numberRevisions(char *filename) */
/* __AUTO int fromFileRevision(char *filename, char *userpw, int revision) */
/* __AUTO void setToolPath(char *tool, char *path) */
/* __AUTO void loadFont(char *name, char *filename) */

/* CHAPTER 2. Merging and Splitting */

/* __AUTO int mergeSimple(int *pdfs, int length) */
/* __AUTO int merge(int *pdfs, int len, int retain_numbering, int remove_duplicate_fonts) */

int pycpdf_mergeSame(int *pdfs, int len, int retain_numbering,
                     int remove_duplicate_fonts, char **ranges) {
  return cpdf_mergeSame(pdfs, len, retain_numbering, remove_duplicate_fonts,
                        (const char **)ranges);
}

/* __AUTO int selectPages(int pdf, char *range) */
/* __AUTO void* splitOnBookmarks(int pdf, int level, int *n) */

/* CHAPTER 3. Pages */

/* __AUTO void scalePages(int pdf, char *range, double sx, double sy) */
/* __AUTO void scaleToFit(int pdf, char *range, double width, double height, double scale, int rotate) */
/* __AUTO void scaleToFitPaper(int pdf, char *range, int papersize, double scale, int rotate) */

void pycpdf_scaleContents(int pdf, char *range, int pos, double p1, double p2,
                          double scale) {
  struct cpdf_position p = {
      .cpdf_anchor = pos, .cpdf_coord1 = p1, .cpdf_coord2 = p2};
  cpdf_scaleContents(pdf, range, p, scale);
}

/* __AUTO void shiftContents(int pdf, char *range, double dx, double dy) */
/* __AUTO void shiftBoxes(int pdf, char *range, double dx, double dy) */
/* __AUTO void rotate(int pdf, char *range, int rotation) */
/* __AUTO void rotateBy(int pdf, char *range, int rotation) */
/* __AUTO void rotateContents(int pdf, char *range, double angle) */
/* __AUTO void upright(int pdf, char *range) */
/* __AUTO void hFlip(int pdf, char *range) */
/* __AUTO void vFlip(int pdf, char *range) */
/* __AUTO void crop(int pdf, char *range, double x, double y, double w, double h) */
/* __AUTO void removeCrop(int pdf, char *range) */
/* __AUTO void removeTrim(int pdf, char *range) */
/* __AUTO void removeArt(int pdf, char *range) */
/* __AUTO void removeBleed(int pdf, char *range) */
/* __AUTO void trimMarks(int pdf, char *range) */
/* __AUTO void showBoxes(int pdf, char *range) */
/* __AUTO void hardBox(int pdf, char *range, char *boxname) */
/* __AUTO void copyBox(int pdf, char *range, char *from_, char *to, int mediabox_if_missing) */
/* __AUTO void centerToFit(int pdf, char *range, double width, double height) */
/* __AUTO void centerToFitPaper(int pdf, char *range, int papersize) */
/* __AUTO void stretch(int pdf, char *range, double width, double height) */
/* __AUTO void compress(int pdf) */

/* CHAPTER 4. Encryption */


/* CHAPTER 5. Compression */

/* __AUTO void decompress(int pdf) */
/* __AUTO void squeezeInMemory(int pdf) */

/* CHAPTER 6. Bookmarks */

/* __AUTO void* getBookmarks(int pdf, int *n) */
/* __AUTO void setBookmarks(int pdf, void *bookmarks, int n) */
/* __AUTO void* getBookmarksJSON(int pdf, int preserve_actions, int *length) */
/* __AUTO void setBookmarksJSON(int pdf, void *data, int datalength) */
/* __AUTO void bookmarksOpenToLevel(int pdf, int level) */
/* __AUTO void tableOfContents(int pdf, char *font, double fontsize, char *title, int bookmark, int dotleader) */

/* CHAPTER 7. Presentations */

/* __AUTO void presentation(int pdf, char *range, char *transition, double duration, int horizontal, int inward, int direction, double effect_duration) */

/* CHAPTER 8. Logos, Watermarks and Stamps */

/* __AUTO void stampOn(int stamp_pdf, int pdf, char *range) */
/* __AUTO void stampUnder(int stamp_pdf, int pdf, char *range) */

void pycpdf_stampExtended(int pdf, int pdf2, char *range, int isover,
                          int scale_stamp_to_fit, int pos, double c1, double c2,
                          char *relative_to_box) {
  struct cpdf_position position = {
      .cpdf_anchor = pos, .cpdf_coord1 = c1, .cpdf_coord2 = c2};
  cpdf_stampExtended(pdf, pdf2, range, isover, scale_stamp_to_fit, position,
                     relative_to_box);
}

/* __AUTO int combinePages(int under, int over, int scale_to_fit, int underneath) */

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

/* __AUTO void removeText(int pdf, char *range) */
/* __AUTO int textWidth(char *font, char *string) */
/* __AUTO void addContent(char *content, int before, int pdf, char *range) */
/* __AUTO char* stampAsXObject(int pdf, char *range, int stamp_pdf) */

/* CHAPTER 9. Multipage facilities */

/* __AUTO void padBefore(int pdf, char *range) */
/* __AUTO void padAfter(int pdf, char *range) */
/* __AUTO void padEvery(int pdf, int n) */
/* __AUTO void padMultiple(int pdf, int n) */
/* __AUTO void padMultipleBefore(int pdf, int n) */
/* __AUTO void impose(int pdf, double x, double y, int fit, int columns, int rtl, int btt, int center, double margin, double spacing, double linewidth) */
/* __AUTO void chop(int pdf, char *range, int x, int y, int columns, int rtl, int btt) */
/* __AUTO void chopH(int pdf, char *range, int columns, double y) */
/* __AUTO void chopV(int pdf, char *range, int columns, double x) */
/* __AUTO void twoUp(int pdf) */
/* __AUTO void twoUpStack(int pdf) */

/* CHAPTER 10. Annotations */

/* __AUTO void* annotationsJSON(int pdf, char *range, char *subtypes, char *subtypes_no, int *length) */
/* __AUTO void removeAnnotations(int pdf, char *range, char *subtypes, char *subtypes_no) */
/* __AUTO void setAnnotationsJSON(int pdf, void *data, int length) */
/* __AUTO void flattenAnnotations(int pdf, char *range, char *subtypes, char *subtypes_no) */
/* __AUTO void copyAnnotations(int from_, int to, char *range) */
/* __AUTO void addRedactionAnnotation(int pdf, char *range, double minx, double miny, double maxx, double maxy, char *overlay_text, char *font, double fontsize) */

/* CHAPTER 11. Document Information and Metadata */

/* __AUTO int isLinearized(char *filename) */
/* __AUTO int hasObjectStreams(int pdf) */
/* __AUTO char* id1(int pdfs) */
/* __AUTO char* id2(int pdfs) */
/* __AUTO int hasAcroForm(int pdf) */
/* __AUTO void* getSubformats(int pdf, int *n) */
/* __AUTO int getVersion(int pdf) */
/* __AUTO int getMajorVersion(int pdf) */
/* __AUTO char* getTitle(int pdf) */
/* __AUTO char* getAuthor(int pdf) */
/* __AUTO char* getSubject(int pdf) */
/* __AUTO char* getKeywords(int pdf) */
/* __AUTO char* getCreator(int pdf) */
/* __AUTO char* getProducer(int pdf) */
/* __AUTO char* getCreationDate(int pdf) */
/* __AUTO char* getModificationDate(int pdf) */
/* __AUTO char* getTitleXMP(int pdf) */
/* __AUTO char* getAuthorXMP(int pdf) */
/* __AUTO char* getSubjectXMP(int pdf) */
/* __AUTO char* getKeywordsXMP(int pdf) */
/* __AUTO char* getCreatorXMP(int pdf) */
/* __AUTO char* getProducerXMP(int pdf) */
/* __AUTO char* getCreationDateXMP(int pdf) */
/* __AUTO char* getModificationDateXMP(int pdf) */
/* __AUTO void setTitle(int pdf, char *s) */
/* __AUTO void setAuthor(int pdf, char *s) */
/* __AUTO void setSubject(int pdf, char *s) */
/* __AUTO void setKeywords(int pdf, char *s) */
/* __AUTO void setCreator(int pdf, char *s) */
/* __AUTO void setProducer(int pdf, char *s) */
/* __AUTO void setCreationDate(int pdf, char *s) */
/* __AUTO void setModificationDate(int pdf, char *s) */
/* __AUTO void setTitleXMP(int pdf, char *s) */
/* __AUTO void setAuthorXMP(int pdf, char *s) */
/* __AUTO void setSubjectXMP(int pdf, char *s) */
/* __AUTO void setKeywordsXMP(int pdf, char *s) */
/* __AUTO void setCreatorXMP(int pdf, char *s) */
/* __AUTO void setProducerXMP(int pdf, char *s) */
/* __AUTO void setCreationDateXMP(int pdf, char *s) */
/* __AUTO void setModificationDateXMP(int pdf, char *s) */
/* __AUTO void getDateComponents(char *str, int *year, int *month, int *day, int *hour, int *minute, int *second, int *hour_offset, int *minute_offset) */
/* __AUTO char* dateStringOfComponents(int year, int month, int day, int hour, int minute, int second, int hour_offset, int minute_offset) */
/* __AUTO int getPageRotation(int pdf, int pagenumber) */
/* __AUTO int numAnnots(int pdf, int pagenumber) */
/* __AUTO int hasBox(int pdf, int pagenumber, char *boxname) */
/* __AUTO void getMediaBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) */
/* __AUTO void getCropBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) */
/* __AUTO void getTrimBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) */
/* __AUTO void getArtBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) */
/* __AUTO void getBleedBox(int pdf, int pagenumber, double *minx, double *maxx, double *miny, double *maxy) */

void pycpdf_setMediaBox(int pdf, char *range, double minx, double maxx,
                        double miny, double maxy) {
  cpdf_setMediabox(pdf, range, minx, maxx, miny, maxy);
}

/* __AUTO void setCropBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) */
/* __AUTO void setTrimBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) */
/* __AUTO void setArtBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) */
/* __AUTO void setBleedBox(int pdf, char *range, double minx, double maxx, double miny, double maxy) */
/* __AUTO void* pageInfoJSON(int pdf, int *size) */
/* __AUTO void markTrapped(int pdf) */
/* __AUTO void markUntrapped(int pdf) */
/* __AUTO void markTrappedXMP(int pdf) */
/* __AUTO void markUntrappedXMP(int pdf) */
/* __AUTO void setPageLayout(int pdf, int layout) */
/* __AUTO int getPageLayout(int pdf) */
/* __AUTO void setPageMode(int pdf, int mode) */
/* __AUTO int getPageMode(int pdf) */
/* __AUTO void hideToolbar(int pdf, int flag) */
/* __AUTO int getHideToolbar(int pdf) */
/* __AUTO void hideMenubar(int pdf, int flag) */
/* __AUTO int getHideMenubar(int pdf) */
/* __AUTO void hideWindowUi(int pdf, int flag) */
/* __AUTO int getHideWindowUi(int pdf) */
/* __AUTO void fitWindow(int pdf, int flag) */
/* __AUTO int getFitWindow(int pdf) */
/* __AUTO void centerWindow(int pdf, int flag) */
/* __AUTO int getCenterWindow(int pdf) */
/* __AUTO void displayDocTitle(int pdf, int flag) */
/* __AUTO int getDisplayDocTitle(int pdf) */
/* __AUTO void nonFullScreenPageMode(int pdf, int pagemode) */
/* __AUTO int getNonFullScreenPageMode(int pdf) */
/* __AUTO void openAtPage(int pdf, int fit, int pagenumber) */
/* __AUTO void openAtPageCustom(int pdf, char *destination) */
/* __AUTO void setMetadataFromFile(int pdf, char *filename) */
/* __AUTO void setMetadataFromByteArray(int pdf, void *data, int length) */
/* __AUTO void* getMetadata(int pdf, int *length) */
/* __AUTO void removeMetadata(int pdf) */
/* __AUTO void createMetadata(int pdf) */
/* __AUTO void setMetadataDate(int pdf, char *date) */
/* __AUTO void addPageLabels(int pdf, int style, char *prefix, int offset, char *range, int progress) */
/* __AUTO void removePageLabels(int pdf) */
/* __AUTO char* getPageLabelStringForPage(int pdf, int pagenumber) */
/* __AUTO void* getPageLabels(int pdf, int *n) */
/* __AUTO void* compositionJSON(int filesize, int pdf, int *size) */
/* __AUTO void setLanguage(int pdf, char *language) */
/* __AUTO char* getLanguage(int pdf) */
/* __AUTO void removeAllMetadata(int pdf) */
/* __AUTO void addPageLabelsJSON(int pdf, void *data, int length) */
/* __AUTO void* signatureInfoJSON(int pdf, int *length) */

/* CHAPTER 12. File Attachments */

/* __AUTO void attachFile(char *filename, int pdf) */
/* __AUTO void attachFileToPage(char *filename, int pdf, int pagenumber) */
/* __AUTO void attachFileFromMemory(void *memory, int length, char *filename, int pdf) */
/* __AUTO void attachFileToPageFromMemory(void *memory, int length, char *filename, int pdf, int pagenumber) */
/* __AUTO void removeAttachedFiles(int pdf) */
/* __AUTO void* getAttachments(int pdf, int *n) */
/* __AUTO void attachFileExtended(char *filename, int pdf, int pagenumber, char *relationship, char *description) */
/* __AUTO void* attachmentsJSON(int pdf, int include_data, int *retlen) */
/* __AUTO void addAttachmentsJSON(int pdf, void *data, int length) */

/* CHAPTER 13. Images. */

/* __AUTO void* getImages(int pdf, int inline_, int *n) */
/* __AUTO void* getImageResolution(int pdf, double min_required_resolution, int inline_, int *n) */
/* __AUTO void* imageResolutionJSON(int pdf, int *length, double min_required_resolution, int inline_) */
/* __AUTO void* imagesJSON(int pdf, int inline_, int *length) */
/* __AUTO void extractImages(int pdf, char *range, char *output_spec, int merge_masks, int inline_) */
/* __AUTO void extractSingleImage(int pdf, int objnum, char *filename, int merge_masks) */
/* __AUTO void processImages(int pdf, char *range, double jpeg_quality, double jpeg_quality_lossless, double jpeg2000_quality_lossless, char *onebppmethod, double dpi_threshold, double resample_factor, double jpeg_to_jpeg_scale, double jpeg_to_jpeg_dpi, int force) */
/* __AUTO void rasterize(int pdf, char *range, char *device, double resolution) */
/* __AUTO void outputImages(int pdf, char *range, char *output_spec, char *device, double resolution) */

/* CHAPTER 14. Fonts. */

/* __AUTO void* getFonts(int pdf, int *n) */
/* __AUTO void* fontsJSON(int pdf, int *size) */
/* __AUTO void removeFonts(int pdf) */
/* __AUTO void copyFont(int from_, int to, char *range, int pagenumber, char *fontname) */
/* __AUTO void* getMissingFonts(int pdf, char *range, int *n) */
/* __AUTO void embedMissingFonts(char *infile, char *outfile) */
/* __AUTO void* extractFontFile(int pdf, int pagenumber, char *fontname, int *retlen) */
/* __AUTO void* getFontTable(int pdf, int pagenumber, char *fontname, int *n) */

/* CHAPTER 15. PDF and JSON */

/* __AUTO void JSONUTF8(int utf8) */
/* __AUTO void outputJSON(char *filename, int parse_content, int no_stream_data, int decompress_streams, int pdf) */
/* __AUTO void* outputJSONMemory(int pdf, int parse_content, int no_stream_data, int decompress_streams, int *length) */
/* __AUTO int fromJSON(char *filename) */
/* __AUTO int fromJSONMemory(void *data, int len) */
/* __AUTO void* pageContentJSON(int pdf, char *range, int *length) */

/* CHAPTER 16. Optional Content Groups */

/* __AUTO void* getOCGList(int pdf, int *n) */
/* __AUTO void OCGRename(int pdf, char *from_, char *to) */
/* __AUTO void OCGOrderAll(int pdf) */
/* __AUTO void OCGRemove(int pdf) */
/* __AUTO void OCGReplace(int pdf, char *filename) */
/* __AUTO void OCGCoalesce(int pdf) */

/* CHAPTER 17. Creating New PDFs */

/* __AUTO int blankDocument(double width, double height, int num_pages) */
/* __AUTO int blankDocumentPaper(int papersize, int num_pages) */
/* __AUTO int textToPDF(double w, double h, char *font, double fontsize, double r, double g, double b, double margin, char *filename) */
/* __AUTO int textToPDFMemory(double w, double h, char *font, double fontsize, double r, double g, double b, double margin, void *data, int length) */
/* __AUTO int textToPDFPaper(int papersize, char *font, double fontsize, double r, double g, double b, double margin, char *filename) */
/* __AUTO int textToPDFPaperMemory(int papersize, char *font, double fontsize, double r, double g, double b, double margin, void *data, int length) */
/* __AUTO int fromPNG(char *filename) */
/* __AUTO int fromPNGMemory(void *data, int length) */
/* __AUTO int fromJPEG(char *filename) */
/* __AUTO int fromJPEGMemory(void *data, int length) */
/* __AUTO int blankDocumentPDFUA(int subformat, char *title, int papersize, int pages) */

void pycpdf_portfolio(int pdf, char **filenames, char **relationships,
                      char **descriptions, int n) {
  cpdf_portfolio(pdf, (const char **)filenames, (const char **)relationships,
                 (const char **)descriptions, n);
}


/* CHAPTER 18. Drawing on PDFs */

/* __AUTO void drawBegin() */
/* __AUTO void drawEnd(int pdf, char *range) */
/* __AUTO void drawEndExtended(int pdf, char *range, int underneath, int bates, char *filename) */
/* __AUTO void drawRect(double x, double y, double w, double h) */
/* __AUTO void drawTo(double x, double y) */
/* __AUTO void drawLine(double x, double y) */
/* __AUTO void drawBez(double x1, double y1, double x2, double y2, double x3, double y3) */
/* __AUTO void drawBez23(double x2, double y2, double x3, double y3) */
/* __AUTO void drawBez13(double x1, double y1, double x3, double y3) */
/* __AUTO void drawCircle(double x, double y, double r) */
/* __AUTO void drawStroke() */
/* __AUTO void drawFill() */
/* __AUTO void drawFillEo() */
/* __AUTO void drawStrokeFill() */
/* __AUTO void drawStrokeFillEo() */
/* __AUTO void drawClose() */
/* __AUTO void drawClip() */
/* __AUTO void drawClipEo() */
/* __AUTO void drawStrokeColGrey(double g) */
/* __AUTO void drawStrokeColRGB(double r, double g, double b) */
/* __AUTO void drawStrokeColCYMK(double c, double y, double m, double k) */
/* __AUTO void drawFillColGrey(double g) */
/* __AUTO void drawFillColRGB(double r, double g, double b) */
/* __AUTO void drawFillColCYMK(double c, double y, double m, double k) */
/* __AUTO void drawThick(double thickness) */
/* __AUTO void drawCap(int captype) */
/* __AUTO void drawJoin(int jointype) */
/* __AUTO void drawMiter(double m) */
/* __AUTO void drawDash(char *description) */
/* __AUTO void drawPush() */
/* __AUTO void drawPop() */
/* __AUTO void drawMatrix(double a, double b, double c, double d, double e, double f) */
/* __AUTO void drawMTrans(double tx, double ty) */
/* __AUTO void drawMRot(double x, double y, double a) */
/* __AUTO void drawMScale(double x, double y, double sx, double sy) */
/* __AUTO void drawMShearX(double x, double y, double a) */
/* __AUTO void drawMShearY(double x, double y, double a) */
/* __AUTO void drawXObjBBox(double x, double y, double w, double h) */
/* __AUTO void drawXObj(char *name) */
/* __AUTO void drawEndXObj() */
/* __AUTO void drawUse(char *name) */
/* __AUTO void drawJPEG(char *name, char *filename) */
/* __AUTO void drawJPEGMemory(char *name, void *data, int length) */
/* __AUTO void drawPNG(char *name, char *filename) */
/* __AUTO void drawPNGMemory(char *name, void *data, int len) */
/* __AUTO void drawImage(char *name) */
/* __AUTO void drawFillOpacity(double n) */
/* __AUTO void drawStrokeOpacity(double n) */
/* __AUTO void drawBT() */
/* __AUTO void drawET() */
/* __AUTO void drawFont(char *fontname) */
/* __AUTO void drawFontSize(double n) */
/* __AUTO void drawText(char *text) */
/* __AUTO void drawSText(char *text) */
/* __AUTO void drawLeading(double n) */
/* __AUTO void drawCharSpace(double n) */
/* __AUTO void drawWordSpace(double n) */
/* __AUTO void drawTextScale(double n) */
/* __AUTO void drawRenderMode(int n) */
/* __AUTO void drawRise(double n) */
/* __AUTO void drawNL() */
/* __AUTO void drawNewPage() */

/* CHAPTER 19. Miscellaneous */

/* __AUTO void draft(int pdf, char *range, int boxes) */
/* __AUTO void removeAllText(int pdf, char *range) */
/* __AUTO void blackText(int pdf, char *range) */
/* __AUTO void blackLines(int pdf, char *range) */
/* __AUTO void blackFills(int pdf, char *range) */
/* __AUTO void revealText(int pdf, char *range) */
/* __AUTO void* getSpotColours(int pdf, int *n) */
/* __AUTO void thinLines(int pdf, char *range, double min_thickness) */
/* __AUTO void copyId(int from_, int to) */
/* __AUTO void removeId(int pdf) */
/* __AUTO void setVersion(int pdf, int version) */
/* __AUTO void setFullVersion(int pdf, int major_version, int minor_version) */
/* __AUTO void removeDictEntry(int pdf, char *key) */
/* __AUTO void removeDictEntrySearch(int pdf, char *key, char *seachterm) */
/* __AUTO void replaceDictEntry(int pdf, char *key, char *newvalue) */
/* __AUTO void replaceDictEntrySearch(int pdf, char *key, char *newvalue, char *searchterm) */
/* __AUTO void* getDictEntries(int pdf, char *key, int *length) */
/* __AUTO void removeClipping(int pdf, char *range) */
/* __AUTO void removeJavaScript(int pdf) */
/* __AUTO void removeArticleThreads(int pdf) */
/* __AUTO void removePagePiece(int pdf) */
/* __AUTO void removeSearchIndex(int pdf) */
/* __AUTO void removeOutputIntents(int pdf) */
/* __AUTO void removeWebCapture(int pdf) */
/* __AUTO void removeProcsets(int pdf) */
/* __AUTO void removeAcroForm(int pdf) */
/* __AUTO void removeThumbnails(int pdf) */
/* __AUTO void removePageComments(int pdf) */
/* __AUTO int containsJavaScript(int pdf) */
/* __AUTO void sanitize(int pdf) */
/* __AUTO void removeMarkedContent(int pdf, char *range) */
/* __AUTO void* getObjJSON(int pdf, char *objspec, int *length) */
/* __AUTO void replaceObj(int pdf, char *chain, char *json) */
/* __AUTO void removeObj(int pdf, char *objnum) */
/* __AUTO void* extractStream(int pdf, char *objspec, int decompress, int *length) */
/* __AUTO void replaceStream(int pdf, char *objspec, char *filename) */

/* CHAPTER 20. Accessibility (PDF/UA) */

/* __AUTO void* verifyJSON(int pdf, char *test, int *length) */
/* __AUTO void markAs(int pdf, int subformat) */
/* __AUTO void removeMark(int pdf) */
/* __AUTO void* extractStructTree(int pdf, int *length) */
/* __AUTO void replaceStructTree(int pdf, void *data, int length) */
/* __AUTO void removeStructTree(int pdf) */
/* __AUTO void markAsArtifact(int pdf) */

/* CHAPTER 21. Redaction */

/* __AUTO void redactReset() */
/* __AUTO void redactSetSpecs(char *text, char *images, char *inline_images, char *vectors, char *annotations) */
/* __AUTO void redactSetLinkSpecs(char *bookmarks, char *links, char *structure) */
/* __AUTO void redactSetAppearance(int show, double r, double g, double b, int outline, double opacity, double linewidth, int underneath) */
/* __AUTO void redactSetInvert(int invert) */
/* __AUTO void redactSetApplyAppearance(int b) */
/* __AUTO void redactSetSanitize(int b) */
/* __AUTO void redactPages(int pdf, char *range) */
/* __AUTO void redactShape(int pdf, char *range, char *rectangles) */
/* __AUTO void redactApply(int pdf, char *range) */
/* __AUTO void redactApplyType(int pdf, char *range, char *subtype) */
/* __AUTO void showBoundingBoxes(int pdf, char *range) */
