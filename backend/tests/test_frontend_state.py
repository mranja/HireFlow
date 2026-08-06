from components.sidebar import normalize_page_selection


def test_normalize_page_selection_keeps_known_pages():
    assert normalize_page_selection("Candidates") == "Candidates"
    assert normalize_page_selection("  Analytics  ") == "Analytics"


def test_normalize_page_selection_falls_back_to_dashboard():
    assert normalize_page_selection(None) == "Dashboard"
    assert normalize_page_selection("Unknown") == "Dashboard"
