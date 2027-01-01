from django_distill import distill_path
from . import views

def get_none():
    return None

# Using distill to specify which pages I want to be exported
urlpatterns = [
    distill_path('', views.index, name='index', distill_func=get_none, distill_file='index.html'),
    distill_path('cv/', views.cv_view, name='cv', distill_func=get_none, distill_file='cv/index.html'),
]
