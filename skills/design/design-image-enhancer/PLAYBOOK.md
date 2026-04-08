# PLAYBOOK: Image Enhancer

---

## Step 1 — Image Analysis

- Assess current image: resolution, format, file size, quality issues
- Identify specific problems: blur, compression artifacts, low resolution, poor lighting
- Determine target use case: blog, social media, presentation, print
- Check if batch processing is needed (single file or folder)

## Step 2 — Enhancement Plan

- Match enhancements to use case and identified issues
- Upscale: increase resolution for target platform (e.g., 2x for blog images)
- Sharpen: improve edge clarity without introducing noise
- Denoise: reduce compression artifacts from heavy JPEG compression
- Optimize: balance quality and file size for the delivery medium

## Step 3 — Platform Sizing

- Resize to platform-optimal dimensions:
  - Twitter/X: 1200x675px
  - LinkedIn: 1200x628px
  - Instagram (square): 1080x1080px
  - Blog featured: 1600x900px
  - Presentation: 1920x1080px
- Maintain aspect ratio — never stretch or distort

## Step 4 — Execute & Save

- Apply enhancements in order: upscale > sharpen > denoise > optimize
- Save enhanced version as `[filename]-enhanced.[ext]`
- Preserve original as `[filename]-original.[ext]` (never overwrite)
- Use PNG for screenshots/UI images (lossless), JPG for photos (smaller)

## Step 5 — Summary & Verify

- Document all changes applied with before/after specs
- Verify enhanced image at actual display size
- Confirm file size is appropriate for delivery medium
- For batch: output a summary of all files processed
