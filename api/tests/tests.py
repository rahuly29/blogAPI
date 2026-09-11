import pytest
from restapiapp.models import Blog

@pytest.mark.django_db
def test_blog_models():
    title = 'The Book Of Life'
    content = 'Book about healthy life'
    author = 'Rahul Yadav'

    blog = Blog.objects.create(
        title = title,
        content = content,
        author = author
    )

    assert blog.title == title
    assert blog.content == content
    assert blog.author == author
