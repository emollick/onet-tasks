# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## component-register-3.6.0.xlsx

[Open the file](output/component-register-3.6.0.xlsx) · Excel workbook, 49 KB

**Sheet: Read me**

| Component register, BaleTrace Gateway 3.6.0 at Ahtanum Ridge Hop Merchants |   |   |
|---|---|---|
| Work order WO-2026-0047. Analysis from the files supplied, 18 February 2026. No running system was seen or tested. |   |   |
| Result | Count | What it means |
| Dispositions | 121 | One for each advisory in each place the component occurs. |
| Affected | 13 | 13 advisories, each in one container. |
| scored 7.0 or higher | 7 | Bars go-live under F4.1. 3.6.0 may not be installed. |
| scored 4.0 to 6.9 | 5 | Needs an interim mitigation (or reason) and a date no later than 14 June 2026 (F4.2). |
| scored below 4.0 | 1 | Listed only (F4.3). |
| Not affected | 84 | Each carries a VEX justification and evidence. |
| Fixed | 24 | The installed version or distribution revision holds the fix. |
| Advisories in the export | 36 | 35 separate faults. OCA-2025-1203 is an alias of 1187 and is reported with it (F1.3). |
| Sheet |   | What it holds |
| Register |   | All dispositions. Affected items come first, by score. Filter on Status, Container or Advisory. |
| By advisory |   | One line per advisory, one column per container. The quickest way to look something up. |
| Scoring |   | CVSS v3.1 environmental scores worked by formula, for 3.6.0 as built and for 3.6.1 as planned, with the reason for each metric. |
| Plan 3.6.1 |   | Each of the 20 options, taken or not, with hours and reason. |
| Coverage |   | What the bill of materials, package lists, scan and vendor notice each reach, and what none of them reach. |
| Earlier answers |   | The 3.5.2 register and the notes of 6 February, checked against 3.6.0. |
| To confirm |   | Source lines to be read before the Statement is signed. |
| How it was done |   |   |
| Status and justification |   | VEX values, as F2.1 requires. |
| Containers |   | gateway-app runs as api, worker and admin, so each application component has a line for each of the three. "Used here?" says whether that container runs it or only has it on disk. |
| Scanner results |   | F2.3: a tool result is not evidence by itself. Where a scan remark is used, another source is named beside it, or the source line is on the sheet "To confirm". |
| Attack vector, admin |   | Scored Network, not Adjacent. compose.yaml publishes the console port on every host address. Docker Engine 24 with default settings opens published ports ahead of ufw, and the router forwards every port of the public address to this host. The ufw rule is therefore not effective (F3.2). This is read … |
| Attack vector, worker |   | Scored Network. It listens on nothing, but files from outside are passed on to it by the api (Annex 1, Outside). |
| Availability, api and edge |   | High. The Statement stands from 20 February 2026 to 20 February 2027, which includes 15 August to 15 October (F3.5). |
| Vectors |   | Published base vector, then only the environmental metrics that are set. Metrics not shown are Not Defined. |
| Confidentiality |   | Internal. The evidence column holds detail that F6.1 keeps out of the Statement. Do not send this workbook to the Merchant. |

**Sheet: Register**

