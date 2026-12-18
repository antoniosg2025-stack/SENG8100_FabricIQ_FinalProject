# FabricIQ image checks

These are synthetic test fixtures generated with OpenAI image generation for FabricIQ. No external photograph was supplied or copied. No third-party photo licence is claimed. Disclose AI use according to your course rules. For the guide's real-photo requirement, supplement these with your own fabric photograph and record the photographer, permission to publish, and any edits.

| File | Preparation | Pixels | Sharpness | Expected at threshold 100 |
| --- | --- | --- | ---: | --- |
| denim_sharp.png | Original generated denim texture | 1254 × 1254 | 2360.59 | Accept |
| denim_blurred.png | AI-generated defocused variation of the sharp image | 1254 × 1254 | 5.46 | Reject for blur |
| denim_small.jpg | ImageMagick thumbnail of sharp image, JPEG quality 95 | 160 × 160 | 10580.07 | Reject for size |

Scores measured independently with Pillow RGB decoding, OpenCV RGB-to-gray conversion and variance of a CV_64F Laplacian. Minimum width and height are each 224 pixels. The small sample is intentionally sharp so the size rule can be tested independently. The team validator may skip scoring undersized files. Confirm the final threshold with Preethi.

For the demo, choose a roll, upload the blurry file, then replace it with the sharp file. Verify the rejection disappears and the Roll ID stays visible. Try the small file last. An accepted result only means the image is ready for later inspection.
