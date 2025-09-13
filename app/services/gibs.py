def get_gibs_map(lat: float, lon: float, date: str):

    bbox = f"{lon-1},{lat-1},{lon+1},{lat+1}"
    url = (
        "https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?"
        f"service=WMS&request=GetMap&layers=MODIS_Terra_CorrectedReflectance_TrueColor&"
        f"styles=&format=image/jpeg&transparent=true&version=1.1.1&"
        f"height=512&width=512&srs=EPSG:4326&bbox={bbox}&time={date}"
    )
    return url




