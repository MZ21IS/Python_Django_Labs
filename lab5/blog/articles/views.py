from django.shortcuts import render, redirect
from django.http import Http404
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