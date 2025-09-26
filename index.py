import random


class Sprite:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def show(self):
        print(f"{self.name} is currently {self.color}")

    def change_color(self, new_color):
        self.color = new_color
        print(f"{self.name} changed color to {self.color}")


sprite1 = Sprite("Sprite A", "Red")
sprite2 = Sprite("Sprite B", "Blue")

sprite1.show()
sprite2.show()


def custom_event_change_color(sprite_list):
    colors = ["Green", "Yellow", "Purple", "Orange", "Pink"]
    for sprite in sprite_list:
        new_color = random.choice(colors)
        sprite.change_color(new_color)


print("\n🎮 Custom Event Triggered: Changing Colors...\n")
custom_event_change_color([sprite1, sprite2])


sprite1.show()
sprite2.show()
