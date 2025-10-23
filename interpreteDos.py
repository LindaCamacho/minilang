import io
import contextlib
from interpreter import evaluate_source, EvalVisitor  # tu código actual

def run_source_capture(source: str):
    visitor = EvalVisitor()
    buf = io.StringIO()
    # redirige los prints al buffer
    with contextlib.redirect_stdout(buf):
        evaluate_source(source, visitor)
    # devuelve todo lo que se imprimió como string
    return buf.getvalue()