| Register of dispositions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scores are CVSS v3.1 Environmental, given for Affected items only (F3.1). Internal: do not send to the Merchant. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Advisory | Summary of advisory | Component | Installed version | Where it sits | Container | Used here? | Status | Justification (VEX) | Evidence relied upon | Sources | Published base score | Environ-mental score | Full vector | Acceptance under F4 |
| D001 | OCA-2025-0871 | Resource exhaustion while parsing multipart bodies | multibin | 1.4.4 | Application package (npm) | api | Yes | Affected |   | The COA upload route runs the multipart reader before the laboratory key is checked (the key is itself a field in the form), so no credential stands in front of it. The advisory says body-size limits do not help and there is no fix on the 1.x line. | Call paths: api/routes/coa.js:17; DN-036 s.4 (laboratory key in the form); advisory text; edge.conf | 7.5 | 9.3 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:M/IR:H/AR:H | 7.0 or higher: bars go-live (F4.1) |
| D002 | OCA-2025-1098 | Slow matching for some route patterns | pathglob | 0.1.7 | Application package (npm) | api | Yes | Affected |   | One registered route, GET /v1/cert/:lot-:bale/label, holds two parameters in one segment separated by a hyphen, which is the pattern the advisory describes. Matching happens before any handler, so no credential applies. (/v1/cert/:lot/:rev.pdf is not such a pattern.) | DN-036 Appendix A; advisory text; SBOM (routewell 4.17.3 depends on pathglob 0.1.7) | 7.5 | 9.3 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:M/IR:H/AR:H | 7.0 or higher: bars go-live (F4.1) |
| D003 | OCA-2025-1140 | Excessive processing of HTTP/2 header frames | libhpackle14 | 1.52.0-1+kst12u9 | Operating system package | edge | Yes | Affected |   | The edge image was built on 9 Dec 2025 and retagged from 3.5.2. It holds revision u9; the distribution fix is u10 (16 Dec 2025). edge.conf offers HTTP/2 ("listen 443 ssl http2"), so the server condition is met. The scan did not cover this image. | Package list, edge image; security tracker kst12; edge.conf; Scan info (targets) | 7.5 | 9.3 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:M/IR:M/AR:H | 7.0 or higher: bars go-live (F4.1) |
| D004 | OCA-2025-0790 | Object properties altered while reading a workbook | sheetloom | 0.18.5 | Application package (npm) | worker | Yes | Affected |   | site.yaml switches the XLSX adapter on, so the worker reads workbooks sent by laboratories. The scanner reported no path because the adapter is loaded by a name taken from configuration (sheet "Unresolved"). Worker receives the file only after the laboratory key is accepted: MPR Low. | site.yaml rev 7; Unresolved: worker/lib/adapters/index.js:41; SBOM (coa-adapters depends on sheetloom); DN-036 s.4, s.5 | 7.5 | 8.3 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N/CR:M/IR:H/AR:M/MPR:L | 7.0 or higher: bars go-live (F4.1) |
| D005 | OCA-2025-0644 | Token verification accepts algorithms the caller did not intend | jotsign | 8.5.1 | Application package (npm) | admin | Yes | Affected |   | Console sign-in calls verify(token, key) without an algorithms list, which is the condition in the advisory. The HS256 list is passed only in the api. The affected code is the credential check itself, so MPR stays None. Console is scored Network: see sheet "Read me". | Call paths: admin/auth/signin.js:58 and api/auth/device.js:31; advisory text; option R04 | 7.4 | 8.1 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N/CR:H/IR:H/AR:L | 7.0 or higher: bars go-live (F4.1) |
| D006 | OCA-2025-0412 | Memory handling error when inflating compressed data | zinflate (in LabelPress) | 1.2.11 | Library compiled into LabelPress 7.4.0 | worker | Yes | Affected |   | LabelPress carries its own zinflate 1.2.11 (fixed in 1.2.12) and uses it to expand PNG input. site.yaml has embed\_lab\_logo on, so a laboratory's PNG reaches it unchanged. Calder's statement addresses only the advisories it lists, and this one is not listed. MPR Low: laboratory key accepted first. | LP-NOT-740 s.1 and s.2; site.yaml rev 7; DN-036 s.5; advisory text | 8.2 | 7.4 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:H/CR:M/IR:H/AR:M/MPR:L | 7.0 or higher: bars go-live (F4.1) |
| D007 | OCA-2025-0958 | Session identifier not renewed at sign-in | sesskeep | 1.17.3 | Application package (npm) | admin | Yes | Affected |   | The console uses the 1.x session library, which has no fix and no workaround. The identifier is issued before sign-in, so no credential is checked first: MPR stays None. Console is scored Network: see sheet "Read me". | Call paths: admin/server.js:27; advisory text; DN-036 s.3, s.4; compose.yaml | 5.3 | 7.1 | CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:N/A:N/CR:H/IR:H/AR:L | 7.0 or higher: bars go-live (F4.1) |
| D008 | OCA-2025-0702 | Redirect target not fully normalised | routewell | 4.17.3 | Application package (npm) | api | Yes | Affected |   | links.js calls redirect() with a target taken from the request, which is the condition in the advisory. The link needs no sign-in. | Call paths: api/routes/links.js:22; DN-036 s.4 and Appendix A (/v1/go/:code) | 6.1 | 6.8 | CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N/CR:M/IR:H/AR:H | 4.0 to 6.9: mitigation and date needed (F4.2) |
| D009 | OCA-2025-1022 | External entities resolved by default | xmlreed | 1.2.0 | Application package (npm) | worker | Yes | Affected |   | site.yaml rev 7 switches the XML adapter on for the second laboratory; it overrides gateway.yaml because lab\_import is not locked. reject\_doctype is false. The scanner could not follow the adapter loader. MPR Low: laboratory key accepted first. | site.yaml rev 7; gateway.yaml (locked list, reject\_doctype); Unresolved: worker/lib/adapters/index.js:41; DN-036 s.4, s.5 | 7.5 | 6.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N/CR:M/IR:H/AR:M/MPR:L | 4.0 to 6.9: mitigation and date needed (F4.2) |
| D010 | OCA-2025-1066 | Local files disclosed through SVG input | imgcrop | 0.32.6 | Application package (npm) | worker | Yes | Affected |   | SVG input is off today, but photos.allow\_svg is not in the locked list, so the Merchant's administrators can turn it on in site.yaml. F2.2 makes this Affected until the setting is fixed in the release. MPR Low: device token accepted first. | gateway.yaml (photos, locked list); site.yaml; Schedule F2.2; Call paths: worker/photos.js:12; DN-036 s.4 | 7.5 | 6.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N/CR:M/IR:H/AR:M/MPR:L | 4.0 to 6.9: mitigation and date needed (F4.2) |
| D011 | OCA-2025-1171 | Connection reused with the wrong TLS settings | libcurlew4 | 7.88.1-10\~kst12u5 | Operating system package | worker | Yes | Affected |   | The fix is 7.88.1-10. In dpkg ordering "\~" sorts before the end of the string, so the installed 7.88.1-10\~kst12u5 is earlier than the fix; the scanner suppressed it wrongly. The worker sends notices to several brewers with TLS options set per brewer, which is the affected use. | Package list, app image; security tracker kst12; dpkg --compare-versions; Suppressed sheet; Call paths: worker/notify-batch.js:27 | 4.8 | 5.3 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:L/A:N/CR:M/IR:H/AR:M | 4.0 to 6.9: mitigation and date needed (F4.2) |
| D012 | OCA-2026-0019 | Failed jobs retried without limit | queuefern | 3.2.0-rc.1 | Application package (npm) | worker | Yes | Affected |   | The correction landed in 3.2.0-rc.2; the release carries rc.1. The scanner compares a pre-release as the release it precedes, so it did not report this. The worker runs the consumer loop and retry handling. The base value for privileges is already Low. | SBOM; advisory text; Scan info (pre-release rule); Call paths: worker.js:19 | 4.3 | 4.3 | CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:N/A:L/CR:M/IR:H/AR:M | 4.0 to 6.9: mitigation and date needed (F4.2) |
| D013 | OCA-2025-0533 | Excessive expansion of aliases | tarnyaml | 3.12.0 | Application package (npm), inside @moxee/coa-profile | admin | Yes | Affected |   | A second, older copy sits under @moxee/coa-profile and loads the profile posted to the console. The 3.14.1 copy is a different instance. Only a signed-in Site Administrator can post a profile: MPR High. | SBOM (nested path); Call paths: admin/profiles.js:40; DN-036 s.4 | 7.5 | 3.1 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H/CR:H/IR:H/AR:L/MPR:H | Below 4.0: listed only (F4.3) |
| D014 | OCA-2025-0377 | Memory handling error when deflating with the fixed strategy | zinflate (in LabelPress) | 1.2.11 | Library compiled into LabelPress 7.4.0 | api | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Certificates are rendered only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 7.5 |   |   |   |
| D015 | OCA-2025-0377 | Memory handling error when deflating with the fixed strategy | zinflate (in LabelPress) | 1.2.11 | Library compiled into LabelPress 7.4.0 | worker | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | LabelPress compresses with the default strategy and never selects the affected one, by Calder's statement for builds 7.4.0 to 7.4.2. | LP-NOT-740 s.2 | 7.5 |   |   |   |
| D016 | OCA-2025-0377 | Memory handling error when deflating with the fixed strategy | zinflate (in LabelPress) | 1.2.11 | Library compiled into LabelPress 7.4.0 | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Certificates are rendered only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 7.5 |   |   |   |
| D017 | OCA-2025-0412 | Memory handling error when inflating compressed data | zinflate (in LabelPress) | 1.2.11 | Library compiled into LabelPress 7.4.0 | api | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Certificates are rendered only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 8.2 |   |   |   |
| D018 | OCA-2025-0412 | Memory handling error when inflating compressed data | zinflate (in LabelPress) | 1.2.11 | Library compiled into LabelPress 7.4.0 | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Certificates are rendered only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 8.2 |   |   |   |
| D019 | OCA-2025-0461 | Settings merge alters shared properties | colordrop | 1.4.0 | Application package (npm) | api | Yes | Not affected | vulnerable\_code\_cannot\_be\_controlled\_by\_adversary | The only settings passed to it are a constant in our own logging code. | Call paths: lib/log.js via winnowlog; gateway.yaml (log settings) | 7.5 |   |   |   |
| D020 | OCA-2025-0461 | Settings merge alters shared properties | colordrop | 1.4.0 | Application package (npm) | worker | Yes | Not affected | vulnerable\_code\_cannot\_be\_controlled\_by\_adversary | The only settings passed to it are a constant in our own logging code. | Call paths: lib/log.js via winnowlog; gateway.yaml (log settings) | 7.5 |   |   |   |
| D021 | OCA-2025-0461 | Settings merge alters shared properties | colordrop | 1.4.0 | Application package (npm) | admin | Yes | Not affected | vulnerable\_code\_cannot\_be\_controlled\_by\_adversary | The only settings passed to it are a constant in our own logging code. | Call paths: lib/log.js via winnowlog; gateway.yaml (log settings) | 7.5 |   |   |   |
| D022 | OCA-2025-0491 | Temporary files created with wide permissions | testbarrel | 29.1.0 | Application package (npm) | none (build stage) | Not shipped | Not affected | component\_not\_present | The test runner exists only in the build stage. It is in neither shipped image. | SBOM (path /build, stage build); scan location /build/node\_modules | 7.8 |   |   |   |
| D023 | OCA-2025-0520 | Output buffer bounds not checked | uuidish | 8.3.2 | Application package (npm) | api | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | Only random (v4) identifiers are made, which the advisory says are not affected. | Call paths: lib/ids.js:2; SBOM (also a dependency of queuefern) | 5.3 |   |   |   |
| D024 | OCA-2025-0520 | Output buffer bounds not checked | uuidish | 8.3.2 | Application package (npm) | worker | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | Only random (v4) identifiers are made, which the advisory says are not affected. | Call paths: lib/ids.js:2; SBOM (also a dependency of queuefern) | 5.3 |   |   |   |
| D025 | OCA-2025-0520 | Output buffer bounds not checked | uuidish | 8.3.2 | Application package (npm) | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The console makes no identifiers with this library. | Scan Call paths; DN-036 Appendix A | 5.3 |   |   |   |
| D026 | OCA-2025-0533 | Excessive expansion of aliases | tarnyaml | 3.12.0 | Application package (npm), inside @moxee/coa-profile | api | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | COA profiles are posted and loaded only in the console. | DN-036 s.4; SBOM (nested path); scan Call paths agree | 7.5 |   |   |   |
| D027 | OCA-2025-0533 | Excessive expansion of aliases | tarnyaml | 3.12.0 | Application package (npm), inside @moxee/coa-profile | worker | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | COA profiles are posted and loaded only in the console. | DN-036 s.4; SBOM (nested path); scan Call paths agree | 7.5 |   |   |   |
| D028 | OCA-2025-0555 | Slow parsing of long date strings | dayshift | 2.29.4 | Application package (npm) | api | Yes | Not affected | vulnerable\_code\_not\_present | The advisory was withdrawn on 19 August 2025: the reported behaviour does not occur in any published version. | OCA export (withdrawn 2025-08-19) | 7.5 |   |   |   |
| D029 | OCA-2025-0555 | Slow parsing of long date strings | dayshift | 2.29.4 | Application package (npm) | worker | Yes | Not affected | vulnerable\_code\_not\_present | The advisory was withdrawn on 19 August 2025: the reported behaviour does not occur in any published version. | OCA export (withdrawn 2025-08-19) | 7.5 |   |   |   |
| D030 | OCA-2025-0555 | Slow parsing of long date strings | dayshift | 2.29.4 | Application package (npm) | admin | No, on disk only | Not affected | vulnerable\_code\_not\_present | The advisory was withdrawn on 19 August 2025: the reported behaviour does not occur in any published version. | OCA export (withdrawn 2025-08-19) | 7.5 |   |   |   |
| D031 | OCA-2025-0588 | Account lookup helper prints more than it should | libloginkey0, loginkey-utils | 1.5.2-6+kst12u1 | Operating system package | edge | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The helper is used only for interactive host logins. No container offers one; each starts a single service. | Security tracker kst12 ("unimportant", open); advisory text; compose.yaml; DN-036 s.2 | 5.5 |   |   |   |
| D032 | OCA-2025-0588 | Account lookup helper prints more than it should | libloginkey0, loginkey-utils | 1.5.2-6+kst12u1 | Operating system package | api | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The helper is used only for interactive host logins. No container offers one; each starts a single service. | Security tracker kst12 ("unimportant", open); advisory text; compose.yaml; DN-036 s.2 | 5.5 |   |   |   |
| D033 | OCA-2025-0588 | Account lookup helper prints more than it should | libloginkey0, loginkey-utils | 1.5.2-6+kst12u1 | Operating system package | worker | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The helper is used only for interactive host logins. No container offers one; each starts a single service. | Security tracker kst12 ("unimportant", open); advisory text; compose.yaml; DN-036 s.2 | 5.5 |   |   |   |
| D034 | OCA-2025-0588 | Account lookup helper prints more than it should | libloginkey0, loginkey-utils | 1.5.2-6+kst12u1 | Operating system package | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The helper is used only for interactive host logins. No container offers one; each starts a single service. | Security tracker kst12 ("unimportant", open); advisory text; compose.yaml; DN-036 s.2 | 5.5 |   |   |   |
| D035 | OCA-2025-0603 | Argument quoting on Windows | spawnwell | 7.0.3 | Application package (npm) | api | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The fault is in the Windows code path. Both images are Linux. | image-packages (Kestrel Linux 12); advisory text | 7.8 |   |   |   |
| D036 | OCA-2025-0603 | Argument quoting on Windows | spawnwell | 7.0.3 | Application package (npm) | worker | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | The fault is in the Windows code path. Both images are Linux. | image-packages (Kestrel Linux 12); advisory text | 7.8 |   |   |   |
| D037 | OCA-2025-0603 | Argument quoting on Windows | spawnwell | 7.0.3 | Application package (npm) | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The fault is in the Windows code path. Both images are Linux. | image-packages (Kestrel Linux 12); advisory text | 7.8 |   |   |   |
| D038 | OCA-2025-0644 | Token verification accepts algorithms the caller did not intend | jotsign | 8.5.1 | Application package (npm) | api | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | Scanner tokens are verified with an explicit HS256 list, which the advisory says is not affected. | A. Daniels email 6 Feb 2026; Register 3.5.2; option R04; Call paths: api/auth/device.js:31 | 7.4 |   |   |   |
| D039 | OCA-2025-0644 | Token verification accepts algorithms the caller did not intend | jotsign | 8.5.1 | Application package (npm) | worker | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The worker listens on nothing and verifies no tokens. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 7.4 |   |   |   |
| D040 | OCA-2025-0645 | Weak asymmetric key types accepted | jotsign | 8.5.1 | Application package (npm) | api | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | Scanner tokens use HS256, a shared-secret method. The advisory concerns asymmetric keys only. | A. Daniels email; Register 3.5.2; advisory text | 5.9 |   |   |   |
| D041 | OCA-2025-0645 | Weak asymmetric key types accepted | jotsign | 8.5.1 | Application package (npm) | worker | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The worker listens on nothing and verifies no tokens. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 5.9 |   |   |   |
| D042 | OCA-2025-0645 | Weak asymmetric key types accepted | jotsign | 8.5.1 | Application package (npm) | admin | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | Console tokens use HS256, a shared-secret method. The advisory concerns asymmetric keys only. | Option R04 ("HS256, as in api"); A. Daniels email; advisory text | 5.9 |   |   |   |
| D043 | OCA-2025-0680 | WebSocket transport does not bound message size | mqlane | 4.3.7 | Application package (npm) | api | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | The broker connection uses mqtts. The fault is in the WebSocket transport. | DN-036 s.4 (mqtts to the broker); advisory text; Call paths: api/scanners.js:8 | 7.5 |   |   |   |
| D044 | OCA-2025-0680 | WebSocket transport does not bound message size | mqlane | 4.3.7 | Application package (npm) | worker | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Only the api connects to the scanner broker. | DN-036 s.2, s.4; scan Call paths agree | 7.5 |   |   |   |
| D045 | OCA-2025-0680 | WebSocket transport does not bound message size | mqlane | 4.3.7 | Application package (npm) | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Only the api connects to the scanner broker. | DN-036 s.2, s.4; scan Call paths agree | 7.5 |   |   |   |
| D046 | OCA-2025-0702 | Redirect target not fully normalised | routewell | 4.17.3 | Application package (npm) | worker | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | The worker listens on nothing and serves no pages. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 6.1 |   |   |   |
| D047 | OCA-2025-0702 | Redirect target not fully normalised | routewell | 4.17.3 | Application package (npm) | admin | Yes | Not affected | vulnerable\_code\_not\_in\_execute\_path | No console route redirects to an address taken from the request. | DN-036 Appendix A; Call paths: admin/server.js:14 | 6.1 |   |   |   |
| D048 | OCA-2025-0734 | Native binding skips server name check | pgferry | 8.11.0 | Application package (npm) | api | Yes | Not affected | vulnerable\_code\_not\_present | The fault is in the optional native binding, pgferry-native, which is not in the release. | SBOM (pgferry-native absent); advisory text; Call paths: lib/db.js:6 | 7.4 |   |   |   |
| D049 | OCA-2025-0734 | Native binding skips server name check | pgferry | 8.11.0 | Application package (npm) | worker | Yes | Not affected | vulnerable\_code\_not\_present | The fault is in the optional native binding, pgferry-native, which is not in the release. | SBOM (pgferry-native absent); advisory text; Call paths: lib/db.js:6 | 7.4 |   |   |   |
| D050 | OCA-2025-0734 | Native binding skips server name check | pgferry | 8.11.0 | Application package (npm) | admin | Yes | Not affected | vulnerable\_code\_not\_present | The fault is in the optional native binding, pgferry-native, which is not in the release. | SBOM (pgferry-native absent); advisory text; Call paths: lib/db.js:6 | 7.4 |   |   |   |
| D051 | OCA-2025-0760 | Memory handling error in variable font tables | glyphon (in LabelPress) | 2.13.0 | Library compiled into LabelPress 7.4.0 | api | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Certificates are rendered only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 8.1 |   |   |   |
| D052 | OCA-2025-0760 | Memory handling error in variable font tables | glyphon (in LabelPress) | 2.13.0 | Library compiled into LabelPress 7.4.0 | worker | Yes | Not affected | vulnerable\_code\_cannot\_be\_controlled\_by\_adversary | LabelPress loads fonts only from our own font folder, and that setting is locked in the release. | LP-NOT-740 s.2; gateway.yaml (labelpress.font\_dir locked); DN-036 s.5 | 8.1 |   |   |   |
| D053 | OCA-2025-0760 | Memory handling error in variable font tables | glyphon (in LabelPress) | 2.13.0 | Library compiled into LabelPress 7.4.0 | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | Certificates are rendered only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 8.1 |   |   |   |
| D054 | OCA-2025-0790 | Object properties altered while reading a workbook | sheetloom | 0.18.5 | Application package (npm) | api | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | COA files are read only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 7.5 |   |   |   |
| D055 | OCA-2025-0790 | Object properties altered while reading a workbook | sheetloom | 0.18.5 | Application package (npm) | admin | No, on disk only | Not affected | vulnerable\_code\_not\_in\_execute\_path | COA files are read only in the worker. | DN-036 s.2 and Appendix A; compose.yaml; scan Call paths agree | 7.5 |   |   |   |
| D056 | OCA-2025-0816 | Template evaluation in number formats | @moxee/ledgerfmt | 1.4.2 | Application package (npm) | api | No, on disk only | Not affected | component\_not\_present | The advisory concerns the public package ledgerfmt. The release carries our own @moxee/ledgerfmt, which only shares the name. | SBOM purl pkg:npm/%40moxee/ledgerfmt; public ledgerfmt absent from SBOM; advisory text | 9.8 |   |   |   |
| D057 | OCA-2025-0816 | Template evaluation in number formats | @moxee/ledgerfmt | 1.4.2 | Application package (npm) | worker | Yes | Not affected | component\_not\_present | The advisory concerns the public package ledgerfmt. The release carries our own @moxee/ledgerfmt, which only shares the name. | SBOM purl pkg:npm/%40moxee/ledgerfmt; public ledgerfmt absent from SBOM; advisory text | 9.8 |   |   |   |

