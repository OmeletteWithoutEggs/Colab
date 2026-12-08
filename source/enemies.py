from source.vectors import Vector2
from source.player import Player
from source.rendering import Renderer
from source.animations import Animations
from source.collisions import AxisAlignedCollider
import enum
import time



class Bullet:
    def __init__(self,position,size,speed,targetPosition):
        self.position = Vector2(position)
        self.targetPosition = targetPosition
        self.speed = speed
        self.width , self.height = size
        self.collider = AxisAlignedCollider(self.position,(self.width,self.height),(self.width/2,self.height/2))
        self.movingBy = (self.targetPosition - self.position).normalised() * self.speed

    def update(self,deltaTime):
        self.position += self.movingBy * deltaTime

    def draw(self, renderer:Renderer):
        renderer.drawRectangle(self.position, (self.width, self.height), (255,0,0,255))

class EnemyStates(enum.Enum):
    IDLE = enum.auto()
    FLEEING = enum.auto()
    MOVING = enum.auto()


class Enemy:
    def __init__(self,position,size,speed):
        self.state = EnemyStates.IDLE
        self.fleeDistance = 100
        self.fleeStep = 200
        self.targetPosition = None
        self.position = Vector2(position)
        self.velocity = Vector2(0,0)
        self.moveSpeed = speed
        self.shootSpeed = 0.01
        self.width , self.height = size
        self.collider = AxisAlignedCollider(self.position,(self.width,self.height),offset=(self.width/2,self.height/2))
        self.images = Animations("assets/images/enemy", 6)
        self.timer = 0

    def update(self,deltaTime,player:Player,scene):
        self.move(player)
        self.position += self.velocity * deltaTime
        self.velocity = Vector2(0,0)
        self.timer += deltaTime
        if self.timer > self.shootSpeed:
            scene.addBullet(Bullet(self.collider.center, (12,12), 500, player.collider.center))
            self.timer = 0

    def draw(self, renderer:Renderer):
        renderer.drawTexturePro(self.images.getCurrentFrame(), self.position, (self.width, self.height),origin=(self.width/2,self.height/2))
        self.collider.draw(renderer)

    def move(self, player:Player):
        playerToSelf = self.position - player.position
        distanceToPlayer = playerToSelf.magnitude
        match self.state:
            case EnemyStates.IDLE:
                if distanceToPlayer < self.fleeDistance:
                    self.targetPosition = self.position + playerToSelf.normalised(self.fleeStep)
                    self.state = EnemyStates.FLEEING
                else:
                    self.targetPosition = None
            case EnemyStates.FLEEING:
                selfToTarget = self.targetPosition - self.position

                if distanceToPlayer < self.fleeStep:
                    self.velocity = playerToSelf.normalised(self.moveSpeed)
                else:
                    self.state = EnemyStates.IDLE
