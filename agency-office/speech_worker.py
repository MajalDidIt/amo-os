"""Persistent OmniVoice process; JSON-line protocol over private pipes."""
import contextlib
import json
import sys
import time

def main():
    protocol = sys.stdout
    with contextlib.redirect_stdout(sys.stderr):
        import torch
        import soundfile as sf
        from omnivoice import OmniVoice
        model = OmniVoice.from_pretrained(sys.argv[1], device_map='mps', dtype=torch.float16)
    for line in sys.stdin:
        try:
            request = json.loads(line)
            started = time.monotonic()
            with contextlib.redirect_stdout(sys.stderr):
                audio = model.generate(text=request['text'], language=request['language'], num_step=16)
                sf.write(request['output'], audio[0], model.sampling_rate)
            result = {'ok': True, 'seconds': time.monotonic()-started}
        except Exception as error:
            result = {'ok': False, 'error': type(error).__name__}
        protocol.write(json.dumps(result)+'\n'); protocol.flush()

if __name__ == '__main__':
    main()
