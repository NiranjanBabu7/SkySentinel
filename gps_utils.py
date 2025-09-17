def detect_gps_spoofing(lat, lon):
    # Dummy logic: flag if outside expected bounds
    if lat < 10 or lat > 50 or lon < 70 or lon > 90:
        return True
    return False
