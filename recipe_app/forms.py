from django import forms
from .models import Recipe, Comment, Rating
class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['name','category','ingredients','steps','image']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']

class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['stars']
