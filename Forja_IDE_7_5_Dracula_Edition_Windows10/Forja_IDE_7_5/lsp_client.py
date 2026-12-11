"""Minimal asynchronous Language Server Protocol 3.17 client for Forja IDE.
Uses only Python standard library; language servers are separate programs."""
import json, subprocess, threading, itertools, queue, os

class LSPClient:
    def __init__(self, command, on_message=None, cwd=None):
        self.command = command if isinstance(command, list) else [command]
        self.on_message = on_message
        self.proc = subprocess.Popen(self.command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=subprocess.DEVNULL, cwd=cwd, bufsize=0)
        self._ids = itertools.count(1)
        self._pending = {}
        self._lock = threading.Lock()
        self._write_lock = threading.Lock()
        self._alive = True
        threading.Thread(target=self._reader, daemon=True).start()

    def _send(self, payload):
        body = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        packet = b'Content-Length: ' + str(len(body)).encode() + b'\r\n\r\n' + body
        with self._write_lock:
            if not self._alive or self.proc.poll() is not None:
                raise RuntimeError('Servidor de linguagem encerrado')
            self.proc.stdin.write(packet); self.proc.stdin.flush()

    def request(self, method, params, callback=None):
        rid = next(self._ids)
        if callback:
            with self._lock: self._pending[rid] = callback
        self._send({'jsonrpc':'2.0','id':rid,'method':method,'params':params})
        return rid

    def notify(self, method, params):
        self._send({'jsonrpc':'2.0','method':method,'params':params})

    def _reader(self):
        try:
            while self._alive:
                headers = {}
                while True:
                    line = self.proc.stdout.readline()
                    if not line: return
                    if line in (b'\r\n', b'\n'): break
                    if b':' in line:
                        k,v=line.decode('ascii','replace').split(':',1); headers[k.lower()] = v.strip()
                length = int(headers.get('content-length','0'))
                if length <= 0: continue
                data = self.proc.stdout.read(length)
                msg = json.loads(data.decode('utf-8'))
                if 'id' in msg and ('result' in msg or 'error' in msg):
                    with self._lock: cb = self._pending.pop(msg['id'], None)
                    if cb: cb(msg.get('result'), msg.get('error'))
                elif self.on_message:
                    self.on_message(msg)
        except Exception:
            pass

    def close(self):
        if not self._alive: return
        try: self.request('shutdown', {}, None)
        except Exception: pass
        try: self.notify('exit', {})
        except Exception: pass
        self._alive = False
        try: self.proc.terminate()
        except Exception: pass
