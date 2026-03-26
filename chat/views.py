from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from.models import Room, Message

# Create your views here.
@login_required
def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'chat/room_list.html', {'rooms' : rooms})

@login_required
def room_detail(request, room_name):
    room = get_object_or_404(Room, name=room_name)
    messages = Message.objects.filter(room=room).order_by('timestamp')[:50]
    return render(request, 'chat/room_detail.html', {
        'room': room,
        'messages': messages
    })