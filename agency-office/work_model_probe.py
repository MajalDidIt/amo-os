"""Explicit local generation smoke check. No real brief or provider secrets."""
import threading
import time

from council import timestamp
from model_runtime import MODEL
from seat_runner import ModelFailure, controlled_local_qwen


class Probe:
    def __init__(self):
        self.lock=threading.Lock()
        self.result={"state":"untested","model":MODEL}

    def last(self):
        return dict(self.result)

    def run(self, generate=controlled_local_qwen):
        if not self.lock.acquire(blocking=False):
            raise ValueError("A local generation check is already running.")
        started=time.monotonic()
        try:
            try:
                output=generate([{"role":"user","content":"Reply with exactly AMO_OK and nothing else."}],
                                None,{"seconds":15,"output_tokens":64},lambda:True)[0]
                state="verified" if output.strip()=="AMO_OK" else "unexpected_output"
            except ModelFailure as error:
                state=error.kind
            except (ValueError,OSError):
                state="unavailable"
            self.result=dict(state=state,model=MODEL,checked_at=timestamp(),
                             elapsed_seconds=round(time.monotonic()-started,2),fallback=False)
            return self.last()
        finally:
            self.lock.release()


LOCAL_PROBE=Probe()
