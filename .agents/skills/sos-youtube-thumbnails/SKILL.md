---
name: sos-youtube-thumbnails
description: "Design YouTube video and Shorts thumbnails for SimeonOnSecurity from a title, script, transcript or approved frames. Use for channel artwork tied to a specific video."
---

# SimeonOnSecurity YouTube Thumbnails

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md). See [YouTube thumbnail and title tips](https://support.google.com/youtube/answer/12340300?hl=en). Compare the title with the script, transcript or supplied frames. Choose one visual promise the video fulfills.

- For demonstrated results, setups or devices, use an actual frame or supplied photo. For conceptual topics, use original illustration.
- Frame the subject for the viewing surface. Keep distinguishing screenshot features legible. Reserve the lower-right corner of standard thumbnails for the duration badge.
- Use a short typeset phrase only when the words add meaning beside the title. Layer text and any supplied brand mark separately for clean edges and accurate spelling.

| Deliverable | Recommended canvas | Export |
| --- | --- | --- |
| Standard video thumbnail | 3840 × 2160, 16:9. Minimum width 640 px. | JPG or PNG |
| Shorts thumbnail | 2160 × 3840, 9:16. Minimum height 640 px. | JPG or PNG |

YouTube lists a 50 MB desktop upload limit for both formats. Stay below the intended device's limit. For vertical videos with 16:9 custom thumbnails, YouTube substitutes an automatic 4:5 image on certain surfaces. If the target platform changes, check current [YouTube custom thumbnail specifications](https://support.google.com/youtube/answer/72431?co=GENIE.Platform%3DDesktop&hl=en).

## Run the Studio renderer or execute the fallback

For existing Studio formats, use the sibling `sos-article-video-studio` checkout. In Metadata, select Full or Short, preview the selected concept at mobile size and use its chosen artwork. For original art, **Generate AI artwork** uses `studio/thumbnail_art.py`. Studio composites text separately.

To export locally without changing project state, run the command below from Studio.

- Supply a JSON copy of the selected format's `metadata` object, an output PNG path and the actual orientation. Use `9:16` for Shorts.
- For standalone thumbnails, the renderer also accepts `{"thumbnail":{"text":"Restore Local Access","background":"#161617","accent":"#00aaff","layout":"left"}}`. Replace the headline with one to six verified words, up to 52 characters. Set `image_path` to an approved local frame when needed.

```bash
.venv/bin/python - METADATA.json OUTPUT.png '16:9' <<'PY'
import json
import sys
from pathlib import Path
from studio.render import export_thumbnail

metadata = json.loads(Path(sys.argv[1]).read_text())
print(export_thumbnail(metadata, sys.argv[2], sys.argv[3]))
PY
```

The renderer starts at the recommended canvas and reduces dimensions as needed for its stricter 2,000,000-byte ceiling. Read back the actual dimensions.

If Studio is unavailable, execute this prompt. For conceptual art, use an available image tool and a local compositor for typography. For a supplied verified frame, use the local compositor directly.

```text
Make a SimeonOnSecurity [FULL VIDEO / SHORT] thumbnail about “[VIDEO TITLE]”. The opening demonstrates [SUPPORTED VIEWER OUTCOME]. Build around [APPROVED SOURCE FRAME OR DESCRIBED CONCEPT]. For original artwork, generate a clean text-free subject layer with empty space on [SIDE] for the headline. For an actual frame, preserve its subject and visible evidence. Use [BRAND BACKGROUND] and [BRAND ACCENT] from the approved design. Typeset “[EXACT HEADLINE OR EMPTY]” as a separate layer. For an original data graphic layer, typeset a small visible © SimeonOnSecurity in its margin or preserve the mark on a reused layer. Retain the source attribution. Keep the video duration corner clear in landscape. Export [OUTPUT PATH] as [JPG/PNG] at [3840 × 2160 OR 2160 × 3840]. Inspect at 160 px wide beside the title, verify dimensions and byte size, and deliver the local file.
```

## Verify the export

1. Preview beside the title at small feed size, such as 160 px wide. Check subject, overlay spelling, contrast and corners.
2. On new graphs, charts, table images or data-point graphics, verify the small `© SimeonOnSecurity` stays visible after cropping and duration badge placement. Preserve source attribution.
3. Verify actual format, pixel dimensions and byte size. Deliver the local upload-ready image.

## Companion skills

- Use `imagegen` for original artwork and [inline evidence](../sos-inline-evidence/SKILL.md) to extract or redact real frames.
- Use [cover images](../sos-cover-images/SKILL.md) for a companion article's website cover and [web quality](../sos-web-quality/SKILL.md) for browser audits involving site video embeds.
