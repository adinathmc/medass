from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer, UserSerializer

#AUTH_USER_MODEL = 'users.User' from Settings.py is used here.
User = get_user_model() 

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer #serializer_class and permission_classes both are Django Rest Framework's built in variable.
    permission_classes = [permissions.AllowAny] #Allow anyone to access API End Point. 'AllowAny' is imported from rest_framework import permissions.

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True) #executes validate() of serializer.
        user = serializer.save() #executes create() of serializer.

        # Return tokens immediately on register
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=201)


class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user