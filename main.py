from panda3d.core import *
from direct.showbase.ShowBase import ShowBase
from panda3d.core import loadPrcFile, DirectionalLight, AmbientLight, TransparencyAttrib
from direct.gui.OnscreenImage import OnscreenImage

from noise import pnoise2
import math


loadPrcFile("cbt-panda3d-minecraft-main\settings.prc")
class MinecraftLike(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.loadLight()
        self.loadModels()
        self.terrain(20,20,10)
        self.setupCamera()
        self.setupSkybox()







    def loadLight(self):
        mainLight = DirectionalLight("main light")
        mainLightNodePath = render.attachNewNode(mainLight)
        mainLightNodePath.setHpr(30,-60, 0)
        render.setLight(mainLightNodePath)

        ambientLight = AmbientLight("ambient light")
        ambientLight.setColor((0.3,0.3,0.3,1))
        mainLightNodePath = render.attachNewNode(ambientLight)
        render.setLight(mainLightNodePath)

    def loadModels(self):
        self.grassBlock = loader.loadModel("cbt-panda3d-minecraft-main\grass-block.glb")
        self.sandBlock=loader.loadModel("cbt-panda3d-minecraft-main\sand-block.glb") 
        self.dirtBlock = loader.loadModel("cbt-panda3d-minecraft-main\dirt-block.glb")
        self.stoneBlock = loader.loadModel("cbt-panda3d-minecraft-main\stone-block.glb")
    def terrain(self,xs,ys,zs):
        for x in range(xs):
            for y in range(ys):
                for z in range(zs):
                    newBlockNode = render.attachNewNode("new-block-placeholder")
                    if z==0:
                        if x<xs*0.8:
                            self.grassBlock.instanceTo(newBlockNode)
                        else:
                           self.sandBlock.instanceTo(newBlockNode)
                    elif z<=3:
                        if z==1 and x>=xs//4:
                           self.sandBlock.instanceTo(newBlockNode)
                        else:
                           self.dirtBlock.instanceTo(newBlockNode)
                    else:
                        self.stoneBlock.instanceTo(newBlockNode)
                    
                    newBlockNode.setPos(x*2-20,y*2-20,-z*2)
    def setupCamera(self):
        self.disableMouse()
        self.camera.setPos(0, 0, 3)

        crosshairs = OnscreenImage(
            image = "cbt-panda3d-minecraft-main\crosshairs.png",
            pos = (0,0,0),
            scale = 0.05
        )
        crosshairs.setTransparency(TransparencyAttrib.MAlpha)

    def setupSkybox(self):
        skybox = loader.loadModel("skybox\skybox.egg")
        skybox.setScale(500)
        skybox.setBin("background",1)
        skybox.setDepthWrite(0)
        skybox.setLightOff()
        skybox.reparentTo(render)

        


game = MinecraftLike()
game.run()
