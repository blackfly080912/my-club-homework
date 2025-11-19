from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

ground = Entity(model='plane', position= (0,-0.5, 0), collider='box', scale = (100,0,100), texture='brick')


player = FirstPersonController(model='cube', speed=5,  scale = (1,2,1), color = color.red, y = 30, origin_y=-.5 )


camera.z = -5






blocks = []

def update():
    # 각 블록에 중력 적용 및 위치 업데이트
    for block in blocks:
        block.velocity.y -= 0.01  # 중력
        block.position += block.velocity

        # 바닥 충돌 처리
        if block.position.y <= 0:
            block.position.y = 0
            block.velocity = Vec3(0,0,0)

        # 플레이어와 충돌 처리 (블록이 플레이어 위로 올라가도록)
        hit_info = block.intersects(player)
        if hit_info.hit:
            block.position.y = player.position.y + 1.5
            block.velocity = Vec3(0,0,0)
 
  

def input(key):
    if key == 'left mouse down':
        # 마우스 클릭 시 플레이어 앞에 블록 생성
        block = Entity(
            model='cube',
            color=color.azure,
            scale=0.5,
            position=player.position + camera.forward * 2 + Vec3(0,1,0),
            collider='box'
        )
        block.velocity = camera.forward * 0.2 + Vec3(0,0.1,0)
        blocks.append(block)

app.run()