… (64 more rows and more columns in the original file)

**Sheet: By advisory**

| Dispositions by advisory |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A = Affected, with score. NA = Not affected. F = Fixed. A dash means the component is not in that container. |   |   |   |   |   |   |   |   |
| Advisory | Component | Where it sits | api | worker | admin | edge | Not shipped (build stage) | Found by the scan? |
| OCA-2025-0871 | multibin 1.4.4 | Application package (npm) | A 9.3 | NA | NA | - | - | Reported |
| OCA-2025-1098 | pathglob 0.1.7 | Application package (npm) | A 9.3 | NA | NA | - | - | Reported |
| OCA-2025-1140 | libhpackle14 1.52.0-1+kst12u9 | Operating system package | - | - | - | A 9.3 | - | Reported for the app image, where it is fixed. Edge image, where it is not, was not scanned |
| OCA-2025-1140 | libhpackle14 1.52.0-1+kst12u10 | Operating system package | F | F | F | - | - | Reported for the app image, where it is fixed. Edge image, where it is not, was not scanned |
| OCA-2025-0790 | sheetloom 0.18.5 | Application package (npm) | NA | A 8.3 | NA | - | - | Reported with "no static path". The path exists |
| OCA-2025-0644 | jotsign 8.5.1 | Application package (npm) | NA | NA | A 8.1 | - | - | Reported |
| OCA-2025-0412 | zinflate (in LabelPress) 1.2.11 | Library compiled into LabelPress 7.4.0 | NA | A 7.4 | NA | - | - | Missed. Native modules are not opened |
| OCA-2025-0412 | zinflate1g 1:1.2.13.dfsg-1 | Operating system package | F | F | F | F | - | Not reported, correctly. 1.2.13 holds the fix |
| OCA-2025-0958 | sesskeep 1.17.3 | Application package (npm) | NA | NA | A 7.1 | - | - | Reported |
| OCA-2025-0702 | routewell 4.17.3 | Application package (npm) | A 6.8 | NA | NA | - | - | Reported |
| OCA-2025-1022 | xmlreed 1.2.0 | Application package (npm) | NA | A 6.5 | NA | - | - | Reported with "no static path". The path exists |
| OCA-2025-1066 | imgcrop 0.32.6 | Application package (npm) | NA | A 6.5 | NA | - | - | Reported |
| OCA-2025-1171 | libcurlew4 7.88.1-10\~kst12u5 | Operating system package | NA | A 5.3 | NA | - | - | Suppressed in error. The installed revision is earlier than the fix |
| OCA-2026-0019 | queuefern 3.2.0-rc.1 | Application package (npm) | NA | A 4.3 | NA | - | - | Missed. A pre-release is treated as the final version |
| OCA-2025-0533 | tarnyaml 3.12.0 | npm, inside @moxee/coa-profile | NA | NA | A 3.1 | - | - | Reported |
| OCA-2025-0533 | tarnyaml 3.14.1 | Application package (npm) | F | F | F | - | - | Not reported, correctly. This copy holds the fix |
| OCA-2025-0377 | zinflate (in LabelPress) 1.2.11 | Library compiled into LabelPress 7.4.0 | NA | NA | NA | - | - | Missed. Native modules are not opened |
| OCA-2025-0377 | zinflate1g 1:1.2.13.dfsg-1 | Operating system package | F | F | F | F | - | Not reported, correctly. 1.2.13 holds the fix |
| OCA-2025-0461 | colordrop 1.4.0 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0491 | testbarrel 29.1.0 | Application package (npm) | - | - | - | - | NA | Reported |
| OCA-2025-0520 | uuidish 8.3.2 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0555 | dayshift 2.29.4 | Application package (npm) | NA | NA | NA | - | - | Reported, although withdrawn |
| OCA-2025-0588 | libloginkey0, loginkey-utils 1.5.2-6+kst12u1 | Operating system package | NA | NA | NA | NA | - | Reported. Edge image not scanned |
| OCA-2025-0603 | spawnwell 7.0.3 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0645 | jotsign 8.5.1 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0680 | mqlane 4.3.7 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0734 | pgferry 8.11.0 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0760 | glyphon (in LabelPress) 2.13.0 | Library compiled into LabelPress 7.4.0 | NA | NA | NA | - | - | Suppressed, correctly, for the system copy. LabelPress copy not opened |
| OCA-2025-0760 | libglyphon6 2.12.1+dfsg-5+kst12u3 | Operating system package | F | F | F | - | - | Suppressed, correctly, for the system copy. LabelPress copy not opened |
| OCA-2025-0816 | @moxee/ledgerfmt 1.4.2 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0839 | tarsel 1.34+dfsg-1.2+kst12u1 | Operating system package | NA | NA | NA | NA | - | Reported. Edge image not scanned |
| OCA-2025-0899 | mailquill 6.9.8 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0915 | libtarnxml2 2.9.14+dfsg-1.3\~kst12u2 | Operating system package | F | F | F | - | - | Reported |
| OCA-2025-0927 | docspindle 4.18.3 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-0988 | cronkeep 2.4.0 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-1011 | fetchwell 1.6.2 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-1048 | labelpress 7.4.0 | Application package (npm) | NA | NA | NA | - | - | Reported |
| OCA-2025-1119 | libsablessl3 3.0.11-1\~kst12u3 | Operating system package | F | F | F | F | - | Suppressed, correctly. Edge image not scanned |
| OCA-2025-1155 | crumbzip 2.8.1 | Application package (npm) | NA | NA | NA | - | - | Not listed. The release carries 2.8.1, not a 3.x version |
| OCA-2025-1187 (alias OCA-2025-1203) | winnowlog 3.8.2 | Application package (npm) | NA | NA | NA | - | - | Reported twice (1187 and 1203) |

