import sys
from object_3d import *
from camera import *
from projection import *
import pygame as pg


class SoftwareRender:

    def __init__(self):
        pg.init()
        # Smaller resolution so the title bar stays on screen
        self.RES = self.WIDTH, self.HEIGHT = 1280, 720
        self.H_WIDTH, self.H_HEIGHT = self.WIDTH // 2, self.HEIGHT // 2
        self.FPS = 60
        self.screen = pg.display.set_mode(self.RES)
        self.clock = pg.time.Clock()
        self.create_objects()

    def create_objects(self):
        self.camera = Camera(self, [-5, 5, -50])
        self.projection = Projection(self)
        self.model = self.get_object_from_file('resources/lowpoly_tree.obj')

        self.object = Object3D(self)
        self.object.translate([0.2, 0.4, 0.2])
        self.axes = Axes(self)
        self.axes.translate([0.7, 0.9, 0.2])

        self.world_axes = Axes(self)
        self.world_axes.movement_flag = False
        self.world_axes.scale(2.5)
        self.world_axes.translate([0.0001, 0.0001, 0.0001])


    def get_object_from_file(self, filename):

        vertex, faces = [], []
        with open(filename) as f:
            for line in f:
                if line.startswith('v '):
                    vertex.append([float(i) for i in line.split()[1:]] + [1])
                elif line.startswith('f'):
                    faces_ = line.split()[1:]
                    faces.append([int(face_.split('/')[0]) - 1 for face_ in faces_])
        return Object3D(self, vertex, faces)

    def draw(self):
        self.screen.fill(pg.Color("darkslategray"))
        self.world_axes.draw()
        self.axes.draw()
        self.object.draw()
        self.model.draw()

    def check_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            # Press ESC anytime to close immediately
            if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                pg.quit()
                sys.exit()

    def run(self):
        while True:
            self.check_events()
            self.draw()
            self.camera.control()
            pg.display.set_caption(f"FPS: {self.clock.get_fps():.1f}")
            pg.display.flip()
            self.clock.tick(self.FPS)


if __name__ == "__main__":
    app = SoftwareRender()
    app.run()
