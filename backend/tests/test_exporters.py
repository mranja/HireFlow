"""Tests for export helpers."""

from __future__ import annotations

from io import BytesIO

import pandas as pd
import pytest

from backend.utils import exporters as e


def _sample_frame() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"Department": "Engineering", "Count": 2},
            {"Department": "Sales", "Count": 1},
        ]
    )


def test_dataframe_to_csv_bytes_contains_headers():
    payload = e.dataframe_to_csv_bytes(_sample_frame())

    text = payload.decode("utf-8-sig")
    assert "Department" in text
    assert "Engineering" in text


@pytest.mark.skipif(not e.has_openpyxl(), reason="openpyxl is not installed")
def test_dataframe_to_excel_bytes_creates_workbook():
    payload = e.dataframe_to_excel_bytes(_sample_frame())
    assert payload[:2] == b"PK"

    from openpyxl import load_workbook

    workbook = load_workbook(BytesIO(payload))
    worksheet = workbook.active
    assert worksheet[1][0].value == "Department"
    assert worksheet[2][0].value == "Engineering"


@pytest.mark.skipif(not e.has_reportlab(), reason="reportlab is not installed")
def test_dataframe_to_pdf_bytes_creates_pdf_header():
    payload = e.dataframe_to_pdf_bytes(_sample_frame(), title="Department Report")
    assert payload.startswith(b"%PDF")


def test_dataframe_export_bundle_returns_available_formats():
    payloads = e.dataframe_export_bundle(_sample_frame(), basename="Department Report")
    assert "csv" in payloads
    assert payloads["csv"][0].endswith(".csv")
