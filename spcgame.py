import random

def spc(system_list):
	global score, system_win, user_win
	system_choice = random.choice(system_list)
	
	if system_choice=='s':
		print("System have chosen Stone.")
	elif system_choice=='p':
		print("System have chosen Paper.")
	else:
		print("System have chosen Scissor.")
	
	user = input("Enter a letter for stone 's', paper 'p', scissor 'c' : \n")
	
	if system_choice=='s' and user=='p':
		print(user_win)
		score += 1
		print('Score increased by 1\n')
		
	elif system_choice=='s' and user=='c':
		print(system_win)
		score -= 1
		print('Score decreased by 1\n')
		
	elif system_choice=='p' and user=='s':
		print(system_win)
		score -= 1
		print('Score decreased by 1\n')
		
	elif system_choice=='p' and user=='c':
		print(user_win)
		score += 1
		print('Score increased by 1\n')
		
	elif system_choice=='c' and user=='s':
		print(user_win)
		score += 1
		print('Score increased by 1\n')
		
	elif system_choice=='c' and user=='p':
		print(system_win)
		score -= 1
		print('Score decreased by 1\n')
		
	else:
		print("Match Tied! / Invalid input.")
		print("Score is neither increase nor decrease.\n")

if __name__=="__main__":
	print("Welcome to stone paper scissor game.")
	rule = ''' Rule : 
	If you won then score will be increase by 1.
	If you lose then score will be decrease by 1.
	If you tied or enter incorrect input your score remain as it is. 
	There are two players in this game:
		System and User (You)
		
	Game rule: stone destroys scissor.
	scissor cuts paper.
	paper covers stone.
	
	When your choice damage or dominate by opponent, you will lose and when your choice dominate opponent, you will win.
	
	At the END OF GAME:
	If you are on track or score well you will win otherwise you will lose the game.
	When you score more than half of turn you will be on track. When your score reach exact no. of turns, you will be consider as excellent. Otherwise, you will lose the game.\n'''
	
	system_win = "You lose!"
	user_win = "You win!"
	
	print(rule)
	
	system_list = ['s', 'p', 'c']
	score = 0
	try:
		turn = int(input("Enter no. of turns: "))
	except:
		print("Invalid input")
		exit()
	if turn<=0:#Handling Negative no.
		turn = abs(turn)
	
	for i in range(0, turn):
		spc(system_list)
	print("You Scored : ", f"{score}/{turn}")
	
	if score==turn:
		print("Congrats! You are Excellent.")
	elif score>=int(turn/2):
		print("Congrats! You keep on track.")
	else:
		print("Oops! You lose the game")