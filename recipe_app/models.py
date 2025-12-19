from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self): return self.name

class Recipe(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    ingredients = models.TextField()
    steps = models.TextField()
    image = models.ImageField(upload_to='recipe_images/', null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    likes = models.ManyToManyField(User, related_name='recipe_likes', blank=True)
    bookmarks = models.ManyToManyField(User, related_name='bookmarked_recipes', blank=True)
    created = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name
    def total_likes(self): return self.likes.count()
    def total_bookmarks(self): return self.bookmarks.count()

class Comment(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'Comment by {self.user} on {self.recipe}'

class Rating(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stars = models.IntegerField(default=1)
    class Meta:
        unique_together = ('recipe', 'user')
    def __str__(self): return f'{self.stars} by {self.user}'
