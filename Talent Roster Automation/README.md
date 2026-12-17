# CentreStage Agency "Our Talent" roster: fortnightly update kit

This folder holds what the fortnightly scheduled task needs to rebuild the Our Talent page on the CentreStage Agency website.

- `roster_snapshot.json`: the talent on the page at the last run (key, name, first, last, type youth/pro, height, Drive folder id, resume file id).
- `struct.json`: structured resume per talent key. `c` = credits [section, production, role, company, year], `t` = training, `s` = skills, `r` = public showreel URL, `v` = vocal range (never published).
- `headshots.zip`: cropped 640x800 headshots (`headshots/<key>.jpg`). Unzip before building and re-zip after adding or removing any.
- `overrides.json`: `excluded` lists talent David has removed from the roster (17 Dec 2026). Never add them back, even if the register still shows them as active. Also holds display-name, stage-name, under-18, scrub and Casting Networks name-alias rules.
- `cnmap.json`: talent key to Casting Networks image id at the last run.
- `build_roster.py <this folder> <site folder>`: writes `talent-data.js` and `assets/talent-roster/` and removes headshots of talent who have left.
- `crop_headshot.py <in> <out> [--fill]`: makes the standard 4:5 face-centred crop.

## Publishing rules
- Show active represented talent only. Consent is confirmed for all of them.
- Youth talent, and any professional talent under 18, are shown as first name plus surname initial.
- Show height only. Never show gender, age, DOB, location, school, measurements, vocal range, contact details or parent details.
- School names in credits become "School production".
- Do not show any counts or totals on the page.
- There is no gender filter.
- Headshots must be headshots: no group shots, documents or forms.
- Showreels must be public links only.

## Sources
- Master register: Google Drive "Talent Agency - Master Spreadsheet.xlsx" (id 1Mwcvw9Y_zT1_Oy4FshN9K-7w24DpjWNY), tab "AGENCY TALENT  - MASTER", headers on row 7. Read it only; never edit it.
- Casting Networks talent roster in David's Chrome: https://app.castingnetworks.com/reps/roster?pageNumber=1&pageSize=100 (and page 2). Card images are on bmedia.castingnetworks.com. For a 4:5 face crop, use https://bmedia.castingnetworks.com/cn-hot/image/upload/c_fill,g_face,h_1000,w_800/q_88,f_jpg/v1/<imageId> and then run crop_headshot.py with --fill.
- Resumes: each talent's Drive folder (resume file id in the register).
- Agency website artifact: slug c019c709-de79-4124-b45a-e52874a57c5e (site files under project/). Local site folder: CentreStageAgencyWebsite (git repo dgreenwood89/CentreStageAgencyWebsite).
