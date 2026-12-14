# Contributing to Khayyam

Thank you for helping. Khayyam is licensed under the [SIL OFL 1.1](OFL.txt); by contributing you agree your work is released under the same license.

## Ways to help

- **Report a bug**: wrong shape, bad kerning, broken mark positioning, missing glyph. Attach a screenshot, the text you typed, the app/browser and OS.
- **Suggest coverage**: more Arabic-script languages. Tell us the language and, ideally, a native reader who can review.
- **Fix a glyph**: open a pull request. Keep changes small and explain them in the PR.
- **Improve docs**: Persian, English or Arabic READMEs and Helps are welcome.
- **Show your work**: tell us where you use Khayyam.

## Ground rules

- One logical change per pull request.
- Do not copy outlines from fonts with an incompatible license (commercial IranSans, Adobe Arabic, BBC fonts, etc.).
- Update `FONTLOG.txt` for any visible change and add yourself to the Acknowledgements.
- Keep the family name `Khayyam` / `خیام`. Do not reuse reserved upstream names `Vazirmatn` or `Dastkhat` on derivatives.
- Be kind. See the [Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).

## Building

```bash
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/fetch_upstream.py
.venv/bin/python tools/build.py
.venv/bin/python tools/check.py
```

`tools/build.py` needs Python 3 with the packages in `requirements.txt`, including `fontmake` and `ufo-extractor`.
