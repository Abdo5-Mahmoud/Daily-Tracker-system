---
name: visual-asset-generation
description: Master engineering and visual standards v2.0 for e-commerce product photos, interior lifestyle staging, and UI design mockups using the image-generator subagent, prompt matrices, MCP pure-white compliance, and 3-stage distortion audit.
---

# Visual Asset Generation & Quality Audit Protocol (v2.0)

Governs visual asset creation, prompt engineering, and automated compliance verification for `Flora_Home` (Amazon Egypt), `Artiflora` (local retail), and engineering portfolio UI mockups.

---

## 1. Operating Rules & Generation Gate

1. **Never Prompt Naively**:
   - Formulate every brief for the `image-generator` subagent (`invoke_subagent` with `TypeName: "image-generator"`) using one of the 4 calibrated archetypes in [references/PROMPT_MATRICES.md](references/PROMPT_MATRICES.md).
   - Include camera focal length, lighting color temperature (e.g., `2700K`), exact material accuracy (e.g., **matte ceramic-look polymer** — NEVER falsely claim ceramic/porcelain on `Flora_Home` listings), and explicit negative constraints.
2. **Mandatory Post-Generation Verification**:
   - Primary check: Call `audit_image_compliance` (`workspace-tools` MCP) on every hero/product asset (`1:1` square, `>= 1000px` zoom floor, `1600px+` recommended, `RGB >= 248` across all 8 border samples for pure-white `#FFFFFF` listings).
   - Local PowerShell fallback:
     ```powershell
     powershell -ExecutionPolicy Bypass -File store/scripts/audit_image_quality.ps1 -ImagePath "<image_path>" -RequireWhiteBackground -MinResolution 1000
     ```
3. **Strict 3-Stage Distortion Gate**:
   - Inspect every generated image against [references/DISTORTION_CHECKLIST.md](references/DISTORTION_CHECKLIST.md).
   - Reject immediately if phantom hands, warped fluting/geometry, hallucinated text, or floating sticker shadows appear. Never upload AI upscales over authentic crisp product photos when product fidelity degrades.

---

## 2. Archetype Decision Tree

```text
Visual Asset Needed
├── Amazon Main Hero Image?
│   └── Archetype 1: hero_white_bg (1:1, #FFFFFF RGB 255,255,255, 2000px, 85-90% fill)
├── Social / Secondary Amazon Lifestyle Scene?
│   └── Archetype 2: lifestyle_interior (4:5 or 1:1, 2700K Warm Light, Authentic Staging)
├── Web App / Dashboard Mockup / Portfolio Asset?
│   └── Archetype 3: ui_mockup (16:9, Flat Viewport, Clean Typography, Zero Fake Bezels)
└── Existing Store Product Requiring 100% Exact Geometry?
    └── Archetype 4: real_photo_composite (Real photo + Photoroom/rembg cutout + Grounded scene)
```

---

## 3. Post-Processing & Optimization

To center and upscale a white-background Amazon hero image to `2000x2000` px with `90%` subject fill:

```powershell
powershell -ExecutionPolicy Bypass -File store/scripts/optimize_hero_image.ps1 -InputPath "<input_image>" -OutputPath "<output_image>"
```

Then re-run `audit_image_compliance` (`workspace-tools` MCP) on `<output_image>` to verify `PASS` before staging for Seller Central.