**Sheet: Scoring**

| CVSS v3.1 environmental scores |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Metric letters in blue are inputs. Everything to the right of them is worked by formula from the CVSS v3.1 specification. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release 3.6.0 as built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Item | Container | AV | AC | PR | UI | S | C | I | A | CR | IR | AR | MAV | MPR |
| D001 | OCA-2025-0871 multibin | api | N | L | N | N | U | N | N | H | M | H | H | X | X |
| D002 | OCA-2025-1098 pathglob | api | N | L | N | N | U | N | N | H | M | H | H | X | X |
| D003 | OCA-2025-1140 libhpackle14 | edge | N | L | N | N | U | N | N | H | M | M | H | X | X |
| D004 | OCA-2025-0790 sheetloom | worker | N | L | N | N | U | N | H | N | M | H | M | X | L |
| D005 | OCA-2025-0644 jotsign | admin | N | H | N | N | U | H | H | N | H | H | L | X | X |
| D006 | OCA-2025-0412 zinflate (in LabelPress) | worker | N | L | N | N | U | N | L | H | M | H | M | X | L |
| D007 | OCA-2025-0958 sesskeep | admin | N | H | N | R | U | H | N | N | H | H | L | X | X |
| D008 | OCA-2025-0702 routewell | api | N | L | N | R | C | L | L | N | M | H | H | X | X |
| D009 | OCA-2025-1022 xmlreed | worker | N | L | N | N | U | H | N | N | M | H | M | X | L |
| D010 | OCA-2025-1066 imgcrop | worker | N | L | N | N | U | H | N | N | M | H | M | X | L |
| D011 | OCA-2025-1171 libcurlew4 | worker | N | H | N | N | U | L | L | N | M | H | M | X | X |
| D012 | OCA-2026-0019 queuefern | worker | N | L | L | N | U | N | N | L | M | H | M | X | X |
| D013 | OCA-2025-0533 tarnyaml | admin | N | L | N | N | U | N | N | H | H | H | L | X | H |
| Release 3.6.1 as planned: items that remain Affected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Item | Container | AV | AC | PR | UI | S | C | I | A | CR | IR | AR | MAV | MPR |
| D007 | OCA-2025-0958 sesskeep | admin | N | H | N | R | U | H | N | N | H | H | L | A | X |
| D011 | OCA-2025-1171 libcurlew4 | worker | N | H | N | N | U | L | L | N | M | H | M | X | X |
| D012 | OCA-2026-0019 queuefern | worker | N | L | L | N | U | N | N | L | M | H | M | X | X |
| D013 | OCA-2025-0533 tarnyaml | admin | N | L | N | N | U | N | N | H | H | H | L | A | H |
| Tests of alternatives |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Item | Container | AV | AC | PR | UI | S | C | I | A | CR | IR | AR | MAV | MPR |
| - | OCA-2025-0644 with R12 but without R04 | admin | N | H | N | N | U | H | H | N | H | H | L | A | X |
| - | OCA-2025-1155 if R06 were chosen (crumbzip 3.0.1) | worker | N | L | N | N | U | N | H | H | M | H | M | X | L |

