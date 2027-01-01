# Maintaining translated documentation

The English README and unprefixed wiki pages are the source texts. Keep the matching wiki clone alongside this checkout or supply its path explicitly. The commands below use Python 3.10 or later with only its standard library.

## Check for outdated pages

```sh
python docs/manage.py --wiki ../ForeverGMPanel.wiki
```

The report covers the README and every topic in `docs/languages.json`. A failing exit status identifies missing pages, outdated translations, generated content drift or differences in headings, tables, links, version strings, commands and alerts. The source fingerprint ignores generated navigation and line endings. Language quality still needs editorial review.

## Update a topic

1. Edit the English source. Keep page names stable so bookmarks still work.
2. Update the translated pages. A German wiki page uses the prefix `DE-`. The corresponding README is `docs/readme/README.de.md`. Keep inline commands, branch names and release numbers intact. Compare translated control names with the addon's locale files.
3. For each page you have reviewed, record the current English fingerprint. Use the English page slug or `README`. The report continues to flag any remaining translations.

```sh
python docs/manage.py --wiki ../ForeverGMPanel.wiki --write --approve de/Getting-Started --approve de/README
```

4. Run the check again without write flags. Inspect both diffs and publish the wiki and repository updates together. The script does not commit or push.

## Add a topic

Add the English slug and translated titles to each language under `titles` in `docs/languages.json`. Add one Markdown file per language in the wiki. Preserve the English link targets when translating a new page. The generator updates same-topic language links, the contents menu, the shared sidebar and the footer. Use English section anchors for new README links. Translations receive stable named anchors.

The script owns the blocks between the language markers, source fingerprints, generated anchors, `_Sidebar.md` and `_Footer.md`. Keep hand-written content outside these blocks. The changelog stays in English.
