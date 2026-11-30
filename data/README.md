# data/

Put data downloaded from external sources here. Everything in this folder is ignored by git except this README and the submodules listed below, so large or third-party files stay out of the repository.

## PHYLACINE 1.2 (git submodule)

[PHYLACINE 1.2](https://github.com/MegaPast2Future/PHYLACINE_1.2) (Faurby et al. 2018, mammal phylogeny, ranges and traits) is included as a git submodule at `data/PHYLACINE_1.2`, pinned to the `v1.2.1` release. The same release is also archived on Zenodo.

Contents: `Data/Ranges` (about 11,700 GeoTIFF range maps, current and present-natural), `Data/Phylogenies` (two NEXUS files of about 96 MB and 132 MB, stored with Git LFS), `Data/Taxonomy`, `Data/Traits/Trait_data.csv`, and the metadata PDF.

Get it with:

```sh
git clone --recurse-submodules https://github.com/tsidhuprivate/geogratree.git
# or, in an existing clone:
git submodule update --init data/PHYLACINE_1.2
```

The phylogeny `.nex` files are Git LFS objects, so install [Git LFS](https://git-lfs.com) (`git lfs install`) before cloning, otherwise you get small pointer files instead. To skip them, set `GIT_LFS_SKIP_SMUDGE=1` when running the commands above.

## CHELSA-bioclim V2.1 (download script)

[CHELSA-bioclim](https://www.chelsa-climate.org/datasets/chelsa_bioclim) V2.1 (Brun et al. 2022, CC0) is a global, roughly 1 km set of bioclimatic layers as Cloud Optimized GeoTIFFs. The files are too large for git (about 100 to 400 MB each), so they are downloaded into `data/CHELSA_bioclim_2.1/` by a script instead of being committed.

By default the script fetches all 74 layers for the 1981-2010 climatology (many GB in total):

```sh
python scripts/download_chelsa_bioclim.py
```

Layers: `bio01` to `bio19`, plus `clt*`, `cmi*`, `fcf`, `fgd`, `gdd*`, `gddlgd*`, `gdgfgd*`, `gsl`, `gsp`, `gst`, `hurs*`, `kg0` to `kg5`, `lgd`, `ngd*`, `npp`, `pet*`, `rsds*`, `scd`, `sfcWind*`, `swb`, `swe` and `vpd*`. Variable definitions are on the dataset page.

Other options (put variable names first):

```sh
python scripts/download_chelsa_bioclim.py bio1 bio4 bio12 bio15   # a subset
python scripts/download_chelsa_bioclim.py --bio-only              # bio01-bio19 only
python scripts/download_chelsa_bioclim.py bio1 --period 2041-2070 --model MRI-ESM2-0 --ssp ssp370
python scripts/download_chelsa_bioclim.py --list                  # print URLs only
```

Future periods (2011-2040, 2041-2070, 2071-2100) default to all five models and three SSPs. Complete files are skipped, so re-running resumes. Files land at `data/CHELSA_bioclim_2.1/<period>/CHELSA_<var>_<period>_V.2.1.tif`, with `<model>/<ssp>/` subfolders for future periods. Source bucket: `https://os.unil.cloud.switch.ch/chelsa02/chelsa/global/bioclim/`.

Cite: Brun, P., Zimmermann, N. E., Hari, C., Pellissier, L., Karger, D. N. (2022). Global climate-related predictors at kilometer resolution for the past and future. ESSD 14(12), 5573-5603. https://doi.org/10.5194/essd-14-5573-2022. Data: https://doi.org/10.16904/envidat.332
