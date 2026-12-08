---
name: nbrx_usage
description: "When prescription trend by territory is needed: run iof-pharma_comm-nbrx_trend on the extract"
---

Run `iof-pharma_comm-nbrx_trend <path to the extract>` with the shell (`exec`)
tool. It prints JSON. Quote that JSON in your deliverable, and report `declining`
and each territory's NBRx change exactly as returned. Never compute a trend
yourself; if the command fails, report the failure.