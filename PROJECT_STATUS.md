# Project status · 0.1.0-rc1

Read this file and [CHANGELOG.md](CHANGELOG.md) before extending the analysis.

The research baseline is the versioned NeiwaiZhixi reproduction project, cross-checked against the second HENGIN atlas audit. The compact annual workflow lives in build_panel.py and hengin.py. Historical scripts, original reports, simulations, input archives and predictions remain outside this release.

Verified locally on Python 3.12.16 with the pinned packages. Both core panels, weighted sodium estimates, extended interaction tables and full baseline and XGBoost prediction tables matched their historical counterparts. The independent annual implementation reproduced the principal MAEs.

Published on [GitHub](https://github.com/li-zetao/HENGIN-Public-Health-Research) at commit 9c91234. The public repository contains code, documentation and synthetic tests. Data redistribution rights and a code license remain under review. Further work includes independent code review, a fully automated raw-source importer and validation against a later data vintage. No hosted research service is available.
