https://huggingface.co/spaces/Hemant493/image-captioner

---
title: Image Captioner
emoji: "🖼️"
colorFrom: indigo
colorTo: blue
sdk: gradio
sdk_version: "latest"
app_file: app.py
pinned: false
license: mit
---

# Image Captioner

A minimal Gradio app that generates captions for uploaded images using a pre-trained BLIP base model (CPU-friendly). Upload an image, click “Generate caption,” and view the result instantly.

## Live demo
- After upload to a Hugging Face Space, the public URL appears once the build completes.
"https://huggingface.co/spaces/Hemant493/image-captioner "

## Features
- Drag-and-drop image input, single-click caption generation.
- Pre-trained model (BLIP base) that works on CPU.
- Simple, clean UI suitable for portfolios and demos.

## Local quickstart
1) Install:
- pip install gradio transformers torch pillow
2) Run:
- python app.py
3) Open the printed local URL.

## Notes
- First request downloads the model; later requests are faster.
- Better quality or faster inference may require GPU and/or a larger model.

## Roadmap
- Add copy-to-clipboard button for the caption.
- Support URL input and batch captioning.
- Add a Florence-2 or BLIP-2 variant with GPU.
