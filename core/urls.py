from django_distill import distill_path
from . import views

def get_index():
    return None

# Using distill to specify which pages I want to be exported
urlpatterns = [
    distill_path('', views.index, name='index', distill_func=get_index, distill_file='index.html'),
]
