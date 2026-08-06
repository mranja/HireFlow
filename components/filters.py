"""Reusable, backend-ready global filters for HireFlow Analytics."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date

import streamlit as st

FilterChangeHandler = Callable[[], None] | None

_OPTIONS_STATE_KEY = "hireflow_global_filter_options"
_DEPARTMENT_STATE_KEY = "hireflow_global_department"
_POSITION_STATE_KEY = "hireflow_global_position"
_STAGE_STATE_KEY = "hireflow_global_stage"
_DATE_RANGE_STATE_KEY = "hireflow_global_date_range"
_APPLIED_STATE_KEY = "hireflow_global_filters_applied"


@dataclass(frozen=True)
class GlobalFilterOptions:
    """Options supplied by a future data source for the global filter UI."""

    departments: tuple[str, ...] = ()
    positions: tuple[str, ...] = ()
    stages: tuple[str, ...] = ()


@dataclass(frozen=True)
class GlobalFilterSelection:
    """The current globally persisted filter selections."""

    department: str | None
    position: str | None
    stage: str | None
    date_range: tuple[date, date] | None

    def has_selection(self) -> bool:
        """Return whether at least one global filter is currently selected."""
        return any((self.department, self.position, self.stage, self.date_range))


def _clean_options(values: Sequence[object] | None) -> tuple[str, ...]:
    """Normalize option values while preserving their source order."""
    if not values:
        return ()

    cleaned: list[str] = []
    for value in values:
        option = str(value).strip()
        if option and option not in cleaned:
            cleaned.append(option)
    return tuple(cleaned)


def _coerce_filter_options(
    options: GlobalFilterOptions | Mapping[str, Sequence[object]] | None,
) -> GlobalFilterOptions:
    """Convert API-ready mappings into a stable options model."""
    if options is None:
        return GlobalFilterOptions()
    if isinstance(options, GlobalFilterOptions):
        return options

    return GlobalFilterOptions(
        departments=_clean_options(options.get("departments")),
        positions=_clean_options(options.get("positions")),
        stages=_clean_options(options.get("stages")),
    )


def set_global_filter_options(
    options: GlobalFilterOptions | Mapping[str, Sequence[object]],
) -> None:
    """Store dynamic filter options supplied by a future backend integration."""
    st.session_state[_OPTIONS_STATE_KEY] = _coerce_filter_options(options)


def get_global_filter_options() -> GlobalFilterOptions:
    """Return currently available global filter options without fabricating data."""
    return _coerce_filter_options(st.session_state.get(_OPTIONS_STATE_KEY))


def get_global_filters() -> GlobalFilterSelection:
    """Read the globally persisted filter selection from session state."""
    selected_dates = st.session_state.get(_DATE_RANGE_STATE_KEY)
    date_range = (
        selected_dates
        if isinstance(selected_dates, tuple) and len(selected_dates) == 2
        else None
    )
    return GlobalFilterSelection(
        department=st.session_state.get(_DEPARTMENT_STATE_KEY),
        position=st.session_state.get(_POSITION_STATE_KEY),
        stage=st.session_state.get(_STAGE_STATE_KEY),
        date_range=date_range,
    )


def _clear_unavailable_selections(options: GlobalFilterOptions) -> None:
    """Remove selections that no longer exist in refreshed backend options."""
    option_keys = (
        (_DEPARTMENT_STATE_KEY, options.departments),
        (_POSITION_STATE_KEY, options.positions),
        (_STAGE_STATE_KEY, options.stages),
    )
    for state_key, available_values in option_keys:
        selection = st.session_state.get(state_key)
        if selection is not None and selection not in available_values:
            st.session_state.pop(state_key, None)


def clear_global_filters() -> None:
    """Clear only the filter state owned by the global filtering system."""
    for state_key in (
        _DEPARTMENT_STATE_KEY,
        _POSITION_STATE_KEY,
        _STAGE_STATE_KEY,
        _DATE_RANGE_STATE_KEY,
        _APPLIED_STATE_KEY,
    ):
        st.session_state.pop(state_key, None)


def _render_select(label: str, options: tuple[str, ...], key: str) -> None:
    """Render one optional dropdown while remaining safe for empty sources."""
    st.selectbox(
        label,
        options=(None, *options),
        format_func=lambda value: "All" if value is None else value,
        key=key,
        disabled=not options,
    )


def render_global_filters(
    options: GlobalFilterOptions | Mapping[str, Sequence[object]] | None = None,
) -> GlobalFilterSelection:
    """Render the reusable sidebar filter panel and persist its selections."""
    if options is not None:
        set_global_filter_options(options)

    available_options = get_global_filter_options()
    _clear_unavailable_selections(available_options)
    st.markdown("#### Global Filters")
    st.caption("Selections stay active while you move between views.")

    if not any(
        (
            available_options.departments,
            available_options.positions,
            available_options.stages,
        )
    ):
        st.info("No filter options available.")

    _render_select("Department", available_options.departments, _DEPARTMENT_STATE_KEY)
    _render_select("Position", available_options.positions, _POSITION_STATE_KEY)
    _render_select("Recruitment Stage", available_options.stages, _STAGE_STATE_KEY)
    st.date_input(
        "Date Range",
        value=None,
        key=_DATE_RANGE_STATE_KEY,
        help="A future backend will use this date range to scope analytics.",
    )

    clear_column, apply_column = st.columns(2)
    with clear_column:
        if st.button("Clear Filters", use_container_width=True):
            clear_global_filters()
            st.rerun()
    with apply_column:
        if st.button("Apply Filters", type="primary", use_container_width=True):
            st.session_state[_APPLIED_STATE_KEY] = True
            st.caption("Filter application will be enabled with the backend.")

    return get_global_filters()


def render_filter_context() -> GlobalFilterSelection:
    """Show page-level filter status for the active workspace filters."""
    selected_filters = get_global_filters()
    if selected_filters.has_selection():
        st.info(
            "Showing data for the selected workspace filters."
        )
    return selected_filters


def apply_global_filters(dataframe: "pd.DataFrame") -> "pd.DataFrame":
    """Return a copy of a dataframe scoped to the active global filters."""
    import pandas as pd

    if dataframe is None or dataframe.empty:
        return dataframe.copy() if isinstance(dataframe, pd.DataFrame) else pd.DataFrame()

    filtered = dataframe.copy()
    selection = get_global_filters()
    column_filters = (
        ("Department", selection.department),
        ("Position", selection.position),
        ("Current Stage", selection.stage),
    )
    for column, value in column_filters:
        if value and column in filtered.columns:
            filtered = filtered.loc[filtered[column].astype(str) == value]

    if selection.date_range:
        date_column = "Applied Date" if "Applied Date" in filtered.columns else "Date"
        if date_column in filtered.columns:
            dates = pd.to_datetime(filtered[date_column], errors="coerce")
            start, end = selection.date_range
            filtered = filtered.loc[dates.between(pd.Timestamp(start), pd.Timestamp(end))]
    return filtered.copy()


from backend.utils.constants import DEPARTMENTS, POSITIONS, STAGES, STATUSES

DEPARTMENT_OPTIONS: tuple[str, ...] = tuple(DEPARTMENTS)
STAGE_OPTIONS: tuple[str, ...] = tuple(STAGES)
POSITION_OPTIONS: tuple[str, ...] = tuple(POSITIONS)
EXPERIENCE_OPTIONS: tuple[str, ...] = ("0-2 yrs", "3-5 yrs", "6-10 yrs", "10+ yrs")
STATUS_OPTIONS: tuple[str, ...] = tuple(STATUSES)


def search_box(
    key: str = "candidate_search",
    on_change: FilterChangeHandler = None,
) -> str:
    """Render the candidate search input."""
    return st.text_input(
        "Search",
        placeholder="Search name, email, phone, or position",
        key=key,
        on_change=on_change,
    )


def _legacy_multiselect(
    label: str,
    options: Sequence[str],
    key: str,
    on_change: FilterChangeHandler,
) -> list[str]:
    """Retain existing page control APIs with safe options fallback."""
    opts = list(options) if options else []
    return st.multiselect(
        label,
        options=opts,
        placeholder=f"All {label.lower()}",
        key=key,
        on_change=on_change,
        disabled=not opts,
    )


def department_filter(
    key: str = "candidate_department_filter",
    on_change: FilterChangeHandler = None,
) -> list[str]:
    """Render a department filter control using dynamic or default options."""
    options = get_global_filter_options().departments or DEPARTMENT_OPTIONS
    return _legacy_multiselect(
        "Department",
        options,
        key,
        on_change,
    )


def stage_filter(
    key: str = "candidate_stage_filter",
    on_change: FilterChangeHandler = None,
) -> list[str]:
    """Render a stage filter control using dynamic or default options."""
    options = get_global_filter_options().stages or STAGE_OPTIONS
    return _legacy_multiselect(
        "Stage",
        options,
        key,
        on_change,
    )


def position_filter(
    key: str = "candidate_position_filter",
    on_change: FilterChangeHandler = None,
) -> list[str]:
    """Render a position filter control using dynamic or default options."""
    options = get_global_filter_options().positions or POSITION_OPTIONS
    return _legacy_multiselect(
        "Position",
        options,
        key,
        on_change,
    )


def experience_filter(
    key: str = "candidate_experience_filter",
    on_change: FilterChangeHandler = None,
) -> list[str]:
    """Render an experience band filter control."""
    return _legacy_multiselect("Experience", EXPERIENCE_OPTIONS, key, on_change)


def status_filter(
    key: str = "candidate_status_filter",
    on_change: FilterChangeHandler = None,
) -> list[str]:
    """Render a candidate status filter control."""
    return _legacy_multiselect("Status", STATUS_OPTIONS, key, on_change)