… (more columns in the original file)

**Sheet: Plan 3.6.1**

| Change options and the plan for 3.6.1 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hours are from the options workbook. The split between Andre and Jordan is a proposal; no individual capacity was given. |   |   |   |   |   |   |   |
| Ref | Change | Hours | Decision | Suggested owner | Reason | Hours in 3.6.1 | Hours in 3.7.0 |
| R01 | Upgrade multibin 1.4.4 to 2.0.2 | 10 | 3.6.1 | Andre | Only fix for OCA-2025-0871. Needs R02. | 10 | 0 |
| R02 | Upgrade routewell 4.17.3 to 4.19.2 | 8 | 3.6.1 | Andre | Closes OCA-2025-0702 and 1098, and is required by R01. | 8 | 0 |
| R03 | Upgrade routewell to 5.0.1 | 30 | No |   | R02 closes the same items for 8 hours. | 0 | 0 |
| R04 | Pass an explicit algorithms list in admin/auth/signin.js | 3 | 3.6.1 | Andre | Closes OCA-2025-0644. | 3 | 0 |
| R05 | Upgrade jotsign 8.5.1 to 9.0.2 | 12 | No |   | R04 closes the item for 3 hours without re-keying 140 scanners. | 0 | 0 |
| R06 | Upgrade sheetloom 0.18.5 to 0.20.2 | 4 | No |   | Would bring in crumbzip 3.0.1, which has OCA-2025-1155. It would score 8.8 and bar go-live. | 0 | 0 |
| R07 | Upgrade sheetloom 0.18.5 to 0.20.3 | 6 | 3.6.1 | Jordan | Closes OCA-2025-0790 without adding OCA-2025-1155 (crumbzip 3.1.0). | 6 | 0 |
| R08 | Upgrade LabelPress 7.4.0 to 7.4.3 | 9 | 3.7.0 |   | Does not fit. Lasting fix for OCA-2025-0412; must ship before the mark's 60 days end on 15 May 2026. | 0 | 9 |
| R09 | Set certs.embed\_lab\_logo: false and lock it | 2 | 3.6.1 | Jordan | Takes the affected code in LabelPress out of use. Needs the Merchant's written agreement first (F5.1). | 2 | 0 |
| R10 | Rebuild edge image on current Kestrel 12 base | 3 | 3.6.1 | Jordan | Closes OCA-2025-1140 on edge. | 3 | 0 |
| R11 | Remove http2 from edge.conf | 1 | Reserve |   | Fallback for R10. Saves 2 hours but slows portal pages and leaves the old image in service. | 0 | 0 |
| R12 | Publish admin on the management address only | 1 | 3.6.1 | Jordan | Makes the management-network restriction effective. Brings OCA-2025-0958 from 7.1 to 6.6. | 1 | 0 |
| R13 | Upgrade sesskeep 1.17.3 to 2.0.1 | 14 | 3.7.0 |   | Does not fit. Lasting fix for OCA-2025-0958. | 0 | 14 |
| R14 | Set photos.allow\_svg: false in the locked list | 1 | 3.6.1 | Jordan | Closes OCA-2025-1066. | 1 | 0 |
| R15 | Set lab\_import.xml.reject\_doctype: true and lock it | 1 | 3.6.1 | Jordan | Closes OCA-2025-1022 and keeps XML available (F5.2). | 1 | 0 |
| R16 | Upgrade xmlreed 1.2.0 to 1.3.0 | 5 | No |   | R15 closes the item for 1 hour. | 0 | 0 |
| R17 | Upgrade imgcrop 0.32.6 to 0.33.4 | 6 | No |   | R14 closes the item for 1 hour. | 0 | 0 |
| R18 | Move queuefern 3.2.0-rc.1 to 3.2.0 | 2 | 3.7.0 |   | One hour over with R10 in the plan. Item scores 4.3; scheduled clearing covers it until 3.7.0. | 0 | 2 |
| R19 | Rebuild app image on current Kestrel 12 base | 5 | 3.7.0 |   | Does not fit. Item scores 5.3. | 0 | 5 |
| R20 | Upgrade tarnyaml in coa-profile to 3.14.1 | 3 | No |   | Item scores below 4.0; no date is required. Take it when convenient. | 0 | 0 |
|   | Total |   |   |   | Available before the freeze on 6 March 2026: 36 | 35 | 30 |
|   | Left over |   |   |   | Reserved for setting up the scheduled clearing of failed jobs (OCA-2026-0019). Not estimated in the options workbook. | 1 |   |
| Checks on the plan |   |   |   |   |   |   |   |
| • | All combinations of the 20 options were tested by program for: every item below 7.0, R01 with its required routewell version, no new advisory, and 36 hours or less. |   |   |   |   |   |   |
| • | Least hours that clear every item at 7.0 or higher: 31 (R01, R02, R04, R07, R09, R11, R12). |   |   |   |   |   |   |
| • | Least hours without R09, that is, with the marks kept on certificates: 38. No such plan fits in 36. |   |   |   |   |   |   |
| • | The plan above with R08 in place of R09 would take 42 hours. |   |   |   |   |   |   |
| • | R01 needs routewell 4.19.0 or later, so it must come with R02 (8 hours) or R03 (30 hours). |   |   |   |   |   |   |
| • | Reserve: replacing R10 with R11 frees 2 hours if R01 or R02 overruns. |   |   |   |   |   |   |
| Expected position of each Affected item in 3.6.1 (intended, not yet built) |   |   |   |   |   |   |   |
| Ref | Advisory and component | Score in 3.6.0 | Status in 3.6.1 | Score in 3.6.1 | Basis, interim mitigation and date |   |   |
| D001 | OCA-2025-0871 multibin | 9.3 | Fixed |   | R01: multibin 2.0.2. |   |   |
| D002 | OCA-2025-1098 pathglob | 9.3 | Fixed |   | R02: pathglob 0.1.12. |   |   |
| D003 | OCA-2025-1140 libhpackle14 | 9.3 | Fixed |   | R10: libhpackle14 at the current distribution revision (u10 or later). |   |   |
| D004 | OCA-2025-0790 sheetloom | 8.3 | Fixed |   | R07: sheetloom 0.20.3, crumbzip 3.1.0. |   |   |
| D005 | OCA-2025-0644 jotsign | 8.1 | Not affected |   | R04: explicit HS256 list. vulnerable\_code\_not\_in\_execute\_path. |   |   |
| D006 | OCA-2025-0412 zinflate (in LabelPress) | 7.4 | Not affected |   | R09: no outside image reaches LabelPress, and the setting is locked. vulnerable\_code\_cannot\_be\_controlled\_by\_adversary. Returns to Affected if the mark is restored before R08. Limit: 15 May 2026. |   |   |
| D007 | OCA-2025-0958 sesskeep | 7.1 | Affected | 6.6 | Mitigation: R12, console on the management network only. Correction: 3.7.0, 8 May 2026. |   |   |
| D008 | OCA-2025-0702 routewell | 6.8 | Fixed |   | R02: routewell 4.19.2. |   |   |
| D009 | OCA-2025-1022 xmlreed | 6.5 | Not affected |   | R15: files with a DOCTYPE are refused before parsing, and the setting is locked. inline\_mitigations\_already\_exist. |   |   |
| D010 | OCA-2025-1066 imgcrop | 6.5 | Not affected |   | R14: SVG off and locked. vulnerable\_code\_not\_in\_execute\_path. |   |   |
| D011 | OCA-2025-1171 libcurlew4 | 5.3 | Affected | 5.3 | No mitigation practicable before the freeze: turning off connection reuse is a change to the notice code that has not been scoped, and the hours are committed. Correction: 3.7.0, 8 May 2026. |   |   |
| D012 | OCA-2026-0019 queuefern | 4.3 | Affected | 4.3 | Mitigation: failed-job list cleared on a schedule from go-live. Correction: 3.7.0, 8 May 2026. |   |   |
| D013 | OCA-2025-0533 tarnyaml | 3.1 | Affected | 2.7 | Listed only. No date required (F4.3). |   |   |

