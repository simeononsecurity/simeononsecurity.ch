---
name: sos-youtube-thumbnails
description: "Design YouTube video and Shorts thumbnails for SimeonOnSecurity from a title, script, transcript or approved frames. Use for channel artwork tied to a specific video."
---

# SimeonOnSecurity YouTube Thumbnails

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md). Review the video title with the script, transcript or supplied frames. Pick one visual promise a viewer will see fulfilled. Use an actual frame or supplied photo for a demonstrated result, setup or device. Use original illustration for a conceptual topic. Include a short typeset phrase only when the phrase adds meaning beside the video title. [YouTube thumbnail and title tips](https://support.google.com/youtube/answer/12340300?hl=en)

Frame the main subject for the intended viewing surface. Leave the lower-right corner clear of essential information on standard video thumbnails so the duration badge has room. Keep screenshots large enough for the distinguishing feature to read. Set text and any supplied brand mark as separate layers for clean edges and spelling.

| Deliverable | Recommended canvas | Export |
| --- | --- | --- |
| Standard video thumbnail | 3840 × 2160, 16:9. Minimum width 640 px. | JPG or PNG |
| Shorts thumbnail | 2160 × 3840, 9:16. Minimum height 640 px. | JPG or PNG |

YouTube lists a desktop upload limit of 50 MB for both formats. Keep the final file under the limit for the intended upload device. YouTube substitutes an automatic 4:5 image on certain surfaces for vertical videos with 16:9 custom thumbnails. Check the current Help page if the target platform changes. [YouTube custom thumbnail specifications](https://support.google.com/youtube/answer/72431?co=GENIE.Platform%3DDesktop&hl=en)

Preview the thumbnail beside its title at small feed size, such as 160 px wide. Check the subject, overlay spelling, contrast and corners. For a newly produced graph, chart, table image or data-point graphic used in the thumbnail, confirm its small visible `© SimeonOnSecurity` survives the crop and duration badge. Preserve source attribution. Verify the exported file's actual format, pixel dimensions and byte size. Deliver the local upload-ready image.

## Run the Studio renderer or execute the fallback

Use the sibling `sos-article-video-studio` checkout for an existing Studio format. From its Metadata tab, select Full or Short, preview the selected concept at mobile size, and use its chosen artwork. To export locally without changing project state, run the following command from the Studio checkout. Supply a JSON copy of the selected format's `metadata` object, an output PNG path and the actual orientation. For a standalone thumbnail, the same renderer accepts `{"thumbnail":{"text":"Restore Local Access","background":"#161617","accent":"#00aaff","layout":"left"}}`. Replace the headline with one to six verified words, up to 52 characters. Set `image_path` to the approved local frame when needed.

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

Use `9:16` for Shorts. The local renderer starts at the recommended canvas and reduces dimensions if needed for its stricter 2,000,000-byte output ceiling. Read back the actual dimensions. For a chosen Studio concept requiring original art, **Generate AI artwork** uses `studio/thumbnail_art.py`; Studio composites its text separately.

If Studio is unavailable, execute this prompt with an available image tool for conceptual artwork and a local compositor for typography. For a verified frame, use the local compositor directly with the supplied frame.

```text
Make a SimeonOnSecurity [FULL VIDEO / SHORT] thumbnail about “[VIDEO TITLE]”. The opening demonstrates [SUPPORTED VIEWER OUTCOME]. Build around [APPROVED SOURCE FRAME OR DESCRIBED CONCEPT]. For original artwork, generate a clean text-free subject layer with empty space on [SIDE] for the headline. For an actual frame, preserve its subject and visible evidence. Use [BRAND BACKGROUND] and [BRAND ACCENT] from the approved design. Typeset “[EXACT HEADLINE OR EMPTY]” as a separate layer. For an original data graphic layer, typeset a small visible © SimeonOnSecurity in its margin or preserve the mark on a reused layer. Retain the source attribution. Keep the video duration corner clear in landscape. Export [OUTPUT PATH] as [JPG/PNG] at [3840 × 2160 OR 2160 × 3840]. Inspect at 160 px wide beside the title, verify dimensions and byte size, and deliver the local file.
```

## Companion skills

Use `imagegen` when the selected concept needs original artwork. Use [inline evidence](../sos-inline-evidence/SKILL.md) when extracting or redacting a real frame. Use [cover images](../sos-cover-images/SKILL.md) when the companion article also needs a website cover.

Use [web quality](../sos-web-quality/SKILL.md) when a site video embed is part of a browser audit.
