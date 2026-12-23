# Example release notes data

Test data for `build_release_notes.py`, in the format of
`products/sentritec/release-notes/data-format.md`. SIT 26.12.12.4 is a real build: its PRs,
branches and PICs are real, and its In short, Before and After and smoke test are
written from the PRs' commits, as the script will give them once the PR template is used.
The Risk values are made up.
LIVE 26.12.13.1 is a sample release: it did not go LIVE.

    python toolkit/release-notes/build_release_notes.py products/sentritec --data toolkit/release-notes/example-data
