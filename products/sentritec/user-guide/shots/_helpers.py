"""Helpers shared by Sentritec's shot lists: JavaScript steps that fill
dialogs, filter lists or drag on a grid before a screenshot is taken.

Each shots/<guide>.py does `from _helpers import *`.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'toolkit' / 'screenshots'))
import capture as engine  # noqa: E402  the shared screenshot engine

CLICK_TEXT = engine.CLICK_TEXT
CLICK = engine.CLICK

# Ticks the 2nd and 3rd row checkboxes on the Users list (the 1st is
# ticked by the shot's `click`), so the bulk-actions bar shows.
SELECT_ROWS_2_3 = ("(()=>{const b=[...document.querySelectorAll('tbody tr input[type=checkbox]')];"
                   "b[1].click();b[2].click();return null;})()")


# add-a-user: fills the Add User dialog's First Name, Last Name and Email
# with the demo person (Ali Rahman). React reads a controlled input through
# its native value setter, so the value is set that way and an input event
# is fired.
ADD_USER_FILL = (
    "(()=>{const set=(lab,val)=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
    ".find(x=>x.textContent.startsWith(lab));const i=document.getElementById(l.htmlFor);"
    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,val);"
    "i.dispatchEvent(new Event('input',{bubbles:true}));};"
    "set('First Name','Ali');set('Last Name','Rahman');set('Email','ali.rahman@example.com');return true})()")
# Opens User Groups, selects Finance, then closes the list.
ADD_USER_FINANCE = [
    CLICK('.MuiDialog-paper button[aria-label="Open"]'),
    CLICK_TEXT('Finance', 'li[role=option] p'),
    "(()=>{document.activeElement.blur();return true})()",
]
# Types `text` into the box under the User heading of the User list.
def USER_FILTER(text):
    return ("(()=>{const i=document.querySelector('thead tr:nth-child(2) th:nth-child(2) input');"
            "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,%r);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()") % text
# Ali Rahman is not in the demo data: these steps add him (Finance, Not
# invited, Manual) with the Add User dialog, then filter the list to him.
# He lives only in the Users page's memory, so his details page cannot open.
ADD_ALI_AND_FILTER = [CLICK_TEXT('Add User', 'button'), ADD_USER_FILL, *ADD_USER_FINANCE,
                      CLICK_TEXT('Create', 'button'), USER_FILTER('Ali')]

# User group guides: clicks the button with this aria-label (its tooltip)
# on the Group list row whose name is `name`.
def GROUP_ROW_BUTTON(name, label):
    return ("(()=>{const r=[...document.querySelectorAll('tbody tr')].find(x=>"
            "x.querySelector('.group-name')?.textContent.trim()===%r);"
            "if(!r)throw new Error('row not found: '+%r);"
            "r.querySelector('button[aria-label=\"%s\"]').click();return true})()") % (name, name, label)

# CSV import guides (import-users-from-a-csv-file,
# import-credentials-from-a-csv-file): hands the open import dialog a CSV
# file, as if it were dropped on it. Demo rows: one with a misspelt group
# and one for an existing user, so the Review step shows both reasons.
def CSV_DROP(csv, name):
    import json
    return ("(()=>{const i=[...document.querySelectorAll('.MuiDialog-paper input[type=file]')].pop();"
            "const dt=new DataTransfer();dt.items.add(new File([%s],%s,{type:'text/csv'}));"
            "i.files=dt.files;i.dispatchEvent(new Event('change',{bubbles:true}));return true})()"
            % (json.dumps(csv), json.dumps(name)))

CSV_USERS = ("first_name,last_name,email,external_id,groups,start_date,end_date\n"
             "Ali,Rahman,ali.rahman@example.com,EMP-2001,Finance,,\n"
             "Aina,Yusof,aina.yusof@example.com,EMP-2002,HR,01-12-2026,31-05-2027\n"
             "Ben,Teo,ben.teo@example.com,EMP-2003,Finanse,,\n"
             "Sarah,Chen,sarah.chen@example.com,,All Employees,,")
CSV_CREDS = ("external_id,email,pin_value,card_type,card_uid,face_id\n"
             ",sarah.chen@example.com,482917,mifare-desfire-felica,04A3-B2C1-7F2A,\n"
             "EMP0212,,305566,,,\n"
             ",nurul.aziz@example.com,,felica,7F2A-04A3-B2C1,\n"
             ",kelvin.goh@example.com,12,,,")
CSV_USERS_OPEN = [CLICK_TEXT('Import', 'button'), CLICK_TEXT('Import users (CSV)', 'p')]
CSV_CREDS_OPEN = [CLICK_TEXT('Import', 'button'), CLICK_TEXT('Import credentials (CSV)', 'p')]

# sign-in-to-sentritec-one: types an organisation admin's email on Get
# started (an address with "useradmin" lands in the User Admin Portal).
SIGNIN_EMAIL = (
    "(()=>{const i=document.querySelector('input[placeholder=\"johndoe@gmail.com\"]');"
    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,'useradmin@example.com');"
    "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()")

# manage-sites-buildings-and-floors: fills the open dialog's text fields,
# found by their label, e.g. SITES_FILL({'Site Name': 'Penang Office'}).
def SITES_FILL(values):
    import json
    return ("(()=>{const v=%s;for(const [lab,val] of Object.entries(v)){"
            "const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
            ".find(x=>x.textContent.replace(/[\\s*]+$/,'')===lab);"
            "if(!l)throw new Error('label not found: '+lab);"
            "const i=document.getElementById(l.htmlFor);"
            "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,val);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));}return true})()") % json.dumps(values)

# manage-schedules: fills one text field of the open dialog, found by
# the start of its label, e.g. SCHED_FILL('Schedule Name', 'Finance Hours').
def SCHED_FILL(label, value):
    return ("(()=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
            ".find(x=>x.textContent.startsWith(%r));if(!l)throw new Error('label not found: '+%r);"
            "const i=document.getElementById(l.htmlFor);"
            "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,%r);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()") % (label, label, value)

# manage-schedules: drags across the schedule grid of the open dialog, from
# hour `h1` on row `r1` to hour `h2` on row `r2` (rows counted from 0, by
# their weekday label). Three steps: press, move, release, so React has
# hooked up its window listeners between them.
def SCHED_DRAG(r1, h1, r2, h2):
    track = ("const T=(n)=>[...document.querySelectorAll('.MuiDialog-paper p')]"
             ".filter(p=>/^(Sun|Mon|Tue|Wed|Thu|Fri|Sat)$/.test(p.textContent.trim()))[n]"
             ".parentElement.parentElement.children[1];"
             "const P=(n,h)=>{const r=T(n).getBoundingClientRect();"
             "return {clientX:r.left+r.width*h/24,clientY:r.top+r.height/2,bubbles:true,button:0}};")
    return [
        "(()=>{%sT(%d).dispatchEvent(new MouseEvent('mousedown',P(%d,%r)));return true})()" % (track, r1, r1, h1),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mousemove',P(%d,%r)));return true})()" % (track, r2, h2),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mouseup',P(%d,%r)));return true})()" % (track, r2, h2),
    ]

# manage-schedules: in an exception dialog's Custom dates calendar, presses
# the n-th day cell (0 = the first cell of the month grid shown).
def SCHED_DAY(n):
    return ("(()=>{const c=[...document.querySelectorAll('.MuiDialog-paper [role=checkbox][aria-label]')]"
            ".filter(e=>/^\\d{4}-\\d{2}-\\d{2}$/.test(e.getAttribute('aria-label')))[%d];"
            "c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));"
            "window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true}));return true})()") % n

# manage-doors-and-access-levels: fills one text field of the open dialog,
# found by the start of its label, e.g. DOORS_FILL('Name', 'Finance Office').
def DOORS_FILL(label, value):
    return ("(()=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
            ".find(x=>x.textContent.startsWith(%r));if(!l)throw new Error('label not found: '+%r);"
            "const i=document.getElementById(l.htmlFor);"
            "const p=i.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;"
            "Object.getOwnPropertyDescriptor(p,'value').set.call(i,%r);"
            "i.dispatchEvent(new Event('input',{bubbles:true}));return true})()") % (label, label, value)

# manage-doors-and-access-levels: drags across the week grid of the open
# dialog, from hour `h1` on row `r1` to hour `h2` on row `r2` (rows from 0 =
# Sun). Press, move, release as three steps.
def DOORS_DRAG(r1, h1, r2, h2):
    track = ("const T=(n)=>[...document.querySelectorAll('.MuiDialog-paper p')]"
             ".filter(p=>/^(Sun|Mon|Tue|Wed|Thu|Fri|Sat)$/.test(p.textContent.trim()))[n]"
             ".parentElement.parentElement.children[1];"
             "const P=(n,h)=>{const r=T(n).getBoundingClientRect();"
             "return {clientX:r.left+r.width*h/24,clientY:r.top+r.height/2,bubbles:true,button:0}};")
    return [
        "(()=>{%sT(%d).dispatchEvent(new MouseEvent('mousedown',P(%d,%r)));return true})()" % (track, r1, r1, h1),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mousemove',P(%d,%r)));return true})()" % (track, r2, h2),
        "(()=>{%swindow.dispatchEvent(new MouseEvent('mouseup',P(%d,%r)));return true})()" % (track, r2, h2),
    ]

# manage-devices: fills Serial number and Device name in Add Device
# (Manual Entry), and opens the row menu (the three dots) of a device.
DEVICE_FILL = (
    "(()=>{const set=(lab,val)=>{const l=[...document.querySelectorAll('.MuiDialog-paper label')]"
    ".find(x=>x.textContent.startsWith(lab));const i=document.getElementById(l.htmlFor);"
    "Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(i,val);"
    "i.dispatchEvent(new Event('input',{bubbles:true}));};"
    "set('Serial number','SNTC-CR-100310');set('Device name','Level 12 Lift Lobby');return true})()")
def DEVICE_ROW_MENU(name):
    return ("(()=>{const r=[...document.querySelectorAll('tbody tr')].find(x=>x.textContent.includes(%r));"
            "if(!r)throw new Error('row not found: '+%r);"
            "r.querySelector('button[aria-label=\"Device actions\"]').click();return true})()") % (name, name)

# One key per task; its shots go in ui/<key>/. A guide covers a module,
# so one guide uses several keys.
