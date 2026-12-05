import random
import sys

print("=== Rock, Paper, Scissors ===")

player_score = 0
computer_score = 0
tie_count = 0

options = ["Rock", "Paper", "Scissors"]

while True:
    while True:
        playerMove = input("Enter (R)ock, (P)aper, (S)cissor or (Q)uit: ").strip().title()
        if playerMove == "Quit":
            print("Thank You for playing!")
            sys.exit()
        if playerMove not in options:
            print("Invalid choice, try again")
            break
            
        computerMove = random.choice(options)
        print(f"You chose: {playerMove}")
        print(f"Computer chose: {computerMove}")
        
        winner = "Player wins"
        playing = "playing"
        if playerMove == computerMove:
            print("It's a tie!")
            playing = "tie"
            tie_count += 1
        elif playerMove == "Rock" and computerMove == "Scissors":
            playing = winner
            print("You win!")
        elif playerMove == "Scissors" and computerMove == "Paper":
            playing = winner
            print("You win!")
        elif playerMove == "Paper" and computerMove == "Rock":
            playing = winner
            print("You win!")
        else:
            print("Computer wins!")
            
        if playing == winner:
            player_score += 1
        elif playing != "tie":
            computer_score += 1
        
        print(f"Score -> You: {player_score} | Computer: {computer_score} | Ties: {tie_count} ")
        
        play = input("Play again? (yes/no): ").lower()
        if play == "yes":
            continue
        else:
            break
        
    print("=== Final Score")
    print(f"Score -> You: {player_score} | Computer: {computer_score} | Ties: {tie_count} ")
    
    if player_score > computer_score:
        print("You won overall")
    elif computer_score > player_score:
        print("Computer won")
    else:
        print("It ended in a draw")
    
    print("Thanks for playin. Goodbye!")
    break
 