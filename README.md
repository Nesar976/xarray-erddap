ERDDAPy engine for xarray.

Work with any netcdf-like response from the ERDDAP server:

1. OPeNDAP
    ```python
    import xarray as xr

    url = "https://gliders.ioos.us/erddap/tabledap/amelia-20200825T1929"
    ds = xr.open_dataset(url, engine="erddapy")
    ```

1. NetCDF file (also works with the `ncCF` and `ncCFMA` responses).
    ```python
    url = "https://gliders.ioos.us/erddap/tabledap/amelia-20200825T1929.nc"
    ds = xr.open_dataset(url, engine="erddapy")
    ```

1. Sliced URLs obatined from the ERDDAP web interface.

    ```python
    url = "https://gliders.ioos.us/erddap/tabledap/amelia-20200825T1929.nc?trajectory%2Cwmo_id%2Cprofile_id%2Ctime%2Clatitude%2Clongitude%2Cdepth%2Cconductivity&time%3E=2020-09-18T00%3A00%3A00Z&time%3C=2020-09-25T14%3A32%3A48Z"
    ds = xr.open_dataset(url, engine="erddapy")
    ```


Should work with both griddap and tabledap responses.
