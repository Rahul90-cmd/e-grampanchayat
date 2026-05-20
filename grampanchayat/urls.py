from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('report/', views.report_view, name='report'),
    path('', views.public_home, name='public_home'),
    path('', views.dashboard, name='dashboard'),
    path('citizens/', views.home, name='home'),
    path('add/', views.add_citizen, name='add'),
    path('edit/<int:id>/', views.edit_citizen, name='edit'),
    path('delete/<int:id>/', views.delete_citizen, name='delete'),
    
    path('dashboard/', views.dashboard, name='dashboard'),
    path('yojana/', views.yojana_list, name='yojana_list'),
    path('yojana/add/', views.yojana_add, name='yojana_add'),
    path('yojana/delete/<int:id>/', views.yojana_delete),
    path('gallery/', views.gallery_view, name='gallery'),
    path('grievance/', views.grievance_view, name='grievance'),
    path('certificate/', views.certificate_request_view, name='certificate'),
    path('ration/', views.ration_list, name='ration_list'),
    path('ration/add/', views.ration_add, name='ration_add'),
    path('ration/delete/<int:id>/', views.ration_delete),
    path('yojana/edit/<int:id>/', views.yojana_edit, name='yojana_edit'),
    path('ration/edit/<int:id>/', views.ration_edit, name='ration_edit'),
    path('announcement/edit/<int:id>/', views.announcement_edit, name='announcement_edit'),

    path('announcement/', views.announcement_list, name='announcement_list'),
    path('announcement/add/', views.announcement_add, name='announcement_add'),
    path('announcement/delete/<int:id>/', views.announcement_delete),
]