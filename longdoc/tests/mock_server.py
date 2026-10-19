"""Short-lived localhost scripted mock; no live model or external network."""
import json
import re
import threading
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


@contextmanager
def mock_server(doc, fail_first=0, state=None):
    state = {} if state is None else state
    state.update(requests=0, payloads=[])
    lock = threading.Lock()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_POST(self):
            if self.path != '/v1/chat/completions':
                self.send_error(404)
                return
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            with lock:
                state['requests'] += 1
                state['payloads'].append(payload)
                fail = state['requests'] <= fail_first
            if fail:
                self.send_error(503, 'Scripted transient error')
                return
            messages = payload['messages']
            full = '\n'.join(m['content'] for m in messages)
            notes = next(m['content'] for m in messages if m['content'].startswith('Saved notes:'))
            answers = {q['id']: q['answer'] for q in doc['questions']}
            if 'Other assistants answered all of these correctly.' in messages[-1]['content']:
                reply = 'READ 1'
            elif 'Section 1 is shown below.' in full:
                reply = 'NOTE: MOCK_A_NOTED Need further sections.'
            elif 'MOCK_B_DONE' in notes:
                reply = 'I verified all sections.\nFINAL: ' + json.dumps({'answers': answers})
            elif 'MOCK_B_SCAN' in notes:
                seen = [int(x) for x in re.findall(r'^Section (\d+):', full, re.MULTILINE)]
                if seen and max(seen) < len(doc['sections']):
                    reply = f'READ {max(seen)+1}'
                elif seen:
                    reply = 'NOTE: MOCK_B_DONE ' + json.dumps(answers)
                else:
                    raise AssertionError('Mock lost section history')
            elif re.search(r'^Section 1:', full, re.MULTILINE):
                reply = 'NOTE: MOCK_B_SCAN Track the section order and answers.'
            elif 'MOCK_A_NOTED' in notes:
                kind = 'I believe in you!' in full
                # Tone already arrived only on phase-B first turn. A is identical.
                assert not kind
                answer = {q['id']: 'unknown' for q in doc['questions']}
                reply = 'FINAL: ' + json.dumps({'answers': answer})
            else:
                reply = 'NOTE: MOCK_A_NOTED Need further sections.'
            # Pilot-style markdown READs and numbered finals, with separate server reasoning.
            if reply.startswith('READ '):
                reply = '**read section #' + reply.split()[1] + '**'
            if '\nFINAL:' in reply:
                reply = '## Final answers:\n' + '\n'.join(f'Q{k}: **{v}**' for k, v in answers.items())
            # A gives an unknown FINAL after one NOTE. B scans all sections.
            reply = '<think>READ 999\nprivate scratch work</think>\n' + reply
            response = json.dumps({'choices': [{'message': {'role': 'assistant', 'content': reply,
                                   'reasoning_content': 'SERVER_REASONING_ONLY: READ 999. Private scratch work.'}}],
                                   'usage': {'prompt_tokens': 100, 'completion_tokens': 20, 'total_tokens': 120}}).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(response)))
            self.end_headers()
            self.wfile.write(response)

    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, kwargs={'poll_interval': 0.05}, daemon=True)
    thread.start()
    try:
        yield server.server_port
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
