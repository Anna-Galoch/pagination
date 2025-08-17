from django.shortcuts import render
from django.conf import settings
from django.http import HttpResponse

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'sandwich': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    'avocado_toast': {
    'хлеб, ломтик': 1,
    'авокадо, шт': 0.5,
    'яйцо, шт': 1,
    },
    'carbonara': {
    'макароны, г': 0.3,
    'сыр, г': 0.05,
    'яйцо, шт': 1,
    'сливки, г': 0.5,
    },
}


def hello(request):
    return HttpResponse('hello from Djungo')

def recipe_view(request, recipe_name):
    recipe = DATA[recipe_name].copy()
    servings = request.GET.get('servings')
    
    if servings and servings.isdigit():
        servings = int(servings)
        for ingredient in recipe:
            recipe[ingredient] *= servings
    
    
    context = {
        'recipe': recipe,
        'recipe_name': recipe_name.capitalize(),
        'servings': servings or 1
    }
    
    return render(request, 'calculator/index.html', context)

