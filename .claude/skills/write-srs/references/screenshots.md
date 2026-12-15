# SRS screenshots

**Job:** where an SRS's screenshots come from, and how to capture and name
them. **Read:** before capturing, and before adding or removing a shot.

## Where they come from

Screenshots come from the real application, never a mock-up. Render the actual
prototype; element-screenshot dialogs rather than cropping full pages. In Flow C
(nothing built yet) there are none: prefer a flow diagram, and never describe a
screen as though it exists.

## Capture

1. Add the shots to the module's shot list, `products/<product>/srs/shots/<module>.py`.
   The shot fields (file, route, crop, crop_el, mark, click, steps, wait,
   viewport) are at the top of the shared engine, `toolkit/screenshots/capture.py`;
   a shot list can import `CLICK_TEXT` and `CLICK` from it.
2. Build the prototype as `screenshots: prototype:` in `product.yml` says
   (`build:`, run inside `app:`).
3. Run `python products/<product>/srs/capture_srs_ui.py <module>`. The shots
   land in `ui/<module>/`.
4. Look at each image before you use it.

Recapture after a UI change, and only for the modules whose SRS is a draft. A
confirmed SRS's screenshots are frozen unless the task names it.

## Names

`NN-what-it-shows.webp`, where NN is the FR the shot belongs to.
