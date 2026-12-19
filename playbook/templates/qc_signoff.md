# Human review sign-off: <title> (<language> · <platform>)

Record only what a person actually did. A result counts only with a reviewer and a date; generating a contact sheet is not an inspection. Leave a row as NOT DONE until it has been done. Use N/A only when a check doesn't apply to this format, with a reviewer, a date and the reason in the notes. Never delete a row. `pipeline/qc/qc_summary.py` reads this table and keeps the overall result INCOMPLETE while any row is outstanding (→ QC-04).

| ID | Human check | Rule | Result (PASS / FAIL / NOT DONE) | Reviewer | Date | Notes / evidence |
|---|---|---|---|---|---|---|
| H1 | Visual checklist, all 12 items, EN and TE separately | QC-01 | NOT DONE | | | |
| H2 | Frame-level inspection: contact sheet, first 3 s, corners and caption lane, phone size | QC-01 | NOT DONE | | | |
| H3 | Unregistered elements (Remotion clips, text inside images), fonts and colours | QC-05 | NOT DONE | | | |
| H4 | Story and composition | ST-01, DIR-02 | NOT DONE | | | |
| H4b | The film delivers all eight points of its approved script checklist; the loop was watched twice on the export | ST-16, FMT-06 | NOT DONE | | | |
| H5 | Facts, numbers and historical interpretation on screen and in the voice | RS-01, RS-03 | NOT DONE | | | |
| H6 | Telugu naturalness (voice, captions, on-screen text) | BR-06 | NOT DONE | | | |
| H7 | Music fit | MU-02 | NOT DONE | | | |
| H8 | Sound-effect fit | SD-02 | NOT DONE | | | |
| H9 | Listening on headphones | QC-04 | NOT DONE | | | |
| H10 | Listening on a phone speaker | QC-04 | NOT DONE | | | |
| H11 | Licences and credits correct | RS-07, ART-02 | NOT DONE | | | |
| H12 | Post copy accurate; disclosure decision right | PUB-05, PUB-07 | NOT DONE | | | |
| H13 | Every automated REVIEW item resolved (e.g. unmarked holds, low sharpness, audio dropouts) | QC-04 | NOT DONE | | | |
