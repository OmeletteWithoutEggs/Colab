from source.enemies import Bullet,Enemy
from source.vectors import Vector2
from source.collisions import AxisAlignedCollider
from source.rendering import Renderer, Texture2D

class Scene:
    def __init__(self,size):
        self.bullets : list[Bullet] = []
        self.enemies : list[Enemy] = []
        self.bounds = Vector2(size)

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

class TileMap:
    def __init__(self):
        self.grid = {}
        self.size = 20
        for x in range(self.size):
            for y in range(self.size): self.grid[(x, y)] = 1
        self.image = Texture2D("assets/images/tiles/tile.png")

    def render(self):
        pass
    #alex over here pls

    