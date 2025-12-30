from appfinal.models import category

def get_categories(req):
    categories=category.objects.all()
    data={
        'categories':categories
    }
    return data