import turtle
from state_name import State
import pandas as pd

screen = turtle.Screen()
screen.setup(height= 550, width = 750)
screen.title('U.S. States Game')
image = 'blank_states_img.gif'
screen.addshape(image)
turtle.shape(image)

us_states = State()

data = pd.read_csv('50_states.csv')
all_states = data.state.to_list()
guessed_states = []


game_is_on = True

while game_is_on:
    answer_state = screen.textinput(title = f"{us_states.score}/50 States Correct", prompt= "What's another state name?").title()
    correct_guess = data[data['state'] == answer_state]
    if answer_state in all_states and answer_state not in guessed_states:
        us_states.name(correct_guess.state.item(), correct_guess.x.item(), correct_guess.y.item())
        us_states.update_score()
        guessed_states.append(answer_state)


    if us_states.score == 50:
        game_is_on = False


    if answer_state == 'Exit':
        missing_states = [state for state in all_states if state not in guessed_states]
        new_df = pd.DataFrame(missing_states)
        new_df.to_csv('states_to_learn.csv')
        game_is_on = False





#title moet ook score weergeven bv 5/50



