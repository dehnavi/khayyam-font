# Publishing guide

## Release checklist

1. Bump `VERSION` in `tools/build.py` and regenerate fonts.
2. Update badges and `?v=` query strings in READMEs and `Webfonts/khayyam.css`.
3. Append an entry to `FONTLOG.txt`.
4. Keep `README.md`, `README.en.md` and `README.ar.md` behaviour-aligned.
5. Run `tools/check.py`.
6. Tag: `git tag -a v0.311 -m "Khayyam v0.311"` and push tags.
7. Attach a zip of `fonts/ttf` + `Webfonts` on the GitHub Release.

## Remote

```bash
cd ~/Projects/khayyam
git remote add origin git@github.com:USER/khayyam-font.git
git push -u origin main
git push --tags
```

## Naming

Family: `Khayyam` / `خیام`. Do not ship derivatives under `Vazirmatn` or `Dastkhat` names.