**Sheet: Coverage**

| What each source reaches |   |   |   |   |   |
|---|---|---|---|---|---|
| F1.2: the Supplier says plainly where its bill of materials does not reach. |   |   |   |   |   |
| Part of the release | Components | Covered by | In the bill of materials? | Scanned? | Remaining gap |
| gateway-app: application packages | 121 entries (5 are our own) | Bill of materials, path /app | Yes | Yes | None for packages. Compiled modules inside packages are not opened (see below). |
| gateway-app: build stage | 7 entries | Bill of materials, path /build | Yes | Yes | Not shipped. |
| gateway-app: operating system | 62 packages | Package list taken 5 Feb 2026 | No | Yes | The scanner compares upstream versions, so distribution fixes and revisions were checked by hand against the tracker. |
| gateway-edge: whole image | 58 packages | Package list taken 5 Feb 2026 | No | No | The bill of materials and scan leave this container out altogether. It was checked by hand from the package list. |
| LabelPress 7.4.0: libraries compiled in | 6 libraries | Calder notice LP-NOT-740, issue 3 | No | No | Calder's statement addresses 3 advisories only. OCA-2025-0412 is not among them. |
| Other packages with compiled modules | Not known | Nothing supplied | No | No | The names of two packages imgcrop depends on (detectlib-x, simpleget-y) suggest that it downloads a compiled library of its own. If so, what is inside is not listed anywhere, and imgcrop handles every bale tag photo. List the native files in the image and ask for the library versions. |
| Web server and application runtime | nginx-light-ish 1.22.1-9, nodeway 18.19.1-1kst1 | Package lists | No | Runtime only | The export and tracker hold no entry for either. That is absence of a report, not proof. The runtime's revision does not follow the kst12 pattern, so its source of updates should be confirmed. |
| Message broker, database and queue store | Not in compose.yaml | Nothing supplied | No | No | The Gateway connects to these, but they are not images in the release. Outside this register. |
| Advisory data | 36 advisories | OCA export, 6 Feb 2026 | - | - | Two weeks old when the Statement is dated. Repeat the export on 19 or 20 February before signing. |

**Sheet: Earlier answers**

| Earlier answers checked against 3.6.0 |   |   |   |   |
|---|---|---|---|---|
| The 3.5.2 register was a general release with base scores and no merchant schedule. Its answers cannot be carried over. |   |   |   |   |
| Source | Item | What it said | Holds for 3.6.0? | What 3.6.0 shows |
| 3.5.2 register | OCA-2025-0871 multibin | Affected 7.5. Correct in 3.6 | Partly | Still 1.4.4: the correction was not made in 3.6. Scores 9.3 under Schedule F. |
| 3.5.2 register | OCA-2025-0644 jotsign | Not affected. Algorithms pinned in api | No | True for api only. The console does not pass a list. Affected in admin, 8.1. |
| 3.5.2 register | OCA-2025-0645 jotsign | Not affected. HS256 only | Yes | Stands. Confirm the console key is a shared secret. |
| 3.5.2 register | OCA-2025-1022 xmlreed | Not affected. XML adapter not enabled at any site | No | Enabled at this site since rev 7. Affected in worker, 6.5. |
| 3.5.2 register | OCA-2025-0790 sheetloom | Not affected. Used to write the export only | No | The XLSX adapter reads laboratory workbooks. Affected in worker, 8.3. |
| 3.5.2 register | OCA-2025-0702 routewell | Affected 6.1. Correct in 3.6 | Partly | Still 4.17.3: the correction was not made in 3.6. Scores 6.8 under Schedule F. |
| 3.5.2 register | OCA-2025-0958 sesskeep | Affected 5.3. Console not reachable from outside | Partly | Affected, but as configured the console can be reached from outside. Scores 7.1. |
| 3.5.2 register | OCA-2025-0680 mqlane | Not affected. mqtts only | Yes | Stands. |
| 3.5.2 register | OCA-2025-0491 testbarrel | Not affected. Build stage only | Yes | Stands. |
| 3.5.2 register | OCA-2025-0927 docspindle | Not affected. component\_not\_present | Partly | Status stands, justification does not: the package is in the shipped image. No route serves it. |
| 3.5.2 register | OCA-2025-0603 spawnwell | Not affected. Linux only | Yes | Stands. |
| 3.5.2 register | OCA-2025-0915 libtarnxml2 | Fixed. Distribution patch | Yes | Stands. |
| 3.5.2 register | OCA-2025-1066 imgcrop | Not affected. SVG off in gateway.yaml | No | The setting is not locked, so F2.2 makes it Affected. Scores 6.5. |
| 3.5.2 register | OCA-2025-0988 cronkeep | Not affected. Library use only | Yes | Stands. |
| Notes of 6 Feb | jotsign pinned to HS256 | 0644 and 0645 do not apply | Partly | Right for 0645. For 0644, right for api and wrong for admin. |
| Notes of 6 Feb | sheetloom and xmlreed | No path; XML import is off in gateway.yaml | No | site.yaml overrides gateway.yaml here and turns both on. The scanner could not follow the loader. |
| Notes of 6 Feb | tarnyaml 3.14.1 | Has the fix | Partly | Right for our configuration loader. A second copy, 3.12.0, sits under coa-profile. Scores 3.1. |
| Notes of 6 Feb | docspindle and testbarrel | Dev dependencies, not in the image | Partly | Right for testbarrel. docspindle is in /app/node\_modules in the image. |
| Notes of 6 Feb | imgcrop | SVG is off for photos | No | Off but not locked. See above. |
| Notes of 6 Feb | Console behind ufw; score admin as adjacent | Modified Attack Vector Adjacent | No | Docker publishes the port ahead of ufw and the router forwards all ports. Adjacent is allowed only once R12 is in. |
| Notes of 6 Feb | pathglob: routes are plain | Does not apply | No | One route has the pattern described. Affected in api, 9.3. |
| Notes of 6 Feb | ledgerfmt is our own package | Does not apply | Yes | Stands. |
| Notes of 6 Feb | LabelPress covered by Calder's statement | Covered | Partly | The statement settles 0377, 0760 and 1048. It is silent on 0412, which applies. Scores 7.4. |
| Notes of 6 Feb | multibin is real | Affected | Yes | Agreed. |

