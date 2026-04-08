# CHECKLIST: Image Enhancer

---

## Pre-Enhancement

- [ ] Image file(s) received and accessible
- [ ] Target use case identified (blog, social, presentation, print)
- [ ] Specific issues noted (blur, low-res, artifacts, dark)
- [ ] Output format decided (PNG for UI/screenshots, JPG for photos)
- [ ] Batch vs. single image confirmed

## Enhancement Steps

- [ ] Original file preserved (never overwritten)
- [ ] Image upscaled to target dimensions (if needed)
- [ ] Edges sharpened without introducing noise
- [ ] Compression artifacts reduced (if present)
- [ ] Brightness/contrast adjusted (if needed)
- [ ] Aspect ratio maintained — no stretching or distortion

## Platform Sizing

- [ ] Dimensions match target platform requirements
- [ ] Image not cropped in ways that lose important content
- [ ] Resolution sufficient for display context (retina-aware if needed)
- [ ] File size appropriate for delivery medium (web = optimized, print = high-res)

## Output

- [ ] Enhanced file saved as `[filename]-enhanced.[ext]`
- [ ] Original preserved as `[filename]-original.[ext]`
- [ ] Summary of changes documented
- [ ] Enhanced image verified at actual display size
- [ ] For batch: all files processed and summary output generated

## Quality Check

- [ ] Enhanced image looks natural (not over-sharpened or over-processed)
- [ ] No new artifacts introduced by enhancement
- [ ] Colors accurate — no unwanted shifts
- [ ] Text in screenshots remains readable after processing
