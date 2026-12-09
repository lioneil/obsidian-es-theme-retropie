# Maintenance

## Testing a change

The theme is plain XML and image files, so testing means copying the working tree to a RetroPie device and reloading EmulationStation.

1. Copy the theme to the device, using the `obsidian` folder name from the README: `rsync -av --delete --exclude .git --exclude docs ./ pi@retropie.local:~/.emulationstation/themes/obsidian/`
2. On the device, select the theme under UI Settings, Theme Set. Restart EmulationStation after each change (`Start`, Quit, Restart EmulationStation) or press F5 on a keyboard to reload the theme.
3. Check the system view, then each gamelist view (basic, detailed, video, grid) with and without a custom collection.

## Checks

Run both from the repo root. CI runs the same commands.

```bash
find . -name '*.xml' -not -path './.git/*' -print0 | xargs -0 -n1 xmllint --noout
python3 .github/scripts/check-paths.py
```

The first command prints nothing when every XML file is well-formed. The second reports every file referenced from the XML that is missing on disk and exits non-zero if any are. Paths that contain an unresolved `${...}` variable are listed as skipped and do not fail the check.

## Monthly upkeep

- Merge the Dependabot pull requests for GitHub Actions.
- Check that CI is green on the default branch.
- Check the EmulationStation and ES-DE release notes and theme documentation for changes to the theme format, then test the theme on a current RetroPie image.

## Releasing

1. Update the `VERSION` file and pick the next semantic version.
2. Tag the release as `vX.Y.Z` and push the tag.
3. Build the zip: `git archive --format=zip --prefix=obsidian/ -o obsidian-vX.Y.Z.zip vX.Y.Z`
4. Create the release with the zip attached and screenshots from `assets/screenshots/` in the notes: `gh release create vX.Y.Z obsidian-vX.Y.Z.zip --title vX.Y.Z --notes-file notes.md`
