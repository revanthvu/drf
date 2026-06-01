from django.urls import path
from .views import *
urlpatterns = [
    path("operations/",student_view),
    path("update/<int:id>",update_student),
    path("delbyid/<int:id>",delete_student_by_id),
    path("viewall/",view_all_students),
    path("viewbyid/<int:id>",view_by_id)
]