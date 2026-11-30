from source.enemies import Bullet,Enemy
from source.vectors import Vector2
from source.collisions import AxisAlignedCollider
from source.rendering import Renderer, Texture2D
import enum
import math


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

    def addEnemy(self,enemy:Enemy):
        self.enemies.append(enemy)

    def addBullet(self,bullet:Bullet):
        self.bullets.append(bullet)

    def updateEnemies(self, deltaTime, player):
        for enemy in self.enemies: enemy.update(deltaTime, player, self)

    def updateBullets(self, deltaTime):
        for bullet in self.bullets: bullet.update(deltaTime)

    def drawEnemies(self, renderer:Renderer):
        for enemy in self.enemies: enemy.draw(renderer)

    def drawBullets(self, renderer:Renderer):
        for bullet in self.bullets: bullet.draw(renderer)


class Tiles(enum.Enum):
    EMPTY = enum.auto()
    GRASS = enum.auto()

class TileMap:
    def __init__(self,size):
        self.grid = {}
        self.size = size
        self.tileSize = Vector2(71,24)
        for x in range(self.size): 
            for y in range(self.size): 
                self.grid[(x, y)] = Tiles.GRASS
        self.image = Texture2D("assets/images/tiles/tile.png")

    def getVisibleTiles(self,renderer:Renderer) -> list:
        topLeft = renderer.getScreenToWorld((0,0))
        bottomRight = renderer.getScreenToWorld((renderer.width,renderer.height))

        xRange = math.ceil((bottomRight.x - topLeft.x) / (self.tileSize.x-2)) +2 # the -2 is to account for the pixel overlap when layering
        yRange = math.ceil((bottomRight.y - topLeft.y) / (self.tileSize.y-2)) +1
        
        startPos = (topLeft / self.tileSize).floor() - (1,1)
        positionsDict = {}
        for x in range(startPos.x, startPos.x+xRange):
            xPos = x*self.tileSize.x
            yOffset = x%2 * (self.tileSize.y/2)
            for y in range(startPos.y, startPos.y+yRange):
                yPos = y*self.tileSize.y
                if yPos + yOffset in positionsDict:
                    positionsDict[yPos + yOffset].append(xPos)
                else:
                    positionsDict[yPos + yOffset] = [xPos]

        yPositions = sorted(positionsDict.keys())


        positionsList = []
        for y in yPositions:
            for x in positionsDict[y]:
                positionsList.append(Vector2(x,y))


        return positionsList

        

    def draw(self,renderer:Renderer):
        for position in self.getVisibleTiles(renderer):
            renderer.drawTexture(self.image,position)



        #18 pix down
        #11 down 43 across