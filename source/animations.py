from source.rendering import Renderer, Texture2D
import time
import os

class Animations():
    def __init__(self, path, frameRate, states=None):
        if not states:
            extraPaths = os.listdir(path)
            self.images = [Texture2D(path + "/" + extraPath) for extraPath in extraPaths]
            self.frames = len(self.images)
        else:
            self.images = {}
            self.frames = {}
            for state in states:
                extraPaths = os.listdir(path + "/" + state)
                self.images[state] = [Texture2D(path + "/" + state + "/" + extraPath) for extraPath in extraPaths]
                self.frames[state] = len(self.images[state])
            
        self.secPerFrame = 1/frameRate
        self.frameRate = frameRate

    def getCurrentFrame(self, state=None):
        
        if not state:
            self.index = int(time.time() / self.secPerFrame) % int(self.frames)
            return self.images[self.index]
        else:
            self.index = int(time.time() / self.secPerFrame) % int(self.frames[state])
            return self.images[state][self.index]
