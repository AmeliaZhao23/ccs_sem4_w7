"""Provided local interfaces for AI Test Lab. Students edit choose_message()."""
from io import BytesIO
from pathlib import Path
import os
os.environ.setdefault('GRADIO_ANALYTICS_ENABLED','False')
HERE=Path(__file__).resolve().parent


def uploaded_image(value):
    from PIL import Image,ImageOps
    if not value:return None
    files=list(value.values()) if isinstance(value,dict) else list(value)
    with Image.open(BytesIO(bytes(files[0]['content']))) as im:
        return ImageOps.exif_transpose(im).convert('RGB').copy()


def make_desktop(callback):
    import gradio as gr
    samples=sorted((HERE/'samples').glob('*.png'))
    with gr.Blocks(title='AI Test Lab',analytics_enabled=False) as demo:
        gr.Markdown('# AI Test Lab\n### When should our app say "Not sure"?\nChoose a picture and a minimum score. Click **Test** after every change.')
        with gr.Row():
            image=gr.Image(type='pil',image_mode='RGB',sources=['upload','clipboard'],height=260,elem_id='lab-image',label='One handwritten digit',value=str(samples[0]) if samples else None)
            with gr.Column():
                threshold=gr.Slider(minimum=0,maximum=100,step=5,value=80,label='Minimum score (%)')
                button=gr.Button('Test',variant='primary')
                message=gr.Textbox(label='Decision and comparison',interactive=False,lines=2)
                scores=gr.Label(label='Model preferences - not guaranteed correctness',num_top_classes=3)
        if samples:
            picker=gr.Dropdown(choices=[(f'Sample {i:02d}',str(p)) for i,p in enumerate(samples,1)],value=str(samples[0]),label='Bundled sample')
            picker.change(lambda path:path,inputs=[picker],outputs=[image],api_name=False)
        button.click(callback,inputs=[image,threshold],outputs=[message,scores],api_name='test_digit')
        def changed():return 'Inputs changed. Click Test.',{}
        image.change(changed,outputs=[message,scores],api_name=False)
        threshold.change(changed,outputs=[message,scores],api_name=False)
        gr.Markdown('Changing the minimum score changes our message, not the model or its training.\n\nDisplayed numbers are rounded; the rule compares the full score. A high score can still be wrong.\n\nLocal model, local files, no API key. For one digit only, not words or objects.')
    return demo


def launch_desktop(callback):
    import gradio as gr
    demo=make_desktop(callback)
    demo.launch(server_name='127.0.0.1',server_port=7860,share=False,inbrowser=True,
                show_error=True,footer_links=[],run_history=False,
                css='#lab-image img {width:100% !important;height:100% !important;object-fit:contain;image-rendering:pixelated;}',
                theme=gr.themes.Base(font=['Arial','sans-serif'],font_mono=['Consolas','monospace']))


def show_notebook(callback):
    import ipywidgets as w
    from IPython.display import display,clear_output
    from PIL import Image
    samples=sorted((HERE/'samples').glob('*.png'))
    if not samples:raise FileNotFoundError('Keep shared/samples beside this notebook.')
    picker=w.Dropdown(options=[(f'Sample {i:02d}',str(p)) for i,p in enumerate(samples,1)],description='Sample:')
    upload=w.FileUpload(accept='.png,.jpg,.jpeg',multiple=False,description='Upload image')
    preview=w.Image(format='png',width=168,height=168)
    threshold=w.IntSlider(value=80,min=0,max=100,step=5,description='Minimum %:',continuous_update=False)
    button=w.Button(description='Test',button_style='primary');reset=w.Button(description='Use sample again')
    output=w.Output()
    def selected_image():
        image=uploaded_image(upload.value)
        if image is None:
            with Image.open(picker.value) as im:image=im.convert('RGB').copy()
        return image
    def changed(change=None):
        try:
            im=selected_image();stream=BytesIO();im.resize((168,168)).save(stream,format='PNG');preview.value=stream.getvalue()
            with output:clear_output(wait=True);print('Inputs changed. Click Test.')
        except (OSError,ValueError) as error:
            preview.value=b''
            with output:clear_output(wait=True);print(f'Choose a PNG or JPEG image. {error}')
    def test(_):
        with output:
            clear_output(wait=True)
            try:
                message,scores=callback(selected_image(),threshold.value);print(message)
                for digit in sorted(scores,key=scores.get,reverse=True)[:3]:print(f'{digit}: {scores[digit]:.2%}')
            except (ValueError,OSError) as error:print(f'Choose one digit. {error}')
    def clear_upload(_):
        upload.value={} if isinstance(upload.value,dict) else ()
        if hasattr(upload,'_counter'):upload._counter=0
        changed()
    button.on_click(test);reset.on_click(clear_upload)
    picker.observe(changed,names='value');upload.observe(changed,names='value');threshold.observe(changed,names='value')
    changed()
    display(w.VBox([picker,upload,preview,threshold,w.HBox([button,reset]),
        w.HTML('After any change, click <b>Test</b>. Scores are not guarantees. The threshold does not retrain the model.'),output]))
    return {'picker':picker,'upload':upload,'preview':preview,'threshold':threshold,'test':button,'reset':reset,'output':output}
