from django.shortcuts import render, redirect, get_object_or_404
from .models import Recipe, Category, Comment, Rating
from .forms import RecipeForm, CommentForm, RatingForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home(request):
    q = request.GET.get('q','')
    recipes = Recipe.objects.all().order_by('-created')
    if q:
        recipes = recipes.filter(name__icontains=q)
    categories = Category.objects.all()
    return render(request, 'recipe_app/home.html', {'recipes': recipes, 'categories': categories, 'q': q})

@login_required
def add_recipe(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            return redirect('home')
    else:
        form = RecipeForm()
    return render(request, 'recipe_app/add_recipe.html', {'form': form})

def view_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    comment_form = CommentForm()
    rating_form = RatingForm()
    user_rating = None
    if request.user.is_authenticated:
        try:
            user_rating = Rating.objects.get(recipe=recipe, user=request.user)
        except Rating.DoesNotExist:
            user_rating = None
    comments = Comment.objects.filter(recipe=recipe).order_by('-timestamp')
    return render(request, 'recipe_app/view_recipe.html', {'recipe': recipe, 'comments': comments, 'comment_form': comment_form, 'rating_form': rating_form, 'user_rating': user_rating})

@login_required
def edit_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.user != recipe.author:
        return redirect('view_recipe', id=id)
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('view_recipe', id=id)
    else:
        form = RecipeForm(instance=recipe)
    return render(request, 'recipe_app/edit_recipe.html', {'form': form, 'recipe': recipe})

@login_required
def delete_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.user == recipe.author:
        recipe.delete()
    return redirect('home')

@login_required
def like_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.user in recipe.likes.all():
        recipe.likes.remove(request.user)
    else:
        recipe.likes.add(request.user)
    return redirect('view_recipe', id=id)

@login_required
def bookmark_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.user in recipe.bookmarks.all():
        recipe.bookmarks.remove(request.user)
    else:
        recipe.bookmarks.add(request.user)
    return redirect('view_recipe', id=id)

@login_required
def add_comment(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            c.recipe = recipe
            c.user = request.user
            c.save()
    return redirect('view_recipe', id=id)

@login_required
def rate_recipe(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    if request.method == 'POST':
        form = RatingForm(request.POST)
        if form.is_valid():
            stars = form.cleaned_data['stars']
            rating, created = Rating.objects.update_or_create(recipe=recipe, user=request.user, defaults={'stars': stars})
    return redirect('view_recipe', id=id)

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'recipe_app/auth/signup.html', {'form': form})


from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('/')

from django.core.mail import send_mail

# send_mail(
#     'Test Email',
#     'Email is working',
#     'chiragnaik343@gmail.com',
#     ['yourgmail@gmail.com'],
# )
