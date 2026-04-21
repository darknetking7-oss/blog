from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import user_blog
from .serializers import BlogSerializer

# 1. Blog List aur Create View
@api_view(['GET', 'POST'])
def blog_list(request):
    if request.method == 'GET':
        # Saare blogs fetch karein
        blogs = user_blog.objects.all()
        serializer = BlogSerializer(blogs, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        # Naya blog add karein
        serializer = BlogSerializer(data=request.data)
        if serializer.is_valid():
            # Agar user login hai toh author save karein
            serializer.save(author=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 2. Blog Detail, Update aur Delete View
@api_view(['GET', 'PUT', 'DELETE'])
def blog_detail(request, pk):
    try:
        blog = user_blog.objects.get(id=pk)
    except user_blog.DoesNotExist:
        return Response({'error': 'Blog nahi mila!'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = BlogSerializer(blog)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = BlogSerializer(blog, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        blog.delete()
        return Response({'message': 'Blog delete ho gaya!'}, status=status.HTTP_204_NO_CONTENT)