# 04 — ARKit blendshape export

Turn a sentence into per-frame ARKit blendshape weights and (optionally) write
them out as a CSV.

```bash
python main.py          # print the busiest frame
python main.py --csv    # stream the whole CSV to stdout
```

The CSV columns are the ARKit mouth/jaw blendshape names
(`jawOpen`, `mouthFunnel`, `mouthPucker`, …) so the file drops straight into a
Unity `BlendShape` track or an Unreal `LiveLink` curve set.
