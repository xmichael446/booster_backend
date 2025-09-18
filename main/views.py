from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializers import LeaderBoardSerializer, StudentPointsSerializer


class LeaderBoardView(APIView):
    def get(self, request):
        qs = Student.objects.annotate(points_sum=Sum("hometask_entries__points"))

        students = list(qs.order_by("-points_sum", "id")[:50])

        serializer = LeaderBoardSerializer(students, many=True)
        data = serializer.data

        for idx, (item, student) in enumerate(zip(data, students), start=1):
            item["rank"] = idx
            item["points"] = getattr(student, "points_sum", 0) or 0

        return Response(data)


class StudentPointsView(APIView):
    def get(self, request, access_code):
        qs = Student.objects.annotate(points_sum=Sum("hometask_entries__points"))

        try:
            student = qs.get(access_code=access_code)
        except Student.DoesNotExist:
            return Response({"error": "Invalid access code"}, status=404)

        student_points = getattr(student, "points_sum", 0) or 0

        higher_count = qs.filter(
            points_sum__gt=student_points
        ).count()

        tie_break_count = qs.filter(
            points_sum=student_points,
            id__lt=student.id
        ).count()

        rank = higher_count + tie_break_count + 1

        serializer = StudentPointsSerializer(student)
        data = serializer.data
        data["rank"] = rank
        data["points"] = student_points

        return Response(data)
