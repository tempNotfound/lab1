from django.shortcuts import render
import random

CHOICES = ['rock', 'paper', 'scissors']

def index(request):
    if request.method == 'POST':
        user_choice = request.POST.get('choice', '').lower()
        computer_choice = random.choice(CHOICES)

        if user_choice == computer_choice:
            result = "It's a tie!"
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'paper' and computer_choice == 'rock') or \
             (user_choice == 'scissors' and computer_choice == 'paper'):
            result = "You win!"
        else:
            result = "Computer wins!"

        return render(request, 'rps/index.html', {
            'user_choice': user_choice,
            'computer_choice': computer_choice,
            'result': result
        })
    else:
        return render(request, 'rps/index.html')
