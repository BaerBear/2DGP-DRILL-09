# world[0] : 가장 밑에
# world[1] : 그 위에
# world[2] : 가장 위에
world = [[], [], []]

# 월드에 객체 추가
def add_object(obj, depth = 0):
    world[depth].append(obj)

# 월드 전체의 객체들을 업데이트
def update():
    for layer in world:
        for obj in layer:
            obj.update()

# 월드 전체의 객체들을 그린다.
def render():
    for layer in world:
        for obj in layer:
            obj.draw()

# 월드에서 객체 제거
def remove_object(obj):
    for layer in world:
        if obj in layer:
            layer.remove(obj)
            return

    print("존재하지 않는 객체 제거 시도.")