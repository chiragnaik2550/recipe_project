from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_recipe, name='add_recipe'),
    path('recipe/<int:id>/', views.view_recipe, name='view_recipe'),
    path('recipe/<int:id>/edit/', views.edit_recipe, name='edit_recipe'),
    path('recipe/<int:id>/delete/', views.delete_recipe, name='delete_recipe'),
    path('recipe/<int:id>/like/', views.like_recipe, name='like_recipe'),
    path('recipe/<int:id>/bookmark/', views.bookmark_recipe, name='bookmark_recipe'),
    path('recipe/<int:id>/comment/', views.add_comment, name='add_comment'),
    path('recipe/<int:id>/rate/', views.rate_recipe, name='rate_recipe'),

    path('login/', auth_views.LoginView.as_view(template_name='recipe_app/auth/login.html'), name='login'),
    # path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('logout/', views.logout_view,name='logout'),
    path('signup/', views.signup, name='signup'),

    # path('reset_password/', auth_views.PasswordResetView.as_view(template_name='recipe_app/auth/password_reset.html'), name='reset_password'),
    path('reset_password_sent/', auth_views.PasswordResetDoneView.as_view(template_name='recipe_app/auth/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='recipe_app/auth/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset_password_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='recipe_app/auth/password_reset_complete.html'), name='password_reset_complete'),

    path('', views.home, name='home'),

    path(
        'reset_password/',
        auth_views.PasswordResetView.as_view(
            template_name='recipe_app/auth/password_reset.html',
            email_template_name='recipe_app/auth/password_reset_email.html',
            subject_template_name='recipe_app/auth/password_reset_subject.txt'
        ),
        name='reset_password'
    ),

    path(
        'reset_password_sent/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='recipe_app/auth/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='recipe_app/auth/password_reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset_password_complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='recipe_app/auth/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
]
