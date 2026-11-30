"""Download CHELSA-bioclim V2.1 rasters into data/CHELSA_bioclim_2.1/.

By default every layer for 1981-2010 is downloaded. Pass variable names to
download a subset, e.g.:

    python scripts/download_chelsa_bioclim.py bio01 bio04 bio12 bio15

Future climatologies need --period, --model and --ssp. Run with --help for details.
Files that are already complete are skipped, so the script can be re-run.
"""

import argparse
import shutil
import sys
import urllib.request
from pathlib import Path

VERSION = "V.2.1"
BASE_URL = "https://os.unil.cloud.switch.ch/chelsa02/chelsa/global/bioclim"
OUT_DIR = Path(__file__).resolve().parents[1] / "data" / "CHELSA_bioclim_2.1"

BIO = [f"bio{i:02d}" for i in range(1, 20)]
OTHER = [
    "cltmax", "cltmean", "cltmin", "cltrange",
    "cmimax", "cmimean", "cmimin", "cmirange",
    "fcf", "fgd",
    "gdd0", "gdd5", "gdd10",
    "gddlgd0", "gddlgd5", "gddlgd10",
    "gdgfgd5", "gdgfgd10",
    "gsl", "gsp", "gst",
    "hursmax", "hursmean", "hursmin", "hursrange",
    "kg0", "kg1", "kg2", "kg3", "kg4", "kg5",
    "lgd",
    "ngd0", "ngd5", "ngd10",
    "npp",
    "petmax", "petmean", "petmin", "petrange",
    "rsdsmax", "rsdsmean", "rsdsmin", "rsdsrange",
    "scd",
    "sfcWindmax", "sfcWindmean", "sfcWindmin", "sfcWindrange",
    "swb", "swe",
    "vpdmax", "vpdmean", "vpdmin", "vpdrange",
]
VARIABLES = BIO + OTHER

CURRENT = "1981-2010"
PERIODS = [CURRENT, "2011-2040", "2041-2070", "2071-2100"]
MODELS = ["GFDL-ESM4", "IPSL-CM6A-LR", "MPI-ESM1-2-HR", "MRI-ESM2-0", "UKESM1-0-LL"]
SSPS = ["ssp126", "ssp370", "ssp585"]


def normalise(name):
    """Accept bio1 as well as bio01."""
    if name.startswith("bio") and name[3:].isdigit():
        return f"bio{int(name[3:]):02d}"
    return name


def targets(variables, period, models, ssps):
    for var in variables:
        if period == CURRENT:
            name = f"CHELSA_{var}_{period}_{VERSION}.tif"
            yield f"{BASE_URL}/{var}/{period}/{name}", OUT_DIR / period / name
        else:
            for model in models:
                for ssp in ssps:
                    name = f"CHELSA_{model.lower()}_{ssp}_{var}_{period}_{VERSION}.tif"
                    url = f"{BASE_URL}/{var}/{period}/{model}/{ssp}/{name}"
                    yield url, OUT_DIR / period / model / ssp / name


def download(url, dest):
    with urllib.request.urlopen(url) as resp:
        size = int(resp.headers.get("Content-Length", -1))
        if dest.exists() and dest.stat().st_size == size:
            print(f"skip {dest.name}")
            return
        dest.parent.mkdir(parents=True, exist_ok=True)
        part = dest.with_suffix(".tif.part")
        print(f"get  {dest.name} ({size / 1e6:.0f} MB)")
        with open(part, "wb") as f:
            shutil.copyfileobj(resp, f, length=1 << 20)
    if size >= 0 and part.stat().st_size != size:
        raise IOError(f"incomplete download: {dest.name}")
    part.replace(dest)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("variables", nargs="*", help="layers to fetch (default: all)")
    p.add_argument("--bio-only", action="store_true", help="only bio01-bio19")
    p.add_argument("--period", default=CURRENT, choices=PERIODS)
    p.add_argument("--model", nargs="+", default=MODELS, choices=MODELS, help="future periods only")
    p.add_argument("--ssp", nargs="+", default=SSPS, choices=SSPS, help="future periods only")
    p.add_argument("--list", action="store_true", help="print URLs and exit")
    args = p.parse_args()

    variables = [normalise(v) for v in args.variables] or (BIO if args.bio_only else VARIABLES)
    unknown = sorted(set(variables) - set(VARIABLES))
    if unknown:
        p.error(f"unknown variables: {', '.join(unknown)}. Known: {', '.join(VARIABLES)}")

    failed = []
    for url, dest in targets(variables, args.period, args.model, args.ssp):
        if args.list:
            print(url)
            continue
        try:
            download(url, dest)
        except Exception as e:
            print(f"FAIL {url}: {e}", file=sys.stderr)
            failed.append(url)
    if failed:
        sys.exit(f"{len(failed)} download(s) failed; re-run to retry")


if __name__ == "__main__":
    main()
