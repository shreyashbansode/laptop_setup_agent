from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.
from rest_framework import status
import uuid
from .models import Conversation
from .serilizers import ConversationSerializer ,SendMessageSerializer,ChatMessageSerializer
from django.shortcuts import get_object_or_404



#   API for the conversation --------------------------------------------------------------------------
@api_view(['POST'])
def create_conversation_view(request):
       
       thread_id = str(uuid.uuid4())

       conversation = ConversationSerializer(data={
               "thread_id": thread_id,
                "title": "New Conversation"
       })
       if conversation.is_valid():
              conversation.save()
              return Response({
                     "success":True,
                     "message":"conversation added success"
              })

       return Response({
              "errors" :conversation.errors,
              "success":False
       })


@api_view(['GET'])
def get_conversations_view(request):
       if request.method=='GET':
              get_data =Conversation.objects.all()
              serilize_data = ConversationSerializer(get_data,many=True )
              return Response({
                     "success":True,
                     "data":serilize_data.data
              },status=status.HTTP_200_OK)

       return Response({
              "success":False,
              "message":"Faile to get data"
       })

@api_view(['GET'])
def get_conversations_view_by_id(request,thread_id):
       if request.method=='GET':
              get_data =Conversation.objects.get(thread_id=thread_id)
              serilize_data = ConversationSerializer(get_data)
              return Response({
                     "success":True,
                     "data":serilize_data.data
              },status=status.HTTP_200_OK)

       return Response({
              "success":False,
              "message":"Faile to get data"
       })


#   API for the send chat --------------------------------------------------------------------------




@api_view(["POST"])
def send_message_view(request):

    # Step 1: Validate incoming request data
    serializer = SendMessageSerializer(data=request.data)

    if serializer.is_valid():

        # Step 2: Get validated data
        thread_id = serializer.validated_data["thread_id"]
        message = serializer.validated_data["message"]

        # Step 3: Find conversation using thread_id
        conversation = get_object_or_404(
            Conversation,
            thread_id=thread_id
        )

        # Step 4: Prepare ChatMessage data
        save_data = ChatMessageSerializer(
            data={
                "conversation": conversation.id,
                "content": message,
                "role": "user"
            }
        )

        # Step 5: Validate and save message
        if save_data.is_valid():

            save_data.save()

            return Response({
                "success": True,
                "message": "Message added successfully",
                "data": save_data.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "success": False,
            "errors": save_data.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    return Response({
        "success": False,
        "errors": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)