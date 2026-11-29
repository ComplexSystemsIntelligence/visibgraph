"""Loaders of the real data sets shipped with the package (see ``data/README.md``)."""

from __future__ import annotations

from importlib import resources

import pandas as pd

__all__ = ["load_nile", "load_lynx", "load_sunspots", "load_tep", "TEP_FAULTS"]

#: Tennessee Eastman test sets shipped with the package and the faults they contain
TEP_FAULTS = {
    0: "normal operation",
    1: "A/C feed ratio, B composition constant (step)",
    4: "reactor cooling water inlet temperature (step)",
    5: "condenser cooling water inlet temperature (step)",
    6: "A feed loss (step)",
    11: "reactor cooling water inlet temperature (random variation)",
}


def _read(name: str, **kw) -> pd.DataFrame:
    with resources.files(__package__).joinpath("data", name).open("rb") as fh:
        return pd.read_csv(fh, compression="gzip" if name.endswith(".gz") else None, **kw)


def load_nile() -> pd.Series:
    """Annual flow of the Nile at Aswan, 1871–1970 (10^8 m^3), with a change point near 1898.

    Sources: Cobb (1978), Biometrika 65, 243–251; Durbin and Koopman (2001); R ``datasets``.
    """
    df = _read("nile.csv")
    return pd.Series(df["flow"].to_numpy(dtype=float), index=pd.Index(df["year"], name="year"), name="Nile flow")


def load_lynx() -> pd.Series:
    """Annual Canadian lynx trappings, 1821–1934 (Campbell and Walker, 1977; R ``datasets``)."""
    df = _read("lynx.csv")
    return pd.Series(df["trappings"].to_numpy(dtype=float), index=pd.Index(df["year"], name="year"), name="lynx trappings")


def load_sunspots() -> pd.Series:
    """Yearly sunspot numbers, 1700–1988 (Tong, 1996; R ``datasets``)."""
    df = _read("sunspots.csv")
    return pd.Series(df["sunspots"].to_numpy(dtype=float), index=pd.Index(df["year"], name="year"), name="sunspots")


def load_tep(fault: int = 0, split: str = "test") -> pd.DataFrame:
    """Tennessee Eastman process data (Downs and Vogel, 1993; Braatz data sets).

    Parameters
    ----------
    fault : int
        0 (normal) or one of the faults in :data:`TEP_FAULTS`.
    split : {"test", "train"}
        ``"train"`` is available for normal operation only (500 samples); a test
        set has 960 samples, the fault starting after sample 160.

    Returns
    -------
    pandas.DataFrame
        52 columns ``XMEAS1``–``XMEAS41`` and ``XMV1``–``XMV11``; the attribute
        ``df.attrs["fault_start"]`` gives the first faulty sample.
    """
    if split == "train":
        if fault != 0:
            raise ValueError("only the normal-operation training set is bundled")
        df = _read("tep_d00.csv.gz")
        df.attrs["fault_start"] = None
    else:
        if fault not in TEP_FAULTS:
            raise ValueError(f"fault must be one of {sorted(TEP_FAULTS)}")
        df = _read(f"tep_d{fault:02d}_te.csv.gz")
        df.attrs["fault_start"] = None if fault == 0 else 160
    df.index.name = "sample"
    df.attrs["fault"] = fault
    df.attrs["description"] = TEP_FAULTS[fault]
    return df
