# SKILL NAME: Image Enhancer

---

## PURPOSE
Improve the quality of images and screenshots — sharpen, upscale, reduce compression artifacts, and optimize for the target use case (web, print, social media, presentations). Produces enhanced images at higher resolution with improved clarity.

---

## WHEN TO USE

**Trigger keywords:** image enhancer, sharpen image, upscale image, improve screenshot, enhance photo, image quality, make this sharper, better resolution, improve image, clean up image, screenshot quality

**Use when:** User wants to improve image quality for publishing, presentations, or social media.

---

## INPUT REQUIRED
1. **Image file(s)**: Path or upload of image to enhance
2. **Target use case**: Blog/documentation / Social media / Presentation / Print?
3. **Specific issues**: Blurry? Low-res? Compression artifacts? Dark?
4. **Output format**: PNG (quality) or JPG (smaller size)?
5. **Batch?**: Single image or folder of images?

---

## OUTPUT STRUCTURE

### Step 1 — Image Analysis
Current specs: resolution, quality issues identified, format.

### Step 2 — Enhancement Plan
Which improvements to apply: upscale / sharpen / denoise / optimize.

### Step 3 — Enhanced Output
- Saved as: `[filename]-enhanced.[ext]`
- Original preserved as: `[filename]-original.[ext]`
- Summary of changes applied

---

## RULES
- Always preserve the original file — never overwrite.
- Match output dimensions to use case (social media platforms have specific optimal sizes).
- PNG for screenshots and UI images (lossless). JPG for photos (smaller file).
- Cannot add detail that isn't there — upscaling improves appearance, not information.
- For batch processing: process all matching files and output a summary.

---

## PLATFORM SIZE GUIDE
| Platform | Recommended dimensions |
|----------|----------------------|
| Twitter/X | 1200 × 675px |
| LinkedIn | 1200 × 628px |
| Instagram (square) | 1080 × 1080px |
| Blog (featured) | 1600 × 900px |
| Presentation slide | 1920 × 1080px |

---

## EXAMPLE

**Input:** "Improve screenshot.png for a blog post."

**Output:**
```
Analyzing screenshot.png...
Current: 960×540px, slight blur, minor compression artifacts

Enhancements applied:
✓ Upscaled to 1920×1080px (2x)
✓ Sharpened edges
✓ Reduced JPEG artifacts
✓ Optimized for web

Saved as: screenshot-enhanced.png
Original preserved: screenshot-original.png
```

---
