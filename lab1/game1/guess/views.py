from django.shortcuts import render
import random

def index(request):
    if request.method == 'POST':
        try:
            guess = int(request.POST.get('guess'))
            target = request.session.get('target', random.randint(1, 100))
            request.session['target'] = target

            if guess < target:
                message = "Too low!"
            elif guess > target:
                message = "Too high!"
            else:
                message = f"Correct! The number was {target}. Play again?"
                request.session['target'] = random.randint(1, 100)
        except (ValueError, TypeError):
            message = "Please enter a valid number."
    else:
        if 'target' not in request.session:
            request.session['target'] = random.randint(1, 100)
        message = ""

    return render(request, 'guess/index.html', {'message': message})
