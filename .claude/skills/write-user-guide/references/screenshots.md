# Screenshots

**Job:** which shots a guide needs, and how to capture and name them.
**Read:** before capturing (workflow step 5), and before adding or removing a
shot.

## Which shots

**Every task has at least one screenshot.** Readers want to see the screen they
are looking for. Each task (each h3 in a page guide, each section in a Getting
started guide) shows:

- the main dialog or page the task works in, once, and
- the control the reader must find, marked with the red box, when it is small
  or hidden (an icon, a row menu, a control inside a menu).

Leave out, because they add upkeep without helping:

- confirmation dialogs (the step already quotes their title and button)
- a second shot of the same dialog or page in the same task
- results the step already describes, unless the result is a screen
  the reader has not seen yet

Every screenshot must be recaptured when the screen changes, so keep to what
the reader needs. Delete a shot's `SHOTS` entry and its file when the guide
stops using it.

## Where they come from

Screenshots come from the running product, never a mock-up: the test
environment named under `screenshots: live:` in `product.yml`, or the
prototype's build while the product has none.

Build the prototype once, and again after a UI change. `product.yml` says
how, under `screenshots: prototype:`:

| Key | What it is | Sentritec's |
| --- | --- | --- |
| `app` | The folder in the prototype repo that holds the app | `frontend` |
| `build` | The command that builds it, run inside `app` | `npx vite build` |
| `output` | The folder the build writes, inside `app` | `dist` |

Then capture:

```
python products/<product>/user-guide/capture_guide_ui.py <guide> [<task>]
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
`ui/<guide>/`), named `NN-what-it-shows.webp`, where NN is the step number.

```markdown
![The Add User button, top right of the Users list](ui/manage-users-and-user-groups/add-a-user/03-add-user-button.webp)
```

The alt text says what the shot shows, for screen readers; the page shows no caption.
