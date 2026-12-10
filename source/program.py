import raylibpy as raylib
from raylibpy import Color
from source.vectors import Vector2
from source.rendering import Renderer,Texture2D
from source.player import Player
from source.world import Scene
from source.enemies import Enemy
import enum
import time
import random

class GameStates(enum.Enum):
    PAUSED = enum.auto()
    RUNNING = enum.auto()


class Program:

    def __init__(self,debugMode):
        self.state = GameStates.RUNNING
        self.debugMode = debugMode
        

        self.renderer = Renderer(700,800,"Program",SCALE=0.25)
        self.renderer.loadFont("assets\\fonts\\firjar\\Firjar-Bold.ttf")
        self.camera = self.renderer.camera

        self.scene = Scene((self.renderer.width,self.renderer.height))
        self.scene.addEnemy(Enemy((150,150),(32,32),800))

        self.player = Player((-200,-200),(32,32))
        self.texture = Texture2D("assets/images/test/mountain.jpg")

    def start(self):
        self.runStart = time.time()
        self.state = GameStates.RUNNING

    def reset(self):
        self.state = GameStates.PAUSED

    def run(self):

        while not raylib.window_should_close():
            if raylib.is_key_pressed(raylib.KeyboardKey.KEY_GRAVE):
                self.debugMode = not self.debugMode

            match self.state:
                case GameStates.RUNNING:
                    self.tick()
                case GameStates.PAUSED:
                    self.start()

            self.render()


    def tick(self):
        self.deltaTime = raylib.get_frame_time()
        self.player.handleInput()
        self.player.updatePhysics(self.deltaTime)
        self.scene.updateEnemies(self.deltaTime, self.player)
        self.scene.updateBullets(self.deltaTime)

    def renderDebug(self):
        return
        raylib.draw_fps(10,10)

    def render(self):
        with self.renderer:
            self.renderer.setCameraPositionLerp(self.player.position,self.deltaTime)

            # self.renderer.drawTexturePro(self.texture,(position.x,position.y),self.texture.size,rotation=-90,origin=(self.texture.size/2))
            self.scene.tilemap.draw(self.renderer)
            self.player.draw(self.renderer)
            self.scene.drawEnemies(self.renderer)
            self.scene.drawBullets(self.renderer)


            if self.debugMode:
                self.renderDebug()
       
        raylib.draw_fps(10,10)

        self.renderer.display()
