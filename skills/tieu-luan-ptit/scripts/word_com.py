"""Microsoft Word automation (COM) used by the build: blank base file, field refresh, PDF export.

Each call starts its own hidden Word instance (DispatchEx) and always quits it, so a Word
window the user has open is never touched.
"""
import contextlib
from pathlib import Path

import pythoncom
import win32com.client

WD_FORMAT_DOCX = 16
WD_EXPORT_PDF = 17
WD_EXPORT_HEADING_BOOKMARKS = 1
WD_STATISTIC_PAGES = 2
WD_ALERTS_NONE = 0


@contextlib.contextmanager
def word_app():
    pythoncom.CoInitialize()
    app = win32com.client.DispatchEx("Word.Application")
    app.Visible = False
    app.DisplayAlerts = WD_ALERTS_NONE
    try:
        yield app
    finally:
        with contextlib.suppress(Exception):
            app.Quit(False)
        pythoncom.CoUninitialize()


def new_blank(path):
    """A blank .docx written by Word itself, so the package starts from Word's own defaults."""
    path = Path(path).resolve()
    with word_app() as app:
        doc = app.Documents.Add()
        doc.SaveAs2(str(path), FileFormat=WD_FORMAT_DOCX)
        doc.Close(False)
    return path


def _update_all_fields(doc):
    for story in doc.StoryRanges:
        rng = story
        while rng is not None:
            rng.Fields.Update()
            rng = rng.NextStoryRange


def finalize(path, pdf_path=None, png_dir=None):
    """Refresh every field (captions, STYLEREF, TOC, lists), save, optionally export PDF.

    Fields are refreshed twice: the tables of contents need final pagination, and the
    pagination itself depends on how long the refreshed contents are.
    Returns the page count Word computes.
    """
    path = Path(path).resolve()
    with word_app() as app:
        doc = app.Documents.Open(str(path), ConfirmConversions=False, ReadOnly=False, AddToRecentFiles=False)
        try:
            for _ in range(2):
                _update_all_fields(doc)
                for i in range(1, doc.TablesOfContents.Count + 1):
                    doc.TablesOfContents(i).Update()
                for i in range(1, doc.TablesOfFigures.Count + 1):
                    doc.TablesOfFigures(i).Update()
                doc.Repaginate()
            _update_all_fields(doc)
            pages = doc.ComputeStatistics(WD_STATISTIC_PAGES)
            doc.Save()
            if pdf_path:
                args = dict(OutputFileName=str(Path(pdf_path).resolve()), ExportFormat=WD_EXPORT_PDF,
                            OpenAfterExport=False, OptimizeFor=0, IncludeDocProps=True,
                            CreateBookmarks=WD_EXPORT_HEADING_BOOKMARKS)
                try:    # the newer export keeps pictures at print quality instead of about 200 dpi
                    doc.ExportAsFixedFormat2(OptimizeForImageQuality=True, **args)
                except Exception:
                    doc.ExportAsFixedFormat(**args)
        finally:
            doc.Close(False)
    return pages


def field_results(path):
    """[(story type, field code, displayed result)] for every field, for build-time checks."""
    path = Path(path).resolve()
    out = []
    with word_app() as app:
        doc = app.Documents.Open(str(path), ReadOnly=True, AddToRecentFiles=False)
        try:
            for story in doc.StoryRanges:
                rng = story
                while rng is not None:
                    for f in rng.Fields:
                        out.append((rng.StoryType, f.Code.Text.strip(), f.Result.Text.strip()))
                    rng = rng.NextStoryRange
        finally:
            doc.Close(False)
    return out
