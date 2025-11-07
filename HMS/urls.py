
from django.urls import path
from .import views
urlpatterns = [
   path('',views.index),
   path('log_view',views.log_view,name='log_view'),
   path('admin_home',views.admin_home,name='admin_home'),
   path('std_view',views.std_view,name='std_view'),
   path('std_list',views.std_list,name='std_list'),
   path('update_std/<int:data_id>/',views.update_std,name='update_std'),
   path('logout_view',views.logout_view,name='logout_view'),
   path('delete_std/<int:data_id>/',views.delete_std,name='delete_std'),
   path('room_view',views.room_view,name='room_view'),
   path('room_list',views.room_list,name='room_list'),
   path('delete_room/<int:data_id>/',views.delete_room,name='delete_room'),
   path('update_room/<int:data_id>/',views.update_room,name='update_room'),
   path('student_home',views.student_home,name='student_home'),
   path('post_notice/', views.post_notice, name='post_notice'),
   path('notice_list/', views.notice_list, name='notice_list'),
   path('submit_complaint/', views.submit_complaint, name='submit_complaint'),
   path('view_complaints/', views.view_complaints, name='view_complaints'),
   path('reply_complaint/<int:complaint_id>/', views.reply_complaint, name='reply_complaint'),
   path('book_now',views.book_now,name='book_now'),
   path('book_room/<int:room_id>/', views.book_room, name='book_room'),
   path('available_rooms',views.available_rooms,name='available_rooms'),
   path('student_profile',views.student_profile,name='student_profile'),
   path('view_std_com/', views.view_std_com, name='view_std_com'),
]


