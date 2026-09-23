# SRS template

`gen_srs_template.py` generates a module SRS: numbered sections, then one page per
functional requirement with its flow diagram, screens, data model and business rules.

```bash
cp gen_srs_template.py ../gen_users_srs.py
cd ..
python3 gen_users_srs.py users-srs.html            # screenshots read from ui/
python3 gen_users_srs.py users-srs.html --inline   # one self-contained file to send
```

No dependencies. Python 3.8+. Fill in the DOCUMENT CONTENT block at the top of the
copy; nothing below "PAGE" needs editing. The conventions are in a comment above
that block — read them first. Sections you leave empty are skipped.

`srs-template-preview.html` shows what the unfilled template produces.
`../org-admin-dashboard-srs.html` and its generator are the worked example.

Edit the generator, never the generated HTML — otherwise the next run overwrites
your changes.
