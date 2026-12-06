"""macOS request-only sandbox; absence of this boundary is an execution error."""
import json
from pathlib import Path
import sys
import sysconfig


def command(program):
    if sys.platform != 'darwin' or not Path('/usr/bin/sandbox-exec').is_file():
        raise ValueError('Worker isolation is unavailable; use manual work.')
    program = Path(program).resolve(strict=True)
    executable = Path(sys._base_executable).resolve(strict=True)
    runtime = Path(sys.base_prefix).resolve(strict=True)
    # Framework bin/python is a launcher, not the interpreter process target.
    # Execute that validated target directly rather than allowing all programs.
    framework = runtime / 'Resources/Python.app/Contents/MacOS/Python'
    if sysconfig.get_config_var('PYTHONFRAMEWORK') and framework.is_file():
        executable = framework.resolve(strict=True)
        if not executable.is_relative_to(runtime):
            raise ValueError('Framework interpreter escapes worker isolation runtime.')
    if not program.is_file() or runtime == Path('/'):
        raise ValueError('Invalid worker isolation paths.')
    quote = lambda path: json.dumps(str(path))
    profile = '\n'.join([
        '(version 1)', '(deny default)',
        '(allow file-read-metadata)', '(allow file-read-data (literal "/"))', '(allow sysctl-read)',
        '(allow file-read* (subpath "/System/Library") (subpath "/usr/lib")'
        ' (literal "/dev/urandom") (literal "/dev/null")'
        f' (subpath {quote(runtime)}) (literal {quote(program)}))',
        f'(allow process-exec (literal {quote(executable)}))',
        '(allow network-outbound (remote ip "localhost:11434"))',
    ])
    return ['/usr/bin/sandbox-exec', '-p', profile, str(executable),
            '-I', '-S', '-B', '-X', 'utf8', str(program)]
