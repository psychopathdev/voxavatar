# 03 — Text to visemes

Phonemize text and print the resulting OVR15 viseme timeline as an ASCII
piano-roll where the bar length tracks each viseme's intensity.

```bash
python main.py "the quick brown fox"
```

## The OVR15 mouth shapes

The bars are labelled with Oculus viseme names. Roughly:

| viseme | mouth                         |
|--------|-------------------------------|
| `sil`  | closed / at rest              |
| `PP`   | lips pressed (p / b / m)      |
| `FF`   | lower lip to teeth (f / v)    |
| `aa`   | wide open (as in *father*)    |
| `E`    | mid-open, spread (as in *bed*)|
| `I`    | narrow, spread (as in *eat*)  |
| `O`    | rounded (as in *go*)          |
| `U`    | tight rounded (as in *too*)   |

The full table lives in `voxavatar/visemes/sets.py`.

