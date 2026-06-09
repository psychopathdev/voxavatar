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

## Importing into Unity

1. Add a `SkinnedMeshRenderer` whose mesh carries ARKit-named blendshapes
   (most VRoid / Ready Player Me heads do).
2. Read the CSV row-by-row and set
   `renderer.SetBlendShapeWeight(index, value * 100f)` each frame — ARKit
   weights are 0–1, Unity blendshape weights are 0–100.
3. Drive playback from the same clock as the `.wav` produced by `voxavatar say`
   so audio and mouth stay aligned.

