import turtle
from operator import index

import pandas as pd
from PIL import Image
import pandas

#TODO : Resize the image for the screen
#img = Image.open("Africa-Country-Blank-Map.gif")
#largeur, hauteur = 800, 600  # Taille de la fenêtre
#img = img.resize((largeur, hauteur))
#img.save("Africa_country_blank_map_resized.gif")

screen = turtle.Screen()
screen.setup(800, 900)

image = "Africa_country_blank_map_resized.gif"

screen.addshape(image)
t=turtle.Turtle()
t.shape(image)

# TODO : Create the countries with their coordianates
#data = []
#def get_mouse_click_coor(x, y):
#    country = screen.textinput("Pays", "Nom du pays:")
#    if country:
#        data.append([country, x, y])
#        pd.DataFrame(data, columns=["country", "x", "y"]).to_csv(
#            "africa_countries.csv",
#            index = False
#        )
#turtle.onscreenclick(get_mouse_click_coor)
#turtle.mainloop()

#TODO : Order the countries alphabetically & create a csv for that
#data_new = pandas.read_csv("africa_countries.csv")
#df = pd.DataFrame(data_new)
#country_alphabet = df.sort_values("country")
#pandas.DataFrame(country_alphabet).to_csv("country_alphabet.csv",index=False)

data_country = pandas.read_csv("country_alphabet.csv")
all_african_countries = data_country.country.to_list()
african_countries = []
while len(african_countries) < 53:

    answer_guessed = screen.textinput(title=f"{len(african_countries)} countries guessed",
                                      prompt="What's another country in Africa").title()

    if answer_guessed == "Exit":
        missing_countries = []
        for country in all_african_countries:
            if country not in african_countries:
                missing_countries.append(country)
        new_data = pandas.DataFrame(missing_countries)
        new_data.to_csv("Countries_in_africa_to_learn")
        break

    if (answer_guessed in all_african_countries
            and answer_guessed not in african_countries):
        african_countries.append(answer_guessed)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        country_data = data_country[data_country.country == answer_guessed]
        t.goto(country_data.x.item(), country_data.y.item())
        t.write(answer_guessed)

print(african_countries)




screen.exitonclick()