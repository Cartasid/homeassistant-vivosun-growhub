"""Regression coverage for the C08 support-capture catalog."""

from custom_components.vivosun_growhub.model_metadata import support_capture_model_metadata


def test_aerolush_catalog_exposes_probe_channels() -> None:
    result = support_capture_model_metadata("vivosun-VSACA08-account-device")
    assert result["matched"] is True
    assert result["device_type"] == "air_conditioner"
    assert result["channel_param_key"] == {"1": {"temp": "pTemp", "humi": "pHumi"}}
    assert result["data_upload_groups"][0]["data_keys"] == ["pTemp", "pHumi", "pVpd"]
