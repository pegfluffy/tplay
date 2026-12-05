import subprocess
#↓↓↓isso daqui tem um motivo↓↓↓
from backend import BackendType
class Player:
    def __init__(self, bck:BackendType):
        # Oxi???
        self.bck = bck
    def play(self, file:str, debug:bool=False):
        self.bck.play(file, debug=debug)
    def stop(self, debug:bool=False):
        self.bck.stop(debug=debug)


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
    
        
        