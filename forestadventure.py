import random
import unittest

class Player:
  def __init__(self, name, hp):
    self.name = name
    self.hp = hp
  def show_hp(self):
    return self.hp
  def eat_waffle(self):
    self.hp +=7
  def eat_bacon(self):
    self.hp += 10
  def get_blowtorched(self):
    self.hp -= 30

Eddie = Player(Eddie, 100)


print("Hello Great Explorer! Gear up for a dangerous mission, you need to go to the lost forests of Gangurnalia")
breakfast = input("You wake up at 7 AM. You are in your caravan in Gangurnalia. You brush your teeth and go to the kitchen. What do you eat for breakfast, waffle or bacon? ")
if breakfast=="Bacon" or breakfast=="bacon":
  print("Healthy meal. You gain 10 hp. Current HP is ",Eddie.show_hp())
elif breakfast=="Waffle" or 
