"""Data export helpers for HireFlow Analytics."""

from __future__ import annotations

from importlib.util import find_spec
from io import BytesIO
from typing import Final

import pandas as pd

_DEFAULT_SHEET_NAME: Final[str] = "HireFlow Export"


def has_openpyxl() -> bool:
    """Return whether Excel exports can be generated."""
    return find_spec("openpyxl") is not None


def has_reportlab() -> bool:
    """Return whether PDF exports can be generated."""
    return find_spec("reportlab") is not None


def _ensure_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    if df is None:
        return pd.DataFrame()
    return df.copy()


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Export a dataframe to CSV bytes using pandas.to_csv."""
    frame = _ensure_dataframe(df)
    return frame.to_csv(index=False).encode("utf-8-sig")


def _iter_column_widths(rows: list[list[object]]) -> list[int]:
    widths: list[int] = []
    for row in rows:
        for index, value in enumerate(row):
            text = "" if value is None else str(value)
            length = min(max(len(text), 10), 40)
            if index >= len(widths):
                widths.append(length)
            else:
                widths[index] = max(widths[index], length)
    return widths


def dataframe_to_excel_bytes(
    df: pd.DataFrame,
    sheet_name: str = _DEFAULT_SHEET_NAME,
) -> bytes:
    """Export a dataframe to an .xlsx workbook using openpyxl."""
    if not has_openpyxl():
        raise RuntimeError("openpyxl is required for Excel exports.")

    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    frame = _ensure_dataframe(df)
    buffer = BytesIO()
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = sheet_name[:31] or _DEFAULT_SHEET_NAME

    rows = [list(frame.columns)] + frame.astype(object).where(pd.notna(frame), "").values.tolist()
    for row in rows:
        worksheet.append(row)

    header_fill = PatternFill("solid", fgColor="1D4ED8")
    header_font = Font(color="FFFFFF", bold=True)
    for cell in worksheet[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    for index, width in enumerate(_iter_column_widths(rows), start=1):
        worksheet.column_dimensions[get_column_letter(index)].width = width

    workbook.save(buffer)
    return buffer.getvalue()


def dataframe_to_pdf_bytes(
    df: pd.DataFrame,
    title: str = _DEFAULT_SHEET_NAME,
    subtitle: str | None = None,
) -> bytes:
    """Export a dataframe to a PDF report using reportlab."""
    if not has_reportlab():
        raise RuntimeError("reportlab is required for PDF exports.")

    from reportlab.lib import colors
    from reportlab.lib.pagesizes import landscape, letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    frame = _ensure_dataframe(df)
    buffer = BytesIO()
    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(letter),
        rightMargin=24,
        leftMargin=24,
        topMargin=24,
        bottomMargin=24,
    )
    styles = getSampleStyleSheet()
    story: list[object] = [Paragraph(title, styles["Title"])]
    if subtitle:
        story.append(Paragraph(subtitle, styles["BodyText"]))
    story.append(Spacer(1, 12))

    if frame.empty:
        table_data = [["No records available"]]
    else:
        table_data = [list(frame.columns)] + frame.astype(object).where(pd.notna(frame), "").values.tolist()

    table = Table(table_data, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1D4ED8")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 7),
                ("LEADING", (0, 0), (-1, -1), 9),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
            ]
        )
    )
    story.append(table)
    document.build(story)
    return buffer.getvalue()


def dataframe_export_bundle(
    df: pd.DataFrame,
    basename: str,
    title: str | None = None,
    subtitle: str | None = None,
) -> dict[str, tuple[str, bytes, str]]:
    """Return a mapping of export format to download metadata."""
    clean_name = (str(basename or "").strip().replace(" ", "_").lower()) or "hireflow_export"
    frame = _ensure_dataframe(df)
    payloads: dict[str, tuple[str, bytes, str]] = {
        "csv": (
            f"{clean_name}.csv",
            dataframe_to_csv_bytes(frame),
            "text/csv",
        ),
    }

    if has_openpyxl():
        payloads["xlsx"] = (
            f"{clean_name}.xlsx",
            dataframe_to_excel_bytes(frame, sheet_name=title or _DEFAULT_SHEET_NAME),
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

    if has_reportlab():
        payloads["pdf"] = (
            f"{clean_name}.pdf",
            dataframe_to_pdf_bytes(frame, title=title or _DEFAULT_SHEET_NAME, subtitle=subtitle),
            "application/pdf",
        )

    return payloads
