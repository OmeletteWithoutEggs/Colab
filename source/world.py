from source.enemies import Bullet,Enemy
from source.vectors import Vector2
from source.collisions import AxisAlignedCollider
from source.rendering import Renderer, Texture2D
import enum


class Scene:
    def __init__(self,size):
        self.bullets : list[Bullet] = []
        self.enemies : list[Enemy] = []
        self.bounds = Vector2(size)
        self.tilemap = TileMap(20)

    def getEnemyColliders(self) -> list[AxisAlignedCollider]:
        colliders  = []
        for enemy in self.enemies:
            if hasattr(enemy,"collider"):
                colliders.append(enemy.collider())
        return colliders
    
    def getBulletColliders(self) -> list[AxisAlignedCollider]:
        colliders  = []
        for bullet in self.bullets:
            if hasattr(bullet,"collider"):
                colliders.append(bullet.collider())
        return colliders

    def addEnemy(self,enemy):
        self.enemies.append(enemy)

    def addBullet(self,bullet):
        self.bullets.append(bullet)


class Tiles(enum.Enum):
    EMPTY = enum.auto()
    GRASS = enum.auto()

class TileMap:
    def __init__(self,size):
        self.grid = {}
        self.size = size
        for x in range(self.size): 
            for y in range(self.size): 
                self.grid[(x, y)] = Tiles.GRASS
        self.image = Texture2D("assets/images/tiles/tile.png")

    def draw(self,renderer:Renderer):
        positions = {}
        for x in range(10):
            xPos = x*71
            yOffset = x%2 *12
            for y in range(10):
                yPos = y*24
                if yPos + yOffset in positions:
                    positions[yPos + yOffset].append(xPos)
                else:
                    positions[yPos + yOffset] = [xPos]

        yPositions = sorted(positions.keys())

        for y in yPositions:
            for x in positions[y]:
                renderer.drawTexture(self.image,(x,y))


        #18 pix down
        #11 down 43 across