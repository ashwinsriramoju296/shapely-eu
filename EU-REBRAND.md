# GeoGuard EU (EU rebrand of `shapely/shapely`)

- **Product name:** GeoGuard EU
- **Fork:** `ashwinsriramoju296/shapely-eu`
- **Upstream:** https://github.com/shapely/shapely
- **Buyer value:** Gives EU GIS teams lightweight ring QA (area, centroid, simplify, bbox) with no extra geometry dependency.
- **Licence:** BSD-3-Clause. Notice kept: Copyright (c) 2007, Sean C. Gillies. 2019, Casper van der Wel. 2007-2022, Shapely Contributors. Upstream licence file is unchanged. This fork does not claim original authorship of the upstream code.
- **Licence class:** closed-allowed (BSD-3-Clause: closed service allowed, notice kept, no original authorship claimed)
- **What changed versus upstream:** Added EU-REBRAND.md, pure-Python ring helpers in eudeploy/polygon_tools.py (shoelace area, centroid, Douglas-Peucker simplify, bbox) and a unittest suite in eudeploy/test_polygon_tools.py, plus a Dockerfile. Upstream code and licence are unchanged.
- **EU selling note:** Sold to EU cadastre, planning and geofence teams that need reproducible parcel checks inside an EU-hosted pipeline.

## Upgrade and test
- Module: `eudeploy/` (see file list in the commit).
- Run the test locally: `python3 -m unittest discover -s eudeploy -p "test_*.py" -v`
- `Dockerfile` is committed. It was NOT built here: no Docker daemon is available in this environment.
