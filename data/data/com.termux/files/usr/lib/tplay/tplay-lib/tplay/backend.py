import subprocess
class BackendType:
    def __init__(self, json:dict):
        self.json = json
    # Replace
    def _replace(self, text, replaced, to):
        return text.replace(replaced, to)
    # Replace2
    def _replace2(self, ls:list, replaced:dict):
        la = ls
        a = 0
        for i in ls:
            if i in replaced:
                la[a] = i.replace(i, replaced[i])
            a = a + 1
        a = 0
        return la
    # Playing
    def play(self, file, debug=False, test=False):
        a = self._replace(self.json["play"]["command"]["text"], "{args1}", file)
        b = self._replace2(self.json["play"]["command"]["split"], {"{args1}":file})
        if debug:
            print(a)
            print(b)
        if not test:
            try:
                subprocess.run(b)
            except FileNotFoundError:
                print(self.json["play"]["errors"][FileNotFoundError]["text"])
    # Stopping
    def stop(self, debug=False, test=False):
        a = self.json["stop"]["command"]["text"]
        b = self.json["stop"]["command"]["split"]
        if debug:
            print(a)
            print(b)
        if not test:
            try:
                subprocess.run(b)
            except FileNotFoundError:
                print(self.json["stop"]["errors"][FileNotFoundError]["text"])
if __name__ == "__main__":
    j = {
        "play":{
            "command":{
                "text":"termux-media-player play {args1}",
                "split":["termux-media-player", "play", "{args1}"]
            },
            "errors":{
                FileNotFoundError:{
                    "text":"The file is not found. make sure you are using termux and termux-api is instaled"
                }
            }
        },
        "stop": {
            "command":{
                "text":"termux-media-player stop",
                "split":["termux-media-player", "stop"]
            },
            "errors":{
                FileNotFoundError:{
                    "text":"The file is not found. make sure you are using termux and termux-api is instaled"
                }
            }
        }
        
    }
    a = BackendType(j)
    a.play("hello.mp3", debug=True)
    input("Press any key...")
    a.stop(debug=True)
    