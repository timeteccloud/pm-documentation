# Screenshots

**Job:** which shots a guide needs, and how to capture and name them.
**Read:** before capturing (workflow step 5), and before adding or removing a
shot.

## Which shots

Add a shot only when the reader cannot do the step from the words alone. Every
shot must be recaptured when the screen changes, so a shot that does not help
is upkeep for nothing. A task can have none.

Worth a shot:

- **The task's main dialog or form, once**, filled in with the example data,
  so the reader can compare it field by field.
- **A control the words cannot point to**, marked with the red box: an icon
  with no label, something that appears only on hover, a control in a row's
  menu.
- **A result the reader must read or check**, not just notice, such as a
  review step listing the rows that will not be imported.
- **Each page before the reader is signed in**, once: activating an account,
  every way of signing in, and resetting a password. The reader has no side
  menu yet, so the shot is how they know they are on the right page.

Not worth a shot:

- getting to the page: the side menu, tabs, page titles ("Find your way
  around" covers them once)
- a button or menu item with a text label: the step names it
- a small dialog with one or two obvious fields the step already describes
- confirmation dialogs and messages: the step says what the reader must do in them
- a second shot of the same dialog or page, or one shot per sub-step

Delete a shot's file, and its `SHOTS` entry if it has one, when the guide stops using it.

## Where they come from

Screenshots come from the running product, never a mock-up: the test
environment named under `screenshots: live:` in `product.yml`, or the
prototype's build while the product has none.

A shot from the live app blurs, on the page and before the capture, every
value that identifies a real person or opens anything: email addresses, phone
numbers, IP and MAC addresses, device serial numbers, card numbers, PINs, QR
codes, keys and tokens, and the name of anyone who is not made-up demo data.
Leave labels, buttons and made-up demo values sharp. In the guide's text, a
serial number or other such value is a made-up one in the same format.

A live shot is captured in the browser, signed in to that environment, and
saved under the name below; the shot list is for the prototype's build only.

A shot from the mobile app shows the whole phone screen, with the status bar painted
over in the colour just below it, and is saved 600 pixels wide. A page shows every
shot at half its width, so a phone shot appears 300 pixels wide, the size of a phone
screen.

Build the prototype once, and again after a UI change. `product.yml` says
how, under `screenshots: prototype:`:

| Key | What it is | Sentritec's |
| --- | --- | --- |
| `app` | The folder in the prototype repo that holds the app | `frontend` |
| `build` | The command that builds it, run inside `app` | `npx vite build` |
| `output` | The folder the build writes, inside `app` | `dist` |

Then capture:

```
python products/<product>/user-guide/capture_guide_ui.py <guide> [<task>]   (copied from assets/)
```

If the build is missing, the capture stops and prints the command to run. A
prototype whose `node_modules` is a Windows install is built from Windows, not
WSL. Look at each image before you reference it.

## The shot list

One shot list per guide: `products/<product>/user-guide/shots/<guide>.py`, with
one key per task (the task's heading, such as `add-a-user`). A Getting started
guide has no tasks: its list has one key, named after the guide.

- The shot fields (`route`, `crop`, `mark`, `steps` …) are listed at the top of
  the shared engine, `toolkit/screenshots/capture.py`.
- A shot list can import `CLICK_TEXT` and `CLICK` from the engine
  (`from capture import CLICK_TEXT, CLICK`). A product's own extra helpers go in
  `shots/_helpers.py`.
- Use `mark` to draw the red box around the control the step names. Its four
  numbers (left, top, right, bottom) count from the top-left of the **crop**,
  not of the page: take the control's position on the page and subtract the
  crop's left and top. Look at the shot to check the box landed on the control.

## Files and names

Files go in `user-guide/ui/<guide>/<task>/` (a Getting started guide:
`ui/<guide>/`), named `NN-what-it-shows.webp`. NN puts the task's shots in
order: the step a shot was first taken for. A name stays the same when the steps
change later.

```markdown
![The Add User dialog filled in for Ali Rahman](ui/manage-users-and-user-groups/add-a-user/02-add-user-dialog.webp)
```

The alt text says what the shot shows, for screen readers.
