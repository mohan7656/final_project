from base.models import Category

def get_categories(request):
    categories=Category.objects.all()
    data={
        'categories':categories
    }
    return data