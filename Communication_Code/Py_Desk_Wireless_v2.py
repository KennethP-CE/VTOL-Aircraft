import pygame


class XboxController:

    def __init__(self, d):
        self.deadzone = float(d)

    def connect(self):
        while True:
            pygame.init()
            pygame.joystick.init()
            pygame.event.pump()
            count = pygame.joystick.get_count()
            if(count == 0):
                pygame.quit()
                input("No controllers detected. Type something once you plug one in.")
            else:
                print("Controller detected.")
                self.Controller = pygame.joystick.Joystick(0)
                self.Controller.init()
                print("Controller connected")
                break

    def applyDeadzone(self, value):
        if (abs(value) < self.deadzone):
            return 0
        else:
            newValue = round(value, 2)
            return newValue

    def pumpCSV(self):
        pygame.event.pump()
        lx = self.applyDeadzone(self.Controller.get_axis(0))
        ly = self.applyDeadzone(-1*self.Controller.get_axis(1))
        rx = self.applyDeadzone(self.Controller.get_axis(2))
        ry = self.applyDeadzone(-1*self.Controller.get_axis(3))
        ab = self.Controller.get_button(0)
        bb = self.Controller.get_button(1)
        xb = self.Controller.get_button(2)
        yb = self.Controller.get_button(3)
        lb = self.Controller.get_button(4)
        rb = self.Controller.get_button(5)
        self.currentCSV = f"<{lx},{ly},{rx},{ry},{ab},{bb},{xb},{yb},{lb},{rb}>"

    def finish(self):
        pygame.quit()


Xbox = XboxController(0.15)
Xbox.connect()
Xbox.finish()