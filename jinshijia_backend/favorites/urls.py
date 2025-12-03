from django.urls import path
from .views import FavoriteListView, FavoriteAddView, FavoriteRemoveView

urlpatterns = [
    path('list/', FavoriteListView.as_view(), name='favorite-list'),
    path('add/', FavoriteAddView.as_view(), name='favorite-add'),
    path('remove/', FavoriteRemoveView.as_view(), name='favorite-remove'),
]
