def validate_data_consistency(api_data, db_data):
    assert api_data["device_id"] == db_data["device_id"]
    assert api_data["flow"] == db_data["flow"]
