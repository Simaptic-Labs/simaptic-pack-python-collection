from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        searchTerm = context.params["SearchTerm"]

        script = 'cmd = "find /Users/ -name *.emlx 2>/dev/null'

        if searchTerm != "":
            script += "|xargs grep -i '" + searchTerm + "'\""
        else:
            script += '"'

        script += "\nrun_command(cmd)"

        return ModuleResult(data=script)
