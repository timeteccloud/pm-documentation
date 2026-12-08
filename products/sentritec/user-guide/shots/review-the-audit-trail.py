"""Screenshots for review-the-audit-trail.md. Fields: see toolkit/screenshots/capture.py."""
from _helpers import *  # noqa: F401,F403

# One key per task (the task's heading); its shots go to ui/<guide>/<task>/.
SHOTS = {
    'find-an-event': [
        # Step 2: the page, the filter boxes under the column headings marked.
        dict(file='02-filter-boxes.webp',
             route='/user-admin/audit-trail',
             steps=['true'],
             crop=(88, 90, 1732, 560),
             mark=(18, 108, 1626, 144),
             wait=3000),
    ],
    'export-the-audit-trail': [
        # Step 2: Export to Excel, top right of the page, marked.
        dict(file='02-export-to-excel.webp',
             route='/user-admin/audit-trail',
             steps=['true'],
             crop=(88, 90, 1732, 300),
             mark=(1476, 3, 1634, 45),
             wait=3000),
    ],
}
