"""The triangle scanner and US rotation view must share the sector universe."""
import sys, types
if 'streamlit' not in sys.modules:
    st=types.ModuleType('streamlit')
    st.cache_data=lambda *a,**k: (lambda f:f)
    sys.modules['streamlit']=st
from extension import GICS_11
from constituent_sources import SECTOR_MAP
from pattern_scanner import DEFAULTS

def test_common_sector_framework():
    assert len(GICS_11)==11 and len(set(GICS_11))==11
    assert all(v in GICS_11 for v in SECTOR_MAP.values())

def test_volume_rule():
    assert DEFAULTS['volume_multiple']==10.0
