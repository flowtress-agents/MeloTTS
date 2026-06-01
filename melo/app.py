import gradio as gr
import io
import click
from melo.api import TTS

device = 'auto'
print("Loading EN model...")
model = TTS(language='EN', device=device)
print("EN loaded.")
speaker_ids = model.hps.data.spk2id

DEFAULT_TEXT = 'The field of text-to-speech has seen rapid development recently.'

def synthesize(speaker, text, speed, progress=gr.Progress()):
    bio = io.BytesIO()
    model.tts_to_file(text, model.hps.data.spk2id[speaker], bio, speed=speed, pbar=progress.tqdm, format='wav')
    return bio.getvalue()

with gr.Blocks() as demo:
    gr.Markdown('# MeloTTS WebUI\n\nEnglish Text-to-Speech.')
    with gr.Group():
        speaker = gr.Dropdown(speaker_ids.keys(), interactive=True, value='EN-US', label='Speaker')
        speed = gr.Slider(label='Speed', minimum=0.1, maximum=10.0, value=1.0, interactive=True, step=0.1)
        text = gr.Textbox(label="Text to speak", value=DEFAULT_TEXT)
    btn = gr.Button('Synthesize', variant='primary')
    aud = gr.Audio(interactive=False)
    btn.click(synthesize, inputs=[speaker, text, speed], outputs=[aud])
    gr.Markdown('WebUI by [mrfakename](https://twitter.com/realmrfakename).')

@click.command()
@click.option('--share', '-s', is_flag=True, show_default=True, default=False, help="Expose a publicly-accessible shared Gradio link usable by anyone with the link. Only share the link with people you trust.")
@click.option('--host', '-h', default=None)
@click.option('--port', '-p', type=int, default=None)
def main(share, host, port):
    demo.queue(api_open=False).launch(share=share, server_name=host, server_port=port)

if __name__ == "__main__":
    main()
