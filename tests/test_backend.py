
import pytest
from xarray_erddap.xarray_erddap import _is_url, ERDDAPyBackendEntrypoint

def test_is_url_valid_https():
    url = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day"
    assert _is_url(url)

def test_is_url_valid_http():
    url = "http://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day"
    assert _is_url(url)

def test_is_url_invalid_no_erddap():
    url = "https://google.com"
    assert not _is_url(url)

def test_is_url_invalid_not_http():
    url = "ftp://coastwatch.pfeg.noaa.gov/erddap/"
    assert not _is_url(url)

def test_is_url_quoted():
    url = '"https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day"'
    assert _is_url(url)

def test_is_url_quoted_single():
    url = "'https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day'"
    assert _is_url(url)

def test_guess_can_open_implemented():
    entrypoint = ERDDAPyBackendEntrypoint()
    assert hasattr(entrypoint, "guess_can_open")
    
    url = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day"
    assert entrypoint.guess_can_open(url)
    
    bad_url = "https://google.com"
    assert not entrypoint.guess_can_open(bad_url)

def test_erddap_endpoints():
    valid_urls = [
        "https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day",
        "https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day.html",
        "https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day.nc",
        "https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1day.nc?sst[(2021-01-01):1:(2021-01-02)]",
        "http://server/erddap/files/dataset/",
    ]
    for url in valid_urls:
        assert _is_url(url), f"Failed for {url}"

def test_edge_cases():
    # URL without erddap in path but potentially confusing
    assert not _is_url("https://coastwatch.pfeg.noaa.gov/somethingelse/griddap/")

def test_opendap_translation():
    from xarray_erddap.xarray_erddap import _make_opendap
    
    url = "https://server/erddap/griddap/dataset.nc"
    opendap = _make_opendap(url)
    assert opendap == "https://server/erddap/griddap/dataset"
    
    # URL with queries should be stripped
    url_query = "https://server/erddap/griddap/dataset.nc?var"
    assert _make_opendap(url_query) == "https://server/erddap/griddap/dataset"
