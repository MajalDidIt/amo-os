"""Request-only isolated subprocess. No Office imports, keys, or file tools."""
import json
import sys
import urllib.request


def main():
    try:
        raw = sys.stdin.buffer.read(100_001)
        if len(raw) > 100_000:
            raise ValueError('Input too large')
        job = json.loads(raw)
        limits = job['limits']
        seconds, tokens = limits['seconds'], limits['output_tokens']
        if (type(seconds) is not int or not 5 <= seconds <= 120 or
                type(tokens) is not int or not 64 <= tokens <= 4096 or
                not isinstance(job['messages'], list)):
            raise ValueError('Invalid request')
        payload = dict(model='qwen3.5:4b-q4_K_M', messages=job['messages'],
                       stream=False, think=False,
                       options=dict(temperature=0.2, num_predict=tokens, num_ctx=8192 if tokens>512 else 4096))
        if job.get('schema'):
            payload['format'] = job['schema']
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *args, **kwargs):
                return None
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
        request = urllib.request.Request('http://127.0.0.1:11434/api/chat',
                    data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
        with opener.open(request, timeout=seconds) as response:
            data = response.read(200_001)
        if len(data) > 200_000:
            raise ValueError('Response too large')
        result = json.loads(data)
    except TimeoutError:
        result = {'failure': 'timeout'}
    except OSError:
        result = {'failure': 'unavailable'}
    except (ValueError, KeyError, TypeError):
        result = {'failure': 'malformed'}
    print(json.dumps(result))


if __name__ == '__main__':
    main()
