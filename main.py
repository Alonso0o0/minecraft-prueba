from panda3d.core import *
from direct.showbase.ShowBase import ShowBase
from noise import pnoise2
import math

class MinecraftLike(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.disableMouse()  # Controlaremos la cámara manualmente

        # --- Cámara inicial ---
        self.camera.setPos(0, -30, 10)
        self.pitch = 0
        self.yaw = 0

        # --- Luz ambiental y direccional ---
        ambient = AmbientLight('ambient')
        ambient.setColor((0.4, 0.4, 0.4, 1))
        self.render.setLight(self.render.attachNewNode(ambient))

        dlight = DirectionalLight('dlight')
        dlnp = self.render.attachNewNode(dlight)
        dlnp.setHpr(45, -45, 0)
        self.render.setLight(dlnp)

        # --- Terreno simple ---
        self.generate_terrain()

        # --- Controles ---
        self.key_map = {"w": False, "s": False, "a": False, "d": False}
        for key in self.key_map:
            self.accept(key, self.update_key, [key, True])
            self.accept(f"{key}-up", self.update_key, [key, False])

        # --- Movimiento del mouse ---
        self.winProps = WindowProperties()
        self.winProps.setCursorHidden(True)
        self.win.requestProperties(self.winProps)
        self.center_mouse()

        self.taskMgr.add(self.update, "updateTask")

    # ======================================================
    # === FUNCIONES DE CONTROL =============================
    # ======================================================

    def update_key(self, key, state):
        self.key_map[key] = state

    def update(self, task):
        dt = globalClock.getDt()
        speed = 20 * dt

        # Movimiento básico
        dir_y = 0
        dir_x = 0
        if self.key_map["w"]: dir_y += 1
        if self.key_map["s"]: dir_y -= 1
        if self.key_map["a"]: dir_x -= 1
        if self.key_map["d"]: dir_x += 1

        # Calcula movimiento relativo a la cámara
        heading = self.camera.getH() * (3.14159 / 180.0)
        dx = (dir_y * math.sin(heading) + dir_x * math.cos(heading)) * speed
        dy = (dir_y * math.cos(heading) - dir_x * math.sin(heading)) * speed

        pos = self.camera.getPos()
        self.camera.setPos(pos.x + dx, pos.y + dy, pos.z)

        # Control del mouse
        md = self.win.getPointer(0)
        x = md.getX()
        y = md.getY()
        delta_x = x - self.win.getXSize() / 2
        delta_y = y - self.win.getYSize() / 2

        self.yaw -= delta_x * 0.1
        self.pitch -= delta_y * 0.1
        self.pitch = max(-90, min(90, self.pitch))

        self.camera.setHpr(self.yaw, self.pitch, 0)
        self.center_mouse()

        return task.cont

    def center_mouse(self):
        self.win.movePointer(0, int(self.win.getXSize() / 2), int(self.win.getYSize() / 2))

    # ======================================================
    # === GENERACIÓN DE TERRENO ============================
    # ======================================================

    def generate_terrain(self):
        for x in range(-10, 11):
            for y in range(-10, 11):
                height = int(pnoise2(x * 0.1, y * 0.1) * 5)
                for z in range(height):
                    block = loader.loadModel("models/box")
                    block.reparentTo(self.render)
                    block.setScale(1)
                    block.setPos(x * 2, y * 2, z * 2)
                    block.setColor(0.3, 0.7 - z*0.05, 0.2, 1)

app = MinecraftLike()
app.run()
