from __future__ import annotations
from typing import Dict, Optional
import pandas as pd
from ..text_utils import norm_text, digits_only

def mode(series: pd.Series) -> Optional[str]:
    if series is None or series.empty:
        return None
    vc = series.value_counts(dropna=True)
    if vc.empty:
        return None
    return str(vc.index[0])

def build_desc_to_ncm_mode(df: pd.DataFrame) -> Dict[str,str]:
    """Map normalized product description -> most frequent NCM (8 digits)."""
    mapping={}
    if df is None or df.empty:
        return mapping
    if "xProd" not in df.columns or "NCM" not in df.columns:
        return mapping
    tmp=df.copy()
    tmp["_desc"]=tmp["xProd"].apply(norm_text)
    tmp["_ncm"]=tmp["NCM"].apply(lambda x: digits_only(x).zfill(8)[:8])
    for d, grp in tmp.groupby("_desc"):
        m=mode(grp["_ncm"])
        if m:
            mapping[d]=m
    return mapping
