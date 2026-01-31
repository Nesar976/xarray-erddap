import sys
from unittest.mock import MagicMock

try:
    import xarray
except ImportError:
    # Mock xarray
    xarray = MagicMock()
    xarray.backends = MagicMock()
    class MockBackendEntrypoint:
        open_dataset_parameters = []
        description = ""
        def open_dataset(self, filename_or_obj, **kwargs):
            pass
        def guess_can_open(self, filename_or_obj):
            return False
            
    xarray.backends.BackendEntrypoint = MockBackendEntrypoint
    sys.modules["xarray"] = xarray
    sys.modules["xarray.backends"] = xarray.backends

try:
    import erddapy
except ImportError:
    # Mock erddapy
    erddapy = MagicMock()
    erddapy.core = MagicMock()
    erddapy.core.interfaces = MagicMock()
    erddapy.core.interfaces.to_xarray = MagicMock(return_value="mocked_dataset")
    sys.modules["erddapy"] = erddapy
    sys.modules["erddapy.core"] = erddapy.core
    sys.modules["erddapy.core.interfaces"] = erddapy.core.interfaces
