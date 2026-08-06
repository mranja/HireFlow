"""Tests for edge-case hardening of backend functions.

These tests validate that backend functions raise proper errors for
None, empty-string, whitespace-only, and wrong-type inputs instead
of producing silent failures or cryptic exceptions.
"""

from __future__ import annotations

import pandas as pd
import pytest

from backend.utils.candidates import (
    filter_candidates as csv_filter_candidates,
    search_candidates as csv_search_candidates,
)
from backend.utils.search import (
    filter_candidates as search_filter_candidates,
    search_candidates as search_search_candidates,
)
from backend.utils.exporters import dataframe_export_bundle
from backend.utils import analytics as a


# -----------------------------------------------------------------------
# utils/candidates.py — search / filter edge cases
# -----------------------------------------------------------------------

class TestCsvSearchCandidatesEdgeCases:
    """Edge cases for utils.candidates.search_candidates."""

    def test_none_dataframe_returns_empty(self):
        result = csv_search_candidates(None, "test")
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_empty_dataframe_returns_empty(self):
        result = csv_search_candidates(pd.DataFrame(), "test")
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_none_search_term(self):
        df = pd.DataFrame({"Name": ["Alice"], "Email": ["a@b.com"], "Position": ["Dev"]})
        result = csv_search_candidates(df, None)
        assert len(result) == 1


class TestCsvFilterCandidatesEdgeCases:
    """Edge cases for utils.candidates.filter_candidates."""

    def test_none_dataframe_returns_empty(self):
        result = csv_filter_candidates(None)
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_empty_dataframe_returns_empty(self):
        result = csv_filter_candidates(pd.DataFrame())
        assert isinstance(result, pd.DataFrame)
        assert result.empty


# -----------------------------------------------------------------------
# utils/search.py — search / filter edge cases
# -----------------------------------------------------------------------

class TestSearchModuleEdgeCases:
    """Edge cases for utils.search module functions."""

    def test_search_none_df(self):
        result = search_search_candidates(None, "test")
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_search_empty_df(self):
        result = search_search_candidates(pd.DataFrame(), "test")
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_filter_none_df(self):
        result = search_filter_candidates(None, departments=["Engineering"])
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_filter_empty_df(self):
        result = search_filter_candidates(pd.DataFrame(), departments=["Engineering"])
        assert isinstance(result, pd.DataFrame)
        assert result.empty


# -----------------------------------------------------------------------
# utils/exporters.py — edge cases
# -----------------------------------------------------------------------

class TestExporterEdgeCases:
    """Edge cases for utils.exporters."""

    def test_none_basename(self):
        df = pd.DataFrame({"A": [1]})
        bundle = dataframe_export_bundle(df, basename=None)
        assert "csv" in bundle
        filename = bundle["csv"][0]
        assert filename == "hireflow_export.csv"

    def test_empty_basename(self):
        df = pd.DataFrame({"A": [1]})
        bundle = dataframe_export_bundle(df, basename="")
        filename = bundle["csv"][0]
        assert filename == "hireflow_export.csv"

    def test_whitespace_basename(self):
        df = pd.DataFrame({"A": [1]})
        bundle = dataframe_export_bundle(df, basename="   ")
        filename = bundle["csv"][0]
        assert filename == "hireflow_export.csv"

    def test_none_dataframe(self):
        bundle = dataframe_export_bundle(None, basename="test")
        assert "csv" in bundle


# -----------------------------------------------------------------------
# utils/analytics.py — edge cases
# -----------------------------------------------------------------------

class TestAnalyticsEdgeCases:
    """Edge cases for analytics module functions."""

    def test_ensure_dataframe_with_none(self):
        result = a._ensure_dataframe(None)
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_ensure_dataframe_with_list(self):
        result = a._ensure_dataframe([{"a": 1}, {"a": 2}])
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 2

    def test_ensure_dataframe_with_non_convertible(self):
        result = a._ensure_dataframe(42)
        assert isinstance(result, pd.DataFrame)

    def test_department_breakdown_empty_frame(self):
        result = a.department_breakdown(pd.DataFrame())
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_department_breakdown_none_input(self):
        result = a.department_breakdown(None)
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_outcome_distribution_empty_frame(self):
        result = a.outcome_distribution(pd.DataFrame())
        assert isinstance(result, pd.DataFrame)

    def test_trend_over_time_empty_frame(self):
        result = a.trend_over_time(pd.DataFrame())
        assert isinstance(result, pd.DataFrame)

    def test_filter_analytics_frame_empty(self):
        result = a.filter_analytics_frame(pd.DataFrame())
        assert isinstance(result, pd.DataFrame)
        assert result.empty

    def test_filter_analytics_frame_none(self):
        result = a.filter_analytics_frame(None)
        assert isinstance(result, pd.DataFrame)
        assert result.empty
