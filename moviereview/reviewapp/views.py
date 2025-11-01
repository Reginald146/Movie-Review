from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from .models import Movie, Review, ReviewReaction
from django.db.models import Count, Q
# Create your views here.
def register_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match.'})

        if User.objects.filter(username=name).exists():
            return render(request, 'register.html', {'error': 'Username already taken.'})

        user = User.objects.create(
            username=name,
            email=email,
            password=make_password(password)
        )
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        user = authenticate(username=name, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials.'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')



def home(request):
    genre = request.GET.get('genre')
    year = request.GET.get('year')
    sort_by = request.GET.get('sort')

    movies = Movie.objects.all()

    if genre:
        movies = movies.filter(genre__iexact=genre)
    if year:
        movies = movies.filter(release_year=year)
    if sort_by == 'popularity':
        movies = movies.order_by('-popularity_score')

    return render(request, 'home.html', {'movies': movies})



def submit_review(request, movie_id):
    if not request.user.is_authenticated:
        return redirect('login')

    movie = get_object_or_404(Movie, id=movie_id)
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        rating = int(request.POST.get('rating'))

        Review.objects.create(
            user=request.user,
            movie=movie,
            title=title,
            content=content,
            rating=rating,
            is_approved=False
        )
        return redirect('home')
    return render(request, 'submit_review.html', {'movie': movie})



def react_to_review(request, review_id, reaction):
    if not request.user.is_authenticated:
        return redirect('login')

    review = get_object_or_404(Review, id=review_id)
    is_like = True if reaction == 'like' else False

    ReviewReaction.objects.update_or_create(
        user=request.user,
        review=review,
        defaults={'is_like': is_like}
    )
    return redirect('home')


def movie_reviews(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    reviews = Review.objects.filter(movie=movie, is_approved=True)
    return render(request, 'movie_reviews.html', {'movie': movie, 'reviews': reviews})
