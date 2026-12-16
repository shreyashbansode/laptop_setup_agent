from django.urls import path

from .views import create_conversation_view ,get_conversations_view,get_conversations_view_by_id,send_message_view
urlpatterns = [
    path('conversation',create_conversation_view,name="create_conversation_view"),
    path('conversation/get',get_conversations_view,name="get_conversations_view"),
   path( "conversation/get/<str:thread_id>/", get_conversations_view_by_id, name="get_conversations_view_by_id"),

# Add chat
   path(
    "chat/send",
    send_message_view,
    name="send_message"
),
]
