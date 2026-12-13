from havoc import RegisterCallback, PayloadConsoleWrite, ScriptResource
import base64
import requests
import havocui
import yaml
from pathlib import Path
from collections import OrderedDict
from pathlib import Path


CALLBACK_UDRL_GENERATE  = 0x1
SPEC_FILE               = ScriptResource("loader.spec")
CAPAB_FILE              = ScriptResource("bin/loader.x64.o")
CPL_ENDPOINT            = "http://127.0.0.1:60060/link"


hooks = OrderedDict()
transform = OrderedDict()
hooks_call_order = f'<b style="color:#50fa7b;font-size: 10pt;">call order:  </b>'
payload_unmask_order = f'<b style="color:#50fa7b;font-size: 10pt;">unmask order:  </b>'

def config_init():
    with open(ScriptResource("config.yaml"), "r") as file:
        data = yaml.safe_load(file)

    config = {
        "hooks": {},
        "transform": {}
    }

    # hooks
    for type, tradecrafts in data["hooks"].items():
        for name, path in tradecrafts.items():
            config["hooks"][type] = { 
                    name: {
                        "name": name,
                        "path": path,
                        "enable": False
                    }
                }

    # transforms
    for name, path in data["transform"].items():
        config["transform"][name] = {
                "name": name,
                "path": path,
                "enable": False
            }

    return config

def make_transform_checkbox_callback(name, path):
    def callback():
        global config
        global payload_unmask_order
        global transform

        if config["transform"][name]["enable"]:
            config["transform"][name]["enable"] = False
            transform.pop(name, None)
        else:
            config["transform"][name]["enable"] = True
            transform[name] = path

        new_payload_unmask_order = f'<b style="color:#50fa7b ;font-size: 10pt;">unmask order: {" -> ".join(transform.keys())} </b>'
        dialog.replaceLabel(payload_unmask_order, new_payload_unmask_order)
        payload_unmask_order = new_payload_unmask_order
        
    return callback

def make_hooks_checkbox_callback(type, name, path):
    def callback():
        global config
        global hooks_call_order
        global hooks

        if config["hooks"][type][name]["enable"]:
            config["hooks"][type][name]["enable"] = False
            hooks.pop(name, None)
        else:
            config["hooks"][type][name]["enable"] = True
            hooks[name] = path

        new_hooks_call_order = f'<b style="color:#50fa7b ;font-size: 10pt;">call order: {" -> ".join(hooks.keys())} </b>'
        dialog.replaceLabel(hooks_call_order, new_hooks_call_order)
        hooks_call_order = new_hooks_call_order

    return callback

def do_nothing():
    pass

def dialog_init():
    global config
    
    dialog  = havocui.Dialog("DemonLdr", True, 600, 400)

    # hooks
    dialog.addButton("Hook", do_nothing)
    dialog.addLabel(hooks_call_order)

    for type, tradecrafts in config["hooks"].items():
        dialog.addLabel(f'<b style="font-size: 12pt;">{type} </b>')
        for tradecraft in tradecrafts.values():
            dialog.addCheckbox(
                tradecraft["name"], 
                make_hooks_checkbox_callback(type, tradecraft["name"], tradecraft["path"]),
                False,
                "margin-left: 20px;"
            )

    # transform
    dialog.addButton("Transform", do_nothing)
    dialog.addLabel(payload_unmask_order)
    for transform in config["transform"].values():
        dialog.addCheckbox(
            transform["name"],
            make_transform_checkbox_callback(transform["name"], transform["path"])
        )

    return dialog


def DemonLdr():
    global dialog

    dialog.exec()

havocui.createtab("DemonLdr", "config", DemonLdr)
config = config_init()
dialog = dialog_init()

#
# Uesr-Defined Reflective Loader
#
def OnDemonGenerate(filename, arch, payload) -> bytes:    
    try:
        if arch == "x86":
            PayloadConsoleWrite("Error", "loader only support x64")
            return None

        response = requests.post(CPL_ENDPOINT, json={
            "action": "link",
            "params": {
                "spec": SPEC_FILE,
                "file": CAPAB_FILE
            },
            "env": {
                "%HOOKS":  ", ".join(ScriptResource(value) for value in hooks.values()),
                "%TRANSFORMS": ", ".join(ScriptResource(value) for value in transform.values()),
                "$DLL": bytes(payload).hex()
            }
        })

        PayloadConsoleWrite("Info", f"Hooks.......: {"-> ".join(Path(ScriptResource(value)).stem for value in hooks.values())}")
        PayloadConsoleWrite("Info", f"Transforms..: {"-> ".join(Path(ScriptResource(value)).stem for value in transform.values())}")

        response.raise_for_status()
        data = response.json()
        if data.get("success") is True:
            if data.get("message") != "":
                PayloadConsoleWrite("Info", data.get("message"))

            loader = base64.b64decode(data["output_b64"])
            PayloadConsoleWrite("Info", f"PIC size....: {len(loader)} bytes")
            
            return loader
        else:
            PayloadConsoleWrite("Error", f"Failure {data.get('context')}:\n{data.get('message')}")
    
    except requests.exceptions.RequestException as e:
        PayloadConsoleWrite("Error", f"Crystal Palace server is down: {e}")

    return None

RegisterCallback(CALLBACK_UDRL_GENERATE, OnDemonGenerate)