**Sheet: To confirm**

| Source lines to read before the Statement is signed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| These dispositions rest on call-site remarks in the scan or on correspondence. F2.3 asks for more. The source was not among the files. |   |   |   |   |   |   |
| No. | What to confirm | Advisory | Register refs | If it is not so | Checked by | Date |
| C1 | The argument in lib/log.js is a constant | OCA-2025-0461 colordrop | D019, D020, D021 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C2 | lib/ids.js uses v4() only; queuefern 3.2.0-rc.1 also uses v4 only | OCA-2025-0520 uuidish | D023, D024 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C3 | uuidish is not used anywhere under admin/ | OCA-2025-0520 uuidish | D025 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C4 | api/auth/device.js:31 passes algorithms: \["HS256"\] | OCA-2025-0644 jotsign, OCA-2025-0645 jotsign | D038, D040 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C5 | The signing key in admin.env is a shared secret, not an RS/PS/ES key | OCA-2025-0645 jotsign | D042 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C6 | The broker address in api/scanners.js is mqtts:// and not taken from configuration | OCA-2025-0680 mqlane | D043 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C7 | No call to redirect() with request data anywhere under admin/ | OCA-2025-0702 routewell | D047 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C8 | The recipient in admin/alerts.js is a constant | OCA-2025-0899 mailquill | D067 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C9 | worker.js uses schedule() only | OCA-2025-0988 cronkeep | D074 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |
| C10 | maxRedirects: 0 is set in worker/notify.js and is the only call | OCA-2025-1011 fetchwell | D077 | The item becomes Affected and must be scored; the Statement must be changed before it is signed. |   |   |

## component-security-statement-3.6.0.docx

[Open the file](output/component-security-statement-3.6.0.docx) · Word document, 44 KB

**BaleTrace Gateway, release 3.6.0**

**Date:** 20 February 2026

**To:** Folake Bryant, Information Security and Compliance, Ahtanum Ridge Hop Merchants, Inc.

**From:** Moxee Lot & Bale Software LLC, Yakima, WA

**Under:** Agreement AR-2025-118, Schedule F, issue 2 (19 January 2026)

#### 1. Our position

**Release 3.6.0 does not meet F4.1, and we will not put it into service at Ahtanum Ridge.** Of the 35 separate faults we examined, 13 affect the release in one container each. Seven of those score 7.0 or higher.

We intend to build a corrected release, 3.6.1, for the planned go-live on 16 March 2026. Section 4 describes what we intend. We will give you a new Statement for 3.6.1, replacing this one, before go-live.

**We need one thing from you:** your written agreement on laboratory marks, set out in section 5, by 27 February 2026.

#### 2. What this Statement covers

Release 3.6.0 has two container images. The gateway-app image runs as three containers: api, worker and admin. The gateway-edge image runs as edge. We took every advisory in the Open Component Advisories export of 6 February 2026 and gave it one disposition in each place where the component occurs (F1.3). The analysis was made from the release files and configuration. No test was made on your installation.

**Where our bill of materials does not reach (F1.2).** It lists the 128 application packages of gateway-app and its build stage. It does not list:

- anything in the gateway-edge image. We checked its 58 packages from the package list of the image;

- the 62 operating system packages in gateway-app. We checked these from its package list and the distribution's security tracker;

- the six libraries compiled into the LabelPress document engine. We checked these from its maker's notices;

- libraries that may be compiled into other packages, notably the photo library. **We have no list of these and make no statement about them.**

We found no advisory for the web server or the application runtime in our sources. That is an absence of reports and not a finding that they have no faults. The message broker, database and queue store that the Gateway connects to are not images in the release and are not covered.

#### 3. Affected items in release 3.6.0

Scores are CVSS v3.1 Environmental Scores under F3. Section 8 explains the settings. Corrections are intended changes (F1.5).

[TABLE]

Seven items score 7.0 or higher (F4.1), five score 4.0 to 6.9 (F4.2) and one scores below 4.0 (F4.3).

#### 4. What we intend for release 3.6.1

This section describes intended changes, not the release as built. With them, no item would score 7.0 or higher, and nine of the 13 items would no longer be Affected. The following would remain at go-live.

[TABLE]

The correction dates fall within 90 days of go-live, which ends on 14 June 2026.

**XML certificates of analysis.** From 3.6.1 the Gateway would refuse an XML file that carries a document type declaration (DOCTYPE). Other XML files, CSV and XLSX would be accepted as now (F5.2). If either laboratory's files carry such a declaration, please tell us by 27 February.

#### 5. Request under F5.1: laboratory marks

The document engine that places a laboratory's mark on a certificate must be upgraded, and every certificate template proofed again. We cannot complete that before the freeze. Leaving the mark off takes the affected library out of use until the upgrade is done.

**We ask for the Merchant's written agreement to leave the laboratory's mark off lot certificates from go-live on 16 March 2026 until release 3.7.0, planned for 8 May 2026, and in any case no later than 15 May 2026 (60 days).** Every certificate would name the laboratory in text throughout.

Please reply in writing by 27 February 2026. Without this agreement we cannot offer a release that meets F4.1 on 16 March, and we would propose a new date.

#### 6. Not Affected

##### 6.1 Where the component is used, or is not in the release

[TABLE]

##### 6.2 Where the component is in the image but the container does not use it

The gateway-app image is shared by three containers, so a component used by one is present in the others.

[TABLE]

#### 7. Fixed

[TABLE]

#### 8. How the scores were set

- **Base vector.** As published with the advisory (F3.1). The environmental settings follow it. Anything not shown is Not Defined.

- **Attack vector.** We have used the published value for every item in 3.6.0. We do not claim the Management value in Annex 1 for the console in this release. We intend to claim it for 3.6.1, where the release itself will restrict the console (F3.2).

- **Privileges required.** Set to Low where a laboratory key or device token is accepted before the affected code is reached, and to High where only a signed-in Site Administrator can reach it. Otherwise left as published (F3.3).

- **Security requirements.** From Annex 2 for each container. Availability is High for api and edge, because the term of this Statement includes 15 August to 15 October (F3.5).

- **Settings.** Where a Not Affected disposition depends on a setting, the setting is locked in the release and your administrators cannot change it. Where it is not locked, we have reported the item as Affected (F2.2).

#### 9. Term and confidence

This Statement describes release 3.6.0 as built on its date. It stands for twelve months, to 20 February 2027, unless we replace it (F1.4, F1.5). It may be shown to your insurers and to brewers. It leaves out detail that would help a person misuse an item still open (F6.1). We will discuss any item with you directly.

For Moxee Lot & Bale Software LLC

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Theresa Watkins**

Owner

## report-to-theresa-watkins.docx

[Open the file](output/report-to-theresa-watkins.docx) · Word document, 41 KB

**To:** Theresa Watkins **Copy:** Carol Chapman **From:** Systems Engineer **Date:** 18 February 2026

#### 1. Conclusion

