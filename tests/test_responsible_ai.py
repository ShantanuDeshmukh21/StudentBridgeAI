from studentbridge.responsible_ai import AI_DISCLAIMER, find_sensitive_data_warnings, with_disclaimer


def test_find_sensitive_data_warnings_detects_ssn():
    warnings = find_sensitive_data_warnings("My SSN is 123-45-6789, please help.")
    assert any("Social Security Number" in w for w in warnings)


def test_find_sensitive_data_warnings_detects_credit_card():
    warnings = find_sensitive_data_warnings("Card number: 4111 1111 1111 1111")
    assert any("credit card number" in w for w in warnings)


def test_find_sensitive_data_warnings_clean_text_has_no_warnings():
    warnings = find_sensitive_data_warnings("Help me plan my study schedule for finals week.")
    assert warnings == []


def test_with_disclaimer_appends_disclaimer_text():
    result = with_disclaimer("Here is your plan.")
    assert result.startswith("Here is your plan.")
    assert AI_DISCLAIMER in result
