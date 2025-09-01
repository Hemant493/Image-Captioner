import gradio as gr
from transformers import pipeline

# Small, CPU-friendly captioning model (BLIP base)
# Alternative models can be swapped later if GPU is enabled.
captioner = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")

def generate_caption(img):
    if img is None:
        return "Please upload an image."
    res = captioner(img, max_new_tokens=30)
    return res["generated_text"]

with gr.Blocks(title="Image Captioner") as demo:
    gr.Markdown("# 🖼️ Image Captioner\nUpload an image to generate a descriptive caption.")
    with gr.Row():
        with gr.Column(scale=2):
            img = gr.Image(type="pil", label="Input image")
            btn = gr.Button("Generate caption", variant="primary")
        with gr.Column(scale=1):
            out = gr.Textbox(lines=4, label="Caption")
    btn.click(generate_caption, inputs=img, outputs=out)

if __name__ == "__main__":
    demo.launch()