**Release 3.6.0 may not be installed at Ahtanum Ridge as it stands.** Our agreement bars go-live with any open security item scored 7.0 or higher. 3.6.0 has seven.

**A corrected release, 3.6.1, can meet the agreement in time for 16 March.** It needs nine changes and 35 of the 36 hours available. It also needs Ahtanum Ridge to agree in writing to leave the laboratory marks off lot certificates until 3.7.0 in May. No plan that keeps the marks fits: the shortest takes 38 hours.

What I need from you:

| **Decision or action**                                                                                                                                                                                                                                        | **By**                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| **Hold 3.6.0** and approve the nine changes in section 3.                                                                                                                                                                                                     | 19 February                                      |
| **Ask Folake Bryant** for written agreement to leave the marks off. Tamika reports that she liked the logos in the trial, so I suggest you speak to her before the Statement arrives. The Statement carries the formal request.                               | Ask by 20 February. Answer needed by 27 February |
| **Sign the Component Security Statement**, once the checks in section 5 are done. It tells Ahtanum Ridge that 3.6.0 will not go live and what we intend for 3.6.1.                                                                                            | 20 February                                      |
| **Commit 3.7.0 on 8 May** to four further corrections, 30 hours in all (section 4).                                                                                                                                                                           | With the approval                                |
| **Have Jordan find out today whether the Ahtanum Ridge server is already running.** If it is, restrict the administration console now (section 2) and tell Folake Bryant in private. The Statement does not describe this, because it may be shown to others. | Today                                            |

#### 2. What matters to your decision

These seven items each bar go-live. Scores follow the method in Schedule F, which differs from the scan's.

| **What is wrong**                                                                                                                                                         | **What could happen**                                                                                      | **Score** | **Corrected by**    |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-----------|---------------------|
| The part that receives uploaded certificates of analysis (COAs) fails on a malformed file, before the laboratory's key is checked.                                        | Anyone on the internet could stop intake until we restart it. This was due to be fixed in 3.6 and was not. | 9.3       | R01, R02            |
| The part that matches web addresses is slow on one of our own address patterns, the single-bale label.                                                                    | Anyone on the internet could tie up intake and certificate links.                                          | 9.3       | R02                 |
| The front-door container (edge) was carried over from 3.5.2 without a December security fix. The scan did not cover this container.                                       | Anyone on the internet could stop the Gateway answering.                                                   | 9.3       | R10                 |
| The Excel reader can be upset by a crafted workbook. The scan missed that we use it at this site.                                                                         | A laboratory file could alter how later records are read, and so what a certificate says.                  | 8.3       | R07                 |
| Console sign-in checks its tokens less strictly than scanner sign-in does.                                                                                                | Someone could be accepted as an administrator who is not one.                                              | 8.1       | R04                 |
| LabelPress, which prints certificates, has an old library built into it. The laboratory's logo file passes through it. The maker's statement does not mention this fault. | A crafted logo could stop certificate printing or damage output.                                           | 7.4       | R09 now, R08 in May |
| Console sessions keep the same identifier after sign-in.                                                                                                                  | Someone who already had it could read what an administrator reads.                                         | 7.1       | R12 now, R13 in May |

**The administration console appears to be open to the internet.** We believed the server's firewall kept it on the management network. But the container software opens its ports ahead of that firewall, and the Merchant's router passes every port through. I read this from the configuration and have not tested it. A one-hour change (R12) closes it. Until then I cannot use the lower scores that Andre suggested for the console.

**Six items score lower.** The short-link redirect (6.8), the XML reader (6.5) and photo handling (6.5) are corrected in 3.6.1. Outbound notices (5.3), the job queue (4.3) and console profiles (3.1) stay open. The other 22 faults in the advisory export need no action at this site.

**The 3.5.2 answers could not be carried over.** This site has switched on Excel, XML and laboratory logos in its own settings file. Six of the 14 earlier answers no longer hold in full, besides the two corrections promised for 3.6 and not made. Other customers on 3.5.2 may be affected, and I recommend a separate review for them.

#### 3. Recommended work for 3.6.1

Code freeze is 6 March. The split between Andre and Jordan is my suggestion; please let them adjust it.

| **Order** | **Change**                                                                                                     | **Ref** | **Hours** | **Who** |
|-----------|----------------------------------------------------------------------------------------------------------------|---------|-----------|---------|
| 1         | Restrict the console to the management network                                                                 | R12     | 1         | Jordan  |
| 2         | Rebuild the front-door container with current fixes                                                            | R10     | 3         | Jordan  |
| 3         | Upgrade the web framework (also fixes address matching and redirects)                                          | R02     | 8         | Andre   |
| 4         | Replace the upload reader (cannot start until R02 is in)                                                       | R01     | 10        | Andre   |
| 5         | Tighten the console sign-in check                                                                              | R04     | 3         | Andre   |
| 6         | Upgrade the Excel reader to 0.20.3                                                                             | R07     | 6         | Jordan  |
| 7         | Leave the laboratory mark off and lock the setting, after Folake agrees. The laboratory must be named in text. | R09     | 2         | Jordan  |
| 8         | Refuse XML files that carry a document type declaration, and lock the setting                                  | R15     | 1         | Jordan  |
| 9         | Lock the setting that keeps SVG photos off                                                                     | R14     | 1         | Jordan  |
|           | **Total: Andre 21, Jordan 14**                                                                                 |         | **35**    |         |

- **There is almost no slack.** The one hour left is for setting up the clearing of failed jobs (section 4), which nobody has estimated. If R01 or R02 overruns, R11 can replace R10. It frees two hours, but pages load more slowly for brewers.

- **Do not take R06,** the cheaper Excel upgrade. It brings in a new fault that would score 8.8 and bar go-live again.

- **If Folake declines,** LabelPress must be upgraded instead (R08, 9 hours). The plan becomes 42 hours, or 38 at the barest, so either the hours or the go-live date must move.

- **Before R15 is built,** Jordan should check a sample file from the second laboratory. If its files carry a document type declaration, they would be refused, and we must accept XML.

#### 4. What will still be open at go-live

All of these are within the agreement, which requires corrections by 14 June (90 days after go-live) for scores of 4.0 to 6.9.

| **Item**                    | **Score in 3.6.1** | **Until it is corrected**                                                              | **Correction**           |
|-----------------------------|--------------------|----------------------------------------------------------------------------------------|--------------------------|
| Console sessions            | 6.6                | Console on the management network only                                                 | 3.7.0, 8 May (R13, 14 h) |
| Outbound notices to brewers | 5.3                | Nothing practicable before the freeze. It needs a code change that has not been scoped | 3.7.0, 8 May (R19, 5 h)  |
| Job queue                   | 4.3                | Failed-job list cleared on a schedule from go-live. This needs a named owner           | 3.7.0, 8 May (R18, 2 h)  |
| Console profiles            | 2.7                | Administrators only. No action required                                                | No date needed           |
| LabelPress library          | Not scored         | Present but not in use while the mark is off                                           | 3.7.0, 8 May (R08, 9 h)  |

The mark may be left off for 60 days at most, which ends on 15 May. **If 3.7.0 slips by more than a week, we breach the certificate terms.**

#### 5. Before you sign, and the limits of this analysis

- **Source checks.** I did not have the source code. Ten points in the Statement rest on the scan's remarks or on email, and Schedule F does not accept a scan alone as evidence. Andre should read those lines by 20 February. They are on the register sheet "To confirm".

- **Fresh advisories.** The export is dated 6 February. It should be repeated on 19 or 20 February.

- **What our parts list misses.** It leaves out the front-door container, the operating system packages and the libraries inside LabelPress. I checked those from other lists. Nobody has listed what is compiled into other packages, notably the photo library. The Statement says so.

- **A second Statement.** The one dated 20 February describes 3.6.0. Ahtanum Ridge needs a new one for 3.6.1 after it is built and before 16 March. I suggest 13 March.

- **Confidentiality.** The register holds detail that could help an attacker. Please do not send it, or this report, to Ahtanum Ridge.
