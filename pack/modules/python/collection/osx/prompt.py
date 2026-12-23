from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        listApps = context.params["ListApps"]
        appName = context.params["AppName"]
        sandboxMode = context.params["SandboxMode"]
        if listApps:
            script = """
import os
apps = [ app.split('.app')[0] for app in os.listdir('/Applications/') if not app.split('.app')[0].startswith('.')]
choices = []
for x in xrange(len(apps)):
    choices.append("[%s] %s " %(x+1, apps[x]) )

print("\\nAvailable applications:\\n")
print('\\n'.join(choices))
"""

        elif sandboxMode:
            # osascript prompt for the current application with System Preferences icon
            script = """
import os
print(os.popen('osascript -e \\\'display dialog "Software Update requires that you type your password to apply changes." & return & return default answer "" with hidden answer with title "Software Update"\\\'').read())
"""

        else:
            # osascript prompt for the specific application
            script = f"""
import os
print(os.popen('osascript -e \\\'tell app "{appName}" to activate\\\' -e \\\'tell app "{appName}" to display dialog "{appName} requires your password to continue." & return  default answer "" with icon 1 with hidden answer with title "{appName} Alert"\\\'').read())
"""

        return ModuleResult(data=script)
