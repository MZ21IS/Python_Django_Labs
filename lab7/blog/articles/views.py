from django.shortcuts import render, redirect
from django.http import Http404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Article

def archive(request):
    posts = Article.objects.all().order_by('-created_date')
    return render(request, 'archive.html', {'posts': posts})

def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {'post': post})
    except Article.DoesNotExist:
        raise Http404

def create_post(request):
    if not request.user.is_authenticated:
        raise Http404

    form = {'title': '', 'text': '', 'errors': ''}

    if request.method == 'POST':
        form['title'] = request.POST.get('title', '').strip()
        form['text'] = request.POST.get('text', '').strip()

        if not form['title'] or not form['text']:
            form['errors'] = 'Не все поля заполнены.'
        elif Article.objects.filter(title=form['title']).exists():
            form['errors'] = 'Статья с таким названием уже существует.'
        else:
            post = Article.objects.create(
                title=form['title'],
                text=form['text'],
                author=request.user
            )
            return redirect('get_article', article_id=post.id)

    return render(request, 'create_post.html', {'form': form})

def registration(request):
    form = {'username': '', 'email': '', 'errors': ''}

    if request.method == 'POST':
        form['username'] = request.POST.get('username', '').strip()
        form['email'] = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        if not form['username'] or not form['email'] or not password or not password2:
            form['errors'] = 'Заполните все поля.'
        elif password != password2:
            form['errors'] = 'Пароли не совпадают.'
        elif User.objects.filter(username=form['username']).exists():
            form['errors'] = 'Пользователь с таким логином уже существует.'
        else:
            User.objects.create_user(
                username=form['username'],
                email=form['email'],
                password=password
            )
            return redirect('user_login')

    return render(request, 'registration.html', {'form': form})

def user_login(request):
    form = {'username': '', 'errors': ''}

    if request.method == 'POST':
        form['username'] = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not form['username'] or not password:
            form['errors'] = 'Введите логин и пароль.'
        else:
            user = authenticate(request, username=form['username'], password=password)
            if user is not None:
                login(request, user)
                return redirect('archive')
            else:
                form['errors'] = 'Неверный логин или пароль.'

    return render(request, 'login.html', {'form': form})