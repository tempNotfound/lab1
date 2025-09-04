from django.shortcuts import render
import random

WORDS = [
    'python', 'django', 'developer', 'programming', 'computer',
    'algorithm', 'database', 'framework', 'application', 'software'
]

def index(request):
    if request.method == 'POST':
        guess = request.POST.get('guess', '').lower()
        original_word = request.session.get('original_word', '')

        if guess == original_word:
            message = f"Correct! The word was '{original_word}'."
            word = random.choice(WORDS)
            jumbled_word = ''.join(random.sample(word, len(word)))
            request.session['original_word'] = word
            request.session['jumbled_word'] = jumbled_word
        else:
            message = "Wrong! Try again."
            jumbled_word = request.session.get('jumbled_word', '')
    else:
        word = random.choice(WORDS)
        jumbled_word = ''.join(random.sample(word, len(word)))
        request.session['original_word'] = word
        request.session['jumbled_word'] = jumbled_word
        message = ""

    return render(request, 'jumble/index.html', {
        'jumbled_word': jumbled_word,
        'message': message
    })